---
title: "Recursive Self-Improvement, Explained, Part 2: What Exactly Is Improving?"
date: 2027-03-20 05:55:00 +1300
categories: [Tech, AI/ML]
tags: [artificial-intelligence, recursive-self-improvement, ai-agents, ai-research, series]
description: "An AI system can improve its answer, prompts, memory, agent software, training data, model weights, or development process. Here is how to tell the changes apart."
---

**Where this sits:** Part I of IV - Ideas and Mechanisms. This is article 2 of 13 in *Recursive Self-Improvement, Explained*. Article 1 introduced the feedback loop and distinguished it from an intelligence explosion. This article asks which part of an AI system actually changes when an improvement is reported.

![The four-part series roadmap, with Part I, Ideas and Mechanisms, highlighted and article 2 of 13 identified as the current article.]({{ '/assets/pic/rsi-post-2-stage.png' | relative_url }})

*Part I establishes the concepts and mechanisms before the series turns to methods, company practices, and implications.*

An AI assistant answers a question incorrectly. It notices an error and gives a better answer. Has the AI improved itself?

The answer depends on what is meant by *itself*. The response may have improved while the model remains exactly the same. A note about the mistake could be saved and retrieved next time. The assistant's software could be modified. Or the mistake could become a training example used to update the model's parameters. All four can change future behavior, but they leave different things behind.

This article separates seven possible objects of improvement: an answer, a prompt, memory, agent software, training data, model weights, and the development process. The distinction is not a ranking. A useful change can occur at any of these levels; the important point is to identify it accurately.

![Seven possible objects of change: an answer, prompt, memory, agent software, training data, model weights, and the development process. Only changing model weights necessarily requires updating the weights.]({{ '/assets/pic/rsi-post-2-layers.png' | relative_url }})

*Conceptual examples, not mutually exclusive categories. A change in one layer can later contribute to a change in another. Preparing training data alone does not update model weights.*

## Start with one hypothetical mistake

Imagine a coding assistant that is asked to edit a project. It changes a function but overlooks a test that would reveal an error. The user points out the failure.

Several different responses are possible:

- The assistant revises the current answer and fixes the code.
- A reusable instruction is added: run relevant tests after editing.
- A note about the project's test command is saved for later tasks.
- The agent's software is changed to run a test tool automatically.
- The failed attempt and correction are collected as a training example.
- A training run uses such examples to update the model's weights.
- The team changes its development pipeline to catch this class of failure earlier.

These are invented examples, not results from an experiment. They are also not guaranteed improvements. An instruction to run every test might waste time; an automatically executed test might be unsafe in an untrusted project; a saved note might be wrong. Each candidate change needs evaluation against the intended use.

The examples nevertheless expose the central distinction: **a better result is not enough to identify what changed inside the system.**

## 1. The answer

The smallest object is the output for one task. An assistant can draft a response, inspect it, and produce a revision. The revised response may be more accurate or useful, even if the same model with the same weights is used throughout.

[Self-Refine](https://arxiv.org/abs/2303.17651), a 2023 research paper, studies this pattern: a language model generates an initial output, provides feedback, and refines the output iteratively. The paper describes doing this without additional training. Its authors report improvements on their evaluated tasks relative to one-step generation; that result does not mean every self-critique is correct or that the model's parameters changed.

The useful question is: **was only this answer revised, or was anything carried into later tasks?** If the revised answer is saved, the text persists as an artifact. But unless it is fed into a later task or another process, saving it alone does not change how that later task is handled.

A single revised answer is therefore different from a lasting improvement to the system that generates answers. It can be a step in a broader loop if the revision is retained and reused, but the revision alone does not establish one.

## 2. The prompt

A prompt is text supplied to a model as part of its input. It can contain the task, instructions, examples, or relevant context. A reusable prompt can be changed without retraining the model.

In the coding example, an instruction to inspect relevant tests may change the next attempt. An AI system could propose the instruction, but a person or an automated procedure still has to decide whether to reuse it. The model's behavior may differ because its input differs, even though its weights are unchanged.

This is not automatically a durable improvement. An instruction can help on the tasks used to select it and hurt elsewhere. It can be too general, too specific, or ignored. A useful evaluation compares the old and new prompt on appropriate tasks while accounting for additional context and inference costs.

A prompt is often stored as part of an application or agent. It is separated here because changing instructions and changing executable code are different operations, even when both affect the same workflow.

## 3. Memory

A system can store information outside the model and retrieve it later. In the example, the assistant might save the project's test command or a correction about its structure. A later request can include that information in the model's context.

This changes what the system can use on the next attempt; it does not necessarily change the model weights. A note can also expire, be overwritten, be retrieved for the wrong task, or contain an error. Storing more material is not the same as making the system more reliable.

The [Reflexion paper](https://arxiv.org/abs/2303.11366) describes agents that generate verbal reflections from feedback and retain them in an episodic memory buffer for subsequent trials, rather than updating model weights. The authors report gains on the tasks they evaluate. The result illustrates an external-memory mechanism; it is not evidence that the underlying model was retrained or that every memory improves future behavior.

The practical questions are what is stored, when it is retrieved, and whether it helps on later tasks. Memory is part of the larger system, but it should not be confused with a change to the model's parameters.

## 4. Agent software and tools

A language model becomes an agent system when it is used within a workflow that may include tools, code execution, state, and rules for deciding what happens next. The software around the model is often called a harness or scaffold.

Changing that software can change the system's behavior even when the underlying model is fixed. A modified harness might expose a test runner, alter how code is edited, or preserve relevant context. In the hypothetical example, adding a reliable test-running step changes the workflow available to the assistant; it does not, by itself, teach the model new weights.

The [Darwin Godel Machine paper](https://arxiv.org/html/2505.22954v3) investigates an agent that modifies its own code and tests resulting variants on coding benchmarks. The paper states that its experiments focus on agent design using frozen pretrained foundation models; it does not demonstrate training a new foundation model. The authors report better coding benchmark results for their system, with sandboxing and human oversight as precautions.

That is a real distinction in the object being optimized: the code and workflow around a model changed. The improvement reported in those tests should not be described as the foundation model rewriting or retraining its own weights.

## 5. Training data

Another possible object is the material used for a later training run. A system can generate examples, retain successful attempts, discard unsuitable ones, or reorganize a dataset. None of those operations alone updates a model's weights. They prepare inputs for training; a training procedure must still use them to change a model.

In the coding example, the failed attempt and its correction could become a candidate example. A collection of such examples might later be used for fine-tuning. Before that happens, the example needs a suitable target, quality checks, and consideration of whether it is representative of the tasks that matter. AI-generated material can contain errors even when it looks convincing.

[STaR](https://arxiv.org/abs/2203.14465) provides a concrete example of generated data entering a training loop. Its authors describe generating reasoning paths for questions, using correct answers to select or generate usable rationales, and fine-tuning the model on the resulting examples before repeating. The approach relies on a designed procedure and answer signal; it is not simply a model deciding that all its own outputs are correct.

Two objects change in that process: the training examples and, when fine-tuning is performed, the model's weights. The distinction matters because a larger or cleaner dataset is not itself proof that a particular training run will produce a better model.

## 6. Model weights

A model's weights are numerical parameters used in its computations. Training adjusts some or all of these parameters using a specified objective and data. A newly trained or fine-tuned model can therefore behave differently even when given the same input and used without an external memory or a modified prompt.

Changing weights is a direct change to the model, but it is not automatically a change designed by the model. People can choose the data, objective, training method, compute budget, and evaluation. An AI system may contribute to one or more of those choices without independently controlling the whole process.

Weight changes also do not guarantee general improvement. A model can improve on the task used for fine-tuning while regressing on another task. Evaluation must examine the intended gains and possible losses, not simply confirm that training produced a new checkpoint.

The reverse distinction matters too: a system can improve at a task without updating weights, as changes to prompts, memory, or software illustrate. Asking only whether weights changed would miss much of what an agent system can do.

## 7. The development process

The broadest object in this list is the process used to build, train, evaluate, and deploy AI systems. An AI assistant can contribute code, identify a bottleneck, suggest an experiment, or help analyze results. A team may then adopt a change in a later development cycle.

[Google DeepMind's AlphaEvolve report](https://deepmind.google/blog/alphaevolve-a-gemini-powered-coding-agent-for-designing-advanced-algorithms/) describes an agent that proposes programs and uses automated evaluation to select candidates. Google reports that one resulting matrix multiplication kernel reduced Gemini training time by 1%. The object of that reported improvement is training infrastructure. It is not, on its own, evidence that the agent updated its own foundation-model weights or that a cycle of development accelerated indefinitely.

A faster training component could free resources for additional experiments, but whether it actually produces better models depends on what the team does with those resources and how the models are evaluated. A gain in one part of development is not a measurement of the entire research process.

## Changes can cross layers

The seven objects are a way to ask clearer questions, not separate boxes that never interact. Consider one possible chain:

1. An agent produces a flawed answer.
2. Feedback is saved as a memory and used to improve a later attempt.
3. Selected attempts and corrections become training data.
4. A training run updates model weights.
5. The updated model is evaluated and, if adopted, becomes part of a later development workflow.

This is a hypothetical sequence, not a result demonstrated by the articles above as one combined experiment. Each arrow requires a mechanism: storage, retrieval, selection, training, or deployment. At each step, a person or another system may make the decision. A failure at any step can prevent the initial correction from producing a durable benefit.

The chain also shows why the boundaries of *self* matter. If the model generates an example but a human team selects the data and runs training, the model contributed to its later version. That is different from the model independently choosing objectives, changing training code, allocating resources, and validating a successor. Both can be described as AI-assisted feedback; the details determine what stronger claims are justified.

## A checklist for reading a claim

When a report says an AI system improved itself, four questions make the claim easier to inspect:

1. **What changed?** An answer, instruction, stored information, tool, dataset, model weights, or development process?
2. **What persisted?** Was the change reused in later tasks or later rounds, or did it affect only one response?
3. **Who or what made the change?** Separate the model's contribution from the roles of the surrounding software, evaluators, and people.
4. **How was improvement measured?** Identify the comparison, tasks, cost, and evidence for transfer. Better task performance is not automatically evidence that the system became better at producing future improvements.

The distinction in this article is the author's framework for reading the sources, not a universal taxonomy. Self-Refine, Reflexion, and STaR are cited here for claims in their abstracts. The Darwin Godel Machine paper was read beyond its abstract, as was Google DeepMind's AlphaEvolve report. The research examples have their own experimental limits, and the company-reported infrastructure result is not an independent evaluation.

An AI system is more than its weights, and an improved system is not necessarily a self-retrained model. Once the object of change is clear, the next question is how a candidate change moves through an improvement loop: proposal, testing, evaluation, and a decision to retain or reject it.
