---
layout: post
title: The Learning Path Landscape for LLMs — A Map of Where to Go at Each Stage
description: "A stage-by-stage map of LLM learning resources, with a practical engineering roadmap and project milestones."
date: 2026-09-27 15:00:00 +1300
categories: [Personal]
tags: [LLM, machine learning, learning resources]
---

![Mind map connecting six LLM learning stages: foundations, theory, architectural intuition, building, engineering at scale, and frontier research](/assets/pic/llm-learning-mindmap.png){: width="900" }

*The six stages are connected areas of learning, not gates that must be completed in a fixed order.*

Learning large language models isn't one long staircase — it's a series of distinct stages, each with its own state of mind and its own best resources. Here is a map of that path, followed by one practical route through it for someone who wants to build LLM applications.

## The learning landscape

| Stage | Learner's State | Representative Solutions |
|---|---|---|
| Foundations | Needs Python, linear algebra, calculus, statistics | [DataCamp](https://www.datacamp.com/), [Khan Academy](https://www.khanacademy.org/), general CS coursework |
| Theoretical Framework | Systematically learning core ML/DL concepts | [Andrew Ng's ML/DL Specializations](https://www.coursera.org/specializations/deep-learning), [StatQuest](https://www.youtube.com/@statquest) |
| Architectural Intuition | Understanding *why* Transformers/LLMs are designed the way they are | [Jay Alammar](https://jalammar.github.io/), [3Blue1Brown](https://www.youtube.com/@3blue1brown), [StatQuest](https://www.youtube.com/@statquest) |
| Following Along, Building | Coding along with a video/book, implementing GPT/Transformer from scratch | [Andrej Karpathy — Zero to Hero](https://karpathy.ai/zero-to-hero.html), [Sebastian Raschka — Build a Large Language Model from Scratch](https://www.manning.com/books/build-a-large-language-model-from-scratch), [Umar Jamil](https://www.youtube.com/@umarjamilai), [Vizuara](https://www.youtube.com/@vizuara), [CodeEmporium](https://www.youtube.com/@CodeEmporium) |
| Engineering at Scale | Handling real engineering problems — out-of-memory errors, loss not converging, distributed training | [HuggingFace forums](https://discuss.huggingface.co/), [PyTorch forums](https://discuss.pytorch.org/), [Trelis Research](https://www.youtube.com/@TrelisResearch), [Abhishek Thakur](https://www.youtube.com/@abhishekkrthakur), [Sam Witteveen](https://www.youtube.com/@samwitteveenai), [James Briggs](https://www.youtube.com/@jamesbriggs), [Unsloth/Daniel Han](https://unsloth.ai/), [AI Anytime](https://www.youtube.com/@AIAnytime) |
| Frontier / Research Level | Reproducing papers, participating in research | [Original papers/arXiv](https://arxiv.org/), [Stanford CS25: Transformers United](https://web.stanford.edu/class/cs25/) (conference-style talks), [Karpathy's nanoGPT](https://github.com/karpathy/nanoGPT), [Yannic Kilcher](https://www.youtube.com/@YannicKilcher), [AI Coffee Break with Letitia](https://aicoffeebreak.com/), [Learn AI with Mu Li](https://space.bilibili.com/1567748478), [Machine Learning Street Talk](https://www.youtube.com/@MachineLearningStreetTalk), [The AI Epiphany](https://www.youtube.com/c/TheAiEpiphany), [Two Minute Papers](https://www.youtube.com/@TwoMinutePapers) |

These stages describe what the learner is trying to understand. They are not job titles or prerequisites for one another. An application developer can build with an API while studying attention; a researcher may need to return to software testing when turning an experiment into a usable system. Engineering at scale includes application reliability and serving as well as training larger models. Frontier work is an option, not a required final exam.

## A practical route: from foundations to a deployed system

The map above describes *kinds* of learning. The following six phases describe one possible *sequence of projects*. They do not correspond one-to-one with the six stages: theory, architectural intuition, implementation and evaluation recur throughout.

The 24-week outline is a planning aid, not a promise of mastery or a required pace. It assumes regular practice; a beginner may spend longer on fundamentals, while an experienced developer may move faster through the programming material. The [LLM Engineering roadmap](https://github.com/tal7aouy/LLM-Engineering) offers another project-oriented sequence; this [language-model roadmap](https://machinelearningmastery.com/the-roadmap-for-mastering-language-models-in-2025/) covers foundations, architecture, application development and deployment. Use them as resource collections, not a checklist of every tool to install. The [interactive LLM engineer roadmap](https://roadmap.sh/r/llm-engineer-ay1q6) is another reference; its interactive content was not available during this review.

### Phase 1 — Foundations (suggested weeks 1–4)

Build the programming habits that make experiments repeatable: Python, Git, basic SQL, HTTP APIs, asynchronous calls, tests and error handling. In parallel, review supervised learning, training versus evaluation, and the difference between fitting a model and using one.

Learn enough model vocabulary to follow data through an application: tokens, context windows, embeddings, attention and the broad role of a Transformer. [PyTorch's basic workflow](https://docs.pytorch.org/tutorials/beginner/basics/intro.html) is a practical introduction to tensors, model construction and optimization. You do not need to derive every equation before making your first request, but you should know that an API response can fail, cost money, or contain output your program cannot use.

**Milestone:** Build a small service with a common interface for two model providers. Validate the response against a schema; handle a timeout and an invalid response; and test the interface with fixtures rather than live credentials. Document the providers' differences instead of assuming their models and options are interchangeable.

### Phase 2 — Applied LLM features and evaluation (suggested weeks 5–8)

Start with a narrow task such as extracting fields from documents or classifying support messages. Compare simple instructions and a few examples, specify the output structure, and check the returned data before using it. Context engineering includes deciding which instructions, examples and external information to supply — not simply making a prompt longer.

Create a small labeled development set and keep separate held-out examples for checking the final approach. Track task-specific errors, malformed output, cost and latency. [OpenAI Evals](https://github.com/openai/evals) is one example of a framework for defining evaluations; a small custom test suite can also be enough to begin. A model used as a judge can help triage open-ended outputs, but compare its judgments with human-labeled examples and inspect disagreements; a judge's score is not ground truth.

**Milestone:** Build an extraction or classification pipeline with a repeatable evaluation command. Save the input set, versioned prompts and schemas, scoring method, errors, and measured cost and latency so a later change can be compared with the same baseline.

### Phase 3 — RAG and knowledge systems (suggested weeks 9–12)

Move beyond information supplied directly in a prompt. Ingest a small document collection, preserve document identifiers and metadata, split the material into chunks, and compare keyword, embedding-based and hybrid retrieval. [FAISS](https://github.com/facebookresearch/faiss) is one library for exploring vector similarity search and index tradeoffs. Add reranking or query transformations only when the evaluation shows a reason to do so.

A retrieved passage is evidence to inspect, not a guarantee that an answer is correct. Keep source references visible; test questions with missing or conflicting evidence as well as questions whose answers are present. Separate retrieval failures from generation failures.

**Milestone:** Build document question answering with citations. Prepare questions with labeled relevant passages, report retrieval precision and recall at a stated cutoff, and separately review whether generated claims are actually supported by the cited passages. Record what happens when the collection does not contain the answer.

### Phase 4 — Agents, tools and protocols (suggested weeks 13–16)

Give a workflow a small set of explicit tools and decide which actions can happen automatically. Learn how the application validates tool arguments, stores state, handles failures, resumes work, and asks for human approval before consequential actions. A simple deterministic workflow is often the right baseline before adding an open-ended agent loop.

Explore interoperability protocols such as [MCP](https://github.com/modelcontextprotocol/modelcontextprotocol) and agent-to-agent patterns when there is a concrete integration to support. A protocol defines an interface; it does not by itself decide who is authorized to use a tool or make the resulting action safe.

**Milestone:** Build a research or support-triage workflow with a read-only tool, a controlled action, a visible approval step, and a failure path. Test invalid tool arguments, unavailable services, duplicate requests and recovery. Document what the system is allowed to do and what remains a human decision.

### Phase 5 — Model adaptation and serving (suggested weeks 17–20)

Start with data quality and a baseline before changing model weights. Learn the difference between prompting, retrieval and fine-tuning, then examine parameter-efficient methods such as LoRA and QLoRA; the [PEFT project](https://github.com/huggingface/peft) is a practical starting point. Keep evaluation examples separate from the data used to choose or train an approach, and compare a candidate with the same baseline and task.

The serving track asks a different question: how to run a model within available hardware and service constraints. Explore quantization, KV caching, batching and an inference runtime such as [vLLM](https://github.com/vllm-project/vllm); measure their effects for the actual model, workload and hardware rather than assuming that a setting always improves performance.

**Milestone:** Choose one route: adapt a small open-weight model and compare it with an unchanged baseline on held-out examples, **or** serve one locally and benchmark throughput and latency under a stated workload. Record hardware, model, configuration, measurement method, errors and limitations. Fine-tuning is not required for every application.

### Phase 6 — Production, security and specialization (suggested weeks 21–24+)

Revisit the earlier projects as systems others might rely on. Add tracing that avoids unnecessary sensitive content, monitor errors and cost, define timeouts and fallback behavior, and document how to roll back a change. Check how your application handles untrusted instructions in retrieved content and tool outputs; test boundaries and failure cases rather than assuming a prompt is a security control.

Choose a depth track based on the problems you want to solve: model adaptation, inference systems, application platforms, evaluation, or research. Research-oriented learners can go back to the architecture and theory branches, reproduce a result, and explain which parts they could and could not reproduce.

**Milestone:** Prepare a project handover with **Problem → Architecture → Evals → Limitations → Results**. Include a short threat model, known failure cases, a rollback or recovery plan, and the conditions under which a human must take over. State what was actually tested; a complete README is not proof that a system is production-ready.

## How to use both maps

The mind map helps answer **what should I learn next?** The project route helps answer **what can I build to practice it?** Move between them rather than treating either as a ladder. If a RAG project returns irrelevant passages, revisit retrieval and evaluation. If serving is too slow, study the runtime and measurement setup. If an agent acts on the wrong instruction, revisit trust boundaries and tool permissions before adding another agent.

What strikes me most about this landscape isn't any single resource — it's how densely covered most of the path is. Foundations through follow-along implementation is a well-trodden highway, competed over by some of the best educators in the field. The harder, messier engineering and research work has real, if more scattered, communities and content. The useful question is not whether to finish every branch, but which branch the next problem asks you to understand.
