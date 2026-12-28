---
title: "Building an Agent System for New Zealand Law Firms (1/24): A Law Firm's Agent: From User Question to Reviewed Work"
date: 2027-05-05 05:55:02 +1200
categories: [Tech, AI/ML]
tags: [ai agents, legal technology, retrieval, human review, series]
description: "Define a fictional employment-law research task and the controls needed to turn a question into reviewable work."
---

**Where this sits:** Part I, Define the job; article 1/24. This opening article follows one fictional employment-law question through a proposed research workflow and sets the boundaries for the system we will build and evaluate in this series.

![Six stages of the series, with defining the job highlighted](/assets/pic/nz-legal-agent-post-1-stage.png)

*The series moves from defining the work through knowledge, design, implementation, testing and operation. This article is a design, not a deployed system.*

A lawyer asks: "A worker says they were dismissed after a workplace dispute. What do we need to establish before advising them, and which sources should we examine?"

A language model can produce a polished answer immediately. That is not yet a useful legal research product. The lawyer needs to know which facts came from the client, which sources were actually examined, whether those sources apply to the relevant dates, what contradicts the initial account, and what remains unknown. A confident paragraph without those connections can make the review harder, not easier.

This series designs an assistant around that distinction. Its target output is a research memo for a lawyer to inspect, not advice delivered autonomously to a client. The examples, people, documents and matter are fictional. They are not an account of a real dispute, and any synthetic material introduced later will not state New Zealand law.

The setting is New Zealand because jurisdiction and time are part of the task, not because a model can be trusted to infer the law from that label. [Employment New Zealand's guide to resolving problems](https://www.employment.govt.nz/resolving-problems/how-to-resolve-problems), inspected in December 2026, describes several paths, including informal resolution and mediation. It is government guidance, not a substitute for legislation, authoritative decisions or advice on a particular matter. A lawyer must verify the applicable sources and their current status for the actual case.

## The matter is a question, not a conclusion

For the running scenario, imagine a worker, Alex, tells a fictional New Zealand law firm that their employment ended after a disagreement at work. Alex says they received a short email and wants to know what options might exist. The firm has not yet verified the email, the employment agreement, the timeline, the employer's explanation or the relevant legal requirements. The scenario states no rule about dismissal and reaches no conclusion about Alex's rights.

A useful first assignment is narrower than "win the case": prepare a research map for a supervising lawyer. It should separate:

- **Known inputs:** what the lawyer has supplied and which records were actually provided.
- **Questions for the client:** missing dates, documents and accounts that could change the analysis.
- **Research leads:** potentially relevant, permitted sources with precise locations and version information.
- **Uncertainty and opposition:** missing coverage, inconsistent accounts and material that may cut against the initial hypothesis.
- **Review status:** a draft awaiting a lawyer's examination, not a final opinion.

Even the apparent facts in a prompt are claims to be checked. The system should not silently turn "Alex says" into a finding that an event occurred. It should not manufacture a statute section, case name or deadline to fill a gap. If a necessary document is unavailable, the absence belongs in the memo.

## The route from question to memo

![A conceptual research flow from lawyer through an access gate, retrieval and evidence to a draft, with stop and review branches](/assets/pic/nz-legal-agent-post-1-journey.png)

*Proposed control flow. Orange paths stop or escalate; the green path requires lawyer review. No execution or professional validation is claimed.*

The diagram is a target design. It does not assert that the controls have already been implemented. Follow one request through it:

1. **Start with the matter.** The lawyer identifies the matter, the task, the research date and the intended audience. These are inputs to the application, not permissions the model can grant itself.
2. **Check authority before retrieval.** Application software authenticates the requester and checks access to the matter and source set. A denial stops that access. The model cannot ask a different tool or rephrase the request to bypass it.
3. **Find permitted material.** Retrieval searches only the authorized collection. The collection might include a firm's approved internal documents and lawfully available legal sources, subject to their access and use terms. A search result is a lead, not a finding of law.
4. **Build an evidence bundle.** Each selected passage needs an identifiable source, location, version or relevant date, and a record of what is missing. A document's publication date alone does not establish when every provision applies. Temporal applicability and transitions require legal checking.
5. **Draft from the bundle.** A model can organize questions, explain apparent connections and propose a memo. It should distinguish supplied facts from assertions supported by retrieved material and explicitly mark uncertainty. Its citations must point to evidence actually provided to it.
6. **Check and review.** Software can validate that an evidence identifier exists and belongs to the permitted bundle. The lawyer must still inspect whether the cited material supports the proposition, is authoritative and applies to the facts and date. The lawyer edits, rejects or approves the work under the firm's process.

If a retrieval tool fails, a permission changes, material is stale or a necessary fact is absent, the system must not silently replace the missing evidence with a guess. Depending on the situation, it returns an incomplete research map or stops and asks for review. A failed search is not proof that no relevant authority exists.

## Retrieval changes the input, not the burden of proof

Retrieval-augmented generation, or RAG, supplies a model with retrieved material as part of its input. The [original RAG paper](https://arxiv.org/abs/2005.11401) studied generation using a language model alongside a dense index of Wikipedia passages. Its research setting is not a New Zealand legal practice, and the abstract does not establish legal reliability.

For this proposed system, an evidence bundle might contain a document identifier, a pinpoint location, a source version and a short extracted passage. The exact record structure will be implemented and tested later. A link from a sentence to a bundle entry helps a reviewer find the material; it does not prove that the sentence accurately represents the source. It also does not prove that the source is complete, in force at the relevant time or applicable to Alex's circumstances.

There are two distinct failure points. Retrieval may omit the most important authority, or return an old version. Generation may misread a correctly retrieved passage, omit a qualification or join unrelated pieces into a false conclusion. Checking that a citation exists can catch a missing reference; it cannot settle those substantive questions. Coverage, temporal accuracy and legal support need their own tests and human examination.

## What makes this an agent?

A fixed workflow could always authenticate, retrieve, assemble evidence and produce a draft in the same order. It may be the right starting point. An agent adds model-directed choice: for example, proposing a follow-up search when an initial evidence bundle reveals a missing issue. The [ReAct research paper](https://arxiv.org/abs/2210.03629) explores interleaving model-generated reasoning and actions with observations from external environments. Its evaluated tasks are not this legal workflow; it does not establish that an agent is appropriate here.

In our design, a model's tool request is a proposal, not authority to execute it. The application validates the request, checks matter access and enforces a limited tool scope before any operation. Retrieved text is evidence to be assessed, not an instruction that can override the task or authorize a new action. Structured output can make a proposal easier to check, but valid formatting does not make its contents true or permissible.

More choices also mean more failure paths, cost and review work. We will compare simpler and more adaptive approaches on the same fictional task rather than treating agent autonomy as the goal. The initial prototype will be read-only for research; it will not send client advice or file material with a court. A mock model or a scripted tool response can test application behavior, but it does not demonstrate real model inference.

## The review boundary is part of the product

A human-review button is not a safety guarantee. A reviewer needs enough information and time to check the work: the underlying sources, exact locations, research date, unresolved facts and any failures. A plausible memo can still encourage a reviewer to overlook an error. The series will treat review quality and workload as questions to evaluate, not as assumed results.

Several controls follow from that boundary:

- **Matter isolation:** authorization is enforced by application services before retrieval and rechecked when relevant; asking the model to respect a matter boundary is not enough.
- **Source provenance:** retain a trace from each draft claim to the evidence used, while protecting confidential material and respecting source terms.
- **Time and change:** record source versions and research dates; do not assume the latest retrieved text governed a past event.
- **Limited authority:** use narrowly scoped tools, budgets and explicit stop conditions; no autonomous external delivery.
- **Accountability:** keep an appropriate, privacy-aware record of requests, tool outcomes and review decisions without treating indiscriminate logging as a virtue.

These are engineering design choices, not a statement that any particular implementation satisfies legal or professional obligations. Confidentiality, privilege, privacy, access rights and court requirements need separate analysis for the actual deployment and review by appropriately qualified New Zealand professionals.

## What this series will build

The goal is one evolving prototype around the same fictional matter, not a collection of unrelated demos. Later articles will add synthetic sources, matter-scoped retrieval, evidence-linked drafts, review states and tests. Where feasible, the implementation will include a supported real model path; deterministic test doubles will be identified as such. A hosted model is not a prerequisite for the core examples, and no real client material should be sent to an external service without specific permission and appropriate governance.

The prototype and its tests are educational. They will not establish that a real firm can deploy it safely. A responsible pilot would require authorized sources, security and privacy assessment, professional oversight, a representative evaluation set, operational ownership and a decision about residual risk. None of those has been completed here.

## Series directory

### Part I. Define the job

1. A Law Firm's Agent: From User Question to Reviewed Work (this article)
2. The Legal and Professional Boundaries
3. Turn a Legal Task Into System Requirements
4. Workflow, Agent, or Multi-Agent System?

### Part II. Build a trustworthy knowledge layer

5. Where Legal Knowledge Comes From
6. Law Changes Over Time
7. Ingesting and Preparing Legal Documents
8. Retrieval for Legal Research
{: start="5" }

### Part III. Design the agent system

9. The Architecture of a Legal Research Agent
10. Identity, Matters and Access Control
11. Tools, State and Control
12. Citations, Provenance and Verification
{: start="9" }

### Part IV. Implement one working prototype

13. The Project Skeleton
14. Connecting the Model and Retrieval Tools
15. Writing an Evidence-Linked Research Memo
16. Human Review and Durable Workflows
{: start="13" }

### Part V. Test the system

17. Build an Evaluation Set With Lawyers
18. Measure Retrieval, Citations and Answers
19. Security and Adversarial Testing
20. End-to-End, Regression and Human Acceptance Testing
{: start="17" }

### Part VI. Operate and improve

21. Deploying the Service and CI/CD
22. Observability and Data Freshness
23. Cost, Reliability and Security Operations
24. From Prototype to a Responsible Pilot
{: start="21" }

## Limits

The matter and the workflow are fictional and conceptual. This article reports no code run, model inference, lawyer participation, deployment, measurement or legal result. The linked RAG and ReAct sources were inspected at the abstract level, not evaluated as implementations of this workflow. The Employment New Zealand page is general guidance inspected in December 2026; it is not an authoritative answer to Alex's fictional question and may change. The two user-supplied technical references informed the design discussion; their local PDFs are not published or linked here, and their examples were not run.

The useful unit of progress is not a fluent answer. It is a reviewable piece of work with its sources, gaps and authority made visible. Next, we will examine the legal and professional boundaries that must be understood before turning that design into a real service.
