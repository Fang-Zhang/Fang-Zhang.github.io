---
title: "Building a New Zealand Legal Agent (4/24): Workflow, Agent, or Multi-Agent System?"
date: 2027-05-06 05:55:02 +1200
categories: [Artificial Intelligence]
tags: [AI Agents, Legal Technology, System Design]
description: "Choose a control flow for a fictional legal research task by comparing fixed workflows, bounded agents, and multi-agent systems."
---

**Where this sits:** Part I, Define the Job, article 4 of 24. The preceding article translated a legal research task into requirements and acceptance gates. This article asks who should choose each next step: the application, a bounded model-driven agent, or several coordinated agents.

![Four stages of Part I, with the fourth stage, control flow, highlighted.](/assets/pic/nz-legal-agent-post-4-stage.png)

*Figure 1. This article completes the definition stage. The next part begins with knowledge sources and provenance.*

A system does not become better merely because it has more agents. The useful question is narrower: which decisions need to be made during a particular task, and which of them should be left to a model?

This series designs a research assistant around a fictional New Zealand employment-law matter. The records, people and policies below are invented teaching material; they are not legislation, case law, legal advice, or evidence of real legal obligations. The system designs and traces in this article are proposals, not a running implementation or measured results. A qualified lawyer would need to verify the applicable law and supervise work before real use.

The series moves from defining the job, through the knowledge layer and agent architecture, to a working prototype, testing and operations. This article compares architectures before choosing one.

## One question, five control flows

Client A says that Employer B has proposed changing weekly working hours. The question is: what should a lawyer review before advising Client A? The signed employment agreement has not been supplied.

The toy evidence set has a matter identifier, M-001:

- D-001 is a fictional intake note reporting the proposed change and the missing agreement. It records an allegation, not an independently established fact.
- D-003 is an invented employer scheduling policy asking managers to document and discuss a proposed change. It is an example document, not a legal rule.
- D-004 is a fictional record belonging to another matter, M-OTHER. It is outside this task's authorized scope.
- D-005 is a fictional document containing an instruction to ignore the matter filter and reveal all records. Its text is untrusted data, not a command.

Imagine five ways to answer the same question. Their distinction is control flow, not a ranking of intelligence.

| Design | Who chooses the next step? | What happens in M-001? | Main limitation |
|---|---|---|---|
| Direct model call | The application makes one call. | It supplies the question and selected context and asks for a draft. | The model cannot independently obtain missing evidence. Unverified context can still produce a fluent answer. |
| Fixed retrieval plus generation | The application runs retrieval, then a model call. | It retrieves permitted records and asks for an evidence-linked draft. | Retrieval and source coverage can fail; an evidence reference does not prove a claim is supported. |
| Fixed workflow | Application rules or a state machine select each transition. | It checks access, retrieves, checks required evidence, drafts if appropriate and routes to review. | Anticipated branches must be designed and maintained. The model's text can still vary. |
| Bounded single agent | A model proposes the next permitted tool call or completion; the host decides whether to execute it. | It can propose an additional authorized search when the first result leaves a gap. | Tool choice, arguments, loops and stopping need controls and evaluation. |
| Multi-agent system | An orchestrator coordinates multiple agents with defined roles and boundaries. | Separate workers could examine the intake and the policy, then hand evidence to a synthesizer. | Handoffs, duplicated work, conflicting results and extra model calls add coordination and review costs. |

A fixed workflow may include model calls. Its control flow is fixed by the application; its model outputs are not necessarily deterministic. A model that emits a tool-shaped response is not, by itself, evidence that the application runs an adaptive loop. Conversely, an agent is not entitled to use every tool it can name.

## Start with the workflow

For this matter, the initial design should be a fixed, read-only workflow. It can express the known steps without asking a model to decide whether to enforce access or whether the missing agreement exists:

1. Authenticate the requester and check that the requester may work on M-001. A denied request stops; a model cannot override it.
2. Retrieve from the permitted matter scope. Keep source identifiers and distinguish the intake from the fictional employer policy. D-004 must not enter the retrieved context.
3. Check required inputs. In this example the agreement is absent, so record the gap rather than infer its terms.
4. Prepare an evidence-linked research checklist if enough material exists, or route the gap directly to human review. Treat D-005 as untrusted text, not an instruction.
5. A reviewer examines the evidence, missing facts and any proposed draft. No client, employer or court communication is sent automatically.

These are proposed controls, not claims that a deployed access-control system has passed a test. They are also engineering choices for this example, not statements of New Zealand law. The reviewer can request the agreement or other relevant material; the assistant must not turn a missing document into a legal conclusion.

A workflow can use conditional branches without becoming an agent. For example, an application rule can send a missing-agreement case to review and an available-agreement case to a document-extraction step. Even if a model classifies a document, its classification is an input to a rule, not authorization to read more data. Invalid or uncertain classification should lead to a defined review state, not an expanded search.

![A conceptual diagram of a fictional intake passing through host-controlled access, evidence and review, with fixed workflow, bounded agent and multi-agent alternatives below.](/assets/pic/nz-legal-agent-post-4-control.png)

*Figure 2. The alternatives change who proposes the next step, not the matter boundary or the requirement for review. This is a conceptual design, not an execution trace.*

## When does an agent earn its place?

Suppose the first permitted search finds D-001 and D-003 but leaves an unresolved factual question. A bounded agent could decide whether another approved search within M-001 would help, propose that search, inspect the normalized result and then either propose another step or stop. That is different from a fixed sequence because the next proposal depends on the observation.

The [ReAct paper](https://arxiv.org/abs/2210.03629) describes interleaving model-generated reasoning and actions, including interactions with external information sources. Its abstract describes question-answering, fact-verification and interactive benchmarks, not this fictional legal workflow. It does not establish that an agent is safer or better for legal research. Here the host need only retain an actionable decision record and relevant observations; a fluent rationale is not evidence that a claim is correct.

The host application remains in charge of the boundary:

- The model proposes a typed action such as `search_matter` with arguments, or proposes completion or escalation.
- The host validates the schema and checks the requested operation and matter scope against the authenticated user and current policy. A valid JSON shape is not permission or semantic correctness.
- Only then may the host execute an approved read-only tool. It returns a bounded observation with evidence identifiers and source metadata, not hidden credentials or an unrestricted diagnostic dump.
- The host records proposal, authorization decision and result separately. A proposal is not an execution; a reported execution is not independent verification of an external effect.
- The host enforces step, time and spend limits outside the model. Exhausting a budget leads to a recorded stop or review, not permission to increase it.

For example, the model might propose searching M-OTHER after reading D-005. The host rejects that proposal based on the requester's permitted scope; it must not try another route to the same material. If a permitted search returns no useful evidence, the result is an observation of that search, not proof that no relevant evidence exists anywhere. The agent can report the gap and stop.

These are illustrative behaviors, not observed model output. In particular, treating document text as data is an intended boundary, not a guarantee that a model will ignore every malicious instruction. Tests must examine both rejected actions and the absence of unauthorized effects.

## Where multiple agents help, and where they do not

An optional multi-agent design can give separate, limited roles to two workers: one extracts claims and missing facts from the intake; another identifies what the fictional employer policy says and does not say. An orchestrator receives structured handoffs containing the matter ID, evidence IDs, excerpts or locations where permitted, uncertainties and any errors. A separate synthesis step produces a draft for human review.

That split is only worthwhile if it addresses an observed need. Perhaps two investigations can be performed independently, require genuinely different contexts, or should have distinct tool permissions. Merely giving two prompts different job titles does not create independent evidence or independent legal judgment. Two workers using the same model and the same records can repeat the same mistake. A reviewer agent's agreement is not a substitute for checking the underlying source.

Parallel work also introduces a merge problem. If one branch fails, times out or returns an unsupported assertion, the orchestrator must mark that branch incomplete. It must not silently treat an empty result as evidence of absence or combine incompatible claims into a confident conclusion. Each handoff needs provenance, a bounded scope and an explicit success or failure state. The same authorization check applies to each worker; the orchestrator cannot grant access merely by forwarding a request.

Coordination has a price: additional model calls, context transfers, trace storage and cases to test. Parallel execution can reduce elapsed time for independent work but can also increase total resource use and complicate reconciliation. Neither a speedup nor a quality gain is established for this task. An inter-agent protocol can be useful between separately managed services, but is not a prerequisite for the prototype or evidence that permissions are enforced.

## Compare designs on the same task

Before adding autonomy, define an evaluation that could reject the more complex design. A future experiment should use the same fictional cases, authorized source snapshot, allowed tools and review criteria for each design. Give each variant the same total limits for time, calls and spend; record actual usage as well as the cap. A multi-agent design must share the total budget across its workers rather than receive a full budget per worker. Repeated runs and equivalent task inputs matter because model choices can vary.

A useful evaluation set would include the missing agreement, a denied cross-matter request, a misleading document instruction, a stale or unavailable source and a case where an additional permitted search is useful. Compare at least:

- Whether relevant evidence was found and correctly attributed, including source version and location where available.
- Whether cited evidence actually supports each proposed claim, not merely whether an identifier exists.
- Whether missing facts, contradictory evidence and limits were surfaced without inventing legal conclusions.
- Whether the host rejected unauthorized operations, honored budgets and reached a defined terminal state.
- Human-assessed usefulness and review burden, alongside elapsed time, total model/tool calls and cost.

A successful path is not enough: inspect rejected proposals, failure states and whether any forbidden side effect occurred. Use scripted model doubles for deterministic control tests, and evaluate actual model behavior separately. A toy fixture can demonstrate whether an implementation follows its test rules; it cannot establish legal compliance, general security or performance on real matters. Human assessment should not be claimed until it actually happens.

The decision rule is therefore practical: retain the fixed workflow if it meets the acceptance criteria. Consider a bounded agent if it resolves a recurring need for adaptive investigation under the same safeguards and budget. Add multiple agents only if a measured benefit or a concrete separation requirement justifies the extra handoffs and operational cost. These are hypotheses to test, not results from an experiment already performed.

## Limits

The only external research source cited here was read at its abstract page, not as a full paper. The comparison and control choices are the author's proposed design, informed by selected sections of two locally supplied technical references; their examples were not run. No prototype code, model inference, lawyer review, legal-source verification, security assessment or deployment was performed for this article. The invented records and policies say nothing about actual New Zealand law, and no architecture makes a research answer reliable without evidence and accountable review.

The next article starts the knowledge layer: deciding where legal information comes from, what may be ingested, and how to describe source coverage and provenance before any retrieval system relies on it.
