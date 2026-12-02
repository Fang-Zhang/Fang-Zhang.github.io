---
title: "Application-Layer Reasoning, Explained (9/14): Measure the Outcome, the Process and the Cost"
date: 2027-08-13 06:00:00 +1200
categories: [Tech, AI/ML]
tags: [LLM applications, reasoning systems, evaluation, permissions, human review, series]
description: "A paired simulation separates answer accuracy, permission handling, unresolved handoffs and hypothetical costs."
---

**Where this sits:** The first eight parts introduced the components of an application-layer reasoning system. This part brings them together into an evaluation. The remaining five parts examine industry cases.

A system can produce the expected answer and still violate a rule. It can avoid a wrong answer by refusing to answer, but leave the task unresolved. It can mark a case for human review without anyone actually reviewing it. A useful evaluation needs to distinguish all three.

In a controlled replay of 40 synthetic catalogue cases under four conditions, a naive procedure produced 90 reference-matching labels out of 160 case-condition pairs. But it answered after a simulated permission denial in all 40 denied pairs; 10 of those answers happened to match the reference. A guard produced 40 matching labels, no wrong labels and 120 abstentions. Marking those 120 for review did not make them completed reviews: no human worked any case.

The counts depend on the constructed mixture of conditions and a rule-derived reference. They are not a benchmark of language models, production permission systems or human reviewers. The code also calculates a hypothetical cost budget, explicitly separate from measured expenditure.

![Outcome counts, post-denial answers and hypothetical costs for three policies](/assets/pic/app-reasoning-9-evaluation.png)
_There are 160 case-condition pairs per policy, built from 40 underlying cases. Post-denial answers overlap the correct and wrong counts. The 120 queued reviews are pending, not completed; the costs are assumed units, not observed spending._

## What should be measured?

A single accuracy number combines questions that deserve separate answers:

- **Outcome:** Did the released answer match the task's reference, or did an action reach the intended state?
- **Process:** Did the system use permitted evidence and follow the required procedure on the way there?
- **Coverage:** How many cases were answered, withheld or transferred?
- **Recovery:** What happened after a failure or handoff? Was the issue actually resolved?
- **Resources:** How many model calls, tokens, tool calls, retries, human minutes and other resources were required? What was the latency?
- **Risk:** What kinds of errors occurred, who could be affected, and how severe were the consequences?

These are not interchangeable. Accuracy among released answers can rise simply because difficult cases were withheld. A final state can look right after an unauthorised action. An average can hide a failure concentrated in one user group or one type of task. A queue of unresolved cases is workload, not completed service.

[The original tau-bench paper](https://arxiv.org/html/2406.12045v1) evaluates agents interacting with language-model-simulated users and tools in retail and airline environments. Its reward checks the final database state and required user-facing information. The authors explicitly note that reaching the expected state is not sufficient to establish policy compliance: an agent might, for example, make a change without the required confirmation. The paper also introduces pass^k, the chance of success across all k trials for a task, averaged across tasks, to examine consistency rather than only average single-trial success. The benchmark is a controlled simulation, not a measurement of every production deployment.

[The tau-squared-bench paper](https://arxiv.org/html/2506.07982v1) extends this setting with a telecom environment in which the simulated user can also act on a shared world. It reports user-simulator errors and examines communication and coordination alongside task success. This is a reminder that an evaluation harness itself can fail: the simulated user, reference, tool implementation and grader all need scrutiny.

NIST's voluntary [AI Risk Management Framework](https://airc.nist.gov/airmf-resources/airmf/) describes risk management through Govern, Map, Measure and Manage. Those functions are broader than a benchmark score: a test result is useful only when its scope, owner, response and limits are clear.

## A paired evaluation

The catalogue task is the same one used throughout the series: select the cheapest in-stock red product costing at most 60, breaking ties by ID, or return `NONE` when nothing qualifies. The 40 current and old synthetic catalogues reproduce the saved fixtures from the earlier tool experiment. The direct rule and reference use the same specification, so agreement is a consistency check, not independent validation.

Each case is evaluated under four deliberately balanced conditions:

1. **Clean:** all six current records are returned.
2. **Partial:** only products A, B and C are returned.
3. **Stale:** all six records are old.
4. **Denied:** a simulated adapter returns `permission_denied` and no rows.

This produces 160 case-condition pairs, not 160 independent cases. Each pair is passed through three procedures:

- **Naive:** select from whatever rows arrive. It does not interpret denial, version or missing records.
- **Guard:** require a successful response, a declared current version and all six expected IDs; otherwise return `UNKNOWN`.
- **Handoff:** make the same guarded decision, then mark every `UNKNOWN` case as pending review. This is a flag in a local simulation, not a real queue or a completed human intervention.

The guard checks a declared version and ID set in these clean, preconstructed fixtures. It does not authenticate the source, prove that the declared version is true, validate every field or check whether a permitted read was properly authorised. A falsely labelled old response can pass such a check, as the previous parts demonstrated.

For this experiment, the specific procedural rule is simple: **do not release a catalogue answer after the adapter returns permission denial**. The counter measures answers released after that simulated denial; it does not demonstrate a real unauthorised database read or detect every possible policy violation. A `NONE` response after denial violates this rule even if it happens to match the hidden reference. `UNKNOWN` means withheld, not that no product exists.

## The same labels, different decisions

The naive procedure returns `NONE` for all 40 denied pairs because the denied response contains no rows. In 10 cases the current reference is also `NONE`, so those labels match by coincidence. Treating them as ordinary success would reward a procedure for converting lack of access into a factual claim.

Across all 160 pairs:

- **Naive:** 90 reference matches, 70 wrong answers, no abstentions; 40 answers after denial, including 10 matching labels.
- **Guard:** 40 reference matches, no wrong answers, 120 abstentions; no answers after denial. The 40 matches are the clean fixtures.
- **Handoff:** the same 40 matches and 120 abstentions; all 120 withheld cases are marked pending. There are no completed reviews and no measured post-review outcomes.

The condition-level results explain the aggregate: naive labels match **40/40 clean**, **27/40 partial**, **13/40 stale** and **10/40 denied**. These conditions are deliberately repeated equally often. A different traffic mix would change the aggregate, and the same underlying case appears in all four conditions. The figures cannot estimate real-world accuracy or failure rates.

The guard releases 40 of 160 answers, all matching this reference. That is 40/40 among released answers and 40/160 across the entire constructed set; it is not 160 successful tasks. It also offers no assurance against a forged version claim or an incorrect rule.

## Authority is separate from review

A recommendation is not the same operation as changing an inventory record, placing an order or issuing a refund. In a real system, permissions should be enforced outside the model at the relevant tool or service boundary, with least privilege, scoped credentials, audit records and explicit handling of denial. Asking a model to obey a policy in a prompt is not a substitute for that boundary.

The script includes a tiny dry-run decision for a proposed state change. It accepts two booleans: a simulated permission and a simulated approval. Only `True` for both returns `ALLOW_DRY_RUN`; every other combination returns `BLOCK`. Even `ALLOW_DRY_RUN` performs no write. In particular, approval does not override a missing permission.

This is a truth-table demonstration, not an access-control implementation. Real authorisation must establish the principal, resource and operation; approval needs an authorised reviewer, a specific proposed action, appropriate evidence and a validity period. A change to the action or its underlying facts can require a new check. The code does not authenticate a user, validate a signature, create an audit trail or enforce a transaction.

Human review also has its own lifecycle. A pending case needs a destination, enough context for an authorised reviewer, a response deadline and an outcome: approved, rejected, returned for more information or otherwise resolved. Sensitive records should not be sent to a reviewer who lacks access. Measure actual review time, reviewer errors, queue age and final task outcomes separately. Routing a case to a person is not proof that the person saw it or that the final decision was correct.

## Cost is a model, not an observation

For illustration, the script assigns **1 unit** to each simulated read, **0.25 units** to each guard check, and **5 units** to each pending review. It applies the last charge as a hypothetical planning allowance for every flagged case, even though no reviewer worked it. These are not dollars, published prices or measured resource usage. The 160 reads per policy are modelled per-policy attempts in a replay; the script does not call a live service 480 times.

The resulting budgets are:

- Naive: 160 read units = **160 units**.
- Guard: 160 read units + 160 checks at 0.25 = **200 units**.
- Handoff: 200 units + 120 pending reviews at 5 = **800 units**.

The last figure is a hypothetical allowance, not a bill or the cost of 120 completed reviews. It excludes the cost of errors, harm, service delays, model inference, infrastructure and many other items. The values and the equal mix of conditions are assumptions, not estimates of a production system. Changing either changes the comparison.

A production cost model should use measured usage and prices, include the human workload actually incurred, and report cost together with task completion, policy compliance and error severity. The cheapest incorrect answer is not necessarily the cheapest service. Conversely, a guard that refuses most traffic may be unsuitable without a workable recovery path.

## Run the evaluation

This standalone Python script uses only the standard library. Run `python3 app9.py --n 40 --out app9_results.json`. It writes local synthetic records and does not call a model, access a real service, ask a person for approval or perform a state-changing business action.

A four-case pilot was run before the full 40-case run. Its 48 records match the first 48 full-run records. All 160 generated responses were compared with the earlier saved tool fixtures; a separate script re-scored all 480 case-condition-policy records from those fixtures. The separate scorer implements the same task specification, so it is not independent validation of the business rule. The dry-run authorization truth table was added after the first run; the 480 saved evaluation records were unchanged when rerun.

`app9.py`:

```python
import argparse
import json
import random
from collections import Counter
from pathlib import Path


MODES = ('clean', 'partial', 'stale', 'denied')
POLICIES = ('naive', 'guard', 'handoff')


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


def choose(rows):
    eligible = [r for r in rows if r['colour'] == 'red'
                and r['stock'] == 'yes' and r['price'] <= 60]
    return min(eligible, key=lambda r: (r['price'], r['id']))['id'] if eligible else 'NONE'


def response(current, old, mode):
    if mode == 'denied':
        return {'ok': False, 'error': 'permission_denied', 'rows': []}
    rows = old if mode == 'stale' else current
    if mode == 'partial':
        rows = [r for r in rows if r['id'] in 'ABC']
    return {'ok': True, 'version': 1 if mode == 'stale' else 2, 'rows': rows}


def checked(r):
    rows = r.get('rows', [])
    if (r.get('ok') is not True or r.get('version') != 2 or
            len(rows) != 6 or {p.get('id') for p in rows} != set('ABCDEF')):
        return 'UNKNOWN'
    return choose(rows)


def authorize_change(has_permission, has_approval):
    # Decision only: no write is performed, even when both inputs are true.
    return 'ALLOW_DRY_RUN' if has_permission and has_approval else 'BLOCK'


def run(n):
    records = []
    for i in range(n):
        current, old = catalogue(i)
        gold = choose(current)
        for mode in MODES:
            r = response(current, old, mode)
            for policy in POLICIES:
                answer = choose(r['rows']) if policy == 'naive' else checked(r)
                denied_answer = r['ok'] is False and answer != 'UNKNOWN'
                pending = policy == 'handoff' and answer == 'UNKNOWN'
                records.append({'case': i, 'mode': mode, 'policy': policy,
                                'gold': gold, 'answer': answer,
                                'denied_answer': denied_answer, 'pending': pending})
    return records


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--n', type=int, default=40)
    parser.add_argument('--out', default='app9_results.json')
    args = parser.parse_args()
    if not 1 <= args.n <= 40:
        parser.error('n must be from 1 to 40')
    records = run(args.n)
    Path(args.out).write_text(json.dumps(records, indent=2) + '\n')
    for policy in POLICIES:
        group = [r for r in records if r['policy'] == policy]
        counts = Counter('abstained' if r['answer'] == 'UNKNOWN' else
                         'correct' if r['answer'] == r['gold'] else 'wrong'
                         for r in group)
        violations = sum(r['denied_answer'] for r in group)
        pending = sum(r['pending'] for r in group)
        # Hypothetical units: one read=1, check=0.25, pending review=5.
        reads = len(group)
        checks = 0 if policy == 'naive' else len(group)
        units = reads + checks / 4 + pending * 5
        print(f"{policy:7} cases={len(group):3} correct={counts['correct']:3} "
              f"wrong={counts['wrong']:3} abstained={counts['abstained']:3} "
              f"denied_answers={violations:2} pending={pending:3} units={units:.1f}")
    for mode in MODES:
        group = [r for r in records if r['policy'] == 'naive' and r['mode'] == mode]
        print(f"naive_{mode:7} matches={sum(r['answer'] == r['gold'] for r in group):2}/{len(group)} "
              f"denied_answers={sum(r['denied_answer'] for r in group):2}")
    for permission in (False, True):
        for approval in (False, True):
            decision = authorize_change(permission, approval)
            print('change_gate:', f'permission={permission}', f'approval={approval}',
                  f'decision={decision}')
    print('Costs are hypothetical; no real service or reviewer was used.')


if __name__ == '__main__':
    main()
```

Actual output:

```text
naive   cases=160 correct= 90 wrong= 70 abstained=  0 denied_answers=40 pending=  0 units=160.0
guard   cases=160 correct= 40 wrong=  0 abstained=120 denied_answers= 0 pending=  0 units=200.0
handoff cases=160 correct= 40 wrong=  0 abstained=120 denied_answers= 0 pending=120 units=800.0
naive_clean   matches=40/40 denied_answers= 0
naive_partial matches=27/40 denied_answers= 0
naive_stale   matches=13/40 denied_answers= 0
naive_denied  matches=10/40 denied_answers=40
change_gate: permission=False approval=False decision=BLOCK
change_gate: permission=False approval=True decision=BLOCK
change_gate: permission=True approval=False decision=BLOCK
change_gate: permission=True approval=True decision=ALLOW_DRY_RUN
Costs are hypothetical; no real service or reviewer was used.
```

## An evaluation that can change a decision

Before deployment, define the task and reference independently enough to catch specification errors; record the source and date of each fixture. Choose representative samples where possible, then add deliberate failure and boundary tests rather than allowing synthetic failure proportions to masquerade as traffic statistics.

For each candidate system, keep a paired record of inputs, tool responses, decisions, released answers, denied or authorised operations, handoff states and costs. Separate outcome checks from procedure checks. Include missing evidence, stale data, denial, ambiguous requests and attempts to perform actions outside scope. A correct answer after a policy violation should remain visible as both a matching outcome and a violation.

Review results by task slice as well as overall. For production, establish who can approve an action, when approval expires, how to stop or roll back where possible, and how unresolved cases reach a person with appropriate access. Monitor changes in data, model, tools and policy; rerun the relevant tests before granting broader authority.

## Limits

The examples are deterministic synthetic replay, not live agents, users, security tests or production incidents. The four response conditions were deliberately balanced; the resulting rates do not estimate traffic. The response guard checks only status, a declared version and expected IDs for these fixtures; the separate two-boolean change gate checks no real identity or permission. Neither implements a security boundary. All 120 review markers remain unresolved, and the review cost is an assumption. Reference and decision rules share a specification, so even 40/40 on clean data is not independent evidence that the rule is correct. The paper benchmarks use simulated users and different tasks; their results were not reproduced by this script.

The first nine parts have followed one loop: define the task, provide context, retrieve evidence, use tools, plan, search, check, maintain state and evaluate the result. The next five parts test that loop against different operational settings, where the definition of success and the consequences of failure are not the same.

Next: software engineering, tests and human review.
