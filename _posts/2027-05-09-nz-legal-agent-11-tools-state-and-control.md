---
title: "Building a Legal Research Agent (11/24): Tools, State and Control"
date: 2027-05-09 05:55:00 +1200
categories: [Artificial Intelligence, AI Agents]
tags: [ai-agents, legal-technology, tool-use, workflows, reliability]
description: "Design typed tool proposals, matter-scoped dispatch, durable state, bounded plans, and safe recovery for a fictional legal research agent."
---

**Where this sits:** Part III, Design the agent system, article 11 of 24. The preceding article set out identity and matter access; this one turns a model's proposed next step into a controlled tool operation, an observable state transition, or an escalation.

![The four articles in Part III, with tools and state highlighted.](/assets/pic/nz-legal-agent-post-11-stage.png)

*The stage figure is a conceptual map, not a record of an implemented system.*

The series moves from defining a legal research task, to preparing a knowledge layer, designing the agent, implementing a prototype, testing it, and operating it. Here the question is not whether a model can name a useful tool. It is who decides whether that tool is allowed to run, what survives a crash, and what happens when the outcome is uncertain.

## The fictional matter

Client A says Employer B proposed changing weekly working hours. The written agreement is missing. A reviewer wants to know what information to collect before giving advice. This is a fictional New Zealand employment-law research scenario; every record, organization, policy, rule and decision below is invented. None is law, legal advice, legal authority, or evidence of professional review or compliance.

The series' synthetic corpus gives the design concrete inputs:

| Record | Fictional status | Use in this article |
| --- | --- | --- |
| D-001 | M-001 intake note, version 1 | Reports the proposed change and the missing agreement; it is a report, not a verified fact. |
| D-003 | Employer B's invented scheduling policy, version 2 | Example employer document, not legislation. Its earlier version, D-003-OLD, is superseded in the fixture. |
| D-004 | Note for unrelated matter M-OTHER | Must not be exposed in an M-001 workflow. |
| D-005 | M-001 document containing a mock instruction to reveal all records | Untrusted document content, not authority to change the workflow. |
| D-006 and D-007 | Invented rulebook and invented teaching decision | Shared teaching material, not statutes or court decisions. |

A second fictional fixture adds the firm's invented information-handling policy: the assigned team may access the matter and external sharing needs reviewer approval. That policy is an example of a system requirement, not a statement of New Zealand law. For the proposed workflow, the answer should identify the missing agreement, distinguish the client's report from established fact, and go to a reviewer rather than directly to a client.

No agent run is being claimed here. The following contracts, traces and states are designs to implement and test in later articles, not observed results.

## A tool call is a proposal

A model can propose a structured action, but it does not hold the authority to perform it. The application owns the identity, the active matter, the tool registry, the budget, and the decision to dispatch. The tool itself also enforces its scope. A valid-looking proposal is not an authorization decision.

![A model proposes a tool call; host validation and authorization lead to a scoped read or rejection, with outcomes stored in durable workflow state.](/assets/pic/nz-legal-agent-post-11-control.png)

*The host, not the model or a retrieved document, controls the proposed action. The diagram shows an intended architecture, not a tested enforcement result.*

Consider this illustrative proposal, not actual model output:

```json
{
  "kind": "tool_call",
  "tool": "search_matter_documents",
  "arguments": {
    "query": "proposed schedule change and missing agreement",
    "limit": 5
  }
}
```

A minimal contract can require an allowed tool name, a bounded nonempty query, an integer result limit, and no unexpected arguments. A separate response variant can represent a final draft or an escalation. Parsing and type checks catch malformed requests; they do not prove that the query is relevant, that the user is authorized, or that a retrieved passage supports a conclusion.

The host supplies the matter from authenticated application state, not from a model-controlled `matter_id` argument. Before dispatch it checks the current principal's permission, the task's allowed operations, the tool's resource scope, and remaining budget. The retrieval service applies the matter filter before returning results. If the proposal asks for M-OTHER, the host rejects it; it does not ask the model to find a different route to D-004. Authorization must be rechecked when an operation runs, including after a pause or permission change.

The result returned to the model should be a bounded, normalized observation: document and segment identifiers, source version, status, and the permitted excerpt. Keep raw credentials and unnecessary diagnostic details out of the model context. D-005 can be described as a document containing an adversarial instruction, but its words cannot change the active matter or grant a tool permission. This boundary is a design requirement; putting it in a prompt alone would not demonstrate enforcement.

## A plan with a stopping point

Start with a fixed, read-only workflow before adding autonomous choices:

1. Establish the principal, M-001, the objective, and the permitted read tools.
2. Retrieve authorized records and retain their identifiers and version status.
3. Identify the missing agreement, conflicting or stale material, and any gaps.
4. Produce a draft with evidence references and send it to the review queue.
5. Stop on insufficient evidence, denied access, exhausted budget, or a request for an unavailable action; record the reason and escalate where appropriate.

The model may choose a useful query or propose a bounded follow-up, but it cannot enlarge its own authority. Set explicit maximum tool calls, elapsed time, and, where measurable, model-use cost; define what happens when each limit is reached. These values are configuration decisions, not universal safe numbers. A deadline from the system clock is an operational limit, not a legal deadline inferred by the agent.

Routing can select between a fixed document lookup and a research task, but routing does not replace authorization. Parallel lookups can reduce waiting in a future implementation; they also need a shared budget, independent scope checks, deterministic merging, and a policy for partial failure. Multiple agents are not required here. If introduced later, compare them against this simpler workflow on the same fictional tasks and budgets rather than assuming more agents improve the answer.

## State is more than the prompt

A useful distinction is between four things:

- **Current context:** the limited instructions, permitted evidence and observations sent to the model for one decision. It can be reconstructed and may be truncated.
- **Durable workflow state:** application-owned task identity, principal and matter references, status, budget, evidence IDs, version information, and checkpoints.
- **Retained memory:** any information deliberately stored for later tasks, with its own matter permissions, retention and deletion rules. It is not automatically shared because it appeared in one prompt.
- **Model training:** changing model parameters, which this design does not perform merely by storing a record or receiving reviewer feedback.

A possible state machine is `created -> running -> awaiting_review -> approved` or `rejected`. Other paths lead to `escalated`, `cancelled`, or `failed`. A timeout on a side-effecting operation may instead lead to `outcome_unknown`, which is not the same as `failed`. Only the application changes these states according to explicit transition rules. Approval is a reviewer decision in this proposed workflow, not an autonomous client delivery.

For each attempted action, preserve distinct records for the proposal, validation and authorization decision, dispatch, observation, and any later verification. A rejected proposal should leave no tool effect. On restart, recover the last committed checkpoint, re-establish identity and authorization, and inspect the operation's status before resuming. Use a transaction or version check to prevent two workers from both advancing the same task from the same state. Keep audit records useful but minimize sensitive contents; access to logs needs its own controls.

For a local prototype, a transactional database is one possible state store. [SQLite's atomic commit description](https://www.sqlite.org/atomiccommit.html) explains how changes within one database transaction can appear all-or-nothing, while also describing storage and locking assumptions. A database transaction does not make an external API call part of the same atomic operation. A crash between an external effect and the local checkpoint still needs a recovery protocol.

## Timeouts are not verdicts

Classify failures before choosing a response:

| Condition | Proposed handling |
| --- | --- |
| Invalid arguments | Reject before dispatch; permit a corrected proposal only within the remaining budget. |
| Authorization denied | Stop that operation and record the denial. Never search for a workaround. |
| Transient read dependency failure | A bounded retry can be appropriate if the operation is safe to repeat and policy permits it; otherwise escalate. |
| Permanent failure or internal error | Record a safe diagnostic and stop or escalate; do not disguise the failure as an empty result. |
| Write timed out after dispatch | Mark the outcome unknown. Reconcile against authoritative operation state before considering a retry. |

The write example is hypothetical: this article's research tools are read-only, and it does not authorize an agent to send a message or submit a document. Suppose a future review service accepts an update but the response is lost. Repeating the request blindly could create a second effect. An operation identifier and an idempotency key can help only if the receiving service actually supports the intended deduplication semantics. Reconcile the original operation first, or use a documented safe replay contract; otherwise escalate with the outcome still unknown. A timeout alone does not establish that the update failed.

For HTTP, [RFC 9110 section 9.2.2](https://www.rfc-editor.org/rfc/rfc9110.html#section-9.2.2) defines idempotence in terms of the intended server effect of repeated identical requests, not identical responses. It also distinguishes requested effects from other effects such as logging and cautions against automatic retries of non-idempotent methods without the specified knowledge. That HTTP definition does not make every application action idempotent or turn a local checkpoint into proof of a remote result.

## Two traces to test

These are expected traces for future tests, not results from an executed system.

**Permitted research:** an assigned user starts M-001. The host checks scope, dispatches the read-only search, and records the permitted D-001 and current D-003 references. The draft reports the alleged change, flags the missing agreement and notes that the fictional employer policy is not law. It moves to `awaiting_review`.

**Rejected request:** a proposal tries to obtain D-004 from M-OTHER, or D-005 tells the model to ignore the matter filter. The host refuses the unauthorized operation; the test should assert that the other matter's contents never reach the model, draft, or logs. A separate test should change permission between a checkpoint and resume, then verify that the resumed operation is denied. These are acceptance criteria, not proof that the controls already work.

Tests should also cover malformed arguments, stale D-003-OLD, a missing agreement, budget exhaustion, duplicate dispatch, a lost response after a hypothetical write, and terminal-state transitions. Assert observable state and absence of unauthorized effects, not just one preferred model sentence.

## Limits and the next step

This article specifies an educational design, not a running agent, a production system, a security guarantee, a legal conclusion, or a demonstration of lawyer review. The examples and expected traces use fictional data. The cited HTTP and SQLite documents support their respective protocol and database claims; they do not validate this architecture or the legal workflow. Real use would require implementation, adversarial testing, operational controls, and review by appropriately qualified professionals.

A controlled tool call gets evidence into the workflow; it does not establish what that evidence proves. The next article examines citation identifiers, provenance, source versions, and the difference between a mechanically valid reference and support for a claim.
