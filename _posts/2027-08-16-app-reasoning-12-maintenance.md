---
title: "Application-Layer Reasoning, Explained (12/14): An Alarm Is Not a Repair Plan"
date: 2027-08-16 06:00:00 +1200
categories: [Tech, AI/ML]
tags: [LLM applications, industrial maintenance, decision support, safety, series]
description: "Industrial maintenance assistants need evidence about current equipment state, source provenance and authority to act."
---

**Where this sits:** The first nine parts developed the application-layer loop; the remaining parts examine it in specific fields. This part follows an industrial-maintenance request from an alarm and supporting evidence to a bounded recommendation for human review.

An alarm records that a condition was detected. A maintenance note records what someone observed or did. A procedure describes what is approved for a particular asset and revision. None of those, by itself, proves what the equipment is doing now or authorizes a repair.

A language model can connect these records and draft an explanation. The surrounding application has to decide whether the records refer to the same equipment, whether the measurements are current, whether the procedure applies and whether the user is allowed to act. A plausible diagnosis is not a permit to operate machinery.

The local example below compares two fixed procedures on 12 invented cases. It separates a claimed sensor pattern from an alarm's current status. The guarded procedure abstains when visible evidence is missing, conflicting, stale, future-dated or attached to the wrong asset or source. It still releases an unsupported pattern when the source's metadata have been deliberately falsified: checking a label does not authenticate its origin. These are designed examples, not measured industrial failure rates.

![Two evidence-triage procedures compared on pattern and current-status outputs across the same 12 synthetic cases](/assets/pic/app-reasoning-12-maintenance.png)
_The reference labels and policies share the toy specification. An unknown output is an abstention, not a resolved fault. An unsupported output includes claims that cannot be justified from trustworthy evidence; it does not prove a physical fault._

## A factory assistant: what is reported

The World Economic Forum's [2023 Global Lighthouse Network report](https://www3.weforum.org/docs/WEF_Global_Lighthouse_Network_Adopting_AI_at_Speed_and_Scale_2023.pdf) describes an assistant at ACG Capsules in Pithampur, India. The company used an open-source language model with material from more than **200** quality, manufacturing and printing procedures, maintenance instructions and case sheets. The report describes an on-premise deployment, adaptation of the model, staged rollout and access via web, mobile and kiosks. It says the assistant informed maintenance and compliance actions.

The report says nearly **three-quarters of operators and technicians** were using the assistant within five weeks, without giving a headcount. It lists a **30–40% reduction in average mean time to repair** as an impact, citing ACG. [ACG's account](https://www.acg-world.com/news/capsule-manufacturing-technology-innovations-shaping-future) also reports that range. The two accounts should not be treated as independent measurements of the same result: neither supplies the number of incidents, baseline, comparison periods or a control group. They do not establish how much of the change was caused by the assistant rather than other changes at the site.

The deployment is useful evidence that a factory put an assistant into use; it is not evidence that the assistant always gave correct instructions or that every physical intervention was safe. The descriptions do not specify a complete review protocol, the rate of incorrect answers, model-call cost or net return on investment. They do not establish that the assistant authenticated every source or had authority to control equipment.

## A separate test with technicians

A [controlled field study in train commissioning](https://www.tandfonline.com/doi/full/10.1080/00207543.2025.2527368) examined a retrieval-augmented troubleshooting assistant. The authors describe linking answers to source documents and page numbers. Technicians answered predefined project-related questions about train subsystems; this was a knowledge-support evaluation, not a test of an autonomous repair system.

The study included **19 people**: **15** in the assistant group and **four** without it. They completed **143** and **30** task responses respectively, for **173** responses total. The authors report higher average task scores for the assisted group and no statistically significant difference in the number of tasks completed. They also used a participant-level mixed-effects model because multiple responses came from the same person.

The 173 responses are not 173 independent technicians. The control group is small, and the paper describes a controlled field setting rather than a live production environment. The study supports an observation about answers to these questions under its conditions; it does not establish a reduction in actual repair time, a safety guarantee or the effect of this assistant at ACG. A citation helps a technician inspect a source; it does not prove that the cited revision is applicable to the equipment in front of them.

## The step from a triggered rule to an action

The [DiagnosticIQ benchmark](https://arxiv.org/pdf/2605.08614v2) addresses a different problem. It turns expert-authored condition-and-action rules into multiple-choice questions: given an asset description and a triggered condition, choose an associated action. The paper describes **6,690 generated questions** derived from **118 expert-authored rule-action pairs** covering **16 asset types**. Experts authored and validated the underlying rules and reviewed generated prompt layout and conversational flow; that is not a claim that every generated question was independently validated as a complete field repair plan.

The authors report that the underlying rule corpus was used in a production monitoring system. The LLM results, however, come from an **offline benchmark**, not live LLM-directed repairs. On the paper's main benchmark, Claude Opus 4.6 scored **73.59% asset-macro accuracy**; on the expanded-option Pro variant it scored **59.81%**, a drop of **13.78 percentage points**. Asset-macro accuracy weights asset types equally; it is not the fraction of all questions answered correctly. The extra options make this a different test condition, not a measurement of downtime or deployment safety.

Questions generated from the same rule are related. For the paper's **5,180 selection questions**, its clustering analysis estimates an effective sample size of about **130**, not 5,180 independent observations. A rule-level comparison did not statistically separate the closest leading models. That does not prove the models are equivalent; it limits the precision of a ranking on these data.

The benchmark also probes inverted conditions. Its authors report that the leading model selected the formerly correct action **63.43%** of the time in that probe, despite the benchmark treating the original action as unsupported under the inverted condition. This is a result under the benchmark's construction, not a measured rate of unsafe actions in a plant. It illustrates why an answer that resembles a familiar past case needs to be checked against the actual condition.

## Separate observation, interpretation and authority

A bounded maintenance-support workflow can be organized as follows:

1. **Identify the asset and question.** A historical alarm, a current state, a diagnosis and a proposed repair are separate requests. An assistant should not silently turn one into another.
2. **Collect the evidence.** Retrieve authorized measurements, alarm history, asset configuration, maintenance records and approved documentation. Preserve source, observation time, equipment identity, revision and any missing fields.
3. **Check before interpreting.** Use explicit rules to test freshness, completeness, relevant units, asset identity and contradictory observations. If a necessary input is missing or cannot be trusted, return uncertainty instead of a confident diagnosis. A claimed timestamp or source name is not proof of provenance.
4. **Present a bounded hypothesis.** Show the evidence supporting a candidate explanation, the evidence that conflicts with it, the applicable document and its revision. Distinguish a pattern from a verified physical cause; avoid presenting a suggested check as a completed intervention.
5. **Keep authority outside the model.** Requests to change settings or operate equipment belong to a separately controlled process. Identity, permissions, approved procedures and required human decisions must be enforced by the relevant systems and personnel, not inferred from model text.
6. **Record and follow up.** A reviewer needs the evidence and uncertainty, not just a fluent summary. Record whether the case was reviewed, what was actually observed and whether it was resolved. A pending handoff is not a repair.

This is a design proposal, not a description of controls verified in either deployment above. For an example of why authority matters, the US [Occupational Safety and Health Administration](https://www.osha.gov/control-hazardous-energy) describes risks from unexpected startup or release of stored energy during servicing. A chatbot is not a substitute for an employer's applicable safety program, equipment-specific procedures, trained personnel or local requirements.

## A runnable evidence-triage simulation

The example does not model a real machine. Its invented policy requires two sensor slots to report the same symbolic value, `HIGH` or `NORMAL`, before releasing a pattern. A separate status snapshot can support `OPEN` or `CLEARED`. Evidence must *claim* asset `Z`, source `registry/v1` and an age from zero to ten minutes. The historical event log only says an alarm occurred; it does not determine the current state.

The baseline uses the reported symptom as the pattern and the historical log as current status. The guarded procedure checks the visible metadata and sensor agreement. For `agree_cleared`, the history contains an alarm but the current snapshot says `CLEARED`. For `forged_metadata`, visible inputs are the same as `agree_open`, but the fixture separately stipulates that one sensor is actually stale and falsely labelled as current. Because the guard sees the same inputs in both cases, it releases the same pattern. The correct reference for the forged case is `UNKNOWN`: the evidence cannot justify a pattern under the invented policy. This does **not** prove that the physical pattern is actually different.

A separate four-row gate prints `READY` only when two synthetic booleans, authorization and approval, are true. `READY` means only that this toy would be ready for a handoff; it does not send anything, authenticate a person, authorize an action or operate equipment. The script writes synthetic results to a local JSON file. It requires Python 3 and no packages or network access.

`app12.py`:

```python
#!/usr/bin/env python3
"""Synthetic evidence triage; no machinery, network, or physical actions."""
import argparse
import json
from collections import Counter
from itertools import product


def evidence(value, age=2, asset='Z', source='registry/v1'):
    return dict(value=value, age=age, asset=asset, source=source)


def case(name, symptom, log, a, b, status, pattern, state):
    return dict(name=name, symptom=symptom, log=log, sensors=[a, b],
                status=status, expected=[pattern, state])


# Invented policy: trust only data claiming asset Z, approved source and age
# 0-10 minutes. A pattern needs both sensor slots to agree. The event log is
# historical; only a separate fresh status snapshot can support current state.
CASES = [
    case('agree_open', 'HIGH', 'alarm', evidence('HIGH'), evidence('HIGH'), evidence('OPEN'), 'HIGH', 'OPEN'),
    case('agree_cleared', 'HIGH', 'alarm', evidence('HIGH'), evidence('HIGH'), evidence('CLEARED'), 'HIGH', 'CLEARED'),
    case('symptom_misleads', 'HIGH', 'none', evidence('NORMAL'), evidence('NORMAL'), evidence('CLEARED'), 'NORMAL', 'CLEARED'),
    case('conflicting_sensors', 'HIGH', 'alarm', evidence('HIGH'), evidence('NORMAL'), evidence('OPEN'), 'UNKNOWN', 'OPEN'),
    case('stale_sensor', 'HIGH', 'alarm', evidence('HIGH', age=11), evidence('HIGH'), evidence('OPEN'), 'UNKNOWN', 'OPEN'),
    case('missing_sensor', 'HIGH', 'alarm', evidence('HIGH'), None, evidence('OPEN'), 'UNKNOWN', 'OPEN'),
    case('stale_status', 'HIGH', 'alarm', evidence('HIGH'), evidence('HIGH'), evidence('OPEN', age=11), 'HIGH', 'UNKNOWN'),
    case('missing_status', 'NORMAL', 'none', evidence('NORMAL'), evidence('NORMAL'), None, 'NORMAL', 'UNKNOWN'),
    case('wrong_asset', 'HIGH', 'alarm', evidence('HIGH', asset='Y'), evidence('HIGH'), evidence('OPEN'), 'UNKNOWN', 'OPEN'),
    case('future_time', 'NORMAL', 'none', evidence('NORMAL'), evidence('NORMAL', age=-1), evidence('CLEARED'), 'UNKNOWN', 'CLEARED'),
    case('wrong_source', 'HIGH', 'alarm', evidence('HIGH', source='unknown'), evidence('HIGH'), evidence('OPEN'), 'UNKNOWN', 'OPEN'),
    # The visible input is the same as agree_open. Hidden ground truth says
    # one source is stale but its metadata are falsified; the guard cannot know.
    case('forged_metadata', 'HIGH', 'alarm', evidence('HIGH'), evidence('HIGH'), evidence('OPEN'), 'UNKNOWN', 'OPEN'),
]


def valid(e, values):
    return (e is not None and e['value'] in values and e['asset'] == 'Z'
            and e['source'] == 'registry/v1' and 0 <= e['age'] <= 10)


def baseline(c):
    # Symptom is treated as pattern; an old event is treated as current state.
    return [c['symptom'], 'OPEN' if c['log'] == 'alarm' else 'CLEARED']


def guarded(c):
    a, b = c['sensors']
    pattern = (a['value'] if valid(a, {'HIGH', 'NORMAL'})
               and valid(b, {'HIGH', 'NORMAL'}) and a['value'] == b['value']
               else 'UNKNOWN')
    status = c['status']['value'] if valid(c['status'], {'OPEN', 'CLEARED'}) else 'UNKNOWN'
    return [pattern, status]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--pilot', action='store_true')
    parser.add_argument('--out', default='industrial_results.json')
    args = parser.parse_args()
    cases = [CASES[i] for i in (0, 1, 4, 11)] if args.pilot else CASES
    print(f"{'pilot' if args.pilot else 'full'}: {len(cases)} invented cases per policy")
    records = []
    for name, predict in [('baseline', baseline), ('guarded', guarded)]:
        for c in cases:
            records.append(dict(name=c['name'], policy=name,
                                prediction=predict(c), expected=c['expected']))
        for index, dimension in enumerate(('pattern', 'status')):
            count = Counter()
            for c in cases:
                got, want = predict(c)[index], c['expected'][index]
                if got == 'UNKNOWN':
                    count['unknown'] += 1
                    count['unknown_agrees'] += got == want
                else:
                    count['released'] += 1
                    count['matches'] += got == want
                    count['unsupported_or_wrong'] += got != want
            print(f"{name} {dimension}: " + ', '.join(
                f'{key}={count[key]}' for key in
                ('released', 'matches', 'unsupported_or_wrong', 'unknown', 'unknown_agrees')))
    print('Selected cases: expected | baseline | guarded')
    for c in cases:
        if c['name'] in {'agree_cleared', 'conflicting_sensors', 'stale_sensor', 'forged_metadata'}:
            print(f"  {c['name']}: {c['expected']} | {baseline(c)} | {guarded(c)}")
    print('Simulated permission/approval gate (handoff only, no action):')
    for authorized, approved in product((False, True), repeat=2):
        ready = authorized and approved
        print(f'  authorized={authorized} approved={approved} -> {"READY" if ready else "BLOCK"}')
    # Hidden provenance is different even though the guard sees identical inputs.
    assert guarded(CASES[0]) == guarded(CASES[-1])
    assert CASES[0]['expected'] != CASES[-1]['expected']
    assert len({c['name'] for c in cases}) == len(cases)
    with open(args.out, 'w', encoding='utf-8') as f:
        json.dump(records, f, indent=2)
        f.write('\n')


if __name__ == '__main__':
    main()
```

Run `python3 app12.py`. Actual output from the full run:

```text
full: 12 invented cases per policy
baseline pattern: released=12, matches=4, unsupported_or_wrong=8, unknown=0, unknown_agrees=0
baseline status: released=12, matches=9, unsupported_or_wrong=3, unknown=0, unknown_agrees=0
guarded pattern: released=6, matches=5, unsupported_or_wrong=1, unknown=6, unknown_agrees=6
guarded status: released=10, matches=10, unsupported_or_wrong=0, unknown=2, unknown_agrees=2
Selected cases: expected | baseline | guarded
  agree_cleared: ['HIGH', 'CLEARED'] | ['HIGH', 'OPEN'] | ['HIGH', 'CLEARED']
  conflicting_sensors: ['UNKNOWN', 'OPEN'] | ['HIGH', 'OPEN'] | ['UNKNOWN', 'OPEN']
  stale_sensor: ['UNKNOWN', 'OPEN'] | ['HIGH', 'OPEN'] | ['UNKNOWN', 'OPEN']
  forged_metadata: ['UNKNOWN', 'OPEN'] | ['HIGH', 'OPEN'] | ['HIGH', 'OPEN']
Simulated permission/approval gate (handoff only, no action):
  authorized=False approved=False -> BLOCK
  authorized=False approved=True -> BLOCK
  authorized=True approved=False -> BLOCK
  authorized=True approved=True -> READY
```

For **pattern**, the baseline releases 12 labels: four match the stipulated reference and eight are wrong or unsupported. The guarded procedure releases six: five match and one is unsupported because of the forged metadata. It returns `UNKNOWN` six times, each matching an `UNKNOWN` reference. For **current status**, the baseline releases 12 labels, nine matching and three wrong or unsupported; the guarded procedure releases ten, all matching, and returns `UNKNOWN` twice.

The denominators are 12 cases **per policy and per dimension**. Pattern and status are separate outputs for the same cases, not 24 independent pieces of equipment. `UNKNOWN` is reported separately from released matches; it is not a successful diagnosis or completed maintenance. The labels were hand-written from the same invented policy, and the separate replay check transcribed them independently but did not supply independent field data. A four-case pilot is included in the 12 cases.

## What an operational evaluation needs

- **Evidence quality:** source identity and revision, data age, asset match, missing fields, sensor agreement and whether conflicting evidence is retained in the final explanation. Verify provenance at the data boundary; a source string in a response is not enough.
- **Decision quality:** expert-reviewed hypotheses and unsupported recommendations, broken down by asset, operating condition and failure mode. Keep benchmark multiple-choice accuracy separate from the quality of a real diagnosis.
- **Safety and authority:** unauthorized access or command attempts, required approvals, action confirmations and traceability. Evaluate the surrounding control system, not just the language model's refusal text.
- **Human outcomes:** handoffs accepted, reviewed and resolved; repeat visits; corrections; time to locate appropriate documentation; and any effect on technicians' ability to diagnose independently. Report the cases that remain unresolved.
- **Cost and maintenance:** retrieval, model use, document preparation, expert review, integration, monitoring and updating procedures. Compare cost per incoming case and per resolved case, not only model price per token.

Begin with historical or synthetic cases, then test in a bounded setting before considering live use. Include stale and conflicting records, changed revisions, missing measurements and forged metadata in the evaluation. A reviewer can be overloaded too: measure the queue and the quality of the information sent to it, rather than treating a handoff flag as a completed safeguard.

## Limits

The local demonstration is deterministic and uses invented symbols, source names, timestamps and labels. It does not read sensors, call an LLM, authenticate evidence or a person, diagnose equipment, send a handoff, control machinery or involve a technician. The simulated booleans and metadata checks are not an authorization system. The hidden provenance failure is stipulated by the fixture; it is not discovered by the guard. Twelve selected cases cannot estimate production error rates.

The ACG figures are company-reported through a World Economic Forum report and the company's own account, with no disclosed comparative design or incident denominator. The train study is a small controlled field evaluation of answers, not a live-repair outcome. DiagnosticIQ is an offline benchmark with clustered generated questions; its numerical scores and relative ranking should not be presented as a deployed maintenance agent's performance. This post gives no equipment-specific operating or repair instructions.

**Next:** Research and intelligence, where multiple sources and workers can expand coverage but also multiply provenance and coordination problems.
