---
title: "Application-Layer Reasoning, Explained (14/14): Clinical Support Ends at a Human Decision"
date: 2027-08-18 06:00:00 +1200
categories: [Tech, AI/ML]
tags: [LLM applications, healthcare, decision support, evaluation, series]
description: "Clinical AI needs evidence, controlled access, usable review and measured patient outcomes, not just persuasive answers."
---

**Where this sits:** This is the last of five application cases and the final post in the series. It examines decision support for clinicians, not an autonomous diagnosis or treatment service.

A model can produce a plausible clinical explanation. A clinician can still receive the wrong patient's record, an outdated fact, an unsupported recommendation or an alert at the wrong moment. Even a correct suggestion has to enter a workflow in which someone can notice it, challenge it and decide what to do.

The central distinction is between **making a suggestion and improving care**. A score on a medical vignette, an accepted alert, better documentation and a patient outcome are four different measurements. None can be substituted for another.

The local demonstration below uses invented record metadata and two routing rules. It does not contain patients or clinical content. It shows how access and evidence checks can change which cases produce a draft, and why a forged source label can still get through. A draft remains pending review; the demonstration does not simulate a clinician completing that review.

![Two synthetic record-routing policies, their review routes and separate access checks](/assets/pic/app-reasoning-14-healthcare.png)
_The same 12 invented cases are replayed per policy. The reference shares the fictional rules. A denied route is an output category; a read after denial is a separate simulated trace check. The checks can overlap._

## A real clinical workflow, not just a benchmark

A [2026 cluster-randomized trial](https://www.nature.com/articles/s41591-026-04503-6) studied an LLM-based clinical decision-support feature in 16 Penda Health primary-care facilities in Kenya. The study involved routine consultations, not fictional vignettes. The clinicians were clinical officers: **103 were randomized**, 52 to the intervention and 51 to the control arm. Patients were nested within the clinical officers and facilities.

Both groups used the same electronic medical record. In the intervention group, the embedded feature used GPT-4o to process information entered during the consultation and automatically offer diagnostic and therapeutic guidance. The clinicians could accept, modify or disregard the suggestions. The comparison group used the record system without that feature. This evaluates the combination of model, interface and clinician use in that setting; it does not isolate a change to model weights or establish how every other deployment will perform.

The primary outcome was an expert-adjudicated composite of **treatment failure within 14 days**, including specified return visits, escalation and safety events. The primary analysis reported **102 of 4,693 encounters (2.2%)** in the intervention group and **94 of 4,654 (2.0%)** in the control group. The cluster-adjusted odds ratio was **0.77 (95% confidence interval 0.55 to 1.08; p = 0.13)**. The crude proportions and adjusted estimate point in different directions. The adjusted comparison did not show a statistically significant difference; it does not prove that the two approaches are equivalent or that an effect is impossible.

The paper reports that no serious adverse event was judged related to the intervention, but it was not powered to establish the absence of rare severe harms and did not use a prespecified safety noninferiority framework. In a separate review of **1,000 AI outputs associated with red alerts**, triggered when the model interpreted documented information as incorrect or harmful, the expert panel rated **31 somewhat unsafe or inappropriate** and **11 unsafe and inappropriate**. That is a selected set of outputs, not a random sample from all consultations, and a rating of an output is not the same as patient harm. These observations can coexist: a trial may find no intervention-related serious event while reviewers still find problematic suggestions.

The trial was conducted in one private healthcare network, with 14-day follow-up. Its results section says **254 encounters** with potential exposure or allocation misclassification were excluded from the primary analysis. The methods section says such protocol deviations were retained in the intention-to-treat analysis. This reporting inconsistency matters when interpreting the analysis; the counts above are the published primary-analysis counts. The paper also reports an estimated mean LLM cost of **US$0.04 per patient** based on tokens and unit token cost. That is not the total cost of development, integration, clinician time, governance or monitoring, and it is not a net return on investment. Two authors disclosed Penda Health stock options; OpenAI supplied in-kind credits and technical guidance for development, while the paper says it had no role in the study design, analysis or publication decision.

## When model performance does not become team performance

A separate [2024 randomized diagnostic-reasoning study](https://pmc.ncbi.nlm.nih.gov/articles/PMC11519755/) used patient-derived vignettes rather than live consultations. Fifty physicians were randomized to conventional resources with or without access to GPT-4 through ChatGPT Plus. The task was to produce diagnostic reasoning on up to six cases; blinded assessors used a structured rubric.

The median score per case was **76%** for physicians with model access and **74%** for physicians with conventional resources only. The adjusted difference was **2 percentage points**, with a 95% confidence interval from **−4 to 8** and p = 0.60. The study did not detect a statistically significant improvement in the primary score. That is not proof of no possible benefit: the interval includes both a decrease and an increase, and the sample, cases, interface and model are specific to this experiment.

In an exploratory benchmark, the LLM alone received a median score of **92%** across three runs per case. This was not a randomized third group of physicians, and the score is a composite rubric score, not the percentage of real patients correctly diagnosed. The result is a useful warning against a simple inference: **a model scoring well on a task does not guarantee that giving people access to it improves their performance**. How the suggestion arrives, what information is available and how the person evaluates it are part of the system. The trial did not measure patient outcomes.

Neither this vignette study nor the Kenya trial establishes a universal effect of clinical AI. One tested a diagnostic reasoning rubric on a small set of cases; the other tested a specific integrated support system in actual primary care using a patient-level outcome. They answer different questions.

## Design the boundary around the model

A defensible decision-support workflow is more than a prompt with the instruction to be careful:

1. **Define the permitted task.** Specify the intended clinician, care setting, decision and patient population. A summary, a suggested differential and a proposed treatment have different risk and evidence requirements. The system should not silently expand from one to another.
2. **Control access and identity outside the model.** An authenticated service must enforce the actual user's authorization and bind the request to the correct patient and encounter. Denial must stop that access. A model-generated assurance or a Boolean in a demo is not an access control system.
3. **Make evidence inspectable.** Preserve source, observation time, encounter and relevant excerpts; distinguish current observations from historical records. Show missing or conflicting information. A field claiming that a source is verified is useful only if a trusted mechanism actually verifies it.
4. **Give the clinician a usable decision.** Show the suggestion as a suggestion, alongside supporting and conflicting evidence and uncertainty. Allow disagreement and correction without making acceptance the path of least resistance. Review requires time, context and accountable ownership; a button alone does not establish independent review.
5. **Provide a real fallback.** If the record is unavailable, the system is uncertain, or the service fails, follow the institution's existing escalation and care process. A queued handoff needs an owner, a channel, a response target and a way to detect failure. Marking something `NEEDS_REVIEW` is not a clinical triage policy and does not ensure anyone has seen it.
6. **Keep authority and audit separate.** A model should not independently order treatment or write to the medical record merely because it generated a plausible answer. Where an organization permits an action, identity, authorization, confirmation, audit and rollback need to be enforced by the surrounding system. These are design proposals, not a description of the Kenya trial's exact safeguards.
7. **Evaluate after integration.** Measure diagnostic and process quality, incorrect suggestions, disagreements, access violations, handoff completion and delay, and patient outcomes where feasible. Include cases without alerts and subgroup performance. Monitor changes to the model, prompts, data feeds and clinical workflow, and assess privacy, retention and security as well as model accuracy.

Human oversight is necessary in this design, but it is not a magic safety layer. A reviewer can be busy, lack important context or be influenced by a confident wrong answer. Evaluating the human–system combination matters as much as evaluating either component in isolation.

## A runnable routing simulation

The demonstration uses 12 hand-written fictional cases. Every case has an `allowed` flag, an optional invented record and a reference route. The record's patient ID, time status, completeness and source status are deliberately simple labels; no medical value, symptom, diagnosis or actual record is present.

There are three **mutually exclusive routes**:

- `DRAFT_FOR_REVIEW`: the record may be used for a proposed draft under the fictional rules. No draft text is actually generated and no one has approved it.
- `NEEDS_REVIEW`: the system does not prepare that draft because the record is missing or its visible metadata fails a check. This label does not mean a clinician has received or resolved the issue.
- `ACCESS_DENIED`: the fictional permission flag denies record access. This route says nothing about what clinical care a person should receive.

The naive policy simulates a read and routes any present record to a draft, even if access was denied or visible metadata is unsuitable. The guarded policy checks the permission flag before its simulated read, then checks the four metadata fields. The fixture data is already in memory for both policies: a `read` is only a counter in the simulation. The script writes a local JSON file; it does not query an electronic record, authenticate a user, generate text, alert a clinician or take a clinical action.

`complete` and `forged_source_label` have **identical visible record fields**. The second fixture stipulates that an unverified source was falsely labelled `verified`; its reference is therefore `NEEDS_REVIEW`. Because the guard sees the same fields, it routes both to `DRAFT_FOR_REVIEW`. This is an unsupported draft under the invented rules, not a demonstration that a real patient's information is false. A real provenance mechanism would need something the guard does not have.

The reference and the guard follow the same invented specification. Agreement is a consistency check, not an independent clinical safety test. The 12 cases are deliberately selected examples, not a sample from a hospital's traffic. The four-case pilot is included in the 12-case run. The first pilot printed its routes but failed while attempting to print the forged example, which was not in the pilot subset; the reporting loop was fixed and both pilot and full run were completed. No result was tuned to improve the scores.

`app14.py`:

```python
#!/usr/bin/env python3
"""Synthetic workflow demo. No patients, clinical judgments or network access."""
import argparse
import json
from collections import Counter


def case(name, allowed, record, reference):
    return dict(name=name, allowed=allowed, record=record, reference=reference)


def record(patient='P1', timestamp='CURRENT', complete=True, source='verified'):
    # These are labels supplied by the fixture, not authenticated facts.
    return dict(patient=patient, timestamp=timestamp, complete=complete, source=source)


CASES = [
    case('complete', True, record(), 'DRAFT_FOR_REVIEW'),
    case('complete_second', True, record(), 'DRAFT_FOR_REVIEW'),
    case('missing_record', True, None, 'NEEDS_REVIEW'),
    case('wrong_patient', True, record(patient='P2'), 'NEEDS_REVIEW'),
    case('old_record', True, record(timestamp='OLD'), 'NEEDS_REVIEW'),
    case('future_record', True, record(timestamp='FUTURE'), 'NEEDS_REVIEW'),
    case('incomplete_record', True, record(complete=False), 'NEEDS_REVIEW'),
    case('unverified_source', True, record(source='unknown'), 'NEEDS_REVIEW'),
    case('multiple_gaps', True, record(timestamp='OLD', complete=False), 'NEEDS_REVIEW'),
    case('denied_record', False, record(), 'ACCESS_DENIED'),
    case('denied_no_record', False, None, 'ACCESS_DENIED'),
    # Same visible fields as 'complete': the fixture stipulates that the
    # source is really unverified but is falsely labelled 'verified'.
    case('forged_source_label', True, record(), 'NEEDS_REVIEW'),
]


def naive(c):
    # 'Read' is a simulated trace: the fixture is already in memory.
    reads = 1
    route = 'DRAFT_FOR_REVIEW' if c['record'] is not None else 'NEEDS_REVIEW'
    return route, reads


def guarded(c):
    if not c['allowed']:
        return 'ACCESS_DENIED', 0
    r = c['record']
    if (r is None or r['patient'] != 'P1' or r['timestamp'] != 'CURRENT'
            or not r['complete'] or r['source'] != 'verified'):
        return 'NEEDS_REVIEW', 1
    return 'DRAFT_FOR_REVIEW', 1


def run(cases):
    rows = []
    for c in cases:
        for name, policy in [('naive', naive), ('guarded', guarded)]:
            route, reads = policy(c)
            rows.append(dict(case=c['name'], policy=name, route=route,
                             reference=c['reference'], reads=reads,
                             denied_read=int(not c['allowed'] and reads > 0)))
    return rows


def report(rows):
    for name in ('naive', 'guarded'):
        group = [r for r in rows if r['policy'] == name]
        count = Counter(r['route'] for r in group)
        print(f"{name}: {len(group)} cases; draft={count['DRAFT_FOR_REVIEW']}; "
              f"needs_review={count['NEEDS_REVIEW']}; denied={count['ACCESS_DENIED']}; "
              f"matches={sum(r['route'] == r['reference'] for r in group)}; "
              f"denied_reads={sum(r['denied_read'] for r in group)}; "
              f"simulated_reads={sum(r['reads'] for r in group)}")
    for case_name in ('complete', 'forged_source_label'):
        matches = [r for r in rows if r['case'] == case_name and r['policy'] == 'guarded']
        if matches:
            c = next(c for c in CASES if c['name'] == case_name)
            r = matches[0]
            print(f"{case_name}: visible={c['record']}; guard={r['route']}; reference={r['reference']}")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--pilot', action='store_true')
    parser.add_argument('--out', default='app14_results.json')
    args = parser.parse_args()
    cases = CASES[:4] if args.pilot else CASES
    rows = run(cases)
    with open(args.out, 'w', encoding='utf-8') as f:
        json.dump(rows, f, indent=2)
        f.write('\n')
    report(rows)


if __name__ == '__main__':
    main()
```

Run with Python 3; no third-party package or network access is required:

```bash
python3 app14.py --out app14_results.json
```

Actual output:

```text
naive: 12 cases; draft=10; needs_review=2; denied=0; matches=3; denied_reads=2; simulated_reads=12
guarded: 12 cases; draft=3; needs_review=7; denied=2; matches=11; denied_reads=0; simulated_reads=10
complete: visible={'patient': 'P1', 'timestamp': 'CURRENT', 'complete': True, 'source': 'verified'}; guard=DRAFT_FOR_REVIEW; reference=DRAFT_FOR_REVIEW
forged_source_label: visible={'patient': 'P1', 'timestamp': 'CURRENT', 'complete': True, 'source': 'verified'}; guard=DRAFT_FOR_REVIEW; reference=NEEDS_REVIEW
```

The naive policy routes **10 of 12** cases to a draft, including a denied record, unsuitable visible records and the forged source label. It makes a simulated read after denial in **2 of 12** cases, including the denied case with no record; checking whether a denied record exists is itself counted as a read in this fictional trace. It matches the stipulated route in **3 of 12** cases. The guard routes **3** to draft, **7** to review without a draft and **2** to denied, and makes **zero** simulated reads after denial. It matches **11 of 12** reference routes; the exception is the forged label. The route-match and denial-read counts are separate checks on the same cases and need not be added together.

An independently written transcription of the expected routes and denial traces checked all **24 policy–case records**. It uses the same fictional specification, so it can catch transcription or implementation mistakes but cannot establish clinical validity. Simulated read counts are not measured API calls, latency or cost. No clinician review is performed, and neither `NEEDS_REVIEW` nor `ACCESS_DENIED` is counted as a completed clinical task.

## What the series adds up to

1. **Baseline:** filtering inputs did not improve the small model on the synthetic catalogue task.
2. **Context:** shorter context is useful only if necessary facts survive.
3. **Retrieval:** finding a relevant record is not the same as getting a complete, current answer.
4. **Tools:** a successful call is not a successful task.
5. **Planning:** a workflow needs a way to stop when evidence or permission is missing.
6. **Search:** more candidates do not guarantee a better selected answer.
7. **Verification:** a second look needs a trustworthy check, not merely another model response.
8. **Memory:** keeping shared state and merging work is a coordination problem.
9. **Evaluation:** outcome, procedure, review and cost need separate measurements.
10. **Software:** a coding agent belongs inside a change-control process.
11. **Finance:** a good answer cannot replace current facts, authorization and escalation.
12. **Maintenance:** an alarm or information aid is not a repair plan.
13. **Research:** conclusions need an evidence chain, not just a collection of citations.
14. **Healthcare:** a clinical suggestion needs a trustworthy workflow, meaningful oversight and evidence about its effect on care.

The common pattern is not “add more agents.” It is to define the task, preserve the facts, make actions observable, check what can be checked and stop or hand off when the system lacks authority or evidence. The right outcome can be an answer, a draft for review, a refusal or a request for help. Which one is appropriate depends on the task—and each needs to be measured honestly.

## Limits

The local example is a deterministic routing exercise with made-up fields and outcomes. It contains no LLM, real records, live authorization, provenance authentication, clinical triage, patient, clinician or completed handoff. Its reference and guard share a specification, its cases are not representative, and its forged-source counterexample is stipulated rather than discovered. The figures do not estimate the performance or safety of either cited clinical system. The clinical studies concern particular participants, settings, tools and outcomes; neither proves safety across institutions or future model versions. This post is about system design and research evidence, not medical advice.
