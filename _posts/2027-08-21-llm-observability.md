---
title: "LLM Observability Starts With the Task, Not the Model Call"
date: 2027-08-21 06:00:00 +1200
categories: [Tech, AI/ML]
tags: [LLM observability, tracing, evaluation, AI systems, monitoring]
description: "Trace the evidence, decisions, tools and outcomes of an LLM workflow without confusing a successful response with a successful task."
---

An assistant answers a question in five seconds. The API returns a success status. The response is fluent and contains a citation. The service dashboard is green.

The cited document, however, is an old policy. The answer reaches the user without review. None of the infrastructure signals establishes that the task was completed correctly.

LLM observability has to connect two kinds of evidence: how a system ran and what happened because it ran. Traces, metrics and logs reveal the execution path. Evaluation, business records and review provide evidence about correctness and consequences. Neither replaces the other.

![A workflow connects request traces, evaluation and improvement](/assets/pic/llm-observability.png)
_An illustrative workflow. A trace records what the instrumentation observed; it does not authenticate sources or establish that a result is correct._

## A response is not a task outcome

Traditional service monitoring can answer whether a request was processed, how long it took and whether a dependency failed. An LLM application needs those answers too, but its failure modes extend beyond service availability.

A successful response can contain an unsupported claim, omit a critical field or follow an unauthorized path. A correct-looking answer can be produced using the wrong document. A request can be sent to human review and remain unresolved. Conversely, a system can make the right decision by declining to answer when evidence is insufficient.

A useful observability design therefore asks five separate questions:

1. **Availability:** Did the application and its dependencies respond?
2. **Execution:** Which models, sources, tools and decisions were involved?
3. **Quality:** Was the result supported and appropriate for the task?
4. **Procedure:** Were permissions, review requirements and other constraints respected?
5. **Cost:** What resources and human work were needed to reach the outcome?

A single dashboard value cannot answer all five. Each needs its own measurements and denominator.

## Trace the workflow, not just the completion

A trace connects operations belonging to one request. A span represents an operation within that trace. For a retrieval-assisted workflow, the structure might look like this:

```text
Trace: answer a policy question
  -> Check access
  -> Search documents
  -> Select evidence
  -> Call a model
  -> Validate citations
  -> Return, escalate or stop
```

This is a schematic, not a recorded trace. A real request can contain repeated searches, several model calls, failed tools and asynchronous review.

Each relevant operation needs enough context to be interpreted: a trace or correlation identifier, timing, status, error category and version information. When a task crosses a queue or a human-review boundary, the later work must retain a connection to the original request. A long-running asynchronous step may be represented by a related trace rather than by keeping one span open indefinitely.

For a model call, useful metadata includes the provider, requested model, returned model identifier if available, prompt-template version, input and output token counts, duration, finish reason, retries and routing decision. The application version and relevant configuration matter too. If a provider exposes only a mutable model alias, recording the alias and time is useful, but it does not guarantee exact replay.

[OpenTelemetry's GenAI observability guide](https://opentelemetry.io/blog/2026/genai-observability/) describes conventions for representing model operations, token usage, durations and optionally content. The [GenAI semantic conventions](https://github.com/open-telemetry/semantic-conventions-genai) are maintained separately from the core conventions. Instrumentation and convention versions should be pinned and tested when upgraded; a field name is useful only if producers and consumers agree on its meaning.

## Follow evidence and authority

The model call is only one part of an LLM workflow. Retrieval and tools need their own observations.

For retrieval, record the index or collection version, document identifiers, document versions, selected passages and whether the system found enough evidence. For tools, record the proposed action, permission decision, target, execution status, retry and any resulting business event. Sensitive content and tool arguments require the privacy controls described below.

These distinctions matter:

```text
A model proposes an action
    != The application authorizes the action
    != A tool executes the action
    != The intended business outcome occurs
```

For example, a model can request a refund, the authorization service can deny it, and the final text can still sound helpful. A later trace should not describe the refund as completed merely because the model proposed it.

The reverse distinction matters too. An answer can coincidentally be correct after a prohibited read. Correctness of the answer and compliance of the process are separate properties. Observability should make both visible.

A recorded document identifier or claimed version is not proof of authenticity. A trace can show what the application received and used; establishing provenance requires an appropriate source of trust outside the model's assertion.

## Measure service health and task quality separately

Operational metrics start with request volume, errors, queue depth, resource use and latency. For streaming responses, at least three timing views are useful:

- **Time to first token:** how long before output begins.
- **Inter-token latency:** whether generation remains responsive.
- **End-to-end task time:** when the complete answer or workflow actually finishes.

A fast first token can coexist with a slow answer. A model service can also be fast while retrieval or a downstream tool dominates the total request.

For self-hosted inference, [vLLM's production metrics documentation](https://docs.vllm.ai/en/stable/usage/metrics/) lists, among other signals, waiting requests, queue time, KV-cache usage and time to first token. Metric names and availability depend on the running version. These measurements help diagnose serving pressure; none proves that an answer is correct.

Task-level metrics depend on the application:

- **Extraction:** field correctness, missing fields and corrections on reviewed items.
- **Question answering:** supported claims, use of current evidence and appropriate abstention.
- **Tool use:** authorized execution, failed calls, duplicate effects and completed actions.
- **Human review:** cases routed, cases actually reviewed and cases resolved after review.

Every rate needs a numerator and denominator. A correction rate among reviewed answers describes reviewed answers, not necessarily every answer in production: review may preferentially receive the hardest cases. Similarly, an abstention is not an incorrect answer or a completed answer by definition; whether it is appropriate depends on the task and available evidence.

## Connect traces to evaluation

Traces show what the system observed. Evaluation asks whether the result and procedure met a defined standard. A test case can contain an input, the information available at the time, expected outcomes, permitted actions and the conditions under which the system should stop.

A useful evaluation set includes ordinary cases and boundary cases: missing documents, conflicting records, stale sources, denied access, ambiguity, incorrect citations and cases requiring a human decision. Such cases can expose failures that do not appear in a service error counter.

Results should be recorded separately from process checks:

```text
Outcome: correct / wrong / abstained / pending review
Process: evidence supported / unsupported / not determined
         authorization followed / violated / not determined
```

A case that produces the expected answer after an unauthorized read remains a process violation. A case routed to a reviewer remains pending until there is evidence of what the reviewer did. Treating a flag as a completed intervention hides the remaining work.

A model can assist evaluation, but the evaluator needs evaluation too. The abstract of [Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena](https://arxiv.org/abs/2306.05685) identifies position, verbosity and self-enhancement biases among the limitations studied. A fluent wrong answer can therefore receive a favorable automated judgment. Compare judges against relevant human-reviewed cases, record the judge and rubric versions, and investigate disagreements. Human review is itself a process to measure, not an automatic guarantee.

## Make cost visible across the whole request

An LLM task can involve an initial model, retrieval, a stronger model, several retries and a reviewer. Reporting only the price of the final model call omits part of the work.

A trace can associate model usage and infrastructure events with the same task. Cost analysis can then include:

- Input and output tokens for each model call.
- Provider charges or estimates based on a recorded price schedule.
- Self-hosted compute, capacity and maintenance.
- Retrieval, tools, retries and escalation.
- Human review and the observability system itself.

The useful business measure is the cost per reliably completed task. It cannot be computed honestly by declaring every response with HTTP success to be correct. Pending or unreviewed cases need a defined treatment, and estimated costs should not be presented as invoices. Changes in model routing can affect both cost and the distribution of cases that receive review.

## Sampling is an engineering decision

Retaining every full trace can be costly and can expand the exposure of sensitive data. An application can aggregate operational metrics for the whole stream, keep a representative sample of ordinary traces, and retain additional traces for errors or high-risk paths when policy permits. Audit records may have different retention requirements and should not automatically inherit ordinary trace sampling.

[OpenTelemetry's sampling documentation](https://opentelemetry.io/docs/concepts/sampling/) distinguishes two approaches. **Head sampling** decides early; it is efficient but cannot know whether an unseen later operation will fail. **Tail sampling** can consider information from more of the completed trace, but requires additional buffering and operational capacity. If an earlier sampler or a failing collector drops data, a later sampler cannot recover it.

Risk-selected examples are useful for investigation, but they are not a representative sample of all traffic. Estimating a production-wide error rate requires an appropriate sampling design, recorded inclusion probabilities where needed, clear denominators and an account of missing or delayed reviews. A small or biased sample can miss a regression even when the dashboard appears stable.

## The observability system has its own data boundary

Prompts, retrieved passages, tool arguments, model responses and exception messages can contain confidential material or credentials. A trace store is therefore another data system with its own security and retention obligations.

A conservative starting point is to collect operational metadata by default, then enable content capture only for an approved purpose. Filter or redact sensitive data before it leaves the application boundary where practical. Restrict access, set retention and deletion policies, and check where data is stored or exported. Redaction can miss information, and a simple hash does not necessarily anonymize a guessable value.

The OpenTelemetry guide describes a specific instrumentation example in which content capture is opt-in. Other libraries and integrations can have different defaults; each must be checked. Ordinary debugging traces are not automatically complete or tamper-resistant audit records. If a workflow requires an audit trail, its integrity, access and retention need separate design.

## Turn observations into regression tests

A practical implementation can begin with one workflow:

1. Define the task, permitted actions and the meaning of success.
2. Trace the model, retrieval, tools, checks and final business state under a common correlation scheme.
3. Collect basic latency, failures, token use and privacy-safe version metadata.
4. Build a reviewed test set, including cases where the right answer is to stop.
5. Measure results, procedure and review completion separately.
6. Investigate incidents and add approved examples to versioned regression tests.

A tool such as [Langfuse](https://langfuse.com/docs/observability/overview) offers LLM-oriented tracing, scores and dashboards, and its documentation describes a self-hosted option. It is one possible component, not a substitute for defining the task, protecting data or validating the scores.

The loop is the point: production behavior informs evaluation, and evaluation informs controlled changes. Observability does not make an LLM reliable by recording more text. It makes the system's evidence, decisions, failures and unresolved questions available for inspection.
