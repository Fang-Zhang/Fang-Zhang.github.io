---
title: "Recursive Self-Improvement, Explained, Part 8: Google DeepMind's AlphaEvolve"
date: 2027-09-16 06:00:00 +1200
categories: [Tech, AI/ML]
tags: [artificial-intelligence, recursive-self-improvement, alphaevolve, google-deepmind, evolutionary-algorithms, series]
description: "How AlphaEvolve generates and scores code candidates, what Google DeepMind reports about data center scheduling, chip design and Gemini training kernels, and why those reports do not by themselves show sustained recursive self-improvement."
---

**Where this sits:** Part III of IV - Company Practices. This is article 8 of 13 in *Recursive Self-Improvement, Explained*. Part II covered methods: training on a model's own outputs, agents that rewrite their own code, AI systems doing research work, and the measurement problem. Part III turns to what organizations that build AI systems have reported about using them in their own development. This article begins with Google DeepMind's AlphaEvolve and separates what its authors measured, what the company reports from production use, and what neither establishes.

![The four-part series roadmap, with Part III, Company Practices, highlighted and article 8 of 13 identified as the current article.]({{ '/assets/pic/rsi-post-8-stage.png' | relative_url }})

*Part III collects what research labs and companies have said about AI inside their own development loops, starting with one system and its reports.*

AlphaEvolve is a coding agent: language models propose changes to a program, automatic evaluators score the result, and a database of scored programs steers the next round of proposals. Google DeepMind announced it on [14 May 2025](https://deepmind.google/blog/alphaevolve-a-gemini-powered-coding-agent-for-designing-advanced-algorithms/) and described it in a white paper posted to arXiv on 16 June 2025, [AlphaEvolve: A coding agent for scientific and algorithmic discovery](https://arxiv.org/abs/2506.13131). A follow-up post of [7 May 2026](https://deepmind.google/blog/alphaevolve-impact/) reports a year of use, and in [July 2026](https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/alphaevolve-on-cloud/) Google made it generally available to Google Cloud customers.

For this series the interesting detail is that some of AlphaEvolve's reported results are improvements to the infrastructure used to train and run the models inside it. That makes it a natural first case for Part III, and a case where the claim needs careful sizing.

## What the system does

The white paper describes a loop with five parts.

1. **Task specification.** A person supplies an initial program, with the parts to be evolved marked by comments (`# EVOLVE-BLOCK-START` and `# EVOLVE-BLOCK-END`), and an evaluation function that maps a candidate to one or more scalar scores. The initial program must be complete but can be rudimentary.
2. **Prompt sampling.** Earlier programs are drawn from a program database and assembled into a prompt, together with instructions and optional context such as equations, code or literature. The paper also describes a meta-prompt step in which the language model proposes prompt instructions that are co-evolved in a separate database.
3. **Generation.** An ensemble of language models proposes changes, usually as diff blocks in a SEARCH/REPLACE format, which are applied to create a new program. The white paper reports an ensemble of Gemini 2.0 Flash and Gemini 2.0 Pro: Flash for a high rate of candidates, Pro for occasional higher-quality suggestions.
4. **Evaluation.** The evaluation function runs the new program. Optional mechanisms include an evaluation cascade (candidates must pass cheaper test stages before costlier ones), LLM-graded properties such as simplicity, and parallel evaluation across a cluster. The paper says evaluation of a single candidate can take on the order of 100 compute-hours.
5. **Evolution.** Scored programs return to the database. The paper describes the database algorithm as inspired by MAP-Elites and island-based population models, balancing improvement of the best programs against diversity.

The authors state the key requirement themselves: the approach handles problems for which an automated evaluator can be written, and tasks that need manual experimentation are out of scope. The evaluator, not the language model, defines what counts as better.

![A diagram of the AlphaEvolve loop, with a human-supplied initial program and evaluation function feeding a program database, prompt sampler, Gemini ensemble, code diff and evaluators, with scored programs returning to the database. Below, one panel lists what changes during a run and another lists what the loop does not change.]({{ '/assets/pic/rsi-post-8-loop.png' | relative_url }})

*Conceptual summary based on the AlphaEvolve white paper. The layout and wording are this article's. The figure shows no measured values.*

## What was changed and what was held fixed

Using the series' vocabulary, the changed object is the code inside the marked blocks of the task program: an optimizer, a heuristic, a search procedure, a circuit description. The white paper describes several ways to apply the system, including evolving the solution directly, evolving a function that constructs it, and evolving a search algorithm that finds it within a fixed compute budget.

Fixed components:

- **The language models.** The ensemble generates code, but its weights are not updated by the loop. The paper calls AlphaEvolve model-agnostic and reports in ablations that results improve as the base models improve.
- **The evaluation function.** People write it before the run. In the matrix multiplication task, for example, scores are the lowest tensor rank reached and the fraction of random seeds reaching it, with entries rounded to integers or half-integers so that the decomposition is exact.
- **The task and its framing.** Problems were chosen and set up by people. The paper says most of its mathematical discoveries were on open problems suggested by outside mathematicians Javier Gomez Serrano and Terence Tao, who also advised on how to formulate them as inputs.

The human role is therefore substantial: choosing the problem, writing a trustworthy scoring function, seeding the program, and, for the infrastructure results below, validating and deploying what comes out. AlphaEvolve does not rewrite its own orchestration code or its own models in anything the white paper reports.

## What the white paper measured

Three groups of results appear in the white paper. Each has a different kind of evidence.

**Algorithm discovery.** AlphaEvolve found a procedure to multiply two 4x4 complex-valued matrices using 48 scalar multiplications. The paper describes this as the first improvement over Strassen's 1969 recursive result of 49 in this setting, and states that it improves the best known result for 14 matrix multiplication targets. The result is a verifiable object: a decomposition anyone can check.

**Open mathematical problems.** On a curated set of more than 50 problems in analysis, geometry, combinatorics and number theory, the paper reports matching the best known construction in about 75% of cases and finding a better one in about 20%. One example is a configuration of 593 spheres touching a central sphere in 11 dimensions, against a previous record of 592. As with matrix multiplication, a new construction can be checked directly. The paper notes that in many of the matching cases the known constructions are likely already optimal.

**Ablations.** On two tasks, tensor decomposition and kissing numbers, the authors removed components one at a time: the evolutionary database, prompt context, meta-prompt evolution, full-file evolution, and the mixture of large and small models. They report that each component contributes a significant improvement, averaged over three independent runs per setting. This evidence concerns the design of the search system on those two tasks.

## What Google reports from production use

The white paper also reports four engineering applications. These are company-reported results on Google's own systems, and outside readers cannot rerun them.

- **Data center scheduling.** AlphaEvolve evolved a heuristic for Borg, Google's cluster manager. The heuristic scores machines for a pending job, and Borg's other logic still decides which machines are eligible, so the paper describes the decisions as correct by construction. The candidate was scored on a simulator using historical snapshots of workloads, then tested on an unseen dataset of recent workloads. After fleet-wide rollout, the paper reports that post-deployment measurements confirmed the simulator results, with an average of 0.7% of fleet-wide compute continuously recovered. The authors say the code form was chosen over a deep reinforcement learning approach for interpretability, debuggability, predictability and ease of deployment.
- **Gemini training kernel.** AlphaEvolve evolved a tiling heuristic for a matrix multiplication kernel used in Gemini training, scored by actual runtime on TPUs. Half of the collected kernel input shapes formed the training set and half the evaluation set. The paper reports an average 23% kernel speedup over the existing expert-designed heuristic and a 1% reduction in Gemini's overall training time, with the heuristic deployed in production. It says the work took days of automated experimentation in place of several months of dedicated engineering effort. The announcement post describes the same saving as weeks of expert effort, so the size of the time saving depends on which source is used.
- **TPU circuit design.** AlphaEvolve proposed a Verilog rewrite that removed unnecessary bits in an arithmetic circuit of a TPU matrix multiplication unit. TPU designers validated its correctness. The paper adds that downstream synthesis tools independently caught the same improvement, and describes the contribution as showing that optimizations can be found early in the design flow.
- **Compiler-generated code.** For a FlashAttention configuration used for inference on GPUs, AlphaEvolve optimized the compiler's intermediate representation. The paper reports a 32% speedup of the kernel and a 15% speedup of pre- and postprocessing code. The announcement post says up to 32.5%. Each proposal was checked against the reference on randomized inputs, and human experts confirmed the final version correct for all inputs.

The 2026 follow-up post reports more of the same kind, all from the company. It says AlphaEvolve "has graduated from pilot testing to becoming a core component of our infrastructure". It reports use as a regular tool for the design of next-generation TPUs, cache replacement policies found in two days where a human effort previously took months, and a 20% reduction in write amplification in Google Spanner after changes to its compaction heuristics. These figures come from a company blog post, and this article did not read the linked papers behind each item.

## How close is this to recursive self-improvement?

This section is this article's reading.

Applying the series' distinctions: the changed objects are algorithms, heuristics and circuit descriptions for specific targets. The loop does not modify the language models it calls, its own evaluators or its own control code. A better evolved program is not a better evolver. In the terms of Part II, this is a loop in which a fixed generator and a fixed evaluator improve an external artifact, rather than a loop in which an agent changes itself.

There is nonetheless a documented route from output back to development. The white paper states that the Gemini kernel optimization is a case where Gemini, through AlphaEvolve, optimizes its own training process, and it says AlphaEvolve can make practical discoveries that improve the efficiency of its own infrastructure and of future versions of its base models. The reported size of that route is modest and specific: one kernel's tiling heuristic, a 1% reduction in one model's training time, a circuit simplification that synthesis tools also found. The authors themselves write that the gains are currently moderate and that the feedback loops for improving the next version of AlphaEvolve are on the order of months. They list distilling AlphaEvolve-augmented performance into the next generation of base models as a natural next step. The white paper does not report that this was done.

Four claims need to be kept apart, as in earlier articles:

1. **A local improvement.** An evolved heuristic beats the previous one on its target. Supported by the reported measurements, with evaluators the authors designed.
2. **Faster engineering.** Evolved search replaces months or weeks of expert tuning on some tasks. Reported by the company, on selected tasks, with the time estimates differing between sources.
3. **An improved development process.** A small efficiency gain reaches model training. Reported for one kernel as 1% of one model's training time. Whether many such gains compound is not measured.
4. **Sustained, accelerating improvement of the improver.** Not reported. Nothing in the sources read here measures whether later versions of the system are better at finding improvements, or whether the gains grow over successive versions.

The last point connects to Article 7. The measurement problem there, separating a better editor from an easier target, applies here too: a record of deployed optimizations shows accumulated wins, not a rising rate of finding them.

The evidence also carries structural limits. Every reported success sits in a domain with a cheap or trustworthy automatic evaluator, and the authors say this is the main limitation. Several results are in settings where candidates were verified by construction, by exhaustive checking, or by human experts, which is where evolution with a reliable scorer works best. How such a loop behaves when the evaluator is noisy, expensive or itself exploitable is outside the reports read here.

## Scope

This article draws on the full main text of the AlphaEvolve white paper (arXiv 2506.13131 v1), read from the PDF, with its appendices consulted only briefly; the per-problem results in the appendix were not examined. It also draws on the DeepMind announcement post of 14 May 2025, the DeepMind impact post of 7 May 2026 and the Google announcement of general availability of 9 July 2026. The papers and customer case studies linked from the 2026 posts were not read, and Google Cloud customer figures were not used. Nothing was rerun. The production figures are company-reported, were not independently verified, and come from systems that cannot be inspected outside Google. The white paper is an arXiv preprint rather than a peer-reviewed publication. Other AlphaEvolve results from 2025 and 2026, including outside mathematicians' work, were not reviewed.

AlphaEvolve is a well-documented example of a model-driven code-evolution loop that reaches its own organization's AI stack, which is why it leads Part III. The next article turns to OpenAI and the public reports about models in its development loop: training debugging, evaluation, research agents and human oversight.
