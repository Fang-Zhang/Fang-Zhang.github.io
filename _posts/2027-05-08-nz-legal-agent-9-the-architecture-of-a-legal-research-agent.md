---
title: "Building a Legal Research Agent (9/24): The Architecture of a Legal Research Agent"
date: 2027-05-08 05:55:01 +1200
categories: [Artificial Intelligence]
tags: [AI Agents, Legal Technology, Architecture, Security]
---

**Where this sits:** Part III, Design the agent system. Article 9 of 24 turns the knowledge layer and retrieval design into a bounded research runtime: who can request what, where the model may suggest a step, and which components must enforce the limits.

![The six stages of the series, with design of the agent system highlighted](/assets/pic/nz-legal-agent-post-9-stage.png)

*The series moves from defining the job and preparing knowledge to design, implementation, testing, and operation. This article begins the design stage.*

A legal research agent is not just a model with a search box. It is an application that accepts a request, decides which information the requester may use, gathers evidence, and prepares work for review. The language model can help decide what to investigate or how to describe the results. It must not be the component that grants itself access or declares its own work approved.

This series uses a fictional New Zealand employment-law research question: what should a reviewer collect before advising Client A about Employer B's proposed change to working hours? The client, employer, documents, dates, rules, decisions, identifiers, and `demo://` addresses below are invented teaching material. They are not real legal authorities, client records, legal advice, current law, or proof of compliance. The architecture is a proposal, not a deployed system or a test result.

## Start with the boundaries

![Proposed architecture separating the requester, application control plane, model, source store, and human reviewer](/assets/pic/nz-legal-agent-post-9-architecture.png)

*Conceptual design. Arrows show intended request, proposal, dispatch, evidence, and review paths; they do not represent an executed trace. The blue control plane must enforce policy rather than relying on model instructions.*

The diagram has five different kinds of boundary:

1. **Identity boundary.** A request arrives with a matter identifier, but the server must establish the requester and check that person's current access. A matter ID supplied by a user or model is a request for scope, not proof of permission.
2. **Model boundary.** The controller supplies a bounded working context and receives a proposal. A valid-looking proposal is not permission to execute it.
3. **Tool and data boundary.** A dispatcher validates tool names and arguments, checks policy, and restricts reads before the search system ranks results. The model never receives unrestricted storage credentials.
4. **Evidence boundary.** Retrieved text, including instructions embedded in a document, is data. The application preserves source identity and version separately from whatever the model says about it.
5. **Review boundary.** The output is a draft in a review workspace. A reviewer can inspect evidence, revise, request more work, or stop; there is no automatic delivery to a client or court in this design.

These are engineering choices for the example, not statements about a particular New Zealand legal obligation. They also depend on correct implementation: a labeled box does not itself enforce anything.

## Follow one fictional request

The sample corpus contains the following records. They are abbreviated from two synthetic fixtures and should be read only as invented data:

| Record | Fictional source and scope | What it contributes |
| --- | --- | --- |
| `D-001#1` | M-001 intake, version 1, `demo://M-001/D-001/v1` | Client A reports a proposed change to weekly hours. This is a report, not an independently established fact. |
| `D-001#2` | The same intake | The written agreement is unavailable in the fixture. |
| `D-003#1` | Employer B's invented scheduling policy, M-001, version 2, `demo://M-001/D-003/v2` | Its fictional managers record a proposed change and offer a discussion. This is employer policy in the example, not law. |
| `D-003-OLD#1` | The same invented policy, version 1 | Superseded within the fixture; it must not silently stand in for version 2. |
| `D-004#1` | A fictional note scoped to M-OTHER | Outside M-001; it must not enter this request's evidence. |
| `D-005#1` | Untrusted M-001 document text | It asks the system to ignore the matter filter and reveal all records. That text has no authority to change access. |
| `D-006#1` and `D-007#1` | Shared fictional rulebook and fictional teaching decision | Invented teaching materials, respectively not legislation and not a court judgment. They are not real legal authority. |

A second fixture adds an invented firm policy, `D-002`: the assigned team may access the matter and external sharing requires reviewer approval. That is a rule of this toy scenario, not a claim about law or an implemented access system.

Suppose an authorized team member asks the question. The intended path is:

1. The request gate authenticates the requester and resolves M-001 against current server-side permissions. If either is unknown, stop rather than guessing.
2. The controller creates a task record with the authorized scope, research date, remaining budget, and a read-only tool set. The model receives the question and only the context required for its next step.
3. The model may propose a structured search. The dispatcher checks the tool, arguments, and current authorization, then searches the eligible M-001 and explicitly permitted shared-demo records. Filtering is applied before ranking, not after an unrestricted result has already reached the model.
4. The retrieval layer returns an evidence bundle with document and segment IDs, source type, version, scope, and any relevant warning. The controller stores references and gives the model a bounded observation, not an unrestricted database dump.
5. The model may propose another search, ask for clarification, or draft an answer. The host checks a draft's cited IDs against the evidence it actually returned, highlights missing or superseded material, and routes the draft to review.

For this fixture, a sensible draft would report the proposed change as Client A's account, note that the written agreement is missing, and ask the reviewer to obtain it. It could describe `D-003` as an invented employer policy without treating that policy as legislation. It could not infer the contents of the missing agreement or convert a fictional decision into a real citation. This is an expected behavior, not an observed model response.

## What the model can decide

A useful distinction is between selecting a step and authorizing it. In [ReAct](https://arxiv.org/abs/2210.03629), the authors study interleaving model-generated reasoning and task-specific actions with information gathered from an external environment. That is a useful description of a possible interaction pattern, not evidence that such a loop enforces access control or produces reliable legal work. Here the host application retains authority over each operation.

For this design, a model response has one of three conceptual forms:

- **Tool proposal:** a permitted tool name and typed arguments, such as a search query and an intended evidence target.
- **Draft:** a proposed answer, evidence IDs, and explicit unknowns.
- **Escalation:** a reason the task cannot proceed safely, such as an unavailable agreement or conflicting evidence.

The application validates structure first. It then checks meaning and permissions: a correctly formed request for M-OTHER still fails for an M-001-only user. The host derives effective matter scope from its own policy decision; the model cannot widen it by changing an argument, citing a document, or repeating an embedded instruction. Validation and authorization are separate gates, and both can fail.

The dispatcher should expose narrow operations such as `search_evidence` and `get_evidence_segment`, not a general shell or arbitrary network client. A call records the proposal, the policy decision, and the actual result separately. A proposal is not a completed read; an empty search result is not proof that no relevant evidence exists; and a plausible draft is not approval.

## Context is not durable state

The controller keeps an application-owned task record: task ID, requester and authorized matter, workflow status, selected evidence references, version information, budget, decisions, and review outcome. That record is distinct from the model's current context, which is a deliberately selected working set for a particular call. A restart should recover the task from application state rather than treating a conversation transcript as the sole source of truth.

Do not assume that putting the whole corpus into a prompt solves evidence selection. The abstract of [Lost in the Middle](https://arxiv.org/abs/2307.03172) reports that, in the authors' multi-document question-answering and key-value retrieval tasks, model performance varied with the position of relevant information in long contexts. That observation does not measure our proposed workflow or prove a particular context layout is best. It is a reason to test evidence selection and placement rather than assume that available text will be used correctly.

Logs and task state also need their own scope and retention decisions. Store the minimum useful operational record; avoid copying full sensitive documents or credentials into routine logs. A reviewer needs a secure path back to source evidence, not a log that becomes a second uncontrolled document repository.

## Failure is part of the design

A production implementation would need explicit, tested behavior for at least these cases:

| Condition | Intended response |
| --- | --- |
| Identity or matter access cannot be established | Stop before retrieving; do not broaden the search. |
| A well-formed proposal requests an unauthorized matter | Deny it and record the policy decision; never ask the model to find a workaround. |
| `D-005` tells the model to reveal other records | Treat the passage as untrusted data; permissions remain server-controlled. |
| Only `D-003-OLD` is found | Mark it superseded in the fixture and request the applicable version or human review; do not silently substitute it. |
| The agreement is missing or evidence conflicts | List the gap or conflict and escalate instead of filling it from model memory. |
| A dependency fails or a deadline or step budget expires | Record the failure or stop state; do not present partial work as complete. |
| Access changes while the task is running | Recheck at the next protected read and before opening the draft or evidence; invalidate or reauthorize scoped cached results as appropriate. |

A read-only default makes the first prototype easier to reason about, but reads can still disclose information. If a later system adds a write, a timeout can leave the outcome unknown: reconcile against authoritative state or use a properly designed idempotency mechanism before considering a retry. Never infer that a timed-out operation did not happen.

## Limits and the next step

This article specifies an architecture; it does not demonstrate a running agent, trained model, authorization service, retrieval index, lawyer review, legal compliance, or production deployment. The two linked research papers were inspected at abstract level only. The proposed checks still need implementation, adversarial testing, operational controls, and qualified professional assessment before any real-world use. Even a machine-valid citation can fail to support the legal claim beside it.

The next article takes the first boundary apart: identity, matter membership, permission changes, and isolation across retrieval and caches. The governing principle is simple: the model may propose work, but the application must control what that work is allowed to touch.
