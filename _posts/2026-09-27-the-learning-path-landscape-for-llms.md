---
layout: post
title: The Learning Path Landscape for LLMs — A Map of Where to Go at Each Stage
description: "A stage-by-stage map of LLM learning resources, with a practical engineering roadmap and project milestones."
date: 2026-09-27 15:00:00 +1300
categories: [Personal]
tags: [LLM, machine learning, learning resources]
---

![A six-stage roadmap from foundations and theoretical framework through architectural intuition, building, engineering at scale, and frontier research](/assets/pic/llm-roadmap-aligned/01-six-stage-roadmap.png){: width="900" }

*The main line is a suggested sequence. The branches can be revisited as a project raises new questions; research is an optional destination.*

Learning large language models is not one uninterrupted staircase. A sequence helps you start, but the branches explain what to study when you encounter a new problem. This map uses the same six stages for the landscape and the practical learning guide below.

## The learning landscape

| Stage | Learner's State | Representative Solutions |
|---|---|---|
| Foundations | Needs Python, linear algebra, calculus, statistics | [DataCamp](https://www.datacamp.com/), [Khan Academy](https://www.khanacademy.org/), general CS coursework |
| Theoretical Framework | Systematically learning core ML/DL concepts | [Andrew Ng's ML/DL Specializations](https://www.coursera.org/specializations/deep-learning), [StatQuest](https://www.youtube.com/@statquest) |
| Architectural Intuition | Understanding *why* Transformers/LLMs are designed the way they are | [Jay Alammar](https://jalammar.github.io/), [3Blue1Brown](https://www.youtube.com/@3blue1brown), [StatQuest](https://www.youtube.com/@statquest) |
| Following Along, Building | Coding along with a video/book, implementing GPT/Transformer from scratch | [Andrej Karpathy — Zero to Hero](https://karpathy.ai/zero-to-hero.html), [Sebastian Raschka — Build a Large Language Model from Scratch](https://www.manning.com/books/build-a-large-language-model-from-scratch), [Umar Jamil](https://www.youtube.com/@umarjamilai), [Vizuara](https://www.youtube.com/@vizuara), [CodeEmporium](https://www.youtube.com/@CodeEmporium) |
| Engineering at Scale | Handling real engineering problems — out-of-memory errors, loss not converging, distributed training | [HuggingFace forums](https://discuss.huggingface.co/), [PyTorch forums](https://discuss.pytorch.org/), [Trelis Research](https://www.youtube.com/@TrelisResearch), [Abhishek Thakur](https://www.youtube.com/@abhishekkrthakur), [Sam Witteveen](https://www.youtube.com/@samwitteveenai), [James Briggs](https://www.youtube.com/@jamesbriggs), [Unsloth/Daniel Han](https://unsloth.ai/), [AI Anytime](https://www.youtube.com/@AIAnytime) |
| Frontier / Research Level | Reproducing papers, participating in research | [Original papers/arXiv](https://arxiv.org/), [Stanford CS25: Transformers United](https://web.stanford.edu/class/cs25/) (conference-style talks), [Karpathy's nanoGPT](https://github.com/karpathy/nanoGPT), [Yannic Kilcher](https://www.youtube.com/@YannicKilcher), [AI Coffee Break with Letitia](https://aicoffeebreak.com/), [Learn AI with Mu Li](https://space.bilibili.com/1567748478), [Machine Learning Street Talk](https://www.youtube.com/@MachineLearningStreetTalk), [The AI Epiphany](https://www.youtube.com/c/TheAiEpiphany), [Two Minute Papers](https://www.youtube.com/@TwoMinutePapers) |

These stages describe kinds of understanding, not job titles or strict prerequisites. An application developer can use an API while studying attention; a researcher can return to software testing while turning an experiment into a usable system. Engineering at scale includes application reliability and serving as well as model training. Research is a distinct, optional direction: building an application is useful practice but is not itself evidence of a research contribution.

## A practical guide to the six stages

Each phase below corresponds to the stage of the same name in the landscape. The branch tables connect a learning objective to starting resources and an observable exercise; the milestone brings the branches together. The maps show connections, not mandatory dependencies. Revisit earlier stages when a later problem exposes a gap.

The exercises are suggestions, not universal hiring standards or proof of mastery. Adjust their scope to your background, hardware and goal, and record what you actually tested. A **24-week plan**, if useful, can structure an optional applied project: choose a limited problem, budget time for a baseline, iteration and evaluation, and adjust as you learn. It is not a timeline for the six stages, a prerequisite, or a promise of mastery.

The [LLM Engineering roadmap](https://github.com/tal7aouy/LLM-Engineering), the [language-model roadmap](https://machinelearningmastery.com/the-roadmap-for-mastering-language-models-in-2025/), and the [community LLM engineer roadmap](https://roadmap.sh/r/llm-engineer-ay1q6) offer other resource collections. The last is community-created, not verified by roadmap.sh. Treat all three as starting points, not a checklist of every tool to install.

### Phase 1 — Foundations

![Phase 1 mind map showing Python and tooling, linear algebra, calculus and optimization, and probability and statistics](/assets/pic/llm-roadmap-aligned/02-phase-1-foundations.png){: width="900" }

*Phase 1: programming gives you a way to experiment; mathematical foundations help you understand what the experiments calculate.*

| Branch | Learning objectives | Starting resources | Observable criteria |
|---|---|---|---|
| Python and tooling | Write functions, work with files, use isolated environments, Git and basic tests. | [Python virtual environments](https://docs.python.org/3/tutorial/venv.html); [Python errors and exceptions](https://docs.python.org/3/tutorial/errors.html); [DataCamp](https://www.datacamp.com/) | Create an environment and a small command-line program; document setup and test a normal input and several invalid inputs. |
| Linear algebra | Work with vectors, matrices, shapes, matrix multiplication and dot products; connect them to batches of numerical inputs. | [Khan Academy](https://www.khanacademy.org/); [3Blue1Brown](https://www.youtube.com/@3blue1brown) | Calculate a small matrix product by hand and in Python; annotate the input and output shapes and explain a dot product. |
| Calculus and optimization | Understand derivatives, the chain rule, gradients and the idea of minimizing an objective. | [Khan Academy](https://www.khanacademy.org/); [3Blue1Brown](https://www.youtube.com/@3blue1brown) | Differentiate a simple composed function, compare its derivative with a numerical approximation, and show how one gradient step changes its value. |
| Probability and statistics | Describe distributions, conditional probability, sampling variability and summary statistics. | [Khan Academy](https://www.khanacademy.org/); [StatQuest](https://www.youtube.com/@statquest) | Simulate repeated samples from a stated distribution, summarize the results and explain why a sample estimate can differ from the underlying value. |

**Phase milestone:** Build a small reproducible Python notebook or program that loads a dataset, computes summary statistics and a matrix operation, and illustrates one gradient step. Include environment instructions, checks and an explanation of what each result means.

### Phase 2 — Theoretical Framework

![Phase 2 mind map showing core machine learning, neural networks, training and optimization, and evaluation and generalization](/assets/pic/llm-roadmap-aligned/03-phase-2-theoretical-framework.png){: width="900" }

*Phase 2: models, training and evaluation form a connected framework for understanding whether a learned system works beyond its training examples.*

| Branch | Learning objectives | Starting resources | Observable criteria |
|---|---|---|---|
| Core machine learning | Distinguish supervised and unsupervised learning, features, targets, objectives and baselines. | [Andrew Ng's ML/DL Specializations](https://www.coursera.org/specializations/deep-learning); [StatQuest](https://www.youtube.com/@statquest) | State the inputs, target and task for a small dataset; compare a simple baseline with a trained model using a stated metric. |
| Neural networks | Follow a forward pass through layers and nonlinear activations; explain parameters, predictions and loss. | [Andrew Ng's ML/DL Specializations](https://www.coursera.org/specializations/deep-learning); [3Blue1Brown](https://www.youtube.com/@3blue1brown) | Trace a small network's shapes and intermediate values for one input; explain why an activation matters. |
| Training and optimization | Distinguish the loss, gradients computed by backpropagation, and optimizer updates; recognize learning-rate and convergence problems. | [StatQuest](https://www.youtube.com/@statquest); [Deep Learning: Practical Methodology](https://www.deeplearningbook.org/contents/guidelines.html) (general ML book chapter) | Train a small network, plot training and validation loss, and describe an experiment changing the learning rate while recording the configuration. |
| Evaluation and generalization | Separate training, validation and test data; understand overfitting, leakage and task-appropriate metrics. | [scikit-learn: cross-validation](https://scikit-learn.org/stable/modules/cross_validation.html); [Train, Validate, Test](https://mlbook.explained.ai/bulldozer-testing.html) (a chapter from a work-in-progress book) | Fit preprocessing on training data only, select a model using validation data, and report a held-out test result with the split and metric. |

**Phase milestone:** Train and evaluate a small neural network against a simple baseline. Save the data split, configurations and learning curves; explain any gap between training and validation performance without treating one result as a universal conclusion.

### Phase 3 — Architectural Intuition

![Phase 3 mind map showing tokens and embeddings, attention and masking, Transformer architecture, and language modeling and context](/assets/pic/llm-roadmap-aligned/04-phase-3-architectural-intuition.png){: width="900" }

*Phase 3: follow text from tokens and embeddings through attention and Transformer blocks to a next-token prediction.*

| Branch | Learning objectives | Starting resources | Observable criteria |
|---|---|---|---|
| Tokens and embeddings | Explain tokenization and how token IDs are mapped to learned vectors; distinguish tokens from words. | [Jay Alammar](https://jalammar.github.io/); [Google's Transformer overview](https://developers.google.com/machine-learning/crash-course/llm/transformers) | Tokenize example text with a chosen tokenizer, record the resulting IDs, and explain the shape of the embedding sequence. |
| Attention and masking | Describe queries, keys and values; explain attention weights and why a causal mask restricts access to future positions. | [3Blue1Brown's visual explanation](https://www.youtube.com/watch?v=wjZofJX0v4M) (video); [Jay Alammar](https://jalammar.github.io/) | Draw an attention mask for a short sequence and identify the positions each token may attend to; trace the shapes of queries, keys, values and output. |
| Transformer architecture | Recognize attention, feed-forward layers, residual connections and normalization in a Transformer block; distinguish a block from a complete model. | [Google's Transformer overview](https://developers.google.com/machine-learning/crash-course/llm/transformers); [Andrej Karpathy — Zero to Hero](https://karpathy.ai/zero-to-hero.html) | Sketch a decoder-style block and trace the sequence and feature dimensions through its components, labeling residual paths. |
| Language modeling and context | Explain next-token prediction, training on sequences and generation from a context; understand that a context window is bounded. | [Andrej Karpathy — Zero to Hero](https://karpathy.ai/zero-to-hero.html); [3Blue1Brown's visual explanation](https://www.youtube.com/watch?v=wjZofJX0v4M) (video) | For a short sequence, identify context and next-token targets; explain how a model generates another token and why earlier text may fall outside a fixed context window. |

**Phase milestone:** Produce an annotated walkthrough of a short input through a decoder-style language model, from token IDs to next-token probabilities. Show tensor shapes, the causal mask and the difference between training targets and generated tokens.

### Phase 4 — Following Along, Building

![Phase 4 mind map showing code along and tooling, building Transformer components, training a small GPT, and applications and evaluation](/assets/pic/llm-roadmap-aligned/05-phase-4-following-along-building.png){: width="900" }

*Phase 4: follow an implementation, test its components, train a small model and use evaluation to understand its behavior.*

| Branch | Learning objectives | Starting resources | Observable criteria |
|---|---|---|---|
| Code along and tooling | Set up a reproducible environment, run a tutorial, read errors and understand the role of each major file. | [Andrej Karpathy — Zero to Hero](https://karpathy.ai/zero-to-hero.html); [Sebastian Raschka — Build a Large Language Model from Scratch](https://www.manning.com/books/build-a-large-language-model-from-scratch); [Python virtual environments](https://docs.python.org/3/tutorial/venv.html) | Run a bounded tutorial example, record versions and hardware, and explain one change you made and how you tested it. |
| Build Transformer components | Implement or complete small embedding, attention, masking and feed-forward components, then connect them into a block. | [Andrej Karpathy — Zero to Hero](https://karpathy.ai/zero-to-hero.html); [PyTorch forums](https://discuss.pytorch.org/) | Test tensor shapes and causal masking on a tiny example; perturb a future token and check that earlier-position outputs do not change under the tested mask. |
| Train a small GPT | Assemble a decoder-style model and training loop, monitor loss, save a checkpoint and generate samples. | [Andrej Karpathy — Zero to Hero](https://karpathy.ai/zero-to-hero.html); [Karpathy's nanoGPT](https://github.com/karpathy/nanoGPT) | Train on a small permitted dataset within available compute, report the split and loss curves, reload a checkpoint and show generated samples without presenting them as a benchmark. |
| Applications and evaluation | Apply a model or API to a bounded task; explore structured outputs or a small retrieval-augmented generation (RAG) workflow, and evaluate failures. | [OpenAI structured model outputs](https://developers.openai.com/api/docs/guides/structured-outputs.md); [Sentence Transformers: semantic search](https://sbert.net/examples/sentence_transformer/applications/semantic-search/); [evaluation best practices](https://developers.openai.com/api/docs/guides/evaluation-best-practices.md) | Create a fixed set of labeled cases and compare outputs to a baseline. For RAG, check retrieval and citation support separately, including questions without an answer in the corpus. |

**Phase milestone:** Complete a small GPT training exercise and document the run, including data, configuration, checkpoint, loss curves and sample limitations. As a complementary application exercise, build a small task-specific prototype and record a repeatable evaluation. A valid output format or a retrieved passage alone does not establish a correct answer.

### Phase 5 — Engineering at Scale

![Phase 5 mind map showing data and adaptation, training and distributed systems, inference and performance, and production reliability and security](/assets/pic/llm-roadmap-aligned/06-phase-5-engineering-at-scale.png){: width="900" }

*Phase 5: data and training choices meet serving constraints, operational reliability and security boundaries.*

| Branch | Learning objectives | Starting resources | Observable criteria |
|---|---|---|---|
| Data and adaptation | Inspect and version data, check splits and leakage, establish a baseline and understand parameter-efficient adaptation such as LoRA. | [Hugging Face: inspect and transform datasets](https://huggingface.co/learn/llm-course/en/chapter5/3); [PEFT LoRA guide](https://huggingface.co/docs/peft/main/en/conceptual_guides/lora) (development-version guide) | Document data provenance and splits; train and reload an adapter on a suitable small model, then report trainable parameters and held-out results against the unchanged base. Fine-tuning is not required for every application. |
| Training and distributed systems | Diagnose memory and convergence problems; understand batching, checkpointing and the need to coordinate work and recovery across devices. | [PyTorch forums](https://discuss.pytorch.org/); [HuggingFace forums](https://discuss.huggingface.co/); [Deep Learning: Practical Methodology](https://www.deeplearningbook.org/contents/guidelines.html) (general ML book chapter) | Profile a training run, record peak memory and loss, test checkpoint recovery, and explain a tradeoff in batch size or accumulation. If multiple devices are available, document and test a distributed run; do not imply a single-device test verifies one. |
| Inference and performance | Serve a model and measure latency, throughput, memory and quality on a defined workload; investigate batching, caching or quantization as appropriate. | [vLLM quickstart](https://docs.vllm.ai/en/v0.6.0/getting_started/quickstart.html); [vLLM OpenAI-compatible server](https://docs.vllm.ai/en/v0.8.2/serving/openai_compatible_server.html); [Transformers: choosing a quantization method](https://huggingface.co/docs/transformers/quantization/selecting) | Compare configurations using the same model, hardware, prompts and concurrency where applicable; report the measurement method, errors, latency, throughput, memory and a task-quality measure without assuming one configuration wins. |
| Production reliability and security | Design observability, recovery, release review and access controls; treat retrieved text and tool inputs as untrusted, including in agent workflows. | [OpenTelemetry observability primer](https://opentelemetry.io/docs/concepts/observability-primer); [OWASP prompt injection](https://genai.owasp.org/llm2026/llm012026-prompt-injection); [NIST's Generative AI Profile](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf) (voluntary risk-management resource) | Trace a request, test timeout and recovery paths, and run harmless direct and indirect injection cases against instrumented tools. Verify unauthorized actions are blocked by application controls; document approval, rollback and remaining risks. A finite test set cannot prove immunity. |

**Phase milestone:** Choose a bounded engineering problem: adapt a small model against a fixed baseline, **or** serve and benchmark one under a stated workload. Add a reliability and security review with failure cases, access boundaries, recovery and a release or rollback plan. Record what was actually tested; a project handover is not proof of production readiness. Agent tools that can change external state need explicit authorization and human review where appropriate.

The linked vLLM guides describe different historical versions; use documentation matching the version you install. LoRA is one adaptation option, not a substitute for assessing data, evaluation or the need to change model weights.

### Phase 6 — Frontier / Research Level

![Phase 6 mind map showing reading and analyzing papers, reproducing a baseline, designing controlled experiments, and research communication and limits](/assets/pic/llm-roadmap-aligned/07-phase-6-frontier-research-level.png){: width="900" }

*Phase 6: a research question connects prior work, a reproducible baseline, controlled comparisons and a transparent account of limitations.*

| Branch | Learning objectives | Starting resources | Observable criteria |
|---|---|---|---|
| Read and analyze papers | Identify a paper's question, method, data, baselines, evidence and limitations; distinguish the authors' claims from your interpretation. | [Original papers/arXiv](https://arxiv.org/); [Stanford CS25: Transformers United](https://web.stanford.edu/class/cs25/) (conference-style talks) | Write a short analysis of a paper, citing the sections actually read and listing one limitation and one question the reported experiments leave open. |
| Reproduce a baseline | Implement or run a bounded published baseline and document differences in data, compute and configuration. | [Karpathy's nanoGPT](https://github.com/karpathy/nanoGPT); [Original papers/arXiv](https://arxiv.org/) | Report the code version, dataset, splits, hardware, configuration and observed metric; compare with the stated reference and explain any mismatch or untested condition. |
| Design controlled experiments | Turn a question into a testable comparison, identify confounders, choose metrics in advance and separate development from held-out evaluation. | [Deep Learning: Practical Methodology](https://www.deeplearningbook.org/contents/guidelines.html) (general ML book chapter); [scikit-learn: cross-validation](https://scikit-learn.org/stable/modules/cross_validation.html) | Define a baseline and one change, hold other relevant settings fixed where possible, record runs and variability, and report the result even if the change does not improve the metric. |
| Research communication and limits | Explain methods and results so another person can assess and repeat the work; distinguish evidence, interpretation and open questions. | [Original papers/arXiv](https://arxiv.org/); [Stanford CS25: Transformers United](https://web.stanford.edu/class/cs25/) (conference-style talks) | Prepare a concise report with the research question, related work, method, baseline, results, compute and data constraints, negative results and limitations. State which results were actually run. |

**Phase milestone:** Produce a reproducible report for a bounded research question: analyze relevant work, reproduce a baseline as closely as resources permit, and compare it with a controlled change. Include discrepancies, uncertainty and limitations. A careful negative or inconclusive result is useful; neither improvement nor novelty should be presumed.

## How to use the maps

The main roadmap helps answer **what should I learn next?** Each mind map identifies branches within the corresponding landscape stage. Move back and forth: if a small GPT implementation behaves unexpectedly, revisit masking and training; if a RAG project returns irrelevant passages, revisit retrieval and evaluation; if an agent acts on the wrong instruction, revisit trust boundaries before adding another agent.

What strikes me most about this landscape is not any single resource — it is how densely covered much of the path is. Foundations through follow-along implementation has many teachers. The harder, messier engineering and research work has real, if more scattered, communities and content. The useful question is not whether to finish every branch, but which branch the next problem asks you to understand.
