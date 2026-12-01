---
title: "Application-Layer Reasoning, Explained (5/14): A Plan Needs a Way to Stop"
date: 2027-08-09 06:00:00 +1200
categories: [Tech, AI/ML]
tags: [LLM applications, reasoning systems, agents, planning, workflows, series]
description: "A controlled simulation compares a one-call catalogue workflow with a bounded conditional fallback."
---

**Where this sits:** Part 4 separated tool-call status from task success. This part asks what an application should do after it observes a result: finish, take an authorized next step, or stop. Part 6 examines search and selection among candidates.

A plan is more than a list of steps. It needs conditions for moving between them, a way to recognize insufficient evidence, and a stopping rule. Adding a fallback can recover from an incomplete result, but it can also add work without resolving anything.

This post reuses the 40 synthetic catalogue cases and saved tool responses from Part 4. A one-call workflow and a conditional workflow are tested on the same six deliberately constructed response conditions. Across the resulting 240 case-condition pairs, the one-call workflow returns 40 matching answers and abstains 200 times using 240 simulated reads. The conditional workflow returns 120 matching answers and abstains 120 times using 400 simulated reads. Neither returns a wrong label in these fixtures.

The improvement is built into two conditions: an incomplete or stale first response is followed by a complete current response. When the fallback is stale or denied, the conditional workflow spends an extra read and still abstains. When the first response is denied, it does not try the fallback. These are deterministic replayed fixtures, not a model benchmark, production failure rates or evidence that adaptive planning always beats fixed workflows.

![One-call and conditional workflows compared on six synthetic response conditions](/assets/pic/app-reasoning-5-planning.png)
_There are 40 cases per row; calls are totals for that row. `UNKNOWN` is an abstention. The backup replays saved responses rather than querying an independent service. Both workflows use the same validator and reference rule._

## Decomposition is not proof

A recommendation task can be decomposed into: obtain catalogue data, check whether it is usable, apply the product constraints, choose the cheapest qualifying item and return an answer. The dependencies matter: choosing before checking whether the data is complete can turn a partial result into a confident but unsupported recommendation.

A written plan does not guarantee that each step is correct or actually happened. A model can omit a step, perform it incorrectly, or describe a tool call without executing one. Application state should record observations and completed actions separately from proposed actions.

[Plan-and-Solve Prompting](https://arxiv.org/html/2305.04091v3) asks a language model first to devise a plan and then carry it out; the authors study reasoning prompts on arithmetic, commonsense and symbolic datasets. Its generated plan and steps are model text. The local example below instead uses a hand-written controller over saved responses: it does not implement that paper or measure whether a model can plan.

[ReAct](https://arxiv.org/html/2210.03629v3) interleaves model-generated reasoning and actions with observations from an environment. The observation can change the next action. That broader pattern is relevant here, but the toy controller uses prewritten conditions, not ReAct's model-generated actions or reasoning traces.

## Two workflows, the same evidence checks

Both workflows apply the Part 4 checker: it expects a successful response, version 2 and six distinct product IDs with the required fields. If the check passes, it selects the cheapest in-stock red product costing at most 60, breaking ties by ID. Otherwise the answer is `UNKNOWN`.

- **One-call:** inspect the primary response, then answer or abstain.
- **Conditional:** inspect the primary response. If it is incomplete or stale but reports `ok=True`, and a separate policy permits a backup read, inspect one backup response. Answer only if that response passes the same check. If the primary reports a denial, stop without calling the backup; if the backup fails, stop without a third read.

Both controllers are deterministic and written in advance. The conditional one adapts its next action to an observed result, but it is still a fixed, pre-specified workflow. A fixed workflow could include exactly these branches. The experiment compares a particular one-call policy with a particular conditional policy; it does not compare all static workflows with all dynamic planners.

The permission flag is an assumption passed into the toy controller, not an actual authorization service. In a real system, permissions must be enforced at the service boundary. A denied operation is not permission to pursue the same operation through another route.

## Six constructed conditions

The conditions reuse Part 4's saved `clean`, `partial`, `stale` and `denied` responses. A simulated backup is just another saved response for the same case: `clean` replays the current response, `stale` replays the old one and `denied` replays the injected error. There is no independent backup service and no network call.

1. **Clean primary:** both workflows answer after one read.
2. **Partial, then current:** the one-call workflow abstains; the conditional workflow reads the replayed complete response and answers.
3. **Stale, then current:** the same pattern occurs after the checker rejects version 1.
4. **Partial, then stale:** the conditional workflow tries the backup but still abstains.
5. **Partial, then denied:** the conditional workflow stops after the denied backup.
6. **Primary denied:** both workflows abstain after one read. A clean fixture exists in the simulation, but neither workflow invokes it after the denial.

Each condition is applied to the same 40 cases. The 240 pairs per workflow are therefore repeated conditions on 40 synthetic catalogues, not 240 independent real-world tasks. The six conditions are deliberately balanced for demonstration; they do not represent observed frequencies.

In case 7, the partial response lacks the actual cheapest qualifying product, F. The one-call workflow returns `UNKNOWN`. In the partial-then-current condition, the conditional workflow checks the full saved response and returns F after two simulated reads. It does not merely accept the partial response's candidate.

## What the extra step buys

For each condition below, counts are out of 40 cases:

- **Clean primary:** both return 40 matching answers with 40 calls.
- **Partial, then current:** one-call returns 0 answers and 40 abstentions with 40 calls; conditional returns 40 matching answers with 80 calls.
- **Stale, then current:** the same 0 versus 40 matching answers, again with 40 versus 80 calls.
- **Partial, then stale:** both abstain 40 times; conditional uses 80 calls rather than 40.
- **Partial, then denied:** both abstain 40 times; conditional uses 80 calls rather than 40.
- **Primary denied:** both abstain 40 times with 40 calls; no backup call occurs.

Across this deliberately balanced mix, the conditional policy adds 160 simulated calls and produces 80 more matching answers: two extra calls per additional matching answer. That ratio is an arithmetic description of these fixtures, not a measured cost-benefit ratio for a real service. `UNKNOWN` is not counted as a correct recommendation.

The reference labels and selection use the same deterministic rule on the same current records. Thus the matching answers are an internal consistency check. They do not independently establish product correctness, model capability or production reliability. The four-case pilot is included in the 40 cases.

## A stop condition is part of the plan

The conditional controller takes at most two simulated reads. It does not try a backup after the initial `permission_denied`, and it does not take a third step when the backup is denied. A separate local check also sets the backup permission flag to false for all 40 partial cases: every case stops after the primary read and returns `UNKNOWN`.

These are properties of the tested branches, not a general access-control guarantee. In the toy data, a denial is represented by `ok=False` and an error field; the controller does not authenticate that status. The version and ID checks also rely on trusted metadata. Part 4 showed that an old response falsely labelled version 2 can pass the same validator. More steps cannot repair a trust assumption the system does not verify.

For a real workflow, the plan should specify at least:

1. **Goal and dependencies:** what must be known before an answer or action is justified.
2. **Allowed actions:** which identity may call which tool and on which resource; enforce this outside the model.
3. **Observations and state:** which step actually ran, what it returned, its provenance and whether the result is complete enough for the next step.
4. **Branches and budget:** what to do on missing data, stale data, timeouts and errors; bound calls, time and expense.
5. **Stop or handoff:** when to abstain, request clarification or send the case to a person. A permission denial must not be bypassed by retrying through another route.
6. **Verification:** check the final answer against the available evidence; for authorized side effects, verify the resulting state rather than treating an intended action as a completed one.

A fixed workflow is often appropriate when the steps and failure modes are well understood. A more open-ended planner may be useful when the next legitimate step cannot be specified in advance, but it needs the same external permissions, state tracking, budgets and stopping rules. The experiment does not establish when a model-based planner is worth its added cost.

## Run the experiment

This script depends on the exact `app4.py` and `app4_results.json` produced by the Part 4 experiment. Save its script as `app4.py`, run `python app4.py --n 40 --out app4_results.json`, and put the following `app5.py` beside both files. The dependencies are Python's standard library and SQLite for the Part 4 setup; this part only replays the saved JSON. It does not call a model or network service.

`app5.py`:

```python
import argparse, copy, json, time
from pathlib import Path
from app4 import checked

# Values name responses saved by Part 4, not real services.
SCENARIOS = {
    'clean': ('clean', 'clean'),
    'partial_then_current': ('partial', 'clean'),
    'stale_then_current': ('stale', 'clean'),
    'partial_then_stale': ('partial', 'stale'),
    'partial_then_denied': ('partial', 'denied'),
    'initial_denied': ('denied', 'clean'),
}


def run_plan(case, scenario, plan, fixtures, backup_permitted=True):
    primary_kind, backup_kind = SCENARIOS[scenario]
    calls = []

    def read(role, kind):
        response = copy.deepcopy(fixtures[case][kind]['response'])
        calls.append({'role': role, 'fixture': kind, 'response': response})
        return response

    primary = read('primary', primary_kind)
    answer = checked(primary)
    if (plan == 'conditional' and answer == 'UNKNOWN' and
            primary.get('ok') is True and backup_permitted):
        # Only one separately permitted read; never proceed after a denial.
        answer = checked(read('backup', backup_kind))
    return {'case': case, 'scenario': scenario, 'plan': plan,
            'gold': fixtures[case]['clean']['gold'], 'answer': answer, 'calls': calls}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--n', type=int, default=4)
    parser.add_argument('--input', default='app4_results.json')
    parser.add_argument('--out', default='app5_results.json')
    args = parser.parse_args()
    raw = json.loads(Path(args.input).read_text())
    fixtures = {}
    for r in raw:
        bucket = fixtures.setdefault(r['case'], {})
        if r['mode'] in bucket:
            raise ValueError('duplicate fixture')
        bucket[r['mode']] = r
    if args.n < 1 or any(i not in fixtures or set(fixtures[i]) != {'clean', 'partial', 'stale', 'denied'}
                          for i in range(args.n)):
        raise ValueError('input must contain all four Part 4 fixtures for each requested case')

    results = []
    for scenario in SCENARIOS:
        for plan in ('one_call', 'conditional'):
            start = time.perf_counter()
            group = [run_plan(i, scenario, plan, fixtures) for i in range(args.n)]
            elapsed_ms = (time.perf_counter() - start) * 1000
            results.extend(group)
            answered = [r for r in group if r['answer'] != 'UNKNOWN']
            print(scenario, plan, 'n=', len(group),
                  'correct=', sum(r['answer'] == r['gold'] for r in answered),
                  'wrong=', sum(r['answer'] != r['gold'] for r in answered),
                  'unknown=', len(group) - len(answered),
                  'calls=', sum(len(r['calls']) for r in group),
                  'elapsed_ms=', round(elapsed_ms, 3))
    for plan in ('one_call', 'conditional'):
        group = [r for r in results if r['plan'] == plan]
        answered = [r for r in group if r['answer'] != 'UNKNOWN']
        print('TOTAL', plan, 'n=', len(group),
              'correct=', sum(r['answer'] == r['gold'] for r in answered),
              'wrong=', sum(r['answer'] != r['gold'] for r in answered),
              'unknown=', len(group) - len(answered),
              'calls=', sum(len(r['calls']) for r in group))
    Path(args.out).write_text(json.dumps(results, indent=2))


if __name__ == '__main__':
    main()
```

Run `python app5.py --n 40 --input app4_results.json --out app5_results.json`. Local output:

```text
clean one_call n= 40 correct= 40 wrong= 0 unknown= 0 calls= 40 elapsed_ms= 0.488
clean conditional n= 40 correct= 40 wrong= 0 unknown= 0 calls= 40 elapsed_ms= 0.529
partial_then_current one_call n= 40 correct= 0 wrong= 0 unknown= 40 calls= 40 elapsed_ms= 0.333
partial_then_current conditional n= 40 correct= 40 wrong= 0 unknown= 0 calls= 80 elapsed_ms= 1.355
stale_then_current one_call n= 40 correct= 0 wrong= 0 unknown= 40 calls= 40 elapsed_ms= 0.637
stale_then_current conditional n= 40 correct= 40 wrong= 0 unknown= 0 calls= 80 elapsed_ms= 1.475
partial_then_stale one_call n= 40 correct= 0 wrong= 0 unknown= 40 calls= 40 elapsed_ms= 0.493
partial_then_stale conditional n= 40 correct= 0 wrong= 0 unknown= 40 calls= 80 elapsed_ms= 1.159
partial_then_denied one_call n= 40 correct= 0 wrong= 0 unknown= 40 calls= 40 elapsed_ms= 0.462
partial_then_denied conditional n= 40 correct= 0 wrong= 0 unknown= 40 calls= 80 elapsed_ms= 2.369
initial_denied one_call n= 40 correct= 0 wrong= 0 unknown= 40 calls= 40 elapsed_ms= 0.232
initial_denied conditional n= 40 correct= 0 wrong= 0 unknown= 40 calls= 40 elapsed_ms= 0.217
TOTAL one_call n= 240 correct= 40 wrong= 0 unknown= 200 calls= 240
TOTAL conditional n= 240 correct= 120 wrong= 0 unknown= 120 calls= 400
```

Elapsed times are local wall-clock measurements for the in-memory controller loops after the fixture file has been loaded. They include Python copying and checking, vary between runs, and exclude fixture generation, disk loading, a model, a database service and network latency. They are not real service latency or prices.

The following separate check exercises the permission flag and denial stop conditions. Save it as `app5_policy_check.py` in the same directory:

```python
import json
from pathlib import Path
from app5 import run_plan

fixtures = {}
for row in json.loads(Path('app4_results.json').read_text()):
    fixtures.setdefault(row['case'], {})[row['mode']] = row

for name, scenario, permitted, expected_calls in [
    ('backup_not_permitted', 'partial_then_current', False, 1),
    ('primary_denied', 'initial_denied', True, 1),
    ('backup_denied', 'partial_then_denied', True, 2),
]:
    results = [run_plan(i, scenario, 'conditional', fixtures, permitted) for i in range(40)]
    passed = sum(r['answer'] == 'UNKNOWN' and len(r['calls']) == expected_calls for r in results)
    print(name, 'passed=', passed, '/ 40')
    assert passed == 40
```

Run `python app5_policy_check.py`. Local output:

```text
backup_not_permitted passed= 40 / 40
primary_denied passed= 40 / 40
backup_denied passed= 40 / 40
```

An additional local checker independently re-counted all 480 plan records, compared each recorded response with its saved fixture and checked the call sequences and two-call maximum. It also checked the backup-forbidden branch across 40 cases. The checker verifies this simulation's recorded behaviour; it does not audit an external authorization system.

## Limits and the next step

The experiment uses 40 synthetic catalogues, six hand-built response conditions and two hand-written policies. The fallback is replayed data, not a second independently operated backend. The reference and selector share the same rule and current snapshot. The checker trusts the reported version and expected IDs, and the permission flag is simulated. Timing measures local Python loops only; no model, real tools, production authorization, external state changes or monetary costs were measured. A different mix of failures or an unreliable source would change the results.

Planning makes dependencies, branches and stopping conditions explicit. It does not make an unchecked source trustworthy, and an extra step is useful only when its result can change a justified decision. The next part examines what happens when the system has multiple candidate paths or answers and must choose among them.

*Application-Layer Reasoning, Explained: 1. Baseline; 2. Context; 3. Retrieval; 4. Tools; 5. Planning; 6. Search and selection; 7. Verification; 8. Memory and multiple agents; 9. Evaluation, permissions and cost; 10. Software development; 11. Financial customer service; 12. Industrial maintenance; 13. Research and information analysis; 14. Healthcare decision support.*
