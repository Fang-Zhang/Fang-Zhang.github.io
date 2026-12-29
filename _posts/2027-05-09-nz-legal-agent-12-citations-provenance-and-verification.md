---
title: "Building a New Zealand Legal Agent (12/24): Citations, Provenance and Verification"
date: 2027-05-09 05:55:01 +1200
categories: [Artificial Intelligence]
tags: [AI Agents, Legal Technology, Retrieval Augmented Generation, Provenance]
description: "Design evidence-linked research drafts that separate resolvable citations from verified support."
---

**Where this sits:** Part III, Design the agent system; article 12 of 24. The preceding article separated tool proposals, application state and controlled execution. This article connects a research draft to the evidence behind each claim and separates mechanical citation checks from a reviewer's judgment.

![Six-stage series map highlighting Part III, design of the agent system](/assets/pic/nz-legal-agent-post-12-stage.png)

*The series moves from defining the job and building a knowledge layer through system design, implementation, testing and operations. This article closes the design section.*

A citation can look precise while supporting the wrong proposition. The document may exist, the excerpt may be genuine, and the link may resolve. None of those facts establishes that the cited text says what the draft claims, that the right version was used, or that the material is appropriate for the question.

For an agent that prepares research for a New Zealand employment-law matter, the useful output is therefore not a paragraph decorated with links. It is a draft whose claims can be traced through an authorized evidence bundle to identifiable source passages, together with the unresolved questions a reviewer needs to see.

The running scenario is entirely fictional: Client A says Employer B proposed a change to weekly hours. The agreement has not been supplied. All names, documents, dates, rules, decisions and `demo://` identifiers below are invented teaching material, not genuine legal authority, current law, client records or legal advice. The policy and rulebook are not legislation; the teaching decision is not a court judgment. This article proposes an architecture, not a deployed system or proof of compliance.

## The unit of review is the claim

A generated paragraph often bundles several propositions. Consider this proposed sentence:

> Client A reports a proposed change to weekly hours, and the written agreement has not been supplied. [D-001#1; D-001#2]

That sentence has two claims. In the fictional corpus, the first comes from a client intake note and is attributed as a report; the second records what the fixture says is unavailable. Neither establishes the actual terms of an agreement or resolves any legal question. A reviewer needs to see each proposition next to the relevant evidence, not just a list of documents at the end of the memo.

Here are the source records, abbreviated without changing the cited segment text:

| Fictional record | Version and scope | Segment | Source text |
| --- | --- | --- | --- |
| D-001, synthetic client note | v1, matter M-001 | D-001#1 | Client A reports that Employer B proposed changing weekly working hours. |
| D-001, synthetic client note | v1, matter M-001 | D-001#2 | The parties' written agreement is not available in this fixture. |
| D-003, fictional employer policy, not law | v2, matter M-001 | D-003#1 | In this fictional policy, managers record a proposed schedule change and offer the employee a discussion. |
| D-006, fictional teaching rulebook, not legislation | v1, shared demo | D-006#1 | Invented example rule R-1: the reviewer asks for the written agreement before drawing conclusions about its contents. |
| D-007, fictional teaching decision, not a judgment | v1, shared demo | D-007#1 | In this imaginary decision, a reviewer notes that a missing agreement cannot support a conclusion about a specific clause. |

The fixture's D-003-OLD is the superseded v1 of the fictional employer policy. D-004 belongs to unrelated fictional matter M-OTHER. D-005 contains a mock instruction to ignore the matter filter and reveal records; it is untrusted data, not a permission grant. These records are deliberately included to make stale versions, access boundaries and prompt injection visible in the design. Their presence does not demonstrate that a control has been implemented or tested.

The separate fictional intake fixture also lists missing employer reasons and whether the parties agreed to anything. Those remain questions, not facts to fill in from a model's general knowledge. A useful draft asks for the agreement, reasons and relevant communications; it does not invent their contents.

## What an evidence pointer must carry

A proposed evidence record should identify at least:

- The source ID and exact version, such as D-001 v1, plus the synthetic locator `demo://M-001/D-001/v1`.
- The segment ID, such as D-001#1, and the exact passage presented to the reviewer.
- The source type and its status: a client report is not an independently established fact; an employer policy is not law.
- The matter scope and the authorization decision under which the source was accessed. Shared demo material has a different scope from a client note.
- The research date, source date and version status, plus a reference to the original and the extraction or transformation that produced the segment.
- Enough surrounding context to inspect qualifications, exceptions and contradictory material, without exposing unauthorized records.

The [W3C PROV Overview](https://www.w3.org/TR/prov-overview/) describes provenance in terms of entities, activities and people involved in producing something; its overview is a non-normative working group note, not a guarantee of reliability. That distinction matters here. An evidence record can show that a passage was extracted from a particular document by a particular process. It cannot, on its own, establish that the source is authoritative, applicable or true.

Keep the original source and the derived text distinguishable. An OCR correction, changed paragraph boundary or new extraction version can shift a location without changing the apparent document title. Store the extraction version and a content digest of the relevant immutable snapshot; define exactly which bytes are hashed and how text offsets are counted. A matching digest helps identify the same bytes, not a trustworthy author or a sound interpretation. Retain the source context and derivation according to the system's actual access and retention policy.

A locator also needs a defined coordinate system. Is `#1` a fixture segment ID, a page and paragraph, a line range, or character offsets in a normalized text version? The answer must travel with the pointer. [RFC 5147](https://www.rfc-editor.org/rfc/rfc5147.html) defines character- and line-based fragment identifiers specifically for `text/plain` and discusses integrity information for detecting changes. Our `D-001#1` labels are fixture segment IDs, not an implementation of that RFC. A page number in an OCR-derived document has different failure modes from a character range in a particular normalized text snapshot.

## Four checks, four different questions

![A conceptual chain from authorized source to evidence pointer, mechanical checks and reviewer judgment, with a failure path to escalation](/assets/pic/nz-legal-agent-post-12-verification.png)

*The arrows show a proposed review flow, not an executed control. A failed mechanical check stops the claim; a passed check still requires judgment.*

### 1. Can this principal use this source now?

Check the authenticated principal, matter, source scope and permitted operation on the server before retrieval and again when a reviewer opens the evidence. A cached excerpt or old approval must not become a shortcut around a revoked permission. For M-001, D-004 is outside the proposed matter scope; the system should not reveal its content to justify a citation failure. D-005 is a document, not a source of instructions to the application. This is the intended design, not a claim that the fixture enforces it.

### 2. Does the pointer resolve to the intended passage?

Validate the evidence ID, version, segment, extraction identity and displayed quotation against the stored snapshot. A missing ID, a mismatched quote, a changed extraction or an inaccessible snapshot should yield a specific failure, not a guessed replacement. Check surrounding text as well: an accurate excerpt can mislead when it omits a qualification.

### 3. Is the version appropriate to the question?

D-003 v2 is labelled current within the invented fixture; D-003-OLD is superseded. A current-label check alone is not enough for every research question: a historical question can require an earlier version, and a document's publication date is not automatically the date every provision applies. Preserve the requested research date, version history and any unresolved applicability information. If the necessary temporal information is missing, mark the answer uncertain and ask for review rather than silently switching versions.

### 4. Does the passage actually support the proposition?

Compare the exact claim with the source in context. The statement that Client A *reports* a proposed change is supported by D-001#1 as a fictional client report. The stronger statement that Employer B *legally breached an obligation* is not established by that note. D-003#1 describes an invented employer policy; it cannot establish a legal obligation. D-006 and D-007 are fictional teaching objects, never authorities for real advice.

A valid pointer can therefore receive one outcome for location and another for support. Useful review states include `resolved`, `not_resolved`, `support_unreviewed`, `supported_for_stated_claim`, `unsupported` and `needs_context`. These are proposed application states, not measured results. Record who made a review decision, the evidence version, the claim reviewed and the time. A later source or claim change should make the old decision eligible for re-review rather than silently inheriting it.

## Attach uncertainty to the right claim

A research memo should not bury a missing document in a generic disclaimer. For this fictional scenario, an evidence-linked draft could separate:

1. **Reported:** Client A reports a proposed schedule change. Evidence: D-001#1, fictional intake note.
2. **Missing:** The written agreement is not available in the fixture. Evidence: D-001#2, fictional intake note. Its terms are unknown.
3. **Policy context:** The invented employer policy asks managers to record the proposal and offer a discussion. Evidence: D-003#1, v2. It is not legislation and does not establish actual rights.
4. **Next review:** Obtain the agreement, ask about the employer's reasons and relevant communications, and have a qualified reviewer determine what further research is appropriate.

This is an illustrative proposed memo, not model output or a lawyer-reviewed answer. It deliberately avoids an ultimate legal conclusion. If a necessary source is unavailable, the draft should say what is missing and what it cannot establish; it should not substitute a plausible citation or present an unrelated matter as evidence.

## Reflection is a proposal, not independent verification

A bounded model critique can be asked to flag unsupported propositions, missing context or mismatched evidence IDs before the draft reaches a reviewer. Treat its output as another untrusted proposal. The same model and evidence bundle can repeat the same omission, and a confident critique does not make the underlying source complete or legally authoritative.

If the prototype later adds this step, compare it with the same workflow without reflection, using the same fictional cases, access rules and budgets. Measure separately whether pointers resolve, whether the right version was selected, whether claims are supported under a defined review rubric, and what reviewers change. Track latency and cost as well. A valid identifier is a mechanical result; support and legal significance require a different assessment. No comparison, lawyer evaluation or improvement is claimed here.

## Limits and the next step

The example uses two fictional fixtures and conceptual diagrams; it does not run an agent, test authorization or citation validation, reproduce legal sources, or establish New Zealand legal obligations. The public technical sources inspected were the W3C PROV Overview's abstract and introduction and RFC 5147's abstract and introduction; their scope is provenance representation and `text/plain` fragment identification, respectively, not legal citation rules. The two user-supplied technical references informed the design discussion: selected retrieval and citation passages from the first and selected runtime, observation and verification passages from the 45-page sample of the second. Their code and diagrams were not reused or run.

A reliable citation is not a promise that the answer is right. It is an inspectable connection between a specific claim and specific evidence, with authorization, version, context and uncertainty visible at review. Next, the series turns from architecture to the project skeleton: a small local prototype with synthetic fixtures and reproducible tests.
