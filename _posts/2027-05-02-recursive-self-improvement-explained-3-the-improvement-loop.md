---
title: "Recursive Self-Improvement, Explained, Part 3: The Improvement Loop"
date: 2027-05-02 05:55:01 +1200
categories: [Tech, AI/ML]
tags: [artificial-intelligence, recursive-self-improvement, ai-agents, ai-research, series]
description: "How an AI improvement loop proposes changes, runs experiments, evaluates candidates, and decides what to retain or roll back."
---

**Where this sits:** Part I of IV - Ideas and Mechanisms. This is article 3 of 13 in *Recursive Self-Improvement, Explained*. Article 2 distinguished the objects that can change, from an answer to model weights. This article follows a proposed change through an improvement loop and closes Part I.

![The four-part series roadmap, with Part I, Ideas and Mechanisms, highlighted and article 3 of 13 identified as the current article.]({{ '/assets/pic/rsi-post-3-stage.png' | relative_url }})

*Part I establishes the concepts and mechanisms before the series turns to methods, company practices, and implications.*

An AI system proposes a modification to its own software. The code compiles. A test score rises. Is the system better?

Possibly. The result also raises other questions: Better at what? Compared with which version? Under the same conditions? Was anything else broken? Who decided that the new version should be used?

An improvement loop is not just a model generating changes. It is the entire process that turns proposals into experiments, experiments into evidence, and evidence into a decision about what happens next. This article follows that process using a hypothetical coding agent, then compares it with research systems that implement different versions of the loop.

## A baseline and a goal

Imagine a coding agent that edits software and runs tests. Its developers want it to solve more of a specified set of coding tasks without exceeding a fixed per-task budget. They also require its changes to pass security and reliability checks before any deployment.

This is a hypothetical example, not a reported experiment. The model, tools, task set, budget, checks, and acceptance rule are chosen for the example; none is assumed to be universally best.

Before the agent changes anything, the existing system becomes the **baseline**. Its code, model version, configuration, and evaluation settings are recorded. The baseline gives later tests something concrete to compare against and provides a version to keep or restore if a proposed change does not work.

The goal needs more than a slogan such as "make the agent smarter." In this example, the target is performance on a defined family of coding tasks, subject to resource and safety constraints. A successful change would need to help under those conditions, not merely look sophisticated.

![A conceptual improvement loop: start with a baseline, propose a candidate, test it against the baseline, and decide. An accepted candidate becomes the new baseline; a rejected candidate leaves the old baseline in place or triggers a rollback. Feedback can inform the next proposal.]({{ '/assets/pic/rsi-post-3-loop.png' | relative_url }})

*One possible loop, not a diagram of a specific research system. People can set constraints, review decisions, or stop the process at any stage.*

## 1. Propose a change

The agent examines its workflow and proposes a modification. For example, it might add a way to select relevant tests after a code edit instead of running the same test sequence every time. The proposal is a candidate: an idea expressed as a change that can be inspected and evaluated.

Candidates can come from different sources. An AI system may generate code, a human researcher may suggest an approach, or a search procedure may combine existing variants. A proposal can change a prompt, a memory policy, a tool, a training dataset, or model weights, depending on the system being studied.

The scope of permission matters. An agent authorized to edit a test-selection module is not necessarily authorized to change the evaluator, remove safety checks, access secrets, or deploy itself. Those boundaries are part of the experimental design, not an afterthought implied by the word "agent."

A proposal can also be rejected before the full experiment: it may fail to build, request forbidden access, or alter files outside the allowed scope. Generating more candidates gives a search more opportunities, but it also consumes resources and creates more possibilities to evaluate and control.

## 2. Run an experiment

The candidate is tested on coding tasks alongside the baseline. Both receive the same task set and comparable resources: model access, tools, execution environment, time limits, and per-task budget. If the candidate is given more attempts or substantially more compute, a higher score alone cannot isolate the contribution of the modification.

The comparison should capture more than one number. For the hypothetical agent, useful observations include whether the returned code passes the tests, how much the attempt costs, whether the change introduces failures, and whether required safeguards remain intact. Repeated trials can help reveal variability, although they do not remove uncertainty.

Experiments also need boundaries. Running generated code in a restricted environment, limiting credentials and network access, and preserving logs can reduce exposure. These controls can fail or be incomplete; a sandbox is a precaution, not proof that an experiment is safe.

The experiment produces observations, not the final decision. A test run might pass, fail, time out, or produce an ambiguous result. The way those outcomes are converted into evidence is the evaluator's job.

## 3. Evaluate the evidence

An evaluator applies criteria to experimental results. For a coding agent, it might check task completion and required safeguards, then compare the candidate with the baseline under the chosen budget.

The evaluator is not necessarily the same component as the model proposing the change. It can include automated tests, measurement software, human review, or a combination. Separating the proposer from the criteria reduces the risk of treating a persuasive explanation as evidence that the change works. It does not make the evaluator infallible.

A test suite can be incomplete. An agent may learn to satisfy the visible checks while missing the intended behavior. A faster solution may achieve its speed by skipping work. A benchmark score may reflect a fortunate sample or repeated tuning to the same tasks rather than an improvement that transfers.

For that reason, a useful evaluation design separates the tasks used to develop and select candidates from additional tasks reserved for checking generalization. Once a supposedly held-out set repeatedly influences design decisions, it is no longer an independent final check. The seventh article in this series will examine these measurement problems in more detail.

## 4. Select, retain, or reject

In the hypothetical loop, the candidate is accepted only if it meets the predeclared task and safety criteria. An accepted version becomes the new baseline for a later round. If it fails, the system retains the previous baseline; if a problem is found after adoption, the team can roll back to a recorded version.

Retaining records matters on both paths. A rejected candidate can reveal a broken assumption or a test that needs investigation. An accepted candidate needs enough provenance to identify what changed and under which conditions it was evaluated. A version without reproducible configuration, dependencies, and model access may be difficult to restore in practice.

Not every improvement system uses a single current winner. Some retain several variants and explore from an archive. That can preserve a candidate that is not best on the present score but contains an idea worth exploring later. It also makes evaluation and resource allocation more complicated.

An acceptance rule is a choice, not a fact of nature. It may prioritize task performance, cost, reliability, safety, or several of these at once. If a change improves the benchmark but violates a required constraint, the correct decision under that rule is to reject it.

## 5. Feed the result into another round

The feedback path closes the loop. The next proposal can use the retained system, the previous results, or a record of what failed. If the new version is accepted and becomes the editor or target in a later round, the system is building on a change it helped produce.

That still leaves two distinct questions:

- **Did the modified system perform the selected tasks better?**
- **Did it become better at producing useful future modifications?**

A change to the test-selection tool might help the agent solve coding tasks. It might also help the agent improve its own software in later rounds, but that second claim needs its own comparison. Simply repeating a loop does not establish that the loop is accelerating or that its ability to improve is growing.

The [*Waiting for Godel* preprint](https://arxiv.org/abs/2612.06167) makes this distinction by comparing original and self-modified agents as editors of the same targets. Its authors report improved validation task performance but no consistent advantage in the modified agents' ability to produce better edits in their tested settings. This is evidence about those experiments, not a general impossibility result.

## Two loops in one research system

The [AIDE-squared preprint](https://arxiv.org/html/2609.26457v1) illustrates why the word "loop" can refer to more than one level. Its inner-loop research agent attempts to improve code on individual research and engineering tasks. An outer-loop agent proposes changes to the code of that research agent. Candidate agents are then evaluated on a selection benchmark, and accepted rewrites become the starting point for later edits.

The researchers held the model fixed within each loop during the improvement run and evaluated candidate agents under a fixed per-task budget. Their paper reports seven accepted improvements in one eight-day run and tests resulting agents on four external benchmarks that did not influence candidate selection. These are author-reported results for the tested tasks and agent software, not evidence that the foundation models retrained themselves.

The paper also asks whether an improved agent makes a better outer-loop improver. It reports that, because of noise and the cost of additional runs, the discovered agent's performance in that role could not be decisively distinguished from a strong baseline. Better performance inside the loop and a stronger ability to improve the loop are separate measurements.

## Not every loop selects the same way

The [Darwin Godel Machine paper](https://arxiv.org/html/2505.22954v3) describes a different design. It maintains an archive of coding agents and samples agents from it to generate new variants. The variants are tested on coding benchmarks and added to the archive, allowing later exploration from different branches rather than only the latest accepted version.

Its reported experiments use frozen pretrained foundation models while modifying agent code. The authors report improved benchmark performance and describe sandboxing and human oversight as precautions. The archive is a search strategy: a retained variant can be useful for exploration without being the single best candidate on the current measure.

This differs from the simple accept-or-reject loop in the figure. The shared elements are proposals, evaluation, and feedback from previous variants. The differences are what is retained, how a parent is selected, and how the evaluation signal directs future search.

## Where people remain in the system

Automation can operate within a human-designed boundary. People may define the objective, choose the models and tools, build the test environment, set budgets, specify restrictions, review changes, or decide when the experiment stops. Some of these decisions can themselves be delegated, but delegation does not erase the need to identify who controls them and how the result is checked.

Human involvement is not a single on/off switch. A person might approve every candidate, review only candidates that pass automated checks, or inspect a completed run. Each arrangement has different costs and failure modes. A human reviewer can miss a problem; an automated check can miss one too. The question is whether the division of responsibilities is explicit and appropriate for the consequences of a mistake.

A system may therefore run many improvement steps without a person approving each step while still depending on human choices about the environment, objective, and limits. Conversely, an AI-assisted research workflow can be valuable even if people make every adoption decision.

## What the sources show

The loop in the figure and the coding-agent example are this article's conceptual framework, not a claim that every system follows the same steps. AIDE-squared illustrates nested optimization of agent software; Darwin Godel Machine illustrates an archive of variants; *Waiting for Godel* illustrates a separate test of the ability to produce improvements.

The AIDE-squared and Darwin Godel Machine papers were read beyond their abstracts for this article. The description of *Waiting for Godel* is based on its abstract. These research reports use bounded tasks, resources, and experimental settings; their results do not establish an unlimited or generally accelerating improvement process.

An improvement loop is only as meaningful as the changes it can make, the evidence it can collect, and the decisions that govern what comes next. Part II turns from the general mechanism to specific methods. The next article begins with a loop that uses a model's own outputs as material for further training.
