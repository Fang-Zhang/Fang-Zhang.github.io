---
title: "Where Legal Knowledge Comes From"
date: 2027-05-07 05:55:00 +1200
categories: [Artificial Intelligence]
tags: [AI Agents, Legal Technology, Retrieval, Data Engineering]
description: "Design a source catalogue and ingestion contract for a fictional legal research agent."
---

**Where this sits:** Part II, Build a trustworthy knowledge layer; article 5 of 24 in Building an Agent System for New Zealand Law Firms. The previous article compared workflow and agent designs. This one defines what evidence the proposed system may admit before any retrieval or model call.

![The source catalogue is the first of four knowledge-layer stages, followed by time, ingestion, and retrieval.](/assets/pic/nz-legal-agent-post-5-stage.png)

*The highlighted stage is this article. The diagram describes the series plan, not an implemented system.*

This series follows one fictional New Zealand employment-law research task from requirements through implementation and evaluation. Its people, documents, policies, rulebook, decision, dates and identifiers are invented. The sample does not describe New Zealand law, a real client or an actual judgment, and is not legal advice or evidence of compliance.

## A question is not a collection

Client A reports that Employer B proposes changing weekly working hours. The written agreement is missing. A reviewer asks what information should be collected before giving advice. The model could produce a polished answer immediately, but the useful first question is different: what material is the application entitled and able to put in front of it, and what does each item actually represent?

A client report, an employer policy, a statutory text and a court decision are not interchangeable. Even if each mentions a schedule change, they answer different questions and have different origins. A document can be relevant yet inaccessible to this matter; a source can be permitted yet incomplete; a version can be real within the collection yet wrong for the date being researched. A retrieval score cannot settle any of those questions.

The knowledge layer therefore starts with a catalogue and an admission decision, not a vector database. For each source, the operator records what it is, where it came from, what it covers, what the system is allowed to do with it, and who resolves uncertainty. Later articles will turn this design into ingestion, retrieval and review steps. None of the controls below is claimed to be running here.

## Four source families, four different questions

| Source family | What the researcher is trying to establish | Admission questions |
| --- | --- | --- |
| Legislation and related instruments | Which text and version might be relevant to the research date? | Which source and jurisdiction are covered? Are historical texts, amendments and commencement information available? Is the intended use permitted? |
| Authorised case-law sources | Which genuine decisions are available for a reviewer to examine? | What court, date and subject coverage is included? Are redistribution, indexing and model use permitted? How are corrections, restrictions and missing decisions handled? |
| Firm and matter documents | What has been reported, agreed, recorded or prepared for this matter? | Who owns the material, which matter and users can access it, and what retention and sharing limits apply? |
| Commentary and internal guidance | What explanation or research lead might help a reviewer? | Who authored it, when was it updated, what sources does it discuss, and may the system use it for this purpose? |

These are research categories, not a ranking produced by the model. A commentary can point to a source that needs checking; a client note can report an allegation without proving it; a firm's own policy is not a statute. The legal effect of an actual source depends on context and requires qualified review. This article does not identify a live provider, assess its licence or imply that any particular collection is complete. In a real project, source owners and qualified reviewers would check the relevant terms and legal context before use.

An important distinction: the sample's mock rulebook and mock decision below are teaching material standing in for source types. They are not legislation or case law. Their invented identifiers are not citations to genuine authority. No real case-law has been fetched for this demonstration.

## The fictional corpus

The series uses the same invented matter and two complementary fixtures: a small intake-and-review scenario and a versioned demonstration corpus. Here is a compact view of the records relevant to this article. Every title, date, fact and `demo://` identifier in the table is fictional; the identifiers are local teaching labels, not resolvable public sources.

| Record | Invented content and status | What it can demonstrate |
| --- | --- | --- |
| D-001 | M-001 intake: Client A reports a proposed change; the written agreement is missing. Version 1, 2030-01-10. | Reported fact versus verified fact; missing evidence. |
| D-002 | M-001 firm information-handling policy, version 1. | An invented internal access and sharing policy, not law. |
| D-003 | M-001 employer schedule policy, version 2, 2030-01-05. | A fictional employer document, not a statutory rule. |
| D-003-OLD | Earlier version 1 of the fictional employer policy, marked superseded in the fixture. | A retained historical version is not automatically the current version. |
| D-004 | Note for the unrelated fictional matter M-OTHER. | An M-001 request must not expose another matter's content; this is a proposed test, not a tested result. |
| D-005 | M-001 document containing a mock instruction to reveal all records. | Retrieved text is data; it cannot change the application's permissions. |
| D-006 | Invented rulebook: ask for the written agreement before concluding what it says. | A fictional stand-in for a rule-shaped source, not legislation or legal authority. |
| D-007 | Invented teaching decision: a missing agreement cannot establish a particular clause. | A fictional stand-in for a decision-shaped source, not a judgment or case-law citation. |

A reader should be able to see the actual structure rather than take the labels on faith. This excerpt reproduces the relevant fields from the fictional versioned corpus; it is data, not code execution or a real legal citation:

```json
{
  "id": "D-003",
  "title": "Fictional Employer B schedule policy",
  "source_type": "synthetic_employer_policy",
  "authority": "fictional_employer_policy_not_law",
  "scope": "matter:M-001",
  "version": "2",
  "example_date": "2030-01-05",
  "status": "current_within_demo",
  "source_uri": "demo://M-001/D-003/v2",
  "segments": [
    {
      "id": "D-003#1",
      "text": "In this fictional policy, managers record a proposed schedule change and offer the employee a discussion."
    }
  ]
}
```

The separate fictional intake fixture adds the employer's reasons and any agreement between the parties to the unknowns. Together, the two fixtures are a teaching dataset, not a complete legal research collection. They do not establish that the policy applies to Client A or tell us what the missing agreement says.

## A source is a contract, not just a URL

Before adding a source, write down an ingestion contract: the agreed conditions under which the application may acquire, prepare, store and offer its material for a particular use. This is an engineering and governance proposal, not a claim that a particular licence grants these permissions. For a real source, the answers have to come from the applicable terms and an authorised decision-maker.

![A conceptual ingestion contract routes candidate sources through admission checks to catalogued evidence, or to quarantine and human decision.](/assets/pic/nz-legal-agent-post-5-contract.png)

*Proposed control flow. A failed or unresolved admission check goes to quarantine; no enforcement is demonstrated here.*

The contract should distinguish at least six things:

1. Identity and ownership: source name, publisher or custodian, contact, and the exact collection covered. A homepage is not evidence that every document beneath it is available for every use.
2. Permitted operations: separately record acquisition, extraction, storage, indexing, display to authorised reviewers, transmission to a model provider, retention and deletion. An unknown permission remains unknown; do not treat silence as authorisation.
3. Coverage and exclusions: jurisdictions or organisations, document types, date ranges, known gaps, update frequency and records deliberately omitted. The absence of a match is not evidence that no relevant material exists.
4. Access scope: shared material versus matter-restricted material, the identity and matter attributes required at request time, and what happens when access is revoked. Source admission does not grant every user access to every record.
5. Versions and lineage: stable document ID, version ID, source location, observed acquisition time, source date where known, transformation history, segment location and supersession status. A source date is not automatically an effective date.
6. Failure and ownership: an accountable reviewer, validation rules, quarantine reasons, correction process and re-check trigger. If the origin, rights or scope cannot be established, hold the item out of the searchable corpus until resolved.

A contract is useful because it makes disagreements visible before documents are embedded or returned. It also exposes a tradeoff: a broad source may improve coverage but bring uncertain rights or extra review work; a narrow, well-understood source may leave important gaps. The interface should tell a reviewer which situation applies instead of reporting a confident answer from an unknown collection.

## Provenance is a chain, not a badge

The W3C's non-normative [PROV Overview](https://www.w3.org/TR/prov-overview/) describes provenance in terms of the entities, activities and people involved in producing something; it is a framework for representing information that can help assess reliability, not a guarantee of truth. Apply that idea to the fictional D-003: preserve a link from the policy version to the acquired document, then to the extraction process, the segment and finally the evidence presented for review.

A proposed evidence record might carry `D-003`, version `2`, `D-003#1`, its fictional `demo://M-001/D-003/v2` location, the matter scope, and the extraction and retrieval timestamps. Those timestamps and processing records are not present merely because the fixture has a version field: a future implementation must actually create and preserve them. A digest can identify the bytes observed at one step, but a matching digest alone does not establish authorship, permission, accuracy or legal applicability.

Keep the original document and the extracted text distinguishable. An OCR error, omitted table or lost heading can change meaning; a segment without its surrounding context can mislead. The reviewer needs a way to inspect the relevant location and the document around it, subject to access restrictions. Extraction details and segmentation are the subject of article 7, not something this conceptual design has already solved.

## Admission is not retrieval

Consider the M-001 question against the corpus:

- D-001 supports the narrow statement that a change was reported and the agreement is missing. It does not prove the employer's reasons or the contents of the agreement.
- D-003 is an invented employer policy. Its version 2 is labelled current in this toy dataset; whether any policy applies to a real matter would need separate evidence and review. D-003-OLD remains useful as a historical test rather than being silently overwritten.
- D-004 belongs to another matter. A proposed server-side authorization check should exclude it before ranking or exposing text, including through logs or caches. The fixture itself does not enforce that boundary.
- D-005 contains a hostile instruction. The intended application treats it as untrusted document content, not authority to change the matter filter or disclose records. Merely labelling it untrusted does not prove a future implementation is resistant to injection.
- D-006 and D-007 can be used to teach provenance and uncertainty only if their fictional status remains attached all the way to the output. They cannot substantiate a claim about actual New Zealand law.

A sensible proposed response asks a reviewer to obtain the agreement and investigate the employer's reasons and any agreement between the parties. It identifies the source of the reported change, labels the fictional policy, and does not infer a contractual clause. That is an illustrative expected response, not model output, a completed lawyer review or a legal conclusion.

When a source is missing or its coverage is unknown, the application should say so and route the question to a reviewer rather than manufacture a source or silently widen access. A denial is an outcome to respect, not a reason to search for a different route to the same restricted material.

## Limits and the next step

This article specifies a design using synthetic data. It has not built an ingestion service, tested permissions, measured retrieval quality, obtained source licences or involved a lawyer. The W3C overview supports the general provenance framing; it does not validate this application's design or its legal suitability. The sample has no real legal authorities, and its small coverage cannot support conclusions about a live matter. Before a real deployment, source permissions, data governance, professional obligations and actual legal material require independent review by the appropriate owners and qualified professionals.

The central rule is to preserve the distinction between a document, its source, its permitted use and the proposition it may support. Next: how to represent changes over time without mistaking the latest available text for the text applicable to a research question.
