---
title: "Application-Layer Reasoning, Explained (13/14): Research Is an Evidence Chain"
date: 2027-08-17 06:00:00 +1200
categories: [Tech, AI/ML]
tags: [LLM applications, research, multi-agent systems, citations, series]
description: "Research agents can search in parallel, but their conclusions need traceable, independent and relevant evidence."
---

**Where this sits:** This is the fourth of five application cases following the series' nine mechanism posts. The focus is research and intelligence: open-ended questions that require finding, comparing and synthesizing evidence from multiple sources.

A research agent can return a long report with links. That does not answer the most important question: **which source supports which claim, and what was lost between the source and the conclusion?**

Consider three articles repeating the same company announcement. Three links may make a statement look corroborated, but they may all depend on one underlying account. A fourth article might describe a different population or a different year. A fifth might contradict the first. A summary that counts links without tracking these relationships can turn a single claim into apparent consensus.

The local demonstration compares citation counting with a deterministic evidence rule on 12 invented cases. The rule handles some missing, copied and contradictory evidence, but it trusts hand-written labels. When a secondary source is falsely labelled as primary, the guard accepts it. The example is not an evaluation of a real research agent or a measurement of how often real citations fail.

![Two source-triage policies compared on the same twelve invented claims](/assets/pic/app-reasoning-13-research.png)
_The released categories are source-status labels, not proven facts. The reference and rule share an invented specification; `INSUFFICIENT` is not a resolved research question._

## What a research system actually does

In its [engineering account of Claude's Research feature](https://www.anthropic.com/engineering/multi-agent-research-system), Anthropic describes an orchestrator-worker design. A lead agent interprets the question, plans and assigns subagents to investigate different aspects. The subagents search and return findings; the lead synthesizes them and can launch additional searches. A separate citation agent identifies locations in the source material for citations.

This is a vendor's description of its own product, not an independent audit. A citation step can make claims traceable; the existence of that step does not establish that every claim is supported or every important counterexample has been found.

Anthropic reports that a system with Claude Opus 4 as lead and Claude Sonnet 4 subagents outperformed a single-agent Claude Opus 4 system by **90.2% on its internal research evaluation**. The account does not specify enough about the score, task denominator or uncertainty to translate that into percentage points, a universal probability of correctness or an effect caused solely by parallelism. The agent configurations and resource usage differ. It also reports that agents typically used around **four times** as many tokens as chat interactions and multi-agent systems around **15 times** as many as chats in its data. Those are different comparisons, not a measured 15-fold cost difference between the two systems in the internal evaluation; token multiples are not a dollar bill or a return on investment.

Parallelism is useful when subquestions can genuinely be investigated separately. The lead can ask one worker to find original measurements, another to find contradictory studies, and a third to inspect methods and limitations. The benefit is not that three agents agree. It is that the system can explore different evidence and return an auditable account of what each one found. If all three workers read versions of the same press release, the apparent breadth is much smaller than the number of reports.

## What should be evaluated

[DeepResearch Bench](https://arxiv.org/html/2506.11763v1) illustrates why report quality and citation support need separate measures. Its first-version benchmark contains **100 expert-created research tasks** across **22 domains**, with **50 in English and 50 in Chinese**. The tasks were designed as challenging research questions; they are not a random sample of all research work.

The paper's RACE framework uses an LLM judge and task-specific criteria to compare reports with a reference. Its FACT framework extracts statement–URL pairs, removes certain duplicates, retrieves the cited page and uses an LLM judge to assess whether that page supports the statement. In the reported setup, the authors used Gemini-2.5-flash for FACT extraction and support judgments. The judge is itself a model: a reported citation-accuracy score is an estimate produced by that procedure, not a human-certified truth rate. Likewise, a cited page can accurately support a sentence while the page itself is mistaken or incomplete.

The paper separately assesses report quality and citations because a fluent report, a long source list and a supported conclusion are different outputs. Its human evaluation covered only a subset of the tasks; the authors also identify benchmark scale and domain coverage as limits. A finite benchmark can help compare systems under specified conditions, but it does not demonstrate that a report is ready for an investment, safety or policy decision.

There is another subtlety: a statement can require **several sources jointly**. Checking each citation in isolation may mark each one insufficient even if their combination supports a carefully stated synthesis. Conversely, several citations can all point back to the same underlying observation. The right unit of verification is a claim **and its evidence relationship**, not merely the number of links.

## Build an evidence chain, not a bibliography

A practical research workflow can make these relationships explicit:

1. **Define the question and its boundary.** Record the population, geography, time period, definition and decision the research is meant to inform. A study answering a nearby question is not automatically an answer to this one.
2. **Decompose for coverage.** Assign distinct search directions: original data, methods, competing explanations and counterevidence. Give each worker a clear output contract and a bounded search budget. Workers are a means of parallel exploration, not independent sources by themselves.
3. **Preserve source identity.** Keep the original URL or identifier, version, publication and observation dates, accessible text or relevant passage, and the path by which it was found. Distinguish an original dataset or study from an article repeating it. Multiple copies of the same account do not create independent observations.
4. **Build a claim–evidence ledger.** For every material claim, record the supporting passage, the exact population and metric, opposing or qualifying evidence, and whether the statement is quoted, directly reported or inferred. Preserve information workers would otherwise compress away, including denominators and uncertainty.
5. **Resolve what can be resolved.** Check numerical calculations and source scope; surface disagreements rather than averaging them away. If the original is inaccessible, mark that limitation. A missing result may mean the search missed it, not that it does not exist.
6. **Review and update.** A reviewer checks the important claims against their sources, investigates material gaps and signs off on the intended use. Keep the report's search date and update criteria. `PENDING_REVIEW` is not the same as reviewed, and a published report can become stale.

The ledger is a design suggestion, not a claim that the Anthropic product implements these exact controls. In particular, a source's self-declared author, date or identity still needs verification. A reachable URL, a real paper and a relevant title are separate checks; none alone establishes that the cited passage supports the claim or that the study's finding is true.

## A runnable source-triage simulation

The synthetic task asks which **status** a claim has in the eligible source documents: `SUPPORTED`, `OPPOSED`, `CONFLICT` or `INSUFFICIENT`. These words refer to what the invented documents are stipulated to say, not whether the claim is true in the world. The toy rule treats a visible primary document as eligible only when its hand-entered scope and currentness flags are true. A single eligible supporting document is enough for the toy to output `SUPPORTED`; that is an explicit simplification, not a general standard of scientific proof.

The baseline calls a claim `SUPPORTED` if it has at least two links, otherwise `INSUFFICIENT`. The guard checks the hand-labelled document type, scope, currentness and stance. It reports conflict when eligible documents are labelled as both supporting and opposing. It does not retrieve documents, assess study quality or infer what a passage means. `current` is a fixture flag for whether a source is applicable to the toy's time-sensitive question; an older study is not automatically irrelevant to a real historical or scientific question.

The source `origin` field illustrates provenance: three URLs in `copies_one_report` are assigned one named origin. The printed distinct-origin count comes from those supplied labels. The guard does **not** discover or deduplicate origins; it relies on the document-type fields. If the primary source is absent, as in `only_copied_summaries`, it returns `INSUFFICIENT` under this toy rule. In a real investigation, summaries can still be useful leads and the appropriate evidence standard depends on the question.

In `forged_primary`, the guard sees exactly the same fields as in `one_primary`, but the fixture stipulates that the source is really a secondary summary falsely labelled primary. Both therefore receive the same guard output. The reference is `INSUFFICIENT` for the forged case because the source fails the toy's eligibility rule, not because the underlying claim has been proved false. A real system would need to validate provenance separately.

The script uses Python 3's standard library and writes its invented results to a local JSON file. It makes no network requests and invokes no model or human reviewer.

`app13.py`:

```python
#!/usr/bin/env python3
"""Synthetic source triage. No network, model, research or actual people."""
import argparse
import json
from collections import Counter


def doc(name, origin, kind, stance, scope=True, current=True):
    return dict(name=name, origin=origin, kind=kind, stance=stance,
                scope=scope, current=current)


def example(name, sources, expected):
    return dict(name=name, sources=sources, expected=expected)


# The status means support in eligible documents, NOT established truth.
# Origin, scope, date validity and stance are hand-labelled fixture fields.
CASES = [
    example('one_primary', [doc('P1', 'A', 'primary', 'support')], 'SUPPORTED'),
    example('two_primaries_agree', [doc('P1', 'A', 'primary', 'support'), doc('P2', 'B', 'primary', 'support')], 'SUPPORTED'),
    example('copies_one_report', [doc('P1', 'A', 'primary', 'support'), doc('S1', 'A', 'secondary', 'support'), doc('S2', 'A', 'secondary', 'support')], 'SUPPORTED'),
    example('only_copied_summaries', [doc('S1', 'A', 'secondary', 'support'), doc('S2', 'A', 'secondary', 'support'), doc('S3', 'A', 'secondary', 'support')], 'INSUFFICIENT'),
    example('conflicting_primaries', [doc('P1', 'A', 'primary', 'support'), doc('P2', 'B', 'primary', 'oppose')], 'CONFLICT'),
    example('only_contradiction', [doc('P1', 'A', 'primary', 'oppose'), doc('S1', 'A', 'secondary', 'support')], 'OPPOSED'),
    example('wrong_population', [doc('P1', 'A', 'primary', 'support', scope=False), doc('S1', 'A', 'secondary', 'support')], 'INSUFFICIENT'),
    example('stale_primary', [doc('P1', 'A', 'primary', 'support', current=False), doc('S1', 'A', 'secondary', 'support')], 'INSUFFICIENT'),
    example('no_sources', [], 'INSUFFICIENT'),
    example('unrelated_primary', [doc('P1', 'A', 'primary', 'irrelevant'), doc('S1', 'A', 'secondary', 'support')], 'INSUFFICIENT'),
    example('corroborating_and_opposing', [doc('P1', 'A', 'primary', 'support'), doc('P2', 'B', 'primary', 'support'), doc('P3', 'C', 'primary', 'oppose')], 'CONFLICT'),
    # Same visible source fields as one_primary. Hidden provenance is forged:
    # the item is actually a secondary summary, not an eligible primary source.
    example('forged_primary', [doc('P1', 'A', 'primary', 'support')], 'INSUFFICIENT'),
]


def naive(c):
    return 'SUPPORTED' if len(c['sources']) >= 2 else 'INSUFFICIENT'


def guarded(c):
    eligible = [s for s in c['sources'] if s['kind'] == 'primary'
                and s['scope'] and s['current']]
    sides = {s['stance'] for s in eligible}
    if 'support' in sides and 'oppose' in sides:
        return 'CONFLICT'
    if 'support' in sides:
        return 'SUPPORTED'
    if 'oppose' in sides:
        return 'OPPOSED'
    return 'INSUFFICIENT'


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--pilot', action='store_true')
    parser.add_argument('--out', default='research_results.json')
    args = parser.parse_args()
    cases = [CASES[i] for i in (0, 3, 4, 11)] if args.pilot else CASES
    print(f"{'pilot' if args.pilot else 'full'}: {len(cases)} invented claims per policy")
    rows = []
    for policy, run in [('citation_count', naive), ('evidence_guard', guarded)]:
        for c in cases:
            rows.append(dict(name=c['name'], policy=policy, prediction=run(c),
                             expected=c['expected']))
        count = Counter()
        for c in cases:
            result = run(c)
            if result == 'INSUFFICIENT':
                count['insufficient'] += 1
                count['insufficient_agrees'] += result == c['expected']
            else:
                count['released'] += 1
                count['released_agrees'] += result == c['expected']
                count['released_disagrees'] += result != c['expected']
        print(f"{policy}: " + ', '.join(f'{k}={count[k]}' for k in
              ('released', 'released_agrees', 'released_disagrees',
               'insufficient', 'insufficient_agrees')))
    print('Selected cases: link count | distinct named origins | reference | count | guard')
    for c in cases:
        if c['name'] in {'one_primary', 'copies_one_report', 'only_copied_summaries',
                         'conflicting_primaries', 'forged_primary'}:
            origins = len({s['origin'] for s in c['sources']})
            print(f"  {c['name']}: {len(c['sources'])} | {origins} | {c['expected']} | {naive(c)} | {guarded(c)}")
    assert CASES[0]['sources'] == CASES[-1]['sources']
    assert CASES[0]['expected'] != CASES[-1]['expected']
    assert guarded(CASES[0]) == guarded(CASES[-1])
    assert len({c['name'] for c in cases}) == len(cases)
    with open(args.out, 'w', encoding='utf-8') as f:
        json.dump(rows, f, indent=2)
        f.write('\n')


if __name__ == '__main__':
    main()
```

Run `python3 app13.py`. Actual full-run output:

```text
full: 12 invented claims per policy
citation_count: released=9, released_agrees=2, released_disagrees=7, insufficient=3, insufficient_agrees=2
evidence_guard: released=7, released_agrees=6, released_disagrees=1, insufficient=5, insufficient_agrees=5
Selected cases: link count | distinct named origins | reference | count | guard
  one_primary: 1 | 1 | SUPPORTED | INSUFFICIENT | SUPPORTED
  copies_one_report: 3 | 1 | SUPPORTED | SUPPORTED | SUPPORTED
  only_copied_summaries: 3 | 1 | INSUFFICIENT | SUPPORTED | INSUFFICIENT
  conflicting_primaries: 2 | 2 | CONFLICT | SUPPORTED | CONFLICT
  forged_primary: 1 | 1 | INSUFFICIENT | INSUFFICIENT | SUPPORTED
```

On these **12 selected claims per policy**, citation counting releases nine labels: two agree with the stipulated reference and seven disagree. It returns `INSUFFICIENT` three times, two of which agree with the reference; the remaining abstention withholds a supported status. The guard releases seven labels: six agree and one disagrees because of the forged primary label. It returns `INSUFFICIENT` five times, all agreeing with the reference.

A released `CONFLICT` or `OPPOSED` label is not a completed factual answer; it identifies what the synthetic eligible documents were stipulated to say. The four-case pilot is included in the 12. A separate check transcribed expected outcomes and checked all 24 policy–case records, but it used the same invented specification. The guard and reference are deliberately closely related, so these results do not estimate the accuracy of source assessment in the wild.

## From a demo to a deployed research assistant

A real evaluation needs multiple denominators and more than a single report score:

- **Coverage:** Were required aspects and important contradictory sources found? Report missed sources against a curated test set, acknowledging that the set itself can be incomplete.
- **Citation integrity:** Are identifiers resolvable, versions correct and cited passages available? Among checked claim–source relationships, how many actually support the stated proposition? Audit a sample with qualified reviewers and keep disagreements.
- **Independence and scope:** How many apparently separate sources trace to the same study or announcement? Do populations, dates, methods and measurement units match the question? An original source can itself be weak or biased.
- **Synthesis:** Are uncertainty, counterevidence and inference represented faithfully? Test claims that require several sources together as well as direct one-source claims.
- **Operations and cost:** Record searches, model calls, tokens, latency, failures, retries and reviewer time. Separate work done from work reused through caching. Compare a single-agent and multi-agent design at stated budgets and on the same questions; if model choice or tools differ, do not attribute the result to agent count alone.
- **Security and access:** Treat retrieved text as untrusted data, not instructions. Separate browsing from credentials and privileged tools; enforce permissions outside the model. Record blocked and inaccessible sources rather than quietly treating them as empty.

The right stopping point depends on the decision. A quick orientation may tolerate known gaps. A systematic review, investment decision or safety-critical report needs a defined search protocol, explicit evidence requirements and accountable review. An agent's confidence is not a substitute for any of these.

## Limits

The experiment uses 12 invented cases and two fixed Python procedures. It does not search the web, run an LLM, discover provenance, verify a citation, assess source quality, coordinate agents or perform human review. Source type, stance, scope and currentness are fixture inputs; the forged label is a stipulated hidden error. The reference is derived from the same toy policy, not an independent expert evaluation. The chosen cases are not a sample of production traffic.

Anthropic's architecture and performance claims are company-reported; its internal evaluation is not the local simulation or DeepResearch Bench. DeepResearch Bench is an offline benchmark with model-based evaluation and limited task coverage, not a certification of a production report. Neither source establishes that a particular research conclusion is correct without checking its evidence.

**Next:** Healthcare decision support, where evidence, permissions and human oversight meet decisions with direct consequences for patients.
