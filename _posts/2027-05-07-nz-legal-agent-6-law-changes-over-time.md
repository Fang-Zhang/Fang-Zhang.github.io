---
title: "Building a Legal Research Agent (6/24): Law Changes Over Time"
date: 2027-05-07 05:55:01 +1200
categories: [Artificial Intelligence]
tags: [AI Agents, Legal Technology, Retrieval Augmented Generation, Data Engineering]
description: "Design a version-aware evidence layer for a fictional legal research agent, with event dates, source history, transitional questions and explicit uncertainty."
---

**Where this sits:** Part II, Build a trustworthy knowledge layer; article 6 of 24. The preceding article catalogued possible sources and their provenance. This article asks which version of a source belongs in an evidence bundle for a particular event, and what the system should do when the answer is unclear.

![The knowledge-layer stage, with version-aware time handling highlighted between sources and ingestion](/assets/pic/nz-legal-agent-post-6-stage.png)

*The highlighted stage is a design for the fictional teaching system, not an implemented legal service.*

This series builds toward a supervised research-agent prototype for a fictional New Zealand employment-law question. It moves from the task and knowledge layer through architecture, implementation, evaluation and operations. Its records and results are instructional, not legal advice.

## A document has more than one clock

Client A reports that Employer B proposed a change to weekly hours. The parties' agreement is missing. In the example corpus, the employer has two invented versions of a schedule policy: D-003-OLD and D-003. The old version asks managers to record a proposed change; the newer one also asks them to offer a discussion. Neither is legislation, and neither establishes anyone's actual rights.

Suppose a reviewer asks about an event on 4 January 2030 while researching on 10 January. The fictional newer policy carries the example date 5 January. Returning it simply because it is the latest document would skip the real question: was that version applicable to the event being researched?

The fixture's dates are example metadata, not an independently established history of when the policies took effect. To teach version selection, this article adds an explicit, invented assumption: version 1 applies from 5 January 2029 up to, but not including, 5 January 2030; version 2 starts on 5 January 2030. The dates, policy and event are fictional. Even under that assumption, a policy's applicability to a particular person or proposal may need additional facts and human review.

![Event date, research date and transition facts converge on an evidence decision or human review](/assets/pic/nz-legal-agent-post-6-time.png)

*The event date selects a candidate; the research date describes the available record; transitional facts can change what must be reviewed. This is a proposed design, not an observed system run.*

Three questions must stay separate:

1. **Event time:** When did the relevant proposal, agreement or other event occur? A matter can contain several events, each with a different relevant date.
2. **Effective time:** During which interval does a particular provision or policy version purport to apply? This is not necessarily the same as when a document was signed, published or collected.
3. **Knowledge time:** When did the source or index record a version or correction? This lets a reviewer distinguish the evidence available during an earlier research session from information learned later.

A research date is a point in the third question, not a substitute for the event date. A system asked to reproduce an earlier research session should also record the index snapshot or ingestion cutoff. A current research session about an old event can use a later correction to find the better-supported historical version, while making clear that the correction was learned later.

## A small, labelled corpus

The shared demo corpus contains the following actual fixture records. Every title, organisation, excerpt, date and `demo://` identifier is fictional. These are not legislation, court cases, legal authority, current law, client records or proof of compliance.

| Record | Fictional source and version | Fixture date | What it contributes |
| --- | --- | --- | --- |
| D-001 | Client intake, v1, `demo://M-001/D-001/v1` | 2030-01-10 | A reported proposed change and a missing written agreement; not independently verified facts. |
| D-003-OLD | Employer policy, v1, `demo://M-001/D-003/v1` | 2029-01-05 | The older example says to record the proposal. The corpus marks it superseded. |
| D-003 | Employer policy, v2, `demo://M-001/D-003/v2` | 2030-01-05 | The newer example adds an opportunity to discuss the proposal. |
| D-006 | Example rulebook, v1, `demo://shared/D-006/v1` | 2030-01-01 | Invented rule R-1 asks the reviewer to obtain the agreement before drawing conclusions about its contents. It is not legislation. |
| D-007 | Teaching decision, v1, `demo://shared/D-007/v1` | 2030-01-03 | An imaginary reviewer notes the missing agreement; it is not a judgment or case law. |

The corpus also contains D-004, a record for another matter, and D-005, a document with a mock instruction to reveal records. They are negative examples: the intended design would exclude the unrelated matter and treat D-005 as untrusted data, not an instruction. These are requirements to test later, not evidence that access controls or injection defences have run.

The intake record is dated 10 January; it does not itself establish that the proposal happened on 4 January. That event date is an additional hypothetical for this article. The agreement remains missing regardless of which example policy version is selected.

## Model versions at the smallest useful unit

A whole-document version is useful for archiving, but an amendment may affect only one provision, while another provision starts on a different date. A single `current: true` flag for the entire document cannot express that distinction. In a real source, determining what commenced and when may itself require substantial legal work; this article does not assert a rule for any actual enactment.

For the proposed teaching design, a version record should carry at least:

- A stable document ID and a provision or segment ID, plus the exact version ID and text location.
- The source type and an explicit authority label: for example, fictional employer policy, not law.
- Effective start and end dates, with the interval convention stated. Here we use `[start, end)`: the start is included and the end is excluded. An unknown end is not automatically an unlimited end; store its status separately.
- The time the source was published or otherwise made available, and the time this system recorded it. If either is unknown, record that fact rather than filling it in.
- A source identifier, collection method, version lineage, and the evidence or reviewer decision supporting each date. A `demo://` address is only a fixture identifier, not a real legal citation.
- Scope and permissions, including the matter where appropriate; temporal relevance never grants access.

For a date-only illustration, the assumed version intervals look like this:

| Fictional policy | Assumed effective interval | Candidate for event on 2030-01-04? | Candidate on 2030-01-05? |
| --- | --- | --- | --- |
| D-003-OLD / v1 | [2029-01-05, 2030-01-05) | Yes | No |
| D-003 / v2 | [2030-01-05, open end) | No | Yes |

In this table, the open end is an explicit assumption for the exercise, not a conclusion that no later version exists. A `Yes` means only that the hypothetical date falls inside the assumed interval. It does not settle scope, transitional treatment or legal effect. The date comparisons are worked examples of the stated assumptions, not test results.

At ingestion, validate the date format, end-after-start, version lineage and interval overlaps for the same provision and scope. Missing or conflicting metadata should produce a review item, not an invented date. There can be legitimate overlapping texts for different scopes or special conditions; an overlap is a reason to investigate, not proof that one record is wrong.

## Transitional rules are not a date filter

Now extend the imaginary teaching rulebook with a fictional transition: a new instruction applies from 5 January, except that a proposal made before that date stays under the earlier instruction if the agreement was signed before 1 January. This invented condition is not a description of New Zealand law or of the existing D-006 record.

The current example lacks the agreement and its signing date. A filter can find the old and new texts, but it cannot decide which branch of that invented condition applies without the missing fact. The safe research output is a question for the reviewer, the relevant versions and the unresolved condition. If the event date itself is unknown, retrieve bounded candidate versions and request that date rather than silently using today's version.

Real transitional provisions may refer to other dates, defined groups, exceptions or later changes, and their interpretation is not a database comparison. A qualified reviewer must examine the actual permitted sources and the particular facts before relying on any real-world conclusion.

## What the retrieval contract should return

For an approved matter and a particular research question, a proposed retrieval request includes the event date or date range, the research cutoff, the scope and the requested source types. The application, not the model or retrieved document, enforces permissions before ranking candidates. It should preserve the boundary between an event date supplied by a user, an effective date supported by a source, and a model's unverified suggestion.

The evidence bundle should include the exact text segment, source and version IDs, effective interval and its support, knowledge or snapshot time, and any uncertainty or conflict. For a known historical event it should not silently replace an older candidate with the newest text. For an unknown event date, missing commencement evidence, ambiguous transition or inconsistent history, it should return the relevant candidates and a review-required status, not a definitive answer. A reviewer can then inspect the source and decide what additional facts or professional analysis are needed.

A correction illustrates why both clocks matter. Imagine the index records version 2 on 6 January, then on 12 January receives a corrected source showing a different effective date. A reconstruction of what the system knew on 10 January should preserve the earlier record and note its limitations. A new review on 12 January should expose the correction as well as the earlier record. Neither snapshot alone proves that either date is legally correct.

Use a consistent date representation and validate the inputs before comparing them. For example, [SQLite's date and time documentation](https://www.sqlite.org/lang_datefunc.html) describes its supported time-value formats and notes that SQLite has no dedicated date/time datatype. Choosing storage formats and comparison rules is an application decision; a database date function does not establish a legal effective date or interpret a transition.

## Limits and the next step

This article specifies an educational design; it does not execute a version selector, retrieval system, model or access-control test. The corpus and every extra date, transition and identifier are invented. The SQLite documentation was consulted for date representation, not for legal interpretation. No real legislation, judgment, legal advice, production deployment or lawyer validation is represented. Version metadata can be incomplete, disputed or wrong, and professional review remains necessary for actual legal work.

The design principle is to retrieve the right evidence for the right question, including what was known and what remains uncertain, rather than treating the latest text as universally applicable. Next, the series turns to ingestion: extracting and segmenting documents while preserving their version, source lineage and access scope.
