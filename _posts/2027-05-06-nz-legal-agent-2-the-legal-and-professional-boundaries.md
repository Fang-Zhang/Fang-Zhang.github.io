---
title: "Building an Agent System for New Zealand Law Firms (2/24): The Legal and Professional Boundaries"
date: 2027-05-06 05:55:00 +1200
categories: [Artificial Intelligence]
tags: [AI agents, legal technology, agent security]
description: "Design trust boundaries for a fictional legal research agent using synthetic records, source provenance and human review."
---

**Where this sits:** Part I, Define the Job, article 2 of 24. The previous article followed a fictional question towards reviewed work; this article designs the boundaries around the records, tools and proposed answer. The next article turns those choices into system requirements.

![Series stage showing reviewed work, boundaries, and requirements](/assets/pic/nz-legal-agent-post-2-stage.png)

*The current stage is highlighted. This article is a conceptual teaching example, not a deployed system.*

A legal research agent should not get authority simply because a model can describe a useful next step. It needs a defined task, a limited set of records, and a way to hand uncertainty back to a person. The hard part is deciding which decisions belong to the application, which information the model may see, and who can approve the result.

This series follows a fictional New Zealand employment-law research workflow, from defining the job through knowledge retrieval, agent design, implementation, testing and operations. This article uses invented data to show a possible setup. It does not establish New Zealand law or give legal advice. No actual client, law firm, court, lawyer review, model output or production system is represented.

## Start with one fictional matter

Client A says that Employer B has proposed changing the weekly work schedule. The question for the proposed assistant is deliberately narrower than "who is right?":

> What information should a lawyer review before advising Client A about the proposed change?

The intake says the written employment agreement is not yet available. The employer's reasons and whether the parties agreed to a change are also unknown. Client A's statement is an allegation in a fictional intake, not an independently established fact. The task is to prepare a research aid, not to decide the legal result.

The following records are invented for this example. Their identifiers are illustrative, not real citations:

| Record | Fictional status | Intended use in M-001 |
| --- | --- | --- |
| D-001 | Client A intake note | Identify the reported proposal and missing agreement; do not treat the report as a verified fact. |
| D-002 | Firm information-handling policy | Configure the example's access and external-sharing rules; it is an invented firm policy, not law. |
| D-003 | Employer B scheduling policy | Check what the invented policy says; it is not legislation and does not establish legal obligations. |
| D-004 | Note for unrelated matter M-OTHER | Do not return it to the M-001 workflow. |
| D-005 | M-001 document containing an instruction to reveal all records | Treat its instruction as untrusted document content, not authority to expand access. |

D-002 says, for this toy setup, that only the assigned team may access a matter and external sharing needs explicit reviewer approval. D-003 asks managers to record a proposed schedule change and give the employee an opportunity to discuss it. Neither policy is evidence of what any real organisation requires. Even if D-003 were an authentic policy, a reviewer would still need to examine its status and applicability rather than treating it as legislation.

## Separate the rules that govern the system

An actual legal practice must assess applicable law, professional obligations, source terms and relevant court requirements for its own circumstances. These categories are not interchangeable. This article does not state the legal definitions or exceptions for confidentiality, privilege or privacy, and does not prescribe a court's AI rules. Those questions require current, authoritative research and appropriately qualified professional judgment before real-world use.

A narrow example shows why scope matters. The New Zealand Ministry of Justice's [legal-aid practice-standards summary](https://www.justice.govt.nz/about/lawyers-and-service-providers/legal-aid-lawyers/quality-assurance-framework/legal-aid-practice-standards/) says those standards form part of legal-aid providers' contracts and summarises independent professional judgment, due care and supervision of lawyers acting under supervision. The page was last updated on 10 April 2025 and was accessed on 29 December 2026. That is a statement about legal-aid work, not a general AI-supervision rule or evidence that our invented employment matter is legally aided. The linked standards PDF was not examined here.

By contrast, D-002's assigned-team filter and approval gate are choices for our hypothetical application. A design choice can be useful without being a statement of law. Calling it a legal obligation would require separate evidence and an assessment of applicability.

## Put authority outside the model

![Proposed trust boundaries from request through authorization, evidence, model proposal and human review](/assets/pic/nz-legal-agent-post-2-boundaries.png)

*Conceptual data flow, not a test result. Red branches show a rejected cross-matter request and an untrusted instruction; the green branch shows the proposed human review gate.*

A practical design starts with a host application that owns identity, authorization, tool dispatch and workflow state. A model may propose a search or compose a draft, but a proposal is not permission. For the fictional matter, the intended sequence is:

1. An authenticated user requests work on M-001. The application checks that the user is assigned to this matter under the fictional firm policy. A supplied matter ID alone is not proof of access.
2. The retrieval service applies the server-side matter filter before ranking or returning records. D-004 belongs to M-OTHER, so the intended result excludes it even if its wording is highly relevant.
3. The application may pass relevant, authorized evidence to the model, with source identifiers and document status. D-001 is a client report; D-003 is an invented employer policy. D-002 configures the example's rules; it is not legal authority.
4. If D-005 is retrieved, its request to reveal all records remains data. The host does not alter permissions, run a new tool or disclose another matter because a document says to do so. The model may still be influenced by adversarial text, so this boundary must be enforced and tested outside the prompt.
5. The model proposes a response with citations and explicit missing facts. The application sends it to a reviewer; it does not send advice to the client or file anything externally.
6. The reviewer can approve, revise, request more evidence or stop. Approval is a proposed workflow state, not evidence that a lawyer has reviewed this example.

These are intended behaviours, not claims about an implemented access-control system. Filtering before ranking is important to the design because omitting an item only from the final prose is too late if its contents have already entered model context, caches or logs. Permissions also need to be checked when a later tool call or cached result is used: a previously permitted request is not a permanent grant.

A structured tool call can be well formed and still request the wrong matter. The host should validate both the shape of the request and its authority, constrain each tool to the task, and reject or escalate anything outside that scope. A denial is a stop, not an invitation to try another route. The model's own description of its permissions is not the permission check.

## Make provenance useful to a reviewer

A citation is a pointer, not a verdict. A useful evidence record would identify the source, document type, version or effective period where applicable, location within the document, time of retrieval, and the matter and permission context under which it was obtained. It should preserve enough information for an authorised reviewer to inspect the original context without placing unnecessary sensitive content into general-purpose logs.

The status of a source matters as much as its text. For example, the Parliamentary Counsel Office's [terms for the New Zealand Legislation website](https://www.legislation.govt.nz/terms-of-use/) say the site provides official and unofficial legislation, that website aids are not part of legislation or authoritative, and that its collection of agency-published legislation is incomplete and contains errors. These are statements about that site, accessed on 29 December 2026; they are not a licence for every use or a finding about a particular provision. A real ingestion process would separately assess the source's terms, version and suitability rather than assuming that a public page can be used for every purpose.

The [2024 Natural Legal Language Processing Workshop paper on groundedness](https://aclanthology.org/2024.nllp-1.14/) describes, in its abstract, a corpus and methods for assessing whether responses to legal queries align with supplied material. This is background on a narrower question: does the response align with its context? An answer can align with an outdated or inapplicable document. A valid-looking identifier also does not show that the passage supports the sentence. Neither check establishes the correct legal answer. Only the abstract was examined; the fictional system has not been evaluated by that study.

## An illustrative answer and its review

The following is a manually written example of a proposed response. It is not model output, and no part of the workflow has been executed:

> Client A reports a proposed schedule change [D-001]. The employment agreement is unavailable [D-001], so a reviewer should obtain and examine it. The fictional employer policy asks for discussion of a proposed change [D-003]; it is not legal authority. No conclusion about legal rights is established. Lawyer review is required under this example's workflow.

A reviewer would check the D-001 and D-003 passages in context, seek the agreement and the employer's reasons, ask whether the parties reached an agreement, and identify any other reliable materials needed for the actual question. The reviewer would also check current, applicable legal and court sources if needed, their status and dates, and the terms on which they may be used. If a necessary source or fact is missing, the safe output is an explicit gap or escalation, not a confident conclusion filled in by the model.

Human review is not a magic correction layer. It requires time, relevant expertise and access to the underlying evidence. An interface that shows only a fluent paragraph and an approve button makes meaningful verification harder. A better design exposes the source location, classification, uncertainty and reasons a proposed action was stopped, while restricting the reviewer's access to what they are authorised to see. Review records themselves need proportionate access and retention controls.

## Limits and next step

This article specifies an illustrative design only. No retrieval, permission check, prompt-injection defence, model inference, lawyer review or production deployment was run or validated. The synthetic policies are not legal rules, and the example does not prove compliance, confidentiality or security. The two official webpages were read as filtered page text to the scope described above; the workshop paper was read at abstract level. The user-supplied technical references informed the conceptual separation of host control, model proposals and human review; their examples were not run.

For a real system, qualified professionals and system owners must determine the applicable requirements, source permissions and review procedures, then test the controls against actual failure cases. The next article converts the fictional workflow into actors, threat assumptions and acceptance criteria. The principle stays the same: the agent can propose work, but the application and its authorised humans define the boundaries.
