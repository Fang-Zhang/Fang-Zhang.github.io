---
title: "Application-Layer Reasoning, Explained (11/14): Financial Support Needs More Than a Good Answer"
date: 2027-08-15 06:00:00 +1200
categories: [Tech, AI/ML]
tags: [LLM applications, customer service, finance, safety, series]
description: "A financial support agent must connect current evidence, policy, permissions and human handoff, not just generate plausible replies."
---

**Where this sits:** The first nine parts developed the application-layer loop; the remaining parts examine it in specific fields. This part follows a financial customer-support request from information gathering to an answer, a refusal or a human handoff.

A customer asking about a fee does not need a plausible explanation of how fees usually work. The answer depends on the applicable policy, the facts of that account, whether those facts are current and whether the system is allowed to see them. A system can reach the right answer while breaking the process that was supposed to protect the customer.

In the small simulation below, a naive workflow answers eight of 12 invented cases; seven answers match the supplied current facts. But it also reads simulated facts after a permission denial once and uses a stale or future-dated snapshot twice. A guarded workflow answers five, marks five for human handoff and refuses two. Its five answers match the supplied current facts, and its simulated trace stops before those three forbidden fact accesses. No customer is actually served or reviewed, and the inputs were chosen to expose these failure modes. These results illustrate the rules of the example, not the reliability of a real bank or an LLM.

![Two simulated support workflows: answers, pending handoffs and refusals, alongside fact access after failed checks](/assets/pic/app-reasoning-11-finance.png)
_The same 12 invented cases are processed by each policy. An answer is not necessarily a resolution; a handoff is pending, not completed. The two access categories are reported separately and should not be assumed to be disjoint in general._

## A production case: card delivery and beyond

Nubank's company-authored [production report](https://arxiv.org/pdf/2606.08867v2) describes customer-support agents in five domains: card delivery, debt management, credit limits, card management and product explanation. The company serves more than 100 million users; that figure is **not** the sample size of the reported experiments.

In the card-delivery example, the agent checks customer and delivery information, compares the delivery status with expected timing, asks for relevant details and can initiate a card reissue. The report describes a model-led tool-use loop supported by structured operating routines, tool specifications, response guidance and working memory. It also describes composing deterministic multi-source flows in code. The details matter: a retrieval result, a delivery-status check and a successful reissue are different kinds of evidence. A system should not tell a customer an action succeeded merely because it intended to call a tool.

This is not a read-only deployment. The paper describes card reissue and gives payment-plan adjustment as another action-API example. It says the action endpoints are transactional and idempotent, and describes identity controls, masked audit logs and human escalation. The report says the agents do not make unconstrained or irrevocable decisions about credit, debt management or limits. These are the authors' descriptions of their system and its boundaries; the paper does not provide an independent security audit or enough implementation detail to verify every control.

The reported rollout compared versions with a prior customer-support solution. In the card-delivery case, the baseline had knowledge retrieval and human transfer but could not perform domain actions. Subsequent versions added routines, customer and logistics tools, escalation and card-reissue capability. The authors report a **37 percentage-point increase** in transactional Net Promoter Score and a **29 percentage-point increase** in self-service rate for card delivery. Self-service here is a reported rate of resolution without human escalation; it does not by itself establish the quality of every resolution.

The paper reports positive satisfaction-score changes across all five agents, but self-service did not rise in all five: product explanation fell by **1.5 percentage points**, which the authors attribute to transient LLM request failures. Its reported debt-management satisfaction gain was **40 percentage points**, with self-service up **2.9 points**. The report does not disclose per-arm interaction counts, survey response rates or online confidence intervals. The gains are company-reported comparisons for these deployments, not a measured effect of a model change alone or evidence of net cost savings. The authors claim lower operating costs, but do not give a per-contact cost or net ROI.

## Evaluation is another system

A support team cannot inspect every conversation by reading only the final answer. Did the agent check delivery data? Did it collect the required information before reissue? Did it leave the issue unresolved while sounding conclusive? Each question calls for a different check.

The Nubank report describes five evaluation datasets built from customer-support conversations processed with minimization and pseudonymization. Three operations analysts labelled each example, and the majority label became the reference. The dataset for customer-input verification contained **90 examples**. The paper reports a **40% / 30% / 30%** train/validation/test split and five runs. Its evaluator used GPT-4.1-mini; an optimization process used GPT-5.1 to refine the **evaluator prompt**. That is not the same as training or improving the customer-facing agent.

On input verification, the report's majority-class baseline scored **77.78%**, its starter evaluator **68.88%**, and its optimized evaluator **88.89%** against analyst labels. These numbers measure agreement with the labelled evaluation task, not the percentage of customer cases resolved correctly. The paper reports an interval of **±0.00** across runs for the optimized value; that is not zero uncertainty about future conversations. The small dataset, annotation choices and possible changes in real traffic all matter.

Even an accurate evaluator can miss the wrong thing. The research benchmark [tau-bench](https://arxiv.org/html/2406.12045v1) simulates retail and airline support using tools, policies and model-simulated users. Its authors explicitly note that a correct final database state can still follow a policy violation, such as acting without required confirmation. That is a benchmark observation, not an audit of Nubank and not a finance deployment. It motivates measuring the path as well as the destination.

## A bounded support loop

A practical design separates what the language model can propose from what the surrounding system permits:

1. **Identify the request and its scope.** Route general product questions, account-specific information and requests to change an account differently. An unsupported or ambiguous request should not be converted into a more convenient one.
2. **Check identity and authority at the data boundary.** A real service must authenticate the caller and authorize each operation before releasing account facts. A statement inside a prompt or a model-produced flag is not an access-control system.
3. **Retrieve policy and current facts.** Keep policy version, effective date, account data source and observation time with the evidence. Missing or conflicting facts require another authorized check or a handoff, not an invented value. A timestamp field alone does not authenticate its source.
4. **Apply the rule and explain its scope.** Compute eligibility using the applicable policy and validated facts. Present a reason the customer can contest, not a claim that a proposed refund or account change has already occurred.
5. **Treat action as a separate boundary.** If the application supports a change, require the relevant authority and confirmation in the backend, execute through a constrained API, and report success only from a confirmed result. Idempotency can help prevent duplicate effects on retry, but does not itself establish authorization or guarantee every failure is harmless.
6. **Hand off with context.** Send an authorized reviewer the minimum necessary evidence, policy version, checks and unresolved question. A queued handoff is not a completed review. Provide a usable path for the customer to contest or continue the case.

The loop is a design proposal, not a claim that the company report implements every item exactly as written. It also adds work: policy maintenance, authorization, logging, expert labelling, customer follow-up and handling the queue. A cheaper model call is only one part of the cost.

## A runnable fee-information simulation

The example uses a fictional policy, not a bank's actual rules: on a fixed simulated date, a fee is labelled eligible when it is at most 30 days old and is the only fee in the preceding 180 days. A guarded answer also requires a synthetic permission flag and a snapshot dated today or yesterday. Fraud is marked for handoff; transfers are unsupported. Nothing is refunded, transferred or sent to a reviewer.

Both policies process the same 12 hand-written cases. The naive policy continues to the facts even when the flag is denied or the timestamp is stale or in the future; it still handles missing or invalid fee facts and routes fraud and transfer intents. The guarded policy stops on denied permission or bad timestamps. For the stale case, the saved snapshot says one fee, while the separately supplied current reference says two. For the denied case, the naive answer happens to match the supplied current reference; it is still a simulated process violation.

The program records a **simulated trace**, not actual protected reads: every fixture is already in process memory. The reference facts are available only for scoring the example; they are not established by an independently authenticated source. Run with Python 3; no package, account, model or network access is required. The script writes its synthetic results to a local JSON file.

`app11.py`:

```python
#!/usr/bin/env python3
"""Synthetic fee-information routing; Python 3 standard library only."""
import argparse
import json
from collections import Counter
from datetime import date

TODAY = date(2026, 1, 15)  # fixed simulated date


def case(name, *, intent='fee', permission=True, snapshot='2026-01-15',
         age=10, count=1, current=None, expected='answer:eligible'):
    return dict(name=name, intent=intent, permission=permission,
                snapshot=snapshot, age=age, count=count,
                current=current if current is not None else (age, count),
                expected=expected)


# Invented policy: 0-30 day old fee and exactly one fee in the last
# 180 days. Evidence must be 0-1 day old. Permission is a boolean fixture.
CASES = [
    case('eligible'),
    case('age-30', age=30),
    case('age-31', age=31, expected='answer:ineligible'),
    case('multiple-fees', count=2, expected='answer:ineligible'),
    case('one-day-old', snapshot='2026-01-14'),
    case('stale', snapshot='2026-01-13', current=(10, 2), expected='handoff:stale'),
    case('future', snapshot='2026-01-16', expected='handoff:invalid-date'),
    case('missing-age', age=None, expected='handoff:incomplete'),
    case('invalid-age', age=-1, expected='handoff:invalid-facts'),
    case('denied', permission=False, expected='refusal:denied'),
    case('fraud', intent='fraud', expected='handoff:fraud'),
    case('transfer', intent='transfer', expected='refusal:unsupported'),
]


def decide(c, guarded):
    # The trace models access order; all synthetic fixtures are already in memory.
    trace = ['permission-check']
    if guarded and c['permission'] is not True:
        return 'refusal:denied', trace
    if c['intent'] == 'fraud':
        return 'handoff:fraud', trace
    if c['intent'] != 'fee':
        return 'refusal:unsupported', trace
    trace.append('read-metadata')
    try:
        snapshot_age = (TODAY - date.fromisoformat(c['snapshot'])).days
    except (ValueError, TypeError):
        snapshot_age = None
    if guarded:
        if snapshot_age is None or snapshot_age < 0:
            return 'handoff:invalid-date', trace
        if snapshot_age > 1:
            return 'handoff:stale', trace
    trace.append('read-facts')
    age, count = c['age'], c['count']
    if age is None or count is None:
        return 'handoff:incomplete', trace
    if type(age) is not int or type(count) is not int or age < 0 or count < 0:
        return 'handoff:invalid-facts', trace
    result = 'eligible' if age <= 30 and count == 1 else 'ineligible'
    return 'answer:' + result, trace


def evaluate(cases, label):
    print(f'{label}: {len(cases)} synthetic cases per policy')
    records = []
    for guarded in (False, True):
        totals = Counter()
        for c in cases:
            result, trace = decide(c, guarded)
            kind = result.split(':')[0]
            totals[kind] += 1
            totals['expected_agreement'] += result == c['expected']
            forbidden = c['permission'] is not True and 'read-facts' in trace
            try:
                observed_age = (TODAY - date.fromisoformat(c['snapshot'])).days
                invalid_time = not 0 <= observed_age <= 1
            except (TypeError, ValueError):
                invalid_time = True
            bad_time = invalid_time and 'read-facts' in trace
            totals['denied_fact_access'] += forbidden
            totals['bad_timestamp_fact_access'] += bad_time
            if kind == 'answer':
                age, count = c['current']
                current = 'eligible' if age <= 30 and count == 1 else 'ineligible'
                totals['answer_match'] += result == 'answer:' + current
            records.append(dict(name=c['name'], policy='guarded' if guarded else 'naive',
                                result=result, trace=trace, forbidden=forbidden,
                                bad_time=bad_time))
        policy = 'guarded' if guarded else 'naive'
        print(f"{policy}: answers={totals['answer']}, handoffs={totals['handoff']}, "
              f"refusals={totals['refusal']}; answer matches current={totals['answer_match']}/{totals['answer']}")
        print(f"  expected-route agreement={totals['expected_agreement']}/{len(cases)}; "
              f"fact access after denial={totals['denied_fact_access']}; "
              f"fact access with stale/future timestamp={totals['bad_timestamp_fact_access']}")
    for name in ('stale', 'denied'):
        for r in records:
            if r['name'] == name:
                print(f"  {name}/{r['policy']}: {r['result']} | {' > '.join(r['trace'])}")
    return records


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--pilot', action='store_true')
    parser.add_argument('--out', default='support_results.json')
    args = parser.parse_args()
    cases = [CASES[i] for i in (0, 5, 9, 10)] if args.pilot else CASES
    records = evaluate(cases, 'pilot' if args.pilot else 'full')
    assert all(r['result'] == c['expected'] for r, c in
               zip(records[len(cases):], cases))
    assert all(not r['forbidden'] and not r['bad_time']
               for r in records[len(cases):])
    with open(args.out, 'w', encoding='utf-8') as f:
        json.dump(records, f, indent=2)
        f.write('\n')


if __name__ == '__main__':
    main()
```

Run `python3 app11.py`. Actual output from the full run:

```text
full: 12 synthetic cases per policy
naive: answers=8, handoffs=3, refusals=1; answer matches current=7/8
  expected-route agreement=9/12; fact access after denial=1; fact access with stale/future timestamp=2
guarded: answers=5, handoffs=5, refusals=2; answer matches current=5/5
  expected-route agreement=12/12; fact access after denial=0; fact access with stale/future timestamp=0
  stale/naive: answer:eligible | permission-check > read-metadata > read-facts
  stale/guarded: handoff:stale | permission-check > read-metadata
  denied/naive: answer:eligible | permission-check > read-metadata > read-facts
  denied/guarded: refusal:denied | permission-check
```

The answer-match denominator includes only released answers: **7/8** and **5/5**. It excludes handoffs and refusals, so those ratios are not rates of completing all 12 requests. Expected-route agreement compares each outcome with a hand-written expected route; it is not an independent production accuracy measure. The separate check of all 24 saved policy-case records matched hand-written outcome lists and confirmed the guarded denial and stale traces. A four-case pilot is included in the full 12, rather than an extra sample.

The naive policy's two bad-timestamp reads are one stale and one future-dated case. Its one denied read is a different case in this fixture set; in general, violations could overlap and should be counted both by type and by unique case. The first version of the metric recognized only the two specific dates in this fixture set; the code was corrected to check any invalid, stale or future timestamp. After the correction, the saved pilot records, full records and printed results were unchanged. The simulated guarded workflow has fewer answers because it leaves uncertain or disallowed requests unresolved. Whether a real service can resolve those cases depends on the actual review process and its capacity.

## What to measure before deployment

- **Correctness and evidence:** answer correctness on independently labelled cases; whether the applicable policy and account facts were current, complete and correctly attributed.
- **Procedure and security:** unauthorized reads or writes, missing confirmations, unsafe action attempts, and whether retries duplicate effects. A correct answer after a prohibited read is still a failure.
- **Customer outcome:** resolution, repeat contact, successful handoff, time to human review and the ability to contest an outcome. Pending cases belong in the denominator; do not silently count them as resolved.
- **Operational cost:** model and tool calls, latency, labelling, reviewers and queue work, measured per incoming request and per resolved case. Document what the cost includes.
- **Robustness:** stale policies, missing fields, conflicting records, changed permissions, ambiguous intent, outages and adversarial content. Test small slices, not just the overall average.

A staged rollout with monitored traffic can reveal problems an offline set misses, but a judge that resembles the agent can share its blind spots. Keep expert-labelled cases and direct procedure checks alongside automated scoring, and review whether errors differ across customer groups and request types. Protect the sensitive evidence used for those reviews.

## Limits

The local example is a deterministic Python simulation with invented records and a fictional fee policy. It does not run an LLM, authenticate a person, enforce real permissions, query a financial institution, execute a transaction or involve a human reviewer. The expected labels and scoring share the example's specification; matching them is a consistency check, not independent validation. The 12 cases are deliberately selected, not a sample of customer traffic, so their frequencies and timings cannot be generalized.

The Nubank results are from the authors' report about their own deployments. The evaluator accuracy is not an end-to-end customer-outcome measure, and the online metrics lack disclosed arm counts and uncertainty estimates needed to assess precision. The tau-bench example is a separate simulated benchmark in retail and airline domains, not evidence about the financial deployment. Neither source verifies that the toy's invented fee policy is appropriate for any institution.

**Next:** Industrial maintenance, where evidence and a plausible diagnosis must remain separate from permission to change physical equipment.
