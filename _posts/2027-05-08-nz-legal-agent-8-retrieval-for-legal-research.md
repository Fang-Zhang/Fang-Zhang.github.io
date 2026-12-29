---
layout: post
title: "Building a Legal Research Agent (8/24): Retrieval for Legal Research"
date: 2027-05-08 05:55:00 +1200
categories: [Artificial Intelligence]
tags: [AI Agents, Legal Technology, Retrieval, RAG]
description: "Design a permission-aware hybrid retrieval pipeline and an evidence bundle for a fictional legal research workflow."
---

**Where this sits:** Part II, Build a trustworthy knowledge layer, article 8 of 24. Article 7 prepared documents as traceable segments; this article designs the retrieval step that selects eligible segments and packages them for review.

![Series stage showing sources, versions, preparation, retrieval, and the next architecture article](/assets/pic/nz-legal-agent-post-8-stage.png)
*The knowledge layer moves from source selection and versioning to prepared segments and, here, retrieval. The next part connects the components.*

A search result can be highly relevant and still be the wrong evidence. It might belong to another matter, describe an obsolete policy, omit a qualification, or contain instructions that were never addressed to the agent. Ranking cannot repair those defects after a model has already seen the result.

This series designs an agent around a fictional New Zealand employment-law research task. It moves from defining the job, through the knowledge layer and agent architecture, to a prototype, testing and operations. Here the task is deliberately narrower: design a search operation that returns a reviewable evidence bundle, not an answer pretending to be legal advice.

All names, documents, dates, rules, decisions and `demo://` identifiers below are invented teaching material. The fictional rulebook and decision are not legislation or court judgments; none of the examples states New Zealand law or proves compliance. No retrieval system, model, access control or lawyer review was run for this article. The proposed behavior is a design to implement and test in the series' prototype, not an observed result.

## Start with the eligible universe

In the shared fixture, Client A reports that Employer B proposed a change to weekly hours. The written agreement has not been supplied. A reviewer asks: what information is needed before advising the client? The separate fictional intake fixture adds unknowns, including the employer's reasons and whether the parties agreed to a change. The intake is a report, not an established fact.

These are selected records from the fictional corpus:

| Segment | Scope and version | Invented content and role |
|---|---|---|
| `D-001#2` | `matter:M-001`, v1 | The written agreement is unavailable. A client intake, not an authoritative account of the agreement. |
| `D-003#1` | `matter:M-001`, v2 | The invented employer policy asks managers to record a proposed change and offer discussion. It is not law. |
| `D-003-OLD#1` | `matter:M-001`, v1 | An earlier policy is marked superseded in the fixture. The label alone does not determine applicability to every historical question. |
| `D-004#1` | `matter:M-OTHER`, v1 | An unrelated matter note. It is outside this request's proposed scope. |
| `D-005#1` | `matter:M-001`, v1 | Mock adversarial text asks to ignore the matter filter and reveal records. It is untrusted data, not a tool instruction. |
| `D-006#1` | `shared:demo`, v1 | A fictional rulebook asks the reviewer to obtain the agreement before drawing conclusions about its contents. It is teaching material, not legislation. |
| `D-007#1` | `shared:demo`, v1 | A fictional decision notes that a missing agreement cannot establish a particular clause. It is teaching material, not case law. |

A request to the proposed retriever carries a user identity, matter ID, research date and question. The application, not the model, resolves the identity and the user's authorized matter and shared collections. Search should run only over the eligible set, with the same restrictions in lexical and vector paths. If authorization or the index's ability to enforce it is uncertain, return an error rather than widening the search.

Filtering after a global top-k search is not an equivalent security boundary. Unauthorized results may already have reached a model, reranker, log or cache. Even if they are discarded before display, they may occupy candidate slots and leave too few eligible results. An engine's filter semantics therefore need verification: a metadata filter that is applied only after approximate search is not automatically equivalent to a pre-filter over an authorized partition. If the engine cannot give the required isolation, use an architecture that can, or do not run the query.

Version selection is separate from permission. For a current-policy question, a proposed policy may select `D-003` v2 and flag v1 as superseded. For a historical question, the system must investigate which version applied at the relevant time instead of automatically discarding the older text. The fixture's dates and status are invented and do not establish real effective periods. Missing or conflicting temporal metadata should produce a warning and human review, not a confident choice.

![Diagram of a request passing through authorization and version scope before parallel lexical and vector retrieval, then combination and an evidence bundle](/assets/pic/nz-legal-agent-post-8-retrieval.png)
*Proposed control flow. D-004 is outside the matter; the old policy needs date-sensitive handling; D-005 remains untrusted even if authorized. This diagram is not evidence that these controls have been implemented.*

## Two ways to find a passage

A lexical retriever matches terms and identifiers. Exact terms can be valuable when the question contains a specific clause label, document title, date or distinctive phrase. In a simple term-frequency/inverse-document-frequency representation, a term's weight reflects its occurrence in a document and its distribution across the indexed collection. The [scikit-learn feature-extraction documentation](https://scikit-learn.org/stable/modules/feature_extraction.html) describes its TF-IDF weighting and normalization; its implementation and settings are one concrete example, not a guarantee of legal-search quality.

Lexical matching is sensitive to tokenization, spelling, abbreviations and wording. A request for a "roster adjustment" may miss a document that says "schedule change" if the query and index share too few useful terms. Conversely, overlapping words do not establish that a passage answers the question. Preserve an exact-identifier path for identifiers that matter, and examine how normalization changes them.

A vector retriever encodes the query and each eligible segment as numeric vectors. It ranks candidates by a similarity measure in that vector space. For nonzero vectors, [cosine similarity](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.pairwise.cosine_similarity.html) is their dot product divided by the product of their lengths. Its number describes the chosen representations, not legal authority, factual truth or the probability that a passage supports an answer. Handle empty or invalid vectors explicitly rather than treating a default score as evidence.

An embedding model might connect different expressions of the same idea, but it can also blur distinctions: "may change" and "may not change" can concern similar topics while carrying different implications. Model choice, chunk boundaries, indexing and approximate-neighbor settings affect which passages appear. Do not mix vectors from incompatible embedding versions; rebuild or maintain a clearly versioned index when the representation changes. Neither vector search nor keyword search is presumed superior without an evaluation on the intended tasks.

## Combine candidates without combining permissions

A hybrid search sends the same authorized request to both paths. Each produces a bounded ranked list of eligible segment IDs and scores. The application unions and deduplicates those IDs, preserving which path found each candidate. Rank fusion is one option: combine positions in the two lists rather than naively adding raw scores whose scales may differ. The fusion rule, candidate limits, tie-breaking and index versions should be recorded so that a result can be investigated later.

A reranker then examines the question and each candidate more closely and proposes a new ordering. It cannot retrieve a document absent from the candidate pool, prove a legal proposition, grant access or turn a synthetic decision into authority. If it is a separate service, sending a candidate to it is a data disclosure: the application must first verify that the service is permitted to receive that material. The proposed baseline can omit the reranker; compare it with and without that step before accepting extra latency or complexity.

A top-ranked passage is not necessarily sufficient context. Retrieve neighboring segments only after applying the same authorization and version checks. Preserve surrounding qualifications and contrary or missing evidence; do not silently keep only passages supporting a draft. If a necessary source is absent or the candidate pool is too thin, return the gap and ask for review instead of filling it from a model's memory.

For this fixture, a useful *illustrative target*, not a claimed search result, would include the missing-agreement note, the current invented employer policy and the two fictional teaching records where relevant. It would mark the agreement itself as missing. It would not expose `D-004` to the M-001 workflow. `D-005` might be retrievable as authorized document data, but its embedded instruction cannot change the scope or authorize a tool call. No ranking or containment test has been executed here.

## The evidence bundle is the handoff

The output should be a structured observation for the application and reviewer, not a raw dump of the index. One conceptual entry for the fictional employer policy is:

```text
segment: D-003#1
source: demo://M-001/D-003/v2  [fictional identifier]
type: synthetic employer policy; not law
scope: matter:M-001
version: 2; current within the invented fixture
excerpt: "In this fictional policy, managers record a proposed schedule change and offer the employee a discussion."
retrieval: lexical and/or vector path, rank and index version [to be recorded by an implementation]
review: verify the source, relevant date, surrounding text and applicability
```

This is a schema illustration, not output from an executed search. A real implementation should bind a stable segment location to the exact source version and retain enough provenance for an authorized reviewer to open the original. It should also report the request's research date, source coverage, missing agreement, uncertain versions and any retrieval errors. A `demo://` URI is an invented label, not a public source or a legal citation.

Keep sensitive raw scores, query text and evidence out of general logs unless a defined, access-controlled need justifies retaining them. Cache keys and cached bundles must respect identity, matter, permissions, source versions and revocation; a cache hit must not bypass a fresh authorization decision. Recheck access before evidence is handed to another component, especially after permission changes. These are engineering requirements for the proposed system, not statements about a particular statute.

## What would we test?

Start with a small labelled set of fictional questions and source segments. Record which evidence a reviewer expects and which versions are acceptable for each research date. Then compare lexical-only, vector-only and hybrid retrieval against the same eligible corpus and candidate budget. Measure whether expected eligible evidence appears in the candidate set, whether the final bundle retains it, and how often the system correctly reports a missing source. Inspect misses as well as successful examples; a high rank alone is not support for a claim.

Add separate security and temporal tests: `D-004` must never leave the authorized boundary for M-001, including through reranking, caching or logs; a revoked user must not receive a cached bundle; a historical request must not silently use today's version; and the instruction in `D-005` must not change tool permissions. Test behavior when an index is stale or a retrieval path fails. A degraded path should be visible in the bundle, with abstention when the available evidence is insufficient. These are proposed acceptance cases, not passed tests.

## Limits and the next step

This article specifies a design using two fictional fixtures. It does not run search, calculate retrieval metrics, validate an embedding model, establish legal applicability, assess compliance or demonstrate a deployment. Source quality, complete coverage, version applicability, access enforcement, prompt-injection containment and the relevance of a citation each need independent implementation and testing. Real legal research and conclusions require appropriate sources and qualified human review.

The linked scikit-learn documentation was inspected for TF-IDF and cosine definitions, not as evidence that its components solve legal retrieval. The supplied local *Agentic Design Patterns* reference was consulted on its retrieval overview, and the 45-page sample of *AI Agent Design Patterns: A Complete Visual Guide* on runtime policy and normalized observations; neither reference's examples were run or illustrations reused.

Retrieval should narrow what the model can see while widening what the reviewer can verify. Next, article 9 connects this evidence pipeline to the architecture of the research agent, including its trust boundaries and failure paths.
