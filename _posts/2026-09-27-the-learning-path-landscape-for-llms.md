---
layout: post
title: The Learning Path Landscape for LLMs — A Map of Where to Go at Each Stage
description: "A stage-by-stage map of LLM learning resources, with a practical engineering roadmap and project milestones."
date: 2026-09-27 15:00:00 +1300
categories: [Personal]
tags: [LLM, machine learning, learning resources]
---

![A sequential roadmap from foundations through theory, architectural intuition, building, engineering at scale, and frontier research, with three topic branches at each stage](/assets/pic/llm-roadmap-expanded/01-six-stage-roadmap.png){: width="900" }

*The main line is a suggested sequence. The branches can be revisited as a project raises new questions; research is an optional destination.*

Learning large language models is not one uninterrupted staircase. A sequence helps you start, but the branches explain what to study when you encounter a new problem. This map preserves six learning stages, then adds a separate project route with resources and observable goals for each branch.

## The learning landscape

| Stage | Learner's State | Representative Solutions |
|---|---|---|
| Foundations | Needs Python, linear algebra, calculus, statistics | [DataCamp](https://www.datacamp.com/), [Khan Academy](https://www.khanacademy.org/), general CS coursework |
| Theoretical Framework | Systematically learning core ML/DL concepts | [Andrew Ng's ML/DL Specializations](https://www.coursera.org/specializations/deep-learning), [StatQuest](https://www.youtube.com/@statquest) |
| Architectural Intuition | Understanding *why* Transformers/LLMs are designed the way they are | [Jay Alammar](https://jalammar.github.io/), [3Blue1Brown](https://www.youtube.com/@3blue1brown), [StatQuest](https://www.youtube.com/@statquest) |
| Following Along, Building | Coding along with a video/book, implementing GPT/Transformer from scratch | [Andrej Karpathy — Zero to Hero](https://karpathy.ai/zero-to-hero.html), [Sebastian Raschka — Build a Large Language Model from Scratch](https://www.manning.com/books/build-a-large-language-model-from-scratch), [Umar Jamil](https://www.youtube.com/@umarjamilai), [Vizuara](https://www.youtube.com/@vizuara), [CodeEmporium](https://www.youtube.com/@CodeEmporium) |
| Engineering at Scale | Handling real engineering problems — out-of-memory errors, loss not converging, distributed training | [HuggingFace forums](https://discuss.huggingface.co/), [PyTorch forums](https://discuss.pytorch.org/), [Trelis Research](https://www.youtube.com/@TrelisResearch), [Abhishek Thakur](https://www.youtube.com/@abhishekkrthakur), [Sam Witteveen](https://www.youtube.com/@samwitteveenai), [James Briggs](https://www.youtube.com/@jamesbriggs), [Unsloth/Daniel Han](https://unsloth.ai/), [AI Anytime](https://www.youtube.com/@AIAnytime) |
| Frontier / Research Level | Reproducing papers, participating in research | [Original papers/arXiv](https://arxiv.org/), [Stanford CS25: Transformers United](https://web.stanford.edu/class/cs25/) (conference-style talks), [Karpathy's nanoGPT](https://github.com/karpathy/nanoGPT), [Yannic Kilcher](https://www.youtube.com/@YannicKilcher), [AI Coffee Break with Letitia](https://aicoffeebreak.com/), [Learn AI with Mu Li](https://space.bilibili.com/1567748478), [Machine Learning Street Talk](https://www.youtube.com/@MachineLearningStreetTalk), [The AI Epiphany](https://www.youtube.com/c/TheAiEpiphany), [Two Minute Papers](https://www.youtube.com/@TwoMinutePapers) |

These stages describe kinds of understanding, not job titles or strict prerequisites. An application developer can use an API while studying attention; a researcher can return to software testing while turning an experiment into a usable system. Engineering at scale includes application reliability and serving as well as model training.

## A practical route: from foundations to a deployed system

The six project phases below are a second way to navigate the landscape. They **do not correspond one-to-one** with the six stages above: theory, architectural intuition, implementation and evaluation recur across projects. Each cloud map groups a phase's branches; the labeled arrows show example connections, not mandatory dependencies.

The 24-week outline is a planning aid, not a promise of mastery or a required pace. A beginner may spend longer on fundamentals; an experienced developer may move faster through programming. The [LLM Engineering roadmap](https://github.com/tal7aouy/LLM-Engineering), the [language-model roadmap](https://machinelearningmastery.com/the-roadmap-for-mastering-language-models-in-2025/), and the [community LLM engineer roadmap](https://roadmap.sh/r/llm-engineer-ay1q6) offer other resource collections. The last is community-created, not verified by roadmap.sh. Use these as starting points, not a checklist of every tool to install.

The criteria below are suggested exercises, not universal hiring standards. Where a number of examples is suggested, change it to fit your time and task; record the actual cases and results. A criterion is evidence of practice, not proof of mastery or production readiness.

### Phase 1 — Foundations (suggested weeks 1–4)

![Phase 1 cloud map: Python and tooling, data and APIs, ML and evaluation, and Transformer intuition, with example connections](/assets/pic/llm-roadmap-expanded/02-phase-1-foundations.png){: width="900" }

*Phase 1: programming and data skills support experiments, while ML and Transformer concepts explain what the experiments use.*

- **Python and tooling.** Practice Python functions, environments, Git and tests. **Study:** [Python virtual environments](https://docs.python.org/3/tutorial/venv.html) and [Python errors and exceptions](https://docs.python.org/3/tutorial/errors.html). **Criterion:** Create a reproducible environment and a small CLI, with tests for a normal input and at least three invalid inputs.
- **Data and APIs.** Read tabular data, make HTTP requests, and handle JSON, timeouts and errors. **Study:** [pandas: reading and writing tabular data](https://pandas.pydata.org/docs/getting_started/intro_tutorials/02_read_write.html) and the [Requests quickstart](https://requests.readthedocs.io/en/latest/user/quickstart/). **Criterion:** Ingest a CSV and a mocked API response; test missing fields, an HTTP error and a timeout without using live credentials.
- **ML and evaluation.** Learn the difference between training, validation and test data, and why preprocessing must not leak information from evaluation examples. **Study:** [scikit-learn: cross-validation](https://scikit-learn.org/stable/modules/cross_validation.html) and [Train, Validate, Test](https://mlbook.explained.ai/bulldozer-testing.html), a chapter from a work-in-progress book. **Criterion:** Train a baseline and a model with preprocessing inside a pipeline; report the split, metric and held-out result without tuning on the test set.
- **Transformer intuition.** Follow tokens and embeddings through a model, then examine attention and next-token prediction. **Study:** [Google's Transformer overview](https://developers.google.com/machine-learning/crash-course/llm/transformers) and [3Blue1Brown's visual explanation](https://www.youtube.com/watch?v=wjZofJX0v4M) (video). **Criterion:** Explain next-token prediction and causal masking, and identify which earlier tokens a given position can attend to.

**Phase milestone:** Build a small service with a common interface for two model providers. Validate responses against a schema; handle a timeout and an invalid response; and test the interface with fixtures. Document provider differences rather than assuming options or models are interchangeable.

### Phase 2 — Applied LLM features and evaluation (suggested weeks 5–8)

![Phase 2 cloud map: prompt and context, structured outputs, evaluation design, and measurement and judges, with example connections](/assets/pic/llm-roadmap-expanded/03-phase-2-applied-llm-features-and-evaluation.png){: width="900" }

*Phase 2: define the task and output, evaluate examples, then use measured failures to revise the prompt and context.*

- **Prompt and context.** Compare instructions, examples and the information included in a request; longer context is not automatically better context. **Study:** [OpenAI prompt engineering](https://developers.openai.com/api/docs/guides/prompt-engineering.md) and [conversation state](https://developers.openai.com/api/docs/guides/conversation-state.md). **Criterion:** Compare two prompts on 20 fixed cases, including irrelevant or conflicting context; record per-case outcomes and token usage.
- **Structured outputs.** Define the expected fields and check them before downstream use. Valid structure does not establish factual correctness. **Study:** [structured model outputs](https://developers.openai.com/api/docs/guides/structured-outputs.md) and [JSON Schema basics](https://json-schema.org/learn/getting-started-step-by-step). **Criterion:** Define a schema and test at least 10 valid, invalid, refusal and incomplete-response fixtures; validate business rules separately.
- **Evaluation design.** Define the task, labels and success metric before choosing a system. Keep development examples separate from held-out tests. **Study:** [evaluation best practices](https://developers.openai.com/api/docs/guides/evaluation-best-practices.md) and [Claude Cookbook: building evals](https://platform.claude.com/cookbook/misc-building-evals). **Criterion:** Create a 30-case task-specific set covering ordinary, edge and failure cases; document expected outcomes, the split and a predefined metric.
- **Measurement and judges.** Track task errors, malformed responses, latency and cost. An LLM judge can help assess open-ended output, but its score is not ground truth. **Study:** [Claude Cookbook: grading methods](https://platform.claude.com/cookbook/misc-building-evals) and [Haystack model-based evaluation](https://docs.haystack.deepset.ai/docs/model-based-evaluation). **Criterion:** Grade 30 outputs using both a written human rubric and an automated judge; report agreement and inspect every disagreement.

**Phase milestone:** Build an extraction or classification pipeline with a repeatable evaluation command. Save the input set, versioned prompts and schemas, scoring method, errors, and measured cost and latency so a later change can be compared with the same baseline.

### Phase 3 — RAG and knowledge systems (suggested weeks 9–12)

![Phase 3 cloud map: ingestion and chunking, embeddings and indexes, retrieval and reranking, and grounded answers and evaluation, with example connections](/assets/pic/llm-roadmap-expanded/04-phase-3-rag-and-knowledge-systems.png){: width="900" }

*Phase 3: chunks become searchable representations, retrieval supplies evidence, and answers can be traced back to source material.*

- **Ingestion and chunking.** Load a small document collection, retain source identifiers and metadata, and compare ways to divide material. **Study:** [LangChain: chunk documents for retrieval](https://docs.langchain.com/oss/python/langchain/chunking) and [recursive text splitting](https://docs.langchain.com/oss/python/integrations/splitters/recursive_text_splitter). **Criterion:** Ingest a small corpus, compare two chunking settings, and verify that each returned chunk retains its source metadata.
- **Embeddings and indexes.** Represent documents and queries as vectors, then study what an index does and which settings affect retrieval. **Study:** [Sentence Transformers: semantic search](https://sbert.net/examples/sentence_transformer/applications/semantic-search/) and [Hugging Face: text embeddings and semantic search](https://www.youtube.com/watch?v=OATCgQtNX2o) (video). **Criterion:** Index a corpus and query it with 20 labeled questions; report recall@5 and the embedding model and index settings.
- **Retrieval and reranking.** Compare keyword, vector and hybrid search; investigate reranking when the evaluation identifies a reason to do so. **Study:** [Sentence Transformers: retrieve and rerank](https://sbert.net/examples/sentence_transformer/applications/retrieve_rerank/) and [FAISS](https://github.com/facebookresearch/faiss). **Criterion:** Compare retrieval alone with retrieval plus reranking on the same labeled queries; report recall@5 and reranking latency without assuming an improvement.
- **Grounded answers and evaluation.** A retrieved passage is evidence to inspect, not a guarantee of a correct answer. Separate retrieval failures from unsupported generation. **Study:** [OpenAI citation formatting](https://developers.openai.com/api/docs/guides/citation-formatting.md) and [Haystack's model-based faithfulness evaluator](https://docs.haystack.deepset.ai/docs/faithfulnessevaluator). **Criterion:** On 20 answerable and unanswerable questions, manually check citation support and abstentions; report both separately from any automated judge score.

**Phase milestone:** Build document question answering with citations. Prepare questions with labeled relevant passages, report retrieval precision and recall at a stated cutoff, and separately assess whether generated claims are supported by the cited passages. Record what happens when the collection lacks an answer.

### Phase 4 — Agents, tools and protocols (suggested weeks 13–16)

![Phase 4 cloud map: tools and permissions, state and recovery, human approval, and protocols and interoperability, with example connections](/assets/pic/llm-roadmap-expanded/05-phase-4-agents-tools-and-protocols.png){: width="900" }

*Phase 4: a workflow connects tools to state, review and interfaces; permissions remain an application responsibility.*

- **Tools and permissions.** Define each tool's inputs and allowed actions; validate requests and enforce access outside the model. **Study:** [OpenAI function calling](https://developers.openai.com/api/docs/guides/function-calling) and [guardrails and approvals](https://developers.openai.com/api/docs/guides/agents/guardrails-approvals). **Criterion:** Implement two schema-validated tools; tests must allow an authorized call and reject malformed arguments and an unauthorized action.
- **State and recovery.** Decide what to persist, how to resume, and how to avoid repeating an external side effect. **Study:** [LangGraph persistence](https://docs.langchain.com/oss/python/langgraph/persistence) and [checkpointers](https://docs.langchain.com/oss/python/langgraph/checkpointers). **Criterion:** Stop and restart a checkpointed workflow; verify it completes with restored state and without duplicating a test side effect.
- **Human approval.** Put review before consequential actions, and design explicit rejection and timeout behavior. **Study:** [LangGraph interrupts](https://docs.langchain.com/oss/python/langgraph/interrupts) and [LangChain's interrupt walkthrough](https://www.youtube.com/watch?v=6t7YJcEFUIY) (video). **Criterion:** Demonstrate approve, reject and timeout paths; assert that no side effect occurs before approval or after rejection or timeout.
- **Protocols and interoperability.** Study protocols when a concrete integration needs them; a shared interface does not itself grant authority or make tool execution safe. **Study:** [MCP architecture](https://modelcontextprotocol.io/specification/latest/architecture.md) and [build an MCP server](https://modelcontextprotocol.io/docs/develop/build-server). **Criterion:** Connect one server to two compatible clients; verify discovery, a successful tool call and a handled invalid request, and record versions.

**Phase milestone:** Build a research or support-triage workflow with a read-only tool, a controlled action, an approval step and a failure path. Test invalid arguments, unavailable services, duplicate requests and recovery. Document what the system is allowed to do and what remains a human decision.

### Phase 5 — Model adaptation and serving (suggested weeks 17–20)

![Phase 5 cloud map: data and baselines, LoRA and QLoRA, inference serving, and performance and quantization, with example connections](/assets/pic/llm-roadmap-expanded/06-phase-5-model-adaptation-and-serving.png){: width="900" }

*Phase 5: data and baselines inform adaptation; a served model can then be benchmarked and evaluated again.*

- **Data and baselines.** Inspect, clean and version data before changing model weights; choose a metric and establish a baseline. **Study:** [Hugging Face: inspect and transform datasets](https://huggingface.co/learn/llm-course/en/chapter5/3) and [Deep Learning, Chapter 11: Practical Methodology](https://www.deeplearningbook.org/contents/guidelines.html) (book; general ML). **Criterion:** Version a dataset, document train/validation/test splits and leakage checks, and report a baseline on a held-out test set.
- **LoRA and QLoRA.** Examine parameter-efficient fine-tuning, where adapters can be trained while most base-model parameters remain fixed; QLoRA combines an adapter approach with a quantized base. **Study:** [PEFT LoRA guide](https://huggingface.co/docs/peft/main/en/conceptual_guides/lora) and [PEFT quantization](https://huggingface.co/docs/peft/developer_guides/quantization). The first is the development-version guide. **Criterion:** Train and reload a LoRA or QLoRA adapter; report trainable parameter count, peak memory and a held-out metric against the unchanged base.
- **Inference serving.** Run a model behind an interface and identify the behavior and failures a client must handle. **Study:** [vLLM quickstart](https://docs.vllm.ai/en/v0.6.0/getting_started/quickstart.html) and [vLLM OpenAI-compatible server](https://docs.vllm.ai/en/v0.8.2/serving/openai_compatible_server.html). These guides describe different historical versions; use documentation matching the version you install. **Criterion:** Serve a model locally and pass model-list and generation requests; record the model, software version and one handled error.
- **Performance and quantization.** Investigate quantization, KV caching and batching on a stated workload; settings can change quality as well as resource use. **Study:** [Transformers: choosing a quantization method](https://huggingface.co/docs/transformers/quantization/selecting) and [vLLM benchmark CLI](https://docs.vllm.ai/en/latest/benchmarking/cli) (developer-preview documentation). **Criterion:** Compare unquantized and quantized versions on the same hardware, prompts and concurrency; report quality, peak memory, throughput and latency without assuming quantization is faster.

**Phase milestone:** Choose one route: adapt a small open-weight model and compare it with an unchanged baseline on held-out examples, **or** serve one locally and benchmark throughput and latency under a stated workload. Record hardware, model, configuration, measurement method, errors and limitations. Fine-tuning is not required for every application.

### Phase 6 — Production, security and specialization (suggested weeks 21–24+)

![Phase 6 cloud map: observability and reliability, security and prompt injection, release and governance, and specialization and research, with example connections](/assets/pic/llm-roadmap-expanded/07-phase-6-production-security-and-specialization.png){: width="900" }

*Phase 6: operational signals and security assessment inform release decisions and future areas of study.*

- **Observability and reliability.** Trace requests across model and tool calls, monitor failures and latency, and decide what information should not enter logs. **Study:** [OpenTelemetry observability primer](https://opentelemetry.io/docs/concepts/observability-primer) and [OpenTelemetry agent demo](https://opentelemetry.io/docs/demo/services/agent), including its content-recording settings. **Criterion:** Trace one request through model and tool spans, measure error rate and latency, and trigger an alert with a deliberately injected failure.
- **Security and prompt injection.** Test untrusted input and retrieved text as potential instruction sources; enforce permissions outside the model. **Study:** [OWASP prompt injection](https://genai.owasp.org/llm2026/llm012026-prompt-injection) and the [OWASP prevention cheat sheet](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html). **Criterion:** Run a documented harmless direct and indirect injection test set against instrumented tools; report successes and failures, and verify unauthorized actions are blocked. A finite test set cannot prove immunity.
- **Release and governance.** Assign owners and review risks, evaluation results, approval and rollback before releasing a change. **Study:** [NIST's Generative AI Profile](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf), a voluntary risk-management resource, and [MLflow model registry workflows](https://mlflow.org/docs/latest/ml/model-registry/workflow). **Criterion:** Produce a release record with owner, risk assessment, evaluation and approval; promote a version, then demonstrate rollback to the recorded prior version.
- **Specialization and research.** Choose depth based on the problems you want to solve: evaluation, adaptation, inference, application platforms or research. **Study:** [TRL GRPO trainer](https://huggingface.co/docs/trl/main/en/grpo_trainer) and the [GRPO cookbook](https://huggingface.co/learn/cookbook/fine_tuning_llm_grpo_trl) as one optional research track, not a requirement for every practitioner. **Criterion:** Reproduce a bounded experiment or baseline and report dataset, compute, configuration, held-out metric and limitations. Improvement is not required.

**Phase milestone:** Prepare a project handover with **Problem → Architecture → Evals → Limitations → Results**. Include a threat model, known failure cases, a rollback or recovery plan, and the conditions under which a human must take over. State what was actually tested; a complete README is not proof that a system is production-ready.

## How to use the maps

The main roadmap helps answer **what should I learn next?** Each cloud map identifies the branches within a practical phase and gives examples of how they connect. Move back and forth: if a RAG project returns irrelevant passages, revisit retrieval and evaluation; if serving is too slow, study the runtime and measurement setup; if an agent acts on the wrong instruction, revisit trust boundaries before adding another agent.

What strikes me most about this landscape is not any single resource — it is how densely covered much of the path is. Foundations through follow-along implementation has many excellent teachers. The harder, messier engineering and research work has real, if more scattered, communities and content. The useful question is not whether to finish every branch, but which branch the next problem asks you to understand.
