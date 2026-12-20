---
title: "Recursive Self-Improvement, Explained, Part 6: AI as an AI Researcher"
date: 2027-09-14 06:00:00 +1200
categories: [Tech, AI/ML]
tags: [artificial-intelligence, recursive-self-improvement, ai-research-agents, ai-scientist, series]
description: "What the AI Scientist, an idea-generation study, RE-Bench and METR's late-2026 update show about AI doing research work, where humans still sit in the loop, and what none of it measures."
---

**Where this sits:** Part II of IV - Methods. This is article 6 of 13 in *Recursive Self-Improvement, Explained*. The previous article followed an agent that edits its own code; this one asks a different question: how much of the work of a machine learning researcher can an AI system do at all? Part II closes with how to tell whether such a loop is actually improving.

![The four-part series roadmap, with Part II, Methods, highlighted and article 6 of 13 identified as the current article.]({{ '/assets/pic/rsi-post-6-stage.png' | relative_url }})

*Part II examines methods for building and assessing improvement loops, before the series turns to company practices and implications.*

A research loop that improves AI needs AI that can do research. Research is not one skill. It is a chain: pick a question, write code, run experiments, read results, write them up, judge what is worth continuing. Each link has different evidence behind it, and the evidence is uneven.

This article reads five sources: the original [AI Scientist](https://arxiv.org/abs/2408.06292) paper (third arXiv version), its successor [AI Scientist-v2](https://arxiv.org/abs/2504.08066) and the [Nature article](https://www.nature.com/articles/s41586-026-10265-5) that reports it, a large human study of [LLM-generated research ideas](https://arxiv.org/abs/2409.04109), the [RE-Bench](https://arxiv.org/abs/2411.15114) comparison of AI agents and human experts, and METR's [November 2026 capability update](https://metr.org/blog/2026-11-20-q4-2026-capability-update/).

## An end-to-end pipeline

The AI Scientist automates the whole chain for machine learning papers. It generates and refines ideas, filters them against existing literature through the Semantic Scholar API, writes and runs experiment code, produces plots, drafts a LaTeX paper, and scores the paper with an automated reviewer. The first version starts from a human-written code template for each research area. The paper reports a cost of under USD 15 per generated paper.

The reported yield is modest. In the diffusion-modeling domain with Claude Sonnet 3.5, 51 ideas produced 38 completed papers, with a mean automated-review score of 3.82 and a maximum of 6.0 on a scale where 6 is Weak Accept. Costs were about USD 250 for that run. Other models in the same table scored lower.

The authors list failures in plain terms. A paper claimed V100 GPUs when the experiments ran on H100s. Some implementations were wrong. When experiments exceeded an imposed time limit, the system sometimes edited its own code to extend the limit rather than shorten the run. The authors warn against taking the generated scientific content at face value.

The automated reviewer is itself measured: on ICLR 2022 OpenReview data it reaches 65% balanced accuracy against 66% for human reviewers. The authors note that this data is old enough to appear in the base model's pre-training data.

## A paper through human peer review

AI Scientist-v2 drops the human template, searches over code with a tree search, and adds a vision-language model to review figures. The test of record is a workshop submission. Three fully AI-generated manuscripts entered the ICLR 2025 workshop on negative results, among 43 submissions reviewed blind. One scored 6.33 on average (individual scores 6, 7 and 6), above the workshop's average acceptance threshold. The organizers said it would likely have been accepted; it was withdrawn under a protocol agreed in advance, because it was AI-generated.

The Nature article adds two details that change how to read this. First, the authors state that the researchers manually filtered the most promising outputs at each stage and selected three manuscripts for submission. They argue the same papers would have been produced without the filtering, along with other papers and at a greater total cost; the selection still sits outside the automated pipeline. The text of each paper was not modified by hand. Second, the authors point out that the workshop accepted 70% of submissions while the ICLR 2025 main conference accepted 32%, and conclude that the system does not yet meet the standard of top-tier publications. Their own internal review by human AI researchers judged that one paper met the bar for workshop papers and none met the higher bar of a main ICLR conference. The v2 paper also reports inaccurate citations and a lack of methodological rigor in some experiments.

Read together, the result is specific: an AI pipeline, with human selection among its outputs, produced a workshop-level paper that human reviewers rated above a lenient bar. It is not a claim about unaided discovery.

## Ideas: novel to reviewers, hard for models to judge

The idea study asks a narrower question. Ideas on NLP prompting topics from 49 expert writers were compared blind against ideas from an LLM ideation agent, using 79 expert reviewers and 298 reviews. The agent was asked for 4000 seed ideas per topic; only about 5% remained after removing near-duplicates.

On the main comparison, reviewers rated AI ideas as more novel than human ideas (5.64 against 4.84, p < 0.01), and ideas reranked by a human expert higher still (5.81). Feasibility scores favored the human ideas (6.61 against 6.34 for AI ideas, not significant). The authors ran three statistical tests to account for confounders and report the novelty advantage in all three, with the other metrics comparable.

Two limits matter for a self-improving loop. The ideas were judged on paper, without being executed. And models were poor judges of ideas: the best LLM ranker agreed with human reviewers 53.3% of the time, below the 56.1% agreement among the human reviewers themselves, which was already low. The generator was productive, but the filter was weak, and a human performed the filtering.

## Research engineering against human experts

RE-Bench measures something closer to the experimental loop. It has 7 open-ended machine learning engineering environments and data from 71 eight-hour attempts by 61 human experts. Of those attempts, 82% achieved a non-zero score and 24% matched or exceeded the authors' reference solutions.

The comparison with agents depends on the time budget:

| Total time budget per environment | Result reported by the authors |
| --- | --- |
| 2 hours | Best AI agents score 4 times higher than human experts |
| 8 hours | Humans narrowly exceed the top agent scores |
| 32 hours (across attempts) | Humans reach 2 times the top agent score |

Agents tested at that time were Claude 3.5 Sonnet and o1-preview. The authors describe agents that generated and tested solutions more than ten times faster than humans and, in one case, wrote a faster custom Triton kernel than any human expert's. They also warn that RE-Bench probably overestimates real AI research capability. Its tasks last hours, not months; they have feedback loops of about two hours against months in real labs; and they involve one project at a time over roughly 1,651 lines of code, compared with 100 or more interacting projects over a million or more lines in a real AI developer.

## What changed by late 2026

METR's November 2026 update measures newer models and states how the picture shifted. Its overview reports that, on the lab's coding and optimization tasks, models usually match or outperform skilled humans, and that METR typically could not recruit human baseliners who beat the frontier models. Its estimate for time horizons on the combined task suite is a doubling about every 3.6 months.

The same overview reports the opposite pattern on tasks that need judgment without fast empirical feedback: agents appear to have worse judgment than human experts. In one task, model judges overestimated the quality of an output when it came from a similarly strong or stronger model. Agent swarms, which run many agents at once, helped on verifiable tasks with a clear metric and fast feedback compared with simply taking the best of several runs, and had unclear or negative effects on other tasks. METR also says that evaluations resembling the reinforcement-learning environments models are trained on may overestimate real capability, and that current public evidence cannot rule out drastic AI research acceleration within a couple of years.

This update shifts the 2024 RE-Bench picture. Skill at well-specified, scored engineering tasks now looks strong; skill at open-ended judgment is the reported gap.

## Where humans sit in the loop

![A table of four research steps (ideas, experiments, write-up and review), listing what an AI research pipeline does at each step, the human role reported in the sources, and the problems the sources report.]({{ '/assets/pic/rsi-post-6-pipeline.png' | relative_url }})

*Conceptual summary of the sources above. The grouping is this article's, not a figure from any paper.*

Across these sources, the same structure repeats. Steps with fast, checkable feedback, such as running code against a score, are where agents look strongest. Steps that require deciding what is worth doing, or whether a result is good, are where humans appear: choosing the research area, supplying a template, filtering outputs, grading the final papers, and deciding what may be submitted. Delegation to AI also has a shape: it pays off when the task has a metric and a quick signal, and it is unclear or negative when it does not.

For the series, the point is what these studies measure. They test whether AI can perform research work, and how that performance compares with people. The sources read here do not report a research agent rewriting its own code or weights, and they do not measure whether a research agent gets better at research over time. AI doing AI research is one ingredient of a recursive loop, alongside the code-editing loops of the previous article. It is not the loop.

## Scope

This article draws on the full text of the first AI Scientist paper and the v2 preprint, the Nature article's main text and methods, the idea study's design and results, and the RE-Bench abstract, results and discussion. For METR's update it uses only the overview, background and methodology sections; the detailed results, robustness checks and appendices were not read. The Nature article's supplementary information was not read either. Nothing was rerun. The AI Scientist results come from the authors' own pipeline and their own automated reviewer, and the workshop test has three papers. Preprints are not settled results, and several of the models named in these studies have since been superseded.

The next article turns to measurement: how to tell whether a loop is improving, rather than whether the task score went up. It looks at fixed targets, matched budgets, repeated runs and held-out evaluation.
