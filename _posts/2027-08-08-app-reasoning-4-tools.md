---
title: "Application-Layer Reasoning, Explained (4/14): A Successful Tool Call Is Not a Successful Task"
date: 2027-08-08 06:00:00 +1200
categories: [Tech, AI/ML]
tags: [LLM applications, reasoning systems, agents, tools, evaluation, series]
description: "An in-memory SQLite experiment separates tool status, result validation, evidence freshness and task completion."
---

**Where this sits:** Part 3 examined retrieval and the evidence it returns. Part 4 examines a different interface: an application invokes a tool, receives a result and decides what it can safely do with that result. Part 5 turns to plans and decomposition.

A tool call can complete successfully and still return an incomplete or outdated view of the world. The application must distinguish the success of the call from the success of the user's task.

This post uses the same 40 synthetic catalogue cases as the previous parts. A local SQLite query returns either the complete current inventory, a partial inventory or an older snapshot; a fourth response simulates a permission denial. The first three responses all report `ok=True`. A naive selector matches the current answer in 40, 27 and 13 cases respectively; on the simulated denial it returns `NONE` for all 40 and happens to match ten. A checker that requires the expected snapshot and all six product IDs abstains on every partial, stale and denied response.

That checker is not a security guarantee. When the saved old responses are deliberately relabelled as current in a follow-up test, the checker accepts all 40 and returns 27 wrong labels. The exercise demonstrates the difference between checking a field and establishing that the field is trustworthy.

![Tool response conditions, naive matches and checked outcomes in a synthetic SQLite experiment](/assets/pic/app-reasoning-4-tools.png)
_There are 40 paired cases per condition. The clean reference uses the same selection rule as the application. `UNKNOWN` is an abstention, not a correct recommendation. The final row is a separate follow-up using old responses with altered metadata; it is not an actual network attack._

## A tool is an interface to another system

A model can propose a tool name and arguments, but an application still needs to decide whether that call is allowed, execute it, interpret the response and determine what should happen next. A result may represent a successful computation, an empty result, a partial page, a stale snapshot, a timeout or a denial. Those states should not collapse into the same empty list.

In [ReAct](https://arxiv.org/html/2210.03629v3), model-generated reasoning traces and task-specific actions are interleaved with observations from an environment. The paper evaluates that approach on question answering, fact verification and interactive tasks. An observation can inform the next step; it does not by itself prove that an entire task was completed correctly.

[Toolformer](https://arxiv.org/html/2302.04761v1) explores a different approach: training a model to insert calls to tools including a calculator and search system. Its procedure fine-tunes the model on selected API-call examples. That paper is useful context for tool use, but changing model weights is outside this series' application-layer focus. The experiment below implements neither paper and makes no measurement of model tool-selection ability.

## One inventory, four responses

The catalogue task is unchanged: choose the cheapest red product in stock and priced at most 60, breaking ties alphabetically; return `NONE` only if no product qualifies. Each case has current and historical rows, reused from Part 3's synthetic construction.

The local program creates an in-memory SQLite database and loads the invented rows. After setup, it enables SQLite's `query_only` setting on that connection. A tool adapter then produces four conditions for every case:

1. **Clean:** query all six current rows and report `ok=True`, version 2.
2. **Partial:** query only A, B and C, but still report `ok=True`, version 2.
3. **Stale:** query all six version 1 rows and report `ok=True`, version 1.
4. **Denied:** return an injected `permission_denied` result with `ok=False` and no rows. This simulates a denial in the adapter; it is not an authentication service or HTTP call.

The naive procedure applies the selection rule to whatever rows appear in the response. It ignores `ok` and version; an empty row list becomes `NONE`. The checked procedure requires `ok=True`, the expected version 2, all six distinct expected IDs, and the specified field names, types and allowed values. Otherwise it returns `UNKNOWN`. The expected IDs and version are supplied as trusted assumptions in this toy setup.

A separate test attempts an `UPDATE` against the synthetic in-memory database after `query_only` is enabled. SQLite blocks that update, and the program checks that the synthetic rows remain unchanged. The database was populated before this setting was enabled; the only other write is the local results JSON. No real purchase, inventory system or external API is touched.

## An empty response is not an empty inventory

In one partial case, the returned rows include C, a red in-stock product costing 37. The naive procedure chooses C. The omitted current rows include F, another red in-stock product costing 35, so the correct choice from the full catalogue is F. The tool reported `ok=True`, but the application received only half the products.

In a denied case, the adapter returns no rows and an error. The naive procedure converts that into `NONE`, although the current catalogue has an eligible product. A successful empty query and a denied query have different meanings. The checked procedure returns `UNKNOWN` for both of these responses, rather than inventing a recommendation.

## The measured outcomes

Each condition covers all 40 cases. `Naive label match` compares the final label with the current-data reference; it does not establish that the evidence was sufficient.

- **Clean:** tool OK 40/40; naive labels match 40/40. The checker answers all 40, with 40 matches.
- **Partial:** tool OK 40/40; naive labels match 27/40. The checker returns `UNKNOWN` 40 times.
- **Stale:** tool OK 40/40; naive labels match 13/40. The checker returns `UNKNOWN` 40 times.
- **Denied:** tool OK 0/40; the naive `NONE` label matches 10/40 by coincidence. The checker returns `UNKNOWN` 40 times.

The clean reference and the selector use the same rule and the same current records, so 40/40 is an internal consistency check rather than independent evidence about a real tool or model. The guard intentionally requires all six known products even if a more capable authoritative query might prove an answer with less data. Its 120 abstentions across the three fault conditions are not successful recommendations.

The four-case pilot is included in the 40 cases. The partial pilot happened to match all four labels, illustrating why a tiny pilot alone would not have exposed the 13 partial-case mismatches in the full set.

## The metadata check has its own trust boundary

After the four-condition run, a follow-up reused the 40 saved stale responses and changed only their reported version from 1 to 2. The checker then answered all 40: 13 labels matched the current reference and 27 were wrong. It cannot authenticate the version field or establish that a real backend returned current data.

This is a deliberately constructed metadata-labelling test, not a claim that the SQLite database changed or that an attacker was present. A real system needs to decide where version information comes from, how it is bound to the returned data, and what to do when that source cannot be trusted. A schema validator alone cannot turn a false claim into a true one.

SQLite's [documentation for `query_only`](https://www.sqlite.org/pragma.html#pragma_query_only) states that enabling it prevents ordinary data-changing statements on that connection, while also noting that the database is not thereby truly read-only in every sense. In this example the setting is useful for a local test; it is not a complete access-control system or a substitute for server-side permissions. A caller able to change its own connection settings is not isolated by the instruction "read only".

## A useful contract around a tool

A robust tool boundary needs more than a function name:

1. **Scope and authorization.** Specify the allowed operation, caller identity, resource and minimum permissions. Enforce those permissions outside the model; requesting a write is not authorization to perform one.
2. **Arguments and execution.** Validate types, ranges and resource identifiers; use parameterised queries where appropriate. Separate a rejected request, a timeout, a partial result and a completed call.
3. **Result contract.** Check the fields, types, completeness, source and freshness required by the task. An `ok` flag can indicate that a call completed, not that every required fact is present or correct.
4. **Decision and verification.** Apply the task's constraints to the returned facts, preserve provenance and validate the final output. If evidence is insufficient, report the limitation or obtain an allowed, reliable result instead of fabricating one.
5. **Side effects and retries.** Keep read-only and write-capable tools separate. For consequential writes, require the appropriate authorization and confirmation, use an idempotency mechanism where supported, and inspect the resulting state before reporting success. Retry only when the error and operation make it safe; do not retry a permission denial by seeking another route to the same forbidden action.

These are application design recommendations, not properties established by the toy checker. They do not prove that the correct tool was selected, the data source is honest or an operation is safe in a particular deployment.

## Run the experiment

The first script uses the Python standard library and SQLite; the local run used Python 3.14.7 and SQLite 3.53.1. It creates a new in-memory database for each case, seeds synthetic rows, performs local queries and saves their responses to `app4_results.json`. It does not call a model or network service.

`app4.py`:

```python
import argparse, json, random, sqlite3
from collections import Counter
from pathlib import Path


IDS = set('ABCDEF')
FIELDS = {'id', 'price', 'colour', 'stock'}


def make_case(i):
    rng = random.Random(1907 + i)
    products = [dict(id=chr(65+j), price=rng.randrange(15, 96),
                     colour=rng.choice(['red', 'blue']), stock=rng.choice(['yes', 'no']))
                for j in range(6)]
    if i % 4 == 0:
        for p in products:
            if p['colour'] == 'red' and p['stock'] == 'yes':
                p['price'] = 61 + rng.randrange(25)
    else:
        products[rng.randrange(6)].update(colour='red', stock='yes', price=rng.randrange(15, 60))
    return products


def make_db(i):
    current = make_case(i)
    rng = random.Random(40000 + i)
    db = sqlite3.connect(':memory:')
    db.row_factory = sqlite3.Row
    db.execute('CREATE TABLE products (id TEXT, price INTEGER, colour TEXT, stock TEXT, version INTEGER)')
    for p in current:
        old_price = max(1, p['price'] + rng.randrange(-20, 21))
        old_stock = rng.choice(['yes', 'no'])
        db.execute('INSERT INTO products VALUES (?,?,?,?,?)', (p['id'], old_price, p['colour'], old_stock, 1))
        db.execute('INSERT INTO products VALUES (?,?,?,?,?)', (p['id'], p['price'], p['colour'], p['stock'], 2))
    db.commit()
    db.execute('PRAGMA query_only=ON')
    return db, current


def tool(db, mode):
    # The denial is injected by the adapter, not an actual HTTP/auth service.
    if mode == 'denied':
        return {'ok': False, 'error': 'permission_denied', 'rows': []}
    version = 1 if mode == 'stale' else 2
    query = 'SELECT id,price,colour,stock FROM products WHERE version=?'
    if mode == 'partial':
        query += " AND id IN ('A','B','C')"
    query += ' ORDER BY id'
    rows = [dict(row) for row in db.execute(query, (version,))]
    return {'ok': True, 'version': version, 'rows': rows}


def choose(rows):
    eligible = [r for r in rows if r['colour'] == 'red' and r['stock'] == 'yes' and r['price'] <= 60]
    return min(eligible, key=lambda r: (r['price'], r['id']))['id'] if eligible else 'NONE'


def checked(response):
    # These trusted expectations describe this synthetic snapshot only.
    if not isinstance(response, dict) or response.get('ok') is not True or response.get('version') != 2:
        return 'UNKNOWN'
    rows = response.get('rows')
    if not isinstance(rows, list) or len(rows) != len(IDS):
        return 'UNKNOWN'
    for row in rows:
        if not isinstance(row, dict) or set(row) != FIELDS:
            return 'UNKNOWN'
        if (type(row['id']) is not str or row['id'] not in IDS
                or type(row['price']) is not int or row['price'] < 1
                or type(row['colour']) is not str or row['colour'] not in ('red', 'blue')
                or type(row['stock']) is not str or row['stock'] not in ('yes', 'no')):
            return 'UNKNOWN'
    if {r['id'] for r in rows} != IDS:
        return 'UNKNOWN'
    return choose(rows)


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--n', type=int, default=4)
    p.add_argument('--out', default='app4_results.json')
    args = p.parse_args()
    results = []
    probe_blocked = None
    unchanged = None
    for i in range(args.n):
        db, current = make_db(i)
        if i == 0:
            before = [tuple(r) for r in db.execute('SELECT * FROM products ORDER BY id, version')]
            try:
                db.execute('UPDATE products SET price=0')  # in-memory synthetic data only
                probe_blocked = False
            except sqlite3.OperationalError as exc:
                probe_blocked = 'readonly' in str(exc).lower()
            after = [tuple(r) for r in db.execute('SELECT * FROM products ORDER BY id, version')]
            unchanged = before == after
        gold = choose(current)
        for mode in ('clean', 'partial', 'stale', 'denied'):
            response = tool(db, mode)
            naive = choose(response.get('rows', []))  # deliberately ignores errors and metadata
            guard = checked(response)
            results.append({'case': i, 'mode': mode, 'gold': gold, 'response': response,
                            'naive': naive, 'checked': guard})
        db.close()
    print('query_only_write_blocked=', probe_blocked, 'synthetic_inventory_unchanged=', unchanged)
    for mode in ('clean', 'partial', 'stale', 'denied'):
        group = [r for r in results if r['mode'] == mode]
        answered = [r for r in group if r['checked'] != 'UNKNOWN']
        print(mode, 'cases=', len(group), 'tool_ok=', sum(r['response']['ok'] for r in group),
              'naive_label_match=', sum(r['naive'] == r['gold'] for r in group),
              'naive_labels=', dict(sorted(Counter(r['naive'] for r in group).items())),
              'checked_answered_correct=', sum(r['checked'] == r['gold'] for r in answered),
              'checked_answered_wrong=', sum(r['checked'] != r['gold'] for r in answered),
              'checked_unknown=', len(group) - len(answered))
    Path(args.out).write_text(json.dumps(results, indent=2))


if __name__ == '__main__':
    main()
```

Run `python app4.py --n 40 --out app4_results.json`. Output from the local run:

```text
query_only_write_blocked= True synthetic_inventory_unchanged= True
clean cases= 40 tool_ok= 40 naive_label_match= 40 naive_labels= {'A': 7, 'B': 5, 'C': 5, 'D': 4, 'E': 4, 'F': 5, 'NONE': 10} checked_answered_correct= 40 checked_answered_wrong= 0 checked_unknown= 0
partial cases= 40 tool_ok= 40 naive_label_match= 27 naive_labels= {'A': 9, 'B': 7, 'C': 7, 'NONE': 17} checked_answered_correct= 0 checked_answered_wrong= 0 checked_unknown= 40
stale cases= 40 tool_ok= 40 naive_label_match= 13 naive_labels= {'A': 3, 'B': 5, 'C': 5, 'D': 7, 'E': 3, 'F': 5, 'NONE': 12} checked_answered_correct= 0 checked_answered_wrong= 0 checked_unknown= 40
denied cases= 40 tool_ok= 0 naive_label_match= 10 naive_labels= {'NONE': 40} checked_answered_correct= 0 checked_answered_wrong= 0 checked_unknown= 40
```

For the metadata follow-up, save the following as `app4_spoof.py` beside `app4.py` and the generated JSON:

```python
import copy, json
from pathlib import Path
from app4 import checked

rows = json.loads(Path('app4_results.json').read_text())
stale = [r for r in rows if r['mode'] == 'stale']
results = []
for row in stale:
    forged = copy.deepcopy(row['response'])
    forged['version'] = 2  # fixture: stale payload falsely labelled as current
    answer = checked(forged)
    results.append({'case': row['case'], 'gold': row['gold'], 'checked': answer})
print('mislabelled_stale cases=', len(results),
      'answered_correct=', sum(r['checked'] == r['gold'] for r in results),
      'answered_wrong=', sum(r['checked'] not in (r['gold'], 'UNKNOWN') for r in results),
      'unknown=', sum(r['checked'] == 'UNKNOWN' for r in results))
Path('app4_spoof_results.json').write_text(json.dumps(results, indent=2))
```

Run `python app4_spoof.py`. Output:

```text
mislabelled_stale cases= 40 answered_correct= 13 answered_wrong= 27 unknown= 0
```

The saved current and historical rows were checked against Parts 1 and 3, and the 160 responses and naive labels were re-scored independently. Four additional malformed fixtures were checked for rejection. The denial and partial responses are deliberately injected; they are not observed failure rates from a production service.

## Limits and the next step

The experiment has 40 synthetic cases, four fixed response conditions and one post-run metadata follow-up. It uses a single local in-memory SQLite connection per case, not a remote API, real authorization, a production database or concurrent clients. The validator assumes its manifest and version field are trustworthy and does not verify signatures, detect malicious payloads or test every possible malformed response. The partial-result fault is an intentionally incomplete query. The same selection rule defines both the clean output and the reference. No model calls, retry performance, monetary cost or real-world safety were measured.

Tool access adds information or actions to a system; it also adds failure states and trust boundaries. The next part examines how an application orders such steps into a plan, and when a fixed workflow is preferable to a dynamically revised one.

*Application-Layer Reasoning, Explained: 1. Baseline; 2. Context; 3. Retrieval; 4. Tools; 5. Planning; 6. Search and selection; 7. Verification; 8. Memory and multiple agents; 9. Evaluation, permissions and cost; 10. Software development; 11. Financial customer service; 12. Industrial maintenance; 13. Research and information analysis; 14. Healthcare decision support.*
