---
title: "Application-Layer Reasoning, Explained (8/14): Memory Is a Coordination Problem"
date: 2027-08-12 06:00:00 +1200
categories: [Tech, AI/ML]
tags: [LLM applications, reasoning systems, memory, agents, coordination, series]
description: "A controlled catalogue simulation shows how shared-state overwrites and stale worker results affect an answer."
---

**Where this sits:** Part 7 examined checks on an existing answer. This part asks what happens when information must survive across steps or be combined across workers. Part 9 examines evaluation, permissions and costs together.

An application can give a model more context without changing its weights. It can also retain facts from earlier steps, hand subtasks to separate workers and combine their outputs. Those capabilities make a longer workflow possible, but they introduce a question that a prompt alone cannot answer: **which state belongs to this task, which version does it describe, and who is allowed to change it?**

In a simulation using 40 synthetic catalogue cases, a direct rule and two workers with separate result slots both matched all 40 current reference labels. When the two workers wrote to the same slot and the second overwrote the first, the final answer matched 23 cases and was wrong in 17. When the second worker used an old catalogue shard, the merged answer matched 25 and was wrong in 15. A version guard rejected all 40 visibly old shards; changing the old shard's declared version to the current value made the guard accept all of them again.

These are deliberately constructed failures, not rates from deployed agents. The workers are deterministic Python functions, run sequentially: there are no language-model calls or parallel processes. The direct answer and reference share the same selection rule, so 40/40 is an internal consistency check, not independent evidence of reliability.

![Six state and coordination conditions, with correct answers, wrong answers and abstentions](/assets/pic/app-reasoning-8-memory.png)
_There are 40 cases per condition. A guard's abstention is not a successful recommendation. The final row deliberately labels an old shard as current; the guard checks the label, not its provenance._

## Memory is more than a longer prompt

A workflow can retain several different kinds of information:

- **Working state:** the current task, constraints, completed steps and pending actions.
- **Retrieved evidence:** records or documents, with source, scope and freshness information.
- **Longer-lived memory:** information intentionally retained between tasks, subject to access, retention and deletion rules.
- **Derived summaries:** compressed results that save space but can omit conditions or preserve an earlier mistake.

These categories can coexist. A conversation transcript is not automatically an authoritative record, and a summary is not the original evidence. A system that stores a product as available should preserve where that fact came from and when it was checked; a preference or instruction should not silently become a verified product fact. Retrieved or user-supplied content should be treated as data, not automatically promoted into instructions or permissions.

The [Generative Agents paper](https://arxiv.org/html/2304.03442v2) describes a memory stream, retrieval using relevance, recency and importance, and higher-level reflections in an interactive simulation of 25 agents. Its goal is believable simulated behaviour, not catalogue accuracy or database consistency. It illustrates an architectural choice: an agent need not place every previous observation into every prompt, but retrieval and summarisation make the choice of what returns to context part of the system's behaviour.

A useful memory record therefore needs more than text. Depending on the task, it may need an owner, task identifier, source, timestamp or snapshot, access scope and expiry. Even those fields do not make a claim true: their trust depends on who supplies them and how the application verifies them.

## More workers mean more coordination

A multi-worker system divides work and combines results. It can search different sources or examine different parts of a problem without forcing every worker to carry the entire history. It can also duplicate effort, share the same incorrect assumption, overwrite state or return mutually inconsistent findings.

[Anthropic's engineering report](https://www.anthropic.com/engineering/multi-agent-research-system) describes a lead agent that delegates research to subagents and synthesises their findings. It also reports increased token usage and coordination challenges. Those are the builder's observations about its system and evaluation, not a universal cost or quality multiplier. The experiment below does not reproduce that system.

Adding a second worker is not, by itself, a demonstration of improved reasoning. The meaningful comparison is against a simpler workflow on the same task, including the cost of producing, communicating, checking and combining results. If a single deterministic rule can already solve the task from trusted data, a team of model-driven agents may add cost without adding value.

## Two shards and one shared slot

The catalogue task is unchanged: choose the cheapest red product in stock with price at most 60, breaking ties by ID. If none qualifies, return `NONE`. Each of the 40 cases has six invented products. Ten cases were constructed to have no qualifying current product; the mix is not a sample of production traffic.

The simulation splits the products into `ABC` and `DEF`. Each worker returns its shard's best eligible product, including its price, or no candidate. A merger chooses the better of the two winners using the same price and ID rule. Keeping only an ID would not be enough for that comparison.

Six conditions use the same cases:

1. **Direct:** apply the rule to all six current products.
2. **Overwrite:** the first and second workers write their reports to the same dictionary key, in that order. The second report replaces the first. The merger sees only the second report.
3. **Separate:** the reports use two distinct keys. A merger checks the expected shard IDs and declared versions, then compares the winners.
4. **Stale:** the `ABC` worker uses current data, while the `DEF` worker uses the saved old version. The merger does not check versions.
5. **Guarded:** the same stale reports are merged only if both declare the expected version and shard IDs. The old shard declares version 1 and is rejected with `UNKNOWN`.
6. **Forged:** the old `DEF` report is deliberately relabelled as version 2. The same guard now accepts it.

The overwrite is a specified, deterministic last-writer-wins sequence, not a measurement of a race condition. The version guard checks the two report labels and declared shard IDs; it does not authenticate either field or independently verify that a worker chose the correct winner. `UNKNOWN` is an abstention. It is not the same as `NONE`, which asserts that no qualifying product exists.

## The result depends on what survives

In case 1, the current `ABC` winner is C at 43 and the current `DEF` winner is D at 57. The correct answer is C. In the overwrite condition, the D report replaces the C report and the merger returns D. Each worker's local result is valid; the loss occurs when one result overwrites the other.

The stale condition produces a different error in the same case. The old `DEF` report also names D, but its old price is 41. The merger compares old D at 41 with current C at 43 and returns D. The product ID alone would conceal the price change.

Across the 40 cases:

- Direct and separate-slot merge each match **40**, with no wrong answers. Both use the same facts and selection rule as the reference.
- The shared-slot overwrite matches **23** and gets **17** wrong. This is the consequence of the particular write order and task split in the script.
- The mixed-version merge matches **25** and gets **15** wrong. Some answers remain correct even though the evidence is stale.
- The version guard releases **0** answers and abstains on **40**. It prevents these particular stale reports from being used, but it does not complete the task.
- With the old shard's version deliberately falsified, the guard releases all 40 answers: **25** match and **15** are wrong, exactly the same outputs as the unchecked stale condition.

Separate slots solve the overwritten-report problem in this example. They do not solve the stale-data problem. A version label detects the honest mismatch in this example. It does not prove that the labelled data came from a trusted current snapshot. Real systems need appropriate source authentication and freshness guarantees, not just a field named `version`.

## Run the simulation

The following script uses only the Python standard library. Run it as `python3 app8.py --n 40 --out app8_results.json`. It regenerates the same deterministic current and old product records used in the earlier catalogue experiment, stores each case and its results locally, and makes no network calls or external writes. It does write the JSON output file in the working directory.

A four-case pilot was run first; its records matched the first four records of the 40-case run. The regenerated current and old records were compared with all 40 saved catalogue fixtures. A separate scoring script recomputed the outcomes from product rows. That check uses another implementation of the same task specification; it is not an independent business-rule or production validation.

`app8.py`:

```python
import argparse
import json
import random
from collections import Counter
from pathlib import Path


SHARDS = ('ABC', 'DEF')
MODES = ('direct', 'overwrite', 'separate', 'stale', 'guarded', 'forged')


def catalogue(i):
    rng = random.Random(1907 + i)
    current = [dict(id=chr(65 + j), price=rng.randrange(15, 96),
                    colour=rng.choice(['red', 'blue']),
                    stock=rng.choice(['yes', 'no'])) for j in range(6)]
    if i % 4 == 0:
        for p in current:
            if p['colour'] == 'red' and p['stock'] == 'yes':
                p['price'] = 61 + rng.randrange(25)
    else:
        current[rng.randrange(6)].update(
            colour='red', stock='yes', price=rng.randrange(15, 60))
    rng = random.Random(40000 + i)
    old = [dict(p, price=max(1, p['price'] + rng.randrange(-20, 21)),
                stock=rng.choice(['yes', 'no'])) for p in current]
    return current, old


def best(rows):
    eligible = [r for r in rows if r['colour'] == 'red'
                and r['stock'] == 'yes' and r['price'] <= 60]
    return min(eligible, key=lambda r: (r['price'], r['id'])) if eligible else None


def label(row):
    return row['id'] if row is not None else 'NONE'


def report(rows, ids, version):
    part = [r.copy() for r in rows if r['id'] in ids]
    return {'ids': ''.join(r['id'] for r in part),
            'version': version, 'winner': best(part)}


def merge(reports, guarded=False):
    if guarded:
        if len(reports) != 2 or any(
            r['ids'] != ids or r['version'] != 2
            for r, ids in zip(reports, SHARDS)
        ):
            return 'UNKNOWN'
    candidates = [r['winner'] for r in reports if r['winner'] is not None]
    return label(best(candidates))


def run_case(i):
    current, old = catalogue(i)
    gold = label(best(current))
    first = report(current, SHARDS[0], 2)
    second = report(current, SHARDS[1], 2)
    second_old = report(old, SHARDS[1], 1)
    second_forged = dict(second_old, version=2)

    # Deterministic last-writer-wins schedule, not actual concurrency.
    shared = {}
    shared['winner'] = first
    shared['winner'] = second
    separate = {'worker_ABC': first, 'worker_DEF': second}
    results = {
        'direct': label(best(current)),
        'overwrite': merge([shared['winner']]),
        'separate': merge([separate['worker_ABC'], separate['worker_DEF']], guarded=True),
        'stale': merge([first, second_old]),
        'guarded': merge([first, second_old], guarded=True),
        'forged': merge([first, second_forged], guarded=True),
    }
    return {'case': i, 'gold': gold, 'current': current, 'old': old,
            'first': first, 'second': second, 'second_old': second_old,
            'results': results}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--n', type=int, default=40)
    parser.add_argument('--out', default='app8_results.json')
    args = parser.parse_args()
    if not 1 <= args.n <= 40:
        parser.error('n must be from 1 to 40')
    records = [run_case(i) for i in range(args.n)]
    Path(args.out).write_text(json.dumps(records, indent=2) + '\n')
    for mode in MODES:
        counts = Counter('abstained' if r['results'][mode] == 'UNKNOWN' else
                         'correct' if r['results'][mode] == r['gold'] else 'wrong'
                         for r in records)
        print(f"{mode:9} cases={len(records):2} correct={counts['correct']:2} "
              f"wrong={counts['wrong']:2} abstained={counts['abstained']:2}")
    changed = [r for r in records if r['results']['stale'] != r['gold']]
    print('stale_mismatches=', len(changed),
          'forged_same_as_stale=', sum(r['results']['forged'] == r['results']['stale']
                                      for r in records))
    examples = [r for r in records if r['results']['overwrite'] != r['gold']]
    if examples:
        r = examples[0]
        print('overwrite_example:', 'case=', r['case'], 'gold=', r['gold'],
              'first=', label(r['first']['winner']),
              'second=', label(r['second']['winner']),
              'overwritten_result=', r['results']['overwrite'])
    if changed:
        r = changed[0]
        print('stale_example:', 'case=', r['case'], 'gold=', r['gold'],
              'current_second=', label(r['second']['winner']),
              'old_second=', label(r['second_old']['winner']),
              'stale_result=', r['results']['stale'])


if __name__ == '__main__':
    main()
```

Actual output from the 40-case run:

```text
direct    cases=40 correct=40 wrong= 0 abstained= 0
overwrite cases=40 correct=23 wrong=17 abstained= 0
separate  cases=40 correct=40 wrong= 0 abstained= 0
stale     cases=40 correct=25 wrong=15 abstained= 0
guarded   cases=40 correct= 0 wrong= 0 abstained=40
forged    cases=40 correct=25 wrong=15 abstained= 0
stale_mismatches= 15 forged_same_as_stale= 40
overwrite_example: case= 1 gold= C first= C second= D overwritten_result= D
stale_example: case= 1 gold= C current_second= D old_second= D stale_result= D
```

## A practical state contract

The demonstration suggests a design checklist, not a guarantee:

1. **Scope state:** associate each entry with the right task and user or tenant. Do not mix working memory with an authority to act.
2. **Make writes explicit:** assign separate result slots or use a store with appropriate atomic update and conflict handling. A namespaced key alone does not provide durable or transactional storage.
3. **Preserve provenance:** carry the source and snapshot alongside each claim, and validate them against a trusted boundary. An unchecked worker assertion is still an assertion.
4. **Define merge semantics:** specify completeness, tie-breaking, duplicate handling, failure and timeout behaviour before combining reports.
5. **Limit authority:** give each worker only the data and tools needed for its task. A recommendation, a purchase and a change to persistent state require different permissions. Denial is not a reason to route around access controls.
6. **Handle uncertainty:** if a required report is missing, stale or denied, abstain, obtain an authorised current source or hand the task to a person. Keep the distinction between no answer and a verified negative answer.
7. **Measure the whole workflow:** compare a single-worker or deterministic baseline with the coordinated alternative, including model calls, tokens, tool calls, latency, failures, retries and review. Apply retention and deletion policies to memory rather than keeping everything indefinitely.

For this small catalogue task, the direct rule scans six products. The two-worker variant also examines the same six products, divided into two reports, and adds a merge and state handling. These are counts of the intended data examined and reports produced, not measured latency or token costs. The script constructs all conditions together rather than profiling each one separately. No parallel speedup was measured.

## Limits

The catalogue and faults are synthetic. Old data and the overwrite schedule are injected on purpose, so their frequencies do not estimate operational failure rates. Both workers are deterministic functions, not autonomous language-model agents; the script runs them in a fixed sequence and does not test concurrent storage, transactions, retries, distributed failures or real permission enforcement. The guard checks only declared shard IDs and versions, not provenance or the correctness of a reported winner. The direct rule, merger and reference share the task specification, so their agreement does not independently validate that specification. Different tasks, worker implementations and data sources require their own evaluation.

The central lesson is not that shared memory or multiple agents are inherently unreliable. It is that memory and coordination are part of the application: what is retained, overwritten, trusted and combined can determine the final answer even when each local step appears reasonable.

Next: evaluation, permissions, human review and cost tradeoffs.
