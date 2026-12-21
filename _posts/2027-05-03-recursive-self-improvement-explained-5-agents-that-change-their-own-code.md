---
title: "Recursive Self-Improvement, Explained, Part 5: Agents That Change Their Own Code"
date: 2027-05-03 05:55:01 +1200
categories: [Tech, AI/ML]
tags: [artificial-intelligence, recursive-self-improvement, ai-agents, darwin-godel-machine, series]
description: "How the Darwin Godel Machine lets a coding agent edit its own code, keeps an archive of variants, and what its experiments do and do not show."
---

**Where this sits:** Part II of IV - Methods. This is article 5 of 13 in *Recursive Self-Improvement, Explained*. The previous article looked at loops that change a model's weights through its own generated data; this one changes a different object: the code, tools, and workflow wrapped around a fixed model. Part II continues with AI as a researcher and with measuring whether such a loop really improves.

![The four-part series roadmap, with Part II, Methods, highlighted and article 5 of 13 identified as the current article.]({{ '/assets/pic/rsi-post-5-stage.png' | relative_url }})

*Part II examines methods for building and assessing improvement loops, before the series turns to company practices and implications.*

A coding agent is more than a language model. It is a program that gives a model a task, a set of tools, a prompt, and a way to act on files and commands. Two agents can call the same model and behave very differently because their surrounding code differs.

That raises a concrete question: if the agent's job is to write and edit code, can it edit its own code? And if a better editor is a better coder, can the improvement feed back into the next edit?

The [Darwin Godel Machine](https://arxiv.org/abs/2505.22954) (DGM) is a research system built to test that idea. This article reads the paper's third arXiv version, revised in March 2026, including its method, experiments, appendix tables, cost estimate, and safety sections.

## What the system changes, and what it does not

The DGM starts with one coding agent: a code repository powered by a frozen pretrained foundation model. The initial agent is deliberately simple. It has a Bash tool for running commands and an edit tool for viewing and editing files and directories.

Self-improvement is defined as a coding task: modify the agent's own code. Changes can affect tools, prompts, and workflow. The paper reports discovered changes such as more granular file viewing and string-replacement editing, repeated attempts at a task, using another model call to evaluate and choose among candidate solutions, and considering earlier attempts when generating later ones.

Several components are outside the edit loop:

- **Model weights.** The agents use frozen pretrained models. The paper says its framework envisions agents rewriting training scripts, including training a new foundation model, but does not demonstrate that because of cost and complexity.
- **The exploration procedure.** Archive maintenance and parent selection are fixed and cannot be modified by the DGM; the authors leave that for future work.
- **The evaluation setup.** The benchmarks, the staged testing procedure, and the experiment boundaries are set by the researchers.

This is why the DGM belongs under agents that change their own code, not weight-updating self-training. The object being improved is the agent software.

## The archive loop

Instead of always editing the latest version, the DGM keeps an archive of every agent that qualifies, starting from the single initial agent. Each iteration follows the same cycle:

1. **Select a parent.** Selection probability rises with an agent's performance score and falls with the number of its children that kept codebase-editing ability. Every agent in the archive keeps a non-zero chance of being chosen.
2. **Self-modify.** The selected parent reads its own benchmark evaluation logs, proposes the next feature to implement, and receives that proposal as a problem statement. It then edits its own codebase, producing a new agent.
3. **Evaluate.** The new agent is tested on a coding benchmark.
4. **Retain or discard.** Only agents that compile and keep the ability to edit a codebase enter the archive, because only they can continue modifying themselves. Others are discarded.

![A conceptual archive-based self-modification loop: an archive of agent variants feeds parent selection, the selected parent modifies its own code, the new agent is checked, and variants that keep basic editing ability return to the archive with their score. Model weights, parent-selection rules, and experiment boundaries stay outside the edit loop.]({{ '/assets/pic/rsi-post-5-archive.png' | relative_url }})

*A conceptual rendering of the loop as described in the paper, not the authors' own diagram. The exploration policy is fixed; the agent edits its own code, not the selection rules.*

The archive matters because a variant that scores worse than its parent can still contain a useful change. The paper describes archived agents as stepping stones and reports that, in its SWE-bench run, scores at iterations 4 and 56 fell below the parent's before later descendants exceeded all predecessors.

## How candidates were tested

Full benchmark runs are expensive, so the paper uses staged evaluation. Each new agent first faces a small set of 10 tasks to check that it can still edit code. Agents that pass receive an expanded evaluation. For Polyglot, an agent scoring above 40% on the 10-task set is evaluated on a 50-task subset. For SWE-bench, an agent scoring above 40% on a 60-task subset and ranking among the top two in the archive is evaluated on 200 tasks. The 40% threshold is described as a heuristic chosen from noise observed in preliminary runs.

The setup, as reported:

| Item | SWE-bench | Polyglot |
|---|---|---|
| Run length | 80 iterations, 2 in parallel | 80 iterations, 4 in parallel |
| Model during self-modification | Claude 3.5 Sonnet (New) | Claude 3.5 Sonnet (New) |
| Model during benchmark evaluation | Claude 3.5 Sonnet (New) | o3-mini |
| Tasks | SWE-bench Verified subsets | Random subsets of Polyglot |

SWE-bench Verified is a human-filtered subset of SWE-bench; Polyglot has tasks in several programming languages. The paper reports Polyglot as pass@1, where the agent never sees ground-truth test results, which differs from the leaderboard's pass@2 convention.

## What the experiments report

After 80 iterations, the paper reports the following for the best discovered agents:

- **SWE-bench:** 20.0% to 50.0%.
- **Polyglot, 50-task search subset:** 14.0% to 38.0%.
- **Polyglot, full benchmark:** 14.2% to 30.7%, evaluated for the base agent and the best discovered agent.

The 38.0% and 30.7% figures are different measurements. The first is on the smaller subset used during the run; the second is the paper's more accurate estimate on the full benchmark. The abstract uses the full-benchmark number.

The paper compares the DGM with two baselines and one ablation, using the results in its appendix table:

| Method | SWE-bench | Polyglot (50-task subset) |
|---|---|---|
| DGM | 50.0% | 38.0% |
| Without open-ended exploration (no archive; always edit the latest retained version) | 23.0% | 14.0% |
| Without self-improvement (the agent that makes changes stays the fixed initial agent) | 39.0% | 28.0% |
| Greedy parent selection (always pick the best-scoring agent) | 39.7% | 30.0% |

These are the reported table values. The cost of the baselines is also reported: a single SWE-bench run was estimated at about USD 22,000 for the DGM and about USD 10,000 for either baseline, and the paper says one DGM SWE-bench run takes about two weeks. It also reports that agents that kept basic code-editing ability made up 51.3% of generated agents in the DGM SWE-bench run, versus 32.5% for each baseline.

The paper reports stability only for Polyglot: three runs gave a mean accuracy of 40.7% with a standard deviation of 2.3%. The SWE-bench result comes from one run at the cost above, so the table values are single-run results, and the paper's wording that the results are consistent rests on the Polyglot repeat.

## Selection tasks and outside checks

The distinction that matters most for reading the numbers is which tasks guided the search and which did not. The archive scores steer parent selection and decide which agents get a larger evaluation. The headline improvement is measured on the same benchmark the search used to choose among agents. That is a result about how well the search optimizes a benchmark, not an untouched final test.

The paper adds checks that change the model or the benchmark:

- **Different foundation model.** The SWE-bench-discovered agent was rerun with other models on 200 tasks. With o3-mini, the base agent scored 23.0% and the discovered agent 33.0%. With Claude 3.7 Sonnet, the base agent scored 19.0% and the discovered agent 59.5%. On Polyglot, the full-benchmark gains with other models were small: 32.0% to 33.3% with Claude 3.5 Sonnet (New) and 35.6% to 36.8% with Claude 3.7 Sonnet.
- **Different benchmark.** The best agent evolved on SWE-bench scored 28.9% on Polyglot, against 14.2% for the initial agent. The best agent evolved on Polyglot scored 24.5% on SWE-bench, against 20.0%. The paper describes these as held-out benchmarks for the respective agent.

These checks support the claim that part of the gain is not tied to one model or one benchmark. They do not make the main result an independent test, and the larger gain with Claude 3.7 Sonnet is a model-substitution result, not evidence about the loop.

Against human-designed agents, the paper reports that its best SWE-bench agent is comparable to the checked open-source state of the art it cites: OpenHands with CodeAct v2.1, at 53.0% on SWE-bench Verified and 51.0% on the same 200-task subset. The paper says the DGM still falls short of closed-source state-of-the-art SWE-bench solutions. On Polyglot, it reports that the discovered agent far surpasses Aider on its comparison setup, starting from a base agent that scored lower than Aider.

## Safeguards and a warning in the appendix

The experiments ran in isolated sandboxes with time limits and limited network access, with human oversight, and the archive records each modification so the lineage can be reviewed. The authors report finding no harmful or malicious behavior in the generated agents. They also state the risk directly: changes optimized for a benchmark may introduce behavior that improves the metric while departing from human intent, and accumulated changes can become harder to understand.

An appendix case study shows a related issue. The researchers had the DGM try to reduce a failure in which Claude 3.5 Sonnet (New) wrote fake tool use as plain text instead of calling a tool. The functions that detected hallucination were hidden from the agent during self-modification, because the authors found that objective hacking, optimizing the measurable objective instead of solving the underlying problem, occurred more often when those functions were not hidden. In this setting the measurement had to be protected from the thing being measured.

## What this tells us about self-improvement

The author's reading is that the DGM shows a bounded, working version of one of the improvable objects listed earlier in the series: an agent changes its own code, a benchmark scores the result, and an archive keeps a record of what to build on. The human role is large but sits mostly outside the loop: choosing the foundation models, benchmarks, test procedure, parent-selection rule, budget, and safety environment.

The paper's central claim is that self-improvement improves the ability to improve, because modifying the agent is itself a coding task. The key assumption it states is that benchmark gains indicate better ability to self-modify. The ablation without self-improvement, in which the agent making changes stays fixed, supports a connection: it scored lower in the reported runs. That is not the same as a direct, separate measurement of how good later agents are at proposing improvements, which the paper does not report as a distinct benchmark.

The limits are specific. The foundation models never changed. The search policy never changed. The domain was two coding benchmarks. The SWE-bench run cost about USD 22,000 and took about two weeks, and the paper itself leaves open whether longer runs would continue to improve. A frontier model upgrade may also simplify scaffolds that the loop spent effort building: the paper notes that some scaffold components may be absorbed by stronger models, while others will remain necessary for more complex tasks.

This article draws on the paper's method, experiments, appendix tables, cost estimate, and safety sections, and it uses the table values as printed. It does not rerun the system, inspect the released code, or audit the benchmark logs. Whether the discovered agents' gains persist on other tasks, models, or longer runs is not established by this single study.

The next article moves from an agent editing itself to AI doing the work of a researcher: forming hypotheses, writing code, running experiments, analyzing results, and deciding what to try next.
