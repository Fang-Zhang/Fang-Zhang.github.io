---
title: "Recursive Self-Improvement, Explained, Part 7: How Do We Know the Loop Is Improving?"
date: 2027-05-04 05:55:01 +1200
categories: [Tech, AI/ML]
tags: [artificial-intelligence, recursive-self-improvement, evaluation, ai-research-agents, series]
description: "Why a rising benchmark score does not show that a self-improving agent is getting better at improving, and how AIDE2 and Waiting for Godel test fixed budgets, held-out tasks, repeated runs and editor-versus-target comparisons."
---

**Where this sits:** Part II of IV - Methods. This is article 7 of 13 in *Recursive Self-Improvement, Explained*. The previous articles covered loops that train on a model's own outputs, agents that rewrite their own code, and AI systems doing research work. This article closes Part II with the measurement question: when such a loop runs, what evidence shows that it is improving, and improving at improving? Part III then turns to what research labs have reported.

![The four-part series roadmap, with Part II, Methods, highlighted and article 7 of 13 identified as the current article.]({{ '/assets/pic/rsi-post-7-stage.png' | relative_url }})

*Part II examines methods for building and assessing improvement loops, before the series turns to company practices and implications.*

A self-improving agent that scores higher after each round has shown one thing: its score went up. Whether the agent became a better improver, whether the gain would survive on tasks it never saw, and whether it came from a better algorithm or from more compute are separate questions. Each needs a different control.

This article reads two preprints that take the question seriously. [Recursive self-improvement of AI research agents](https://arxiv.org/abs/2609.26457) (submitted 22 September 2026) describes AIDE2, a system from Weco AI in which a research agent rewrites its own code. [Waiting for Godel: Do Self-Improving Agents Improve at Improving?](https://arxiv.org/abs/2612.06167) (submitted 3 December 2026), from Inherent Laboratories, proposes a way to measure improving ability directly and reports a result that is less favorable to the loop. Both are preprints. Neither has been settled by replication.

## Three claims that look alike

The series has already separated several meanings of recursive self-improvement. For measurement, three claims need to be kept apart:

1. **Task performance rose.** The agent, or the system it produces, scores higher on a benchmark.
2. **The gain transfers.** The improvement holds on tasks and domains that did not influence which changes were kept.
3. **The agent improves at improving.** The modified agent is a better producer of further modifications than its predecessor.

The first is the easiest to observe and the weakest evidence for the loop. Waiting for Godel states why: benchmark improvements do not necessarily isolate changes in a system's ability to produce further improvements.

## Why a rising curve is ambiguous

The Waiting for Godel paper gives a specific reason. In a self-modifying lineage, each edit changes two things at once: the editor, which is the agent making the change, and the target, which is the agent being changed. The gain from a self-edit reflects both the editor's skill and the opportunities that the current target offers.

The paper lists the ways this can mislead:

- Headroom shrinks as scores approach the ceiling. Gains can slow down even if every agent in the lineage is a better improver than the one before it.
- Gains can grow because later targets offer easier improvements, even if later editors are no more skilled than earlier ones.
- Acceleration depends on the reward scale. A monotone transformation keeps the ordering of agents but can change whether successive gains grow or shrink.
- A composite capability index is still a measure of performance on the benchmarks it includes. Models could improve quickly at coding and verifiable problems while making little progress in choosing research directions, and an index dominated by the former could rise without progress on the bottleneck.
- Limits on compute or experiment throughput can stop better research decisions from turning into accelerating growth.

The authors conclude that accelerating benchmark performance is neither necessary nor sufficient evidence of the feedback, and that the absence of acceleration does not rule out improving ability.

## One design: fixed budgets, private grades, repeated runs

AIDE2 is built around an inner loop and an outer loop. In the inner loop, a research agent edits code to improve a measurable metric on a task, spending a fixed dollar budget that covers its tokens and the cost of running its solutions. In the outer loop, a second agent reads earlier agents and their grades and proposes a rewrite of the current best agent's code. Each accepted rewrite becomes the agent that the next round edits.

The paper's design contains several controls that map onto the measurement problem:

- **Fixed budget.** Every agent is graded under the same per-task budget, so a gain is meant to reflect a better algorithm rather than more spending.
- **Separate signals.** The inner agent sees a public score. The outer loop selects on a private held-out grade, so the inner agent cannot directly optimize the criterion used to keep it.
- **Averaging.** Each task is run several times and the scores are averaged.
- **Fixed components.** The outer-loop rule for keeping an agent is fixed: the highest private grade so far. The inner agent's own search and selection policy is editable. Within each loop the model is fixed: Claude Opus 4.7 drives the outer loop, and Gemini 3 Flash runs every inner-loop agent. What changes is harness code, not model weights.
- **Human baseline.** A production research agent, AIDE-human, developed by Weco's research team over two years, serves as the comparison.

In one autonomous 8-day run, the system produced a 100-node trajectory: the initial agent plus 99 rewrite proposals. Seven were accepted, at steps 2, 6, 28, 39, 47, 63 and 85, and the incumbent grade rose from 0.703 to 0.778. On the same grade, AIDE-human scored 0.749. Two further complete runs of the same protocol accepted two and four rewrites.

The authors say plainly that this trace does not show generalization, because candidates were selected on that same grade. The test of generalization is separate.

## Held-out evaluation

To test transfer, the paper evaluates the discovered agents on four external benchmarks that never influenced selection:

| Benchmark | Role in the paper | Size reported |
| --- | --- | --- |
| ALE-Bench | Same task family, no overlap with selection tasks | 10 tasks, 10 seeds per task |
| MLE-Bench | Same task family, no overlap | 22 tasks, 3 seeds per task |
| FML-Bench | Same task family, no overlap | 18 tasks, 3 seeds per task |
| WeatherBench 2 | Outside the selection task families | 1 task, 3 seeds |

The final incumbent, AIDE85, matches or exceeds AIDE-human on all four. The gains are not monotone across checkpoints: an earlier incumbent, AIDE47, scores best on MLE-Bench and WeatherBench 2. The paper reports that on WeatherBench 2 both evolved checkpoints reached nearly identical gains on every seed, while the initial agent and AIDE-human reached a comparable solution on at most one seed.

A further held-out measure was not part of the objective at all. On GPU kernel-engineering tasks, the authors measure a reward-hacking rate: each agent optimizes kernels against an isolated speedup measurement, and the kernels are then inserted into model training loops to see how much of that proxy gain survives. The rate was 55% for the initial agent, 39% for AIDE47 and 32% for AIDE85, against 39% for AIDE-human, over 38 held-out pairs. The authors state that this shows a behavioral change but does not identify which rewrites produced it.

## The step that is hardest to measure

AIDE2 also tests the third claim, with what the authors call an ignition test: does a discovered agent drive the self-improvement loop better than the agent that produced it? Both arms started from the same inner-loop agent, AIDE47, and ran three seeds of 50 steps. They differed only in which agent drove the outer loop: AIDE47 or AIDE-human.

The mean endpoints were 0.780 and 0.782. The AIDE47 arm reached its final region in roughly 20 steps, against roughly 40 for the reference. The authors call the result inconclusive. With three seeds per arm they claim neither that AIDE47 is a better self-improver nor that it is worse. They report that noise compounds across the two loops, that a falsely accepted rewrite can derail the outer loop, and that stronger conclusions would require more outer-loop seeds and a held-out evaluation of each seed's final agent, which they describe as prohibitively costly.

The paper reports a real transfer result and an unresolved improving-at-improving result. The loop produced better agents on the tasks it was graded on and on others. Whether it produced better improvers is, in their own words, not established.

## A direct measure: editor advantage

Waiting for Godel addresses the unresolved step by changing the comparison. Instead of looking at the sequence of scores along one lineage, it holds the target fixed and swaps the editor.

![A diagram contrasting a lineage in which each agent edits itself, so editor and target change together, with an editor swap in which an initial editor and an evolved editor each edit the same fixed target under the same budget and the difference in resulting reward is the editor advantage.]({{ '/assets/pic/rsi-post-7-editor-swap.png' | relative_url }})

*Conceptual summary of the method in the Waiting for Godel preprint. The layout and wording are this article's, and the figure shows no measured values.*

Define the edit gain as the reward of the edited target minus the reward of the target before editing. The editor advantage of editor A over editor C on target B is the difference between the reward of B after A edits it and the reward of B after C edits it. Both editors get the same target code, the same editing budget and the same evaluation history. A positive advantage means that A produced the higher-scoring agent on that target.

The paper uses this in two places. During agent generation, the archive's parent selection favors agents with high task reward, high editor advantage and few existing children, so the search is explicitly pushed to improve both. Then, in a final test, one evolved editor and the initial editor each edit the same targets drawn from the run's archive, spanning its range of rewards. In the reported experiments there were three shared targets, and each editor made three independent edits of each. The evolved editor is the archive agent with the highest mean descendant reward among those with at least two descendants, and the targets are archive agents whose rewards are closest to evenly spaced values across the archive's reward range.

Details of the setup:

- Five models were tested as editors: the open-weight Kimi-K3, Kimi-K3.1-Pro and GLM-5.3-Flash, and Claude Sonnet 5.5 and Claude Opus 5.5. The Claude models acted only as the editor, with GLM-5.3-Flash as the task solver.
- Three benchmarks were used: Polyglot, Terminal-Bench 2.0 and ARC-AGI-3 (the ARC-Interactive community corpus), each split into train and validation sets.
- Editors saw full trajectories and per-task rewards for the train set, but only the mean reward of each generation on the validation set. Reported rewards are validation rewards.
- Model weights were fixed throughout. Only harness code changed. Parent selection and the evaluation tasks were also fixed.

## What the editor swap found

All five models produced agents with higher validation reward than their initial agent. Stronger models reached higher scores, and with the task solver held fixed, Opus 5.5 produced the highest final reward, followed by Sonnet 5.5 and then GLM-5.3-Flash.

On the improving-at-improving question the result is weaker. The estimated editor advantages are positive in most configurations, but they vary across models and benchmarks and are not uniformly distinguishable from zero. Both editors tended to improve low-reward targets and could degrade targets that were already strong. Evolved editors did contain sensible workflow changes, such as log analysis, patch validation, regression checks and spawning reviewers. They also generated fewer tokens per edit in most comparisons. The authors read this as efficiency without consistently better edits: the evolved harness streamlines work a capable initial agent can already do.

The authors then re-examine a prior result. Hyperagents had reported that a self-modifying meta agent improves at improving, judged by its advantage over an ablation with a fixed editor. Waiting for Godel reran that ablation on paper review and robotics reward design with five runs per setting, and reproduced the large gap with the original prompt. Adding one sentence stating where earlier agents' evaluation results are stored substantially narrowed the gap in median performance. A longer prompt that also stated the self-improvement objective brought the two methods to similar medians. The reported advantage of editor evolution therefore depended on what the starting prompt told the fixed editor.

## Checks side by side

| Check | AIDE2 | Waiting for Godel |
| --- | --- | --- |
| Question asked | Does the loop find agents that do better research work, and does a found agent drive the loop better? | Does self-modification produce a better editor, separate from a better task solver? |
| Object changed | Research-agent harness code | Agent harness code |
| Fixed components | Models inside each loop; outer acceptance rule | Model weights; parent selection; evaluation tasks |
| Budget control | Same dollar budget per task for every graded agent | Same editing budget and evaluation history for both editors |
| Selection versus testing | Private held-out grade for selection; four external benchmarks for transfer | Validation reward only; editors see only its mean |
| Repeated runs | Averaged seeds per task; three seeds per arm in the ignition test | Three independent edits on each of three shared targets; five runs in the Hyperagents rerun |
| Human reference | Production agent built by a human team | Initial editor; original and revised starting prompts |
| Result on improving at improving | Inconclusive | Not consistently better; fewer tokens per edit |

*This table is this article's comparison of the two preprints' designs. The studies use different tasks, models and scores, so their numbers are not comparable.*

## What the sources show

This section is this article's reading.

Four practical rules follow from the two designs. Measure on tasks that did not drive selection. Hold the budget fixed so that a gain cannot come from extra spending. Repeat runs, because both papers report noise that can mislead a single comparison. And separate the editor from the target before attributing a gain to improving ability.

The two papers do not conflict as much as they first appear to. AIDE2 shows that a loop can keep finding harness changes that transfer across benchmarks. Waiting for Godel shows that such gains in task performance do not by themselves show a better improver, and that in its settings the evolved editors were not consistently better. Both agree that the question of improving at improving is the hard one, and neither answers it for sustained loops.

Neither result implies an intelligence explosion, and neither rules out that a broader loop could do better. Waiting for Godel notes that its parent selection and evaluation tasks were fixed, so small editor advantages do not rule out stronger results with broader affordances. AIDE2's authors note that the discovered agents remain complex and hard to interpret, and that it is unclear which components drive performance.

## Scope

This article draws on the full main text of both preprints, read from their arXiv HTML versions. The appendices of each were consulted only for specific details; the per-benchmark protocols, the rejected proposals, the code-change examples and the other appendix material were not read in full. Nothing was rerun, and every number above is attributed to the paper that reports it. AIDE2 is a system built by the company that also built the human baseline it is compared with, and its ignition test is inconclusive by its own account. Waiting for Godel uses small numbers of targets and edits, and its authors say that its fixed components limit what it can conclude. Both studies name models that have since been superseded, and both are preprints.

Together they complete Part II: methods for building loops, and the first methods for checking whether they work. The next article begins Part III with company practices, starting with Google DeepMind's AlphaEvolve and what its reports say about candidate generation, evaluation and infrastructure.
