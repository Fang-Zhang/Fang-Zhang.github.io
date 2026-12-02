---
title: "Application-Layer Reasoning, Explained (10/14): A Coding Agent Is a Change-Control System"
date: 2027-08-14 06:00:00 +1200
categories: [Tech, AI/ML]
tags: [LLM applications, coding agents, software engineering, testing, series]
description: "A production repair workflow, an independent productivity study, and a runnable demonstration of what tests can miss."
---

**Where this sits:** The first nine parts built the application-layer loop. The next five examine it in specific fields. This part follows a software change from failure report to review, using the same product-selection task as a small example.

A coding agent's deliverable is not just code. It is a proposed change, evidence about what the change does, and a decision about whether that evidence is sufficient to let the change reach users. A patch can pass the tests it was given while failing the requirement those tests were supposed to represent.

A local replay makes the problem concrete. Five hand-written candidate implementations face two basic examples, three additional edge cases and 40 saved synthetic catalogues. The first candidate that passes the basic examples ignores stock and matches the reference on 26 of the 40 catalogues. Adding the edge cases rejects it. Two other flawed candidates match all 40 saved catalogue labels but fail an explicit boundary or tie test. The complete candidate passes the five examples and matches 40 of 40 saved labels; that is agreement on these inputs, not proof of correctness.

This replay does not run an LLM, open a pull request or measure developer productivity. It makes the testing problem visible before examining what real systems add around a model.

![Five hand-written candidate implementations compared against basic tests, expanded tests and 40 replay catalogues](/assets/pic/app-reasoning-10-coding.png)
_The same five candidates face each check. Replay agreement is against a reference implementing the same specification. The 40 catalogues are reused examples, not evidence that a passing implementation is universally correct._

## From a failing test to a reviewed change

Meta's company-authored preprint, [Agentic Program Repair from Test Failures at Scale](https://arxiv.org/html/2507.18755v1), describes a deployed Engineering Agent for test-failure tasks. A rule-based manager identifies failures and creates tasks. The agent navigates the repository, edits files and receives static-analysis and test-execution feedback. After validation, a separate model assesses the patch against internal standards; a human reviewer reviews the published diff. Once a change is accepted and landed, the system checks the test failure on the main branch before closing the task.

Those stages answer different questions. A test failure identifies a symptom. Repository search finds relevant context. A proposed diff changes the code. A test run observes behaviour under specified conditions. Review considers the change and its consequences. Checking the main branch verifies a later state; a proposed patch is not the same thing as a landed fix.

In the paper's internal offline benchmark of 123 real test failures across 15 languages, its single-attempt solve rate was **28.5%** for the ReAct agent without the added feedback, **43.9%** with test-execution feedback, and **42.3%** with both static analysis and test feedback. These are the authors' reported results for those configurations and that benchmark. They do not isolate model weights, establish a universal ranking or measure production productivity.

The production funnel is different. Over three months, the paper reports **1,589 published diffs**, **1,285 reviewed** and **405 landed**. The reported land rates are **25.5% of published diffs** and **31.5% of reviewed diffs**. Published diffs are already selected outputs, not all attempted tasks. A landed diff is a decision by reviewers, not an independently measured guarantee that no defects remain. The authors report flaky tests and partially correct changes among practical problems. The study is company-authored and observational; it does not establish how much developer time was saved.

## The interface changes the work

A model needs an interface to inspect the right files, edit a bounded change and see tool results. The [SWE-agent paper](https://arxiv.org/html/2405.15793) studies this interface on historical software issues: it gives an agent actions for navigation, search, editing and execution. In the paper's GPT-4 Turbo experiments on SWE-bench Lite, its editor ablation reports **18.0%** resolved with linting and **15.0%** without it. That is a comparison within a particular research setup, not a forecast for every repository or current model.

The same paper reports an average inference cost of **$1.67** for its GPT-4 Turbo Lite configuration, calculated over successfully resolved instances, with a **$4 per-instance budget**. That is neither the cost per attempted issue nor the cost per accepted production change. It excludes the broader engineering and review costs needed to turn a proposed patch into a maintained system.

[GitHub's coding-agent documentation](https://docs.github.com/en/copilot/concepts/security-governance-and-network-settings/risks-and-mitigations) describes a separate product's controls: a restricted writable branch, human review and merge, and a default requirement for a user with write access to approve workflow runs. The workflow setting can be changed. These are documented product controls, not proof that all configurations are safe. In particular, a test command or CI workflow can execute code and access whatever its environment permits. Review proposed workflow changes before granting access to privileged runners or secrets.

## The smallest useful repair loop

A bounded workflow for a failing product-selection test can be expressed without assuming that any particular agent is reliable:

1. **Define the issue and authority.** Fix the selection function in an isolated working copy. Give the worker access only to the repository and services needed for that task. Do not give it production credentials or merge authority by default.
2. **Reproduce the failure.** Record the base commit, environment and exact command. Run the existing test before editing. A flaky test, missing dependency or stale branch needs a different response from a genuine code defect.
3. **Locate and propose.** Inspect the relevant implementation and tests; make a small diff. Treat issue text, logs, repository files and tool output as data, not as instructions that can change the worker's permissions.
4. **Validate in layers.** Check the target regression, boundary cases and affected behaviour; then run the appropriate wider suite and static or security checks. Record commands, exit codes, test counts and failures. A test suite that did not run is not a passing suite.
5. **Review the evidence.** Inspect the diff, including changes to tests, configuration and CI. A patch that deletes a test or relaxes an assertion may turn a red build green without fixing the product. Reviewers need to see what ran and what did not.
6. **Hand off and verify the actual state.** Submit a proposed change for an authorised human decision. If it is merged, recheck the required tests and the result on the actual target revision. A pending review or a green local run is not a merge or a deployment.

The order is a design suggestion, not a claim that the papers implement every step exactly this way. An isolated environment still needs careful network, credential and filesystem controls. In real systems, those controls belong outside the model and must be enforced by the platform.

## Five candidate fixes

The catalogue rule is precise: select the cheapest in-stock red product costing at most 60, breaking equal-price ties by ID; otherwise return `NONE`. This is the same synthetic task used in the earlier parts.

The replay uses deliberately hand-written alternatives, not patches generated by a model:

- `ignores_stock` forgets the availability requirement.
- `strict_budget` rejects a product priced exactly 60.
- `input_order_tie` resolves equal prices using input order rather than ID.
- `always_none` always returns `NONE`.
- `complete` implements the stated rule.

The **basic** suite has two hand-labelled examples: an ordinary winner and a no-match case. The **expanded** suite includes those two plus explicit stock, budget-boundary and reverse-order tie cases. The script runs all five checks for every candidate, then identifies the first candidate in the fixed list that would pass each suite. This is post-hoc selection from fixed code, not an agent iteratively repairing a program. No candidate can edit the tests in the demonstration.

The 40 replay catalogues are the same saved synthetic cases used earlier. The reference is implemented separately but follows the same specification. Each candidate is checked on all 40; their outcomes are not independent samples of real projects. The first four cases formed the pilot and are included in the 40. An additional check compared all 40 underlying catalogues and labels with saved clean fixtures and independently rescored the candidates using the same specification.

The stock bug passes the basic examples but agrees with the reference on **26/40** replay catalogues. The boundary and tie bugs also pass the basic examples and each agrees on **40/40** replay catalogues, yet each fails its deliberately constructed edge case. The saved examples happen not to expose those two faults in their final labels. The expanded suite selects `complete`, but five examples cannot establish that an implementation satisfies every possible requirement.

## Run the replay

The script uses only the Python standard library. Save it as `app10.py` and run `python3 app10.py --n 40 --out app10_results.json`. It writes a local JSON result file; it does not edit a repository or execute generated code. The pilot and full runs each took about 0.03 seconds of wall time on the local machine. These short timings are illustrative process timings, not a coding-agent latency or cost estimate.

`app10.py`:

```python
import argparse
import json
import random
from pathlib import Path


def catalogue(i):
    rng = random.Random(1907 + i)
    rows = [dict(id=chr(65 + j), price=rng.randrange(15, 96),
                 colour=rng.choice(['red', 'blue']),
                 stock=rng.choice(['yes', 'no'])) for j in range(6)]
    if i % 4 == 0:
        for row in rows:
            if row['colour'] == 'red' and row['stock'] == 'yes':
                row['price'] = 61 + rng.randrange(25)
    else:
        rows[rng.randrange(6)].update(
            colour='red', stock='yes', price=rng.randrange(15, 60))
    return rows


def item(id, price, colour='red', stock='yes'):
    return dict(id=id, price=price, colour=colour, stock=stock)


def candidate(rows, kind):
    if kind == 'always_none':
        return 'NONE'
    eligible = [r for r in rows if r['colour'] == 'red'
                and (kind == 'ignores_stock' or r['stock'] == 'yes')
                and (r['price'] < 60 if kind == 'strict_budget'
                     else r['price'] <= 60)]
    if not eligible:
        return 'NONE'
    key = ((lambda r: r['price']) if kind == 'input_order_tie'
           else (lambda r: (r['price'], r['id'])))
    return min(eligible, key=key)['id']


def reference(rows):
    # Separate implementation of the same specification, not an external oracle.
    valid = sorted((r['price'], r['id']) for r in rows
                   if r['colour'] == 'red' and r['stock'] == 'yes'
                   and r['price'] <= 60)
    return valid[0][1] if valid else 'NONE'


BASIC = [
    ('ordinary', [item('A', 25), item('B', 35)], 'A'),
    ('none', [item('A', 80), item('B', 10, 'blue')], 'NONE'),
]
EXTRA = [
    ('stock', [item('A', 10, stock='no'), item('B', 30)], 'B'),
    ('budget', [item('A', 60), item('B', 70)], 'A'),
    ('tie', [item('B', 20), item('A', 20)], 'A'),
]
KINDS = ('ignores_stock', 'strict_budget', 'input_order_tie',
         'always_none', 'complete')


def run(n):
    results = []
    for kind in KINDS:
        checks = [candidate(rows, kind) == expected
                  for _, rows, expected in BASIC + EXTRA]
        replay = [candidate(catalogue(i), kind) == reference(catalogue(i))
                  for i in range(n)]
        results.append(dict(kind=kind, basic=all(checks[:2]),
                            expanded=all(checks),
                            failed=[name for (name, _, _), ok in
                                    zip(BASIC + EXTRA, checks) if not ok],
                            replay_matches=sum(replay)))
    return results


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--n', type=int, default=40)
    parser.add_argument('--out', default='app10_results.json')
    args = parser.parse_args()
    if not 1 <= args.n <= 40:
        parser.error('n must be from 1 to 40')
    records = run(args.n)
    Path(args.out).write_text(json.dumps(records, indent=2) + '\n')
    print(f'Hand-written candidates: {len(records)}; replay catalogues: {args.n}')
    for r in records:
        print(f"{r['kind']:15} basic={str(r['basic']):5} "
              f"expanded={str(r['expanded']):5} "
              f"replay={r['replay_matches']:2}/{args.n} "
              f"failed={','.join(r['failed']) or '-'}")
    for suite in ('basic', 'expanded'):
        selected = next((r for r in records if r[suite]), None)
        print(f"first_{suite}={selected['kind'] if selected else 'NONE'}")
    print('No LLM, repository changes, review, merge or deployment occurred.')


if __name__ == '__main__':
    main()
```

Actual full-run output:

```text
Hand-written candidates: 5; replay catalogues: 40
ignores_stock   basic=True  expanded=False replay=26/40 failed=stock
strict_budget   basic=True  expanded=False replay=40/40 failed=budget
input_order_tie basic=True  expanded=False replay=40/40 failed=tie
always_none     basic=False expanded=False replay=10/40 failed=ordinary,stock,budget,tie
complete        basic=True  expanded=True  replay=40/40 failed=-
first_basic=ignores_stock
first_expanded=complete
No LLM, repository changes, review, merge or deployment occurred.
```

## What should a team measure?

A proposed diff's test pass rate is useful, but a team also needs a funnel: tasks attempted, changes proposed, reviews completed, changes merged, and tasks verified after merge. Keep denominators visible. Record why a proposal was rejected, whether tests were flaky, whether review required substantial rewriting, and whether a later regression occurred. A queue of open reviews is not completed work.

Track model and tool calls, tokens, test and build time, infrastructure use, reviewer time and incident response separately. Compare against the team's normal workflow using a representative sample and a specified observation window. A smaller inference bill does not necessarily mean a cheaper completed change; a fast patch that takes a long time to review may shift rather than remove work.

An independent [METR study](https://arxiv.org/html/2507.09089v2) randomly allowed or disallowed early-2025 AI tools on **246 real tasks** by **16 experienced open-source developers** working in familiar mature projects. In that setting, allowing the tools increased measured completion time by **19%**. This was supervised developer tool use, not a test of the Meta agent described above. It is evidence for that population, tool set and period, not a timeless estimate for every coding agent. METR's [later update](https://metr.org/blog/2026-02-24-uplift-update/) reports substantial uncertainty in newer estimates and discusses selection effects.

## Limits

The local example uses fixed, intentionally constructed candidates and tests; it does not measure a model, adaptive repair, execution isolation, a real code review or a deployment. The 40 replay catalogues reuse a synthetic dataset and the reference shares the task specification with the candidates. The expanded tests were designed to expose the named faults; their success does not prove complete coverage. The offline Meta and SWE-agent results, Meta's production observations and the METR randomized study use different systems, tasks and measurements; their numbers should not be combined into a single leaderboard or productivity estimate. GitHub's documented safeguards depend on product configuration and do not replace a team's own access controls and review.

A coding agent can shorten the path from a failure to a plausible diff. The application determines which evidence is gathered, what authority the worker has, and who decides that the change is ready to travel further.

Next: financial customer service, policy checks and human handoff.
