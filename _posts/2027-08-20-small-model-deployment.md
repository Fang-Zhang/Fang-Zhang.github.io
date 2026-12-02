---
title: "Five Ways to Deploy a Small Language Model"
date: 2027-08-20 06:00:00 +1200
categories: [Tech, AI/ML]
tags: [small language models, model deployment, inference, AI systems, infrastructure]
description: "From a local model on a laptop to shared services and routed workflows, deployment determines where data, cost and responsibility go."
---

A small language model can run inside a desktop application, on a phone, behind an internal company API, or as one component in a larger workflow. The same model may be suitable for one of these arrangements and unsuitable for another.

Deployment is more than placing weights on a machine. It determines where data travels, how requests are handled, what happens when the model is wrong, and who maintains the service. This post examines five illustrative patterns and follows one document-processing task through a complete system. The patterns can be combined: a batch job can run on a laptop or a shared server, and a routed workflow can use local or hosted models.

![Five combinable small-model deployment patterns](/assets/pic/small-model-deployment.png)
_These are illustrative configurations, not mutually exclusive categories. A model's location and the way a workflow uses it are separate decisions._

## Start with the layers

A model deployment typically has several distinct layers:

```text
Application or batch job
    -> Model interface
    -> Inference engine
    -> Model weights and runtime state
    -> CPU, GPU or device accelerator
```

The **model** is the trained artifact. The **inference engine** loads the weights and performs the calculations. The **interface** lets an application send inputs and receive results; it may be a function call, an operating-system framework or an HTTP API.

The surrounding application handles the business task. It may retrieve documents, check permissions, validate results and decide whether to escalate. Those responsibilities do not disappear when an inference engine returns an answer.

## 1. A local model on a personal computer

The simplest arrangement keeps both the application and the model on the same machine:

```text
Desktop application
    -> Local model service
    -> Model running on the computer
    -> Result returned to the application
```

The [llama.cpp project](https://github.com/ggml-org/llama.cpp) provides an inference engine for a range of hardware and describes a local API server. Its examples use models in GGUF format. [Ollama's documentation](https://docs.ollama.com/api/introduction) describes a local API for downloaded models and also supports cloud models. A local API call is therefore not, by itself, proof that every configured model runs locally; the actual model and route matter.

This setup works well for experimentation, personal document processing and low-concurrency tools. It can reduce reliance on a network connection during inference. It also exposes resource limits directly: available memory, processor speed, context length, battery and competing applications affect the experience.

A local model service should not be exposed to a wider network by accident. The application still needs to decide what to log, which files the model can receive and whether any fallback sends data elsewhere. Local inference does not make those decisions automatically.

## 2. A model embedded in a device

A mobile application may use a model through an operating-system framework rather than managing its own model server:

```text
Mobile application
    -> Device framework
    -> On-device model and accelerator
    -> Result returned to the application
```

[Apple's 2025 foundation-model update](https://machinelearning.apple.com/research/apple-foundation-models-2025-updates) describes an approximately 3-billion-parameter on-device model, a separate server-based model, and a framework through which developers can access the on-device model. This is a documented product design, not evidence that every task or request is handled on the device.

The deployment priorities differ from a desktop experiment. A device shares memory with other applications, has a battery and operates under thermal limits. Downloads, model updates, device compatibility and offline behavior all become product decisions. A model that fits on one device may not provide the same latency or capabilities on another.

On-device processing can keep particular inputs from leaving the device for that inference step. The full application may still synchronize data, send telemetry or use cloud fallback. Privacy depends on the complete data path and retention policy, not only on where one model call runs.

## 3. A shared model service inside an organization

When several applications need the same capability, a model can be operated as a shared service:

```text
Document app --\
Search app -----> Internal gateway -> Model service -> CPU / GPU server
Support app ---/
```

The gateway can authenticate callers, apply access policies and limit traffic. The model service loads the model and handles inference. An application can then use the result within its own workflow.

For example, an internal document system could submit extracted text to a model for tagging. A separate service could validate the returned tags before saving them. This is an illustrative design, not a measured deployment.

[vLLM's serving documentation](https://docs.vllm.ai/en/stable/serving/online_serving/openai_compatible_server/) describes an HTTP server with OpenAI-compatible interfaces; llama.cpp also offers a server. An API with a familiar shape can reduce integration work, but compatible endpoints do not guarantee identical model behavior, supported features or security settings.

A shared service introduces operational responsibilities:

- **Capacity:** control concurrency, queue excess requests and account for memory used by long inputs.
- **Isolation:** authenticate callers, restrict network exposure and separate permissions between applications.
- **Versioning:** record the model, quantization, engine, prompt and relevant configuration used for each result.
- **Operations:** monitor failures and latency, prepare rollback, and assign an owner for upgrades and incidents.

These are costs of the deployment. Replacing a per-call provider bill with an internal server does not eliminate infrastructure or maintenance work. Conversely, an internal service can provide more control over where inference runs when the organization can operate it effectively.

## 4. A routed workflow with a stronger model or a human

Small models are often part of a decision path rather than the only model in the system:

```text
Request -> Small model -> Checks and routing
                              |-> Return a result
                              |-> Escalate to a stronger model
                              |-> Human review or stop
```

A support application might use a small model to classify a request, retrieve the relevant policy and draft a response. A rule could require review when a required document is missing. A stronger model could handle selected ambiguous cases. A request involving account changes could require separate authorization.

The routing decision deserves its own evaluation. Two errors matter:

- **Unnecessary escalation:** easy cases are sent onward, reducing savings and potentially increasing latency.
- **Missed escalation:** difficult or unsafe cases are treated as routine and returned without the intended review.

A model's statement that it is confident is a signal to test, not a guarantee of correctness. Rules, independent checks and calibrated measures can contribute to routing, but each can miss failures too. A human-review queue is not proof that a person actually caught every error.

Fallback also changes the data boundary. If the stronger model is hosted by a third party, a locally processed request may still leave the organization during escalation. Sending it onward should be subject to the applicable data policy and permissions.

## 5. Offline batch processing

Many tasks do not require a person to wait for an immediate answer. Historical documents can be processed through a queue:

```text
Document collection -> Queue -> Batch inference
                               -> Validate -> Store or review
```

Examples include tagging an archive, extracting fields from reports and preparing documents for search. The useful question is not only how quickly one response appears, but how many items the system completes reliably for a given resource budget.

A batch pipeline should record which inputs were processed, which failed and which require review. It needs a restart policy, a way to avoid duplicate writes on retries, and versioned results when the model or input documents change. Batch processing can run on a single computer, an internal server or a hosted service; it is a workflow pattern rather than a location.

## The complete path: extracting contract fields

Consider a hypothetical contract-processing system. Its task is to extract the parties, dates and amounts for review. The example is a design sketch, not an experiment or a production performance claim.

**First, prepare the document.** The system receives a PDF, checks access permissions, extracts text or performs OCR, and records the document version. A model cannot recover the correct clause from a page that OCR never transcribed correctly.

**Second, produce a candidate.** A small model receives relevant text and returns structured fields with references to source passages. Structured output makes downstream processing easier; valid JSON does not make the extracted facts correct.

**Third, check what can be checked.** Software can verify that dates parse, required fields exist and referenced passages are present. It can compare the returned version with the expected document version. These checks do not prove that the correct clause was selected or that a document's asserted provenance is authentic.

**Fourth, decide what happens next.** Cases meeting the application's criteria enter a queue for the next authorized step. Missing fields, conflicting dates and high-risk cases go to review or stop. If a cloud model is used for escalation, its access to the document is a separate policy decision.

**Finally, monitor outcomes.** The service records versions and decision paths while limiting sensitive logs. A team samples real cases, measures extraction errors and tracks what happens after review. Updating the model, OCR component or document templates requires regression testing: each can change the final result.

The model is one component in this chain. A correct answer requires the right document, adequate extraction, an appropriate prompt, a useful model, effective checks and an authorized next action.

## Choose hardware for the workload, not the label

Parameter count is a starting point for sizing, not a full memory requirement. A four-billion-parameter model represented at exactly four bits per parameter would use 2.0 GB for raw weights in decimal units. Real deployment also needs quantization metadata, runtime buffers and state for the context. Concurrent requests add pressure, and some values may be stored at higher precision.

The [PagedAttention paper's abstract](https://arxiv.org/abs/2309.06180) highlights a related serving problem: the key-value cache for each request changes dynamically, and inefficient memory management can limit batching. Its authors propose PagedAttention to manage that cache more efficiently. The paper does not establish a universal speedup for every small model or device.

Test the intended model on the intended hardware using realistic input lengths, output lengths and concurrency. Measure memory, time to first token, end-to-end latency and throughput. A model that fits can still be too slow for an interactive task; a system with good single-request latency can still fail under concurrent load. Quantization can help with resource use, but its effect on task quality must also be measured.

## Operate the task, not just the model

A deployment needs more than an uptime dashboard. Measurements should connect the service to its intended outcome:

- **System:** latency, queue depth, throughput, memory use and service errors.
- **Model:** invalid outputs, field errors and abstentions on reviewed examples.
- **Workflow:** escalation, missed escalation, review completion and time to resolution.
- **Business:** correctly completed tasks, rework and the cost of errors.

An HTTP success response means the service replied. It does not mean the extracted amount is correct or that a reviewer acted. Likewise, an escalation count says how many cases were routed, not how many problematic cases were missed. Representative evaluation and ongoing sampling are needed to connect infrastructure metrics to actual outcomes.

The choice between local, shared, routed and batch deployment is ultimately a choice about boundaries. Where does data travel? Which component is allowed to act? Who can inspect and change the system? What happens when its answer is wrong?

A successful deployment answers those questions before treating the model's output as a completed task.
