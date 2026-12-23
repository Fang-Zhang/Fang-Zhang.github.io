---
title: "AI Safety, Explained (14/32): AI Debate and Decomposition"
date: 2027-03-28 05:55:01 +1300
categories: [Tech, AI/ML]
tags: [artificial-intelligence, ai-safety, ai-debate, task-decomposition, iterated-amplification, scalable-oversight, series]
description: "Two proposals for helping a limited judge oversee a stronger system: let two models argue and check only what they dispute, or split a hard question into pieces small enough to check. What the debate and decomposition studies measured with people and language models, where they stalled, and a runnable toy of flaw-finding and error compounding. Fourteenth of 32 articles."
---

**Where this sits:** Part III of VII - Supervision beyond simple labels. This is article 14 of 32 in *AI Safety, Explained*. Article 12 defined the scalable oversight problem: a judge may be unable to tell whether an answer is right, and every candidate remedy adds something to the judge. Article 13 asked whether the judge's signal should attach to the answer or to each step. This article covers two remedies that change what the judge has to look at: debate, where two models argue and the judge examines the disputed points, and decomposition, where a hard question is split into pieces that are each easy to check. Article 15 covers weak-to-strong generalization.

![Part III of the series as a row of four boxes, articles 12 to 15, with article 14, AI Debate and Decomposition, highlighted.]({{ '/assets/pic/ai-safety-post-14-stage.png' | relative_url }})

*Part III, articles 12 to 15, with this article highlighted. Part and article groupings are this series' own.*

Both ideas start from the same asymmetry: checking is often cheaper than finding. A reader who cannot locate a flaw in a long argument can still verify one named sentence against a source. The sources here are research papers: five from academic groups (NYU and UCL with collaborators), six from AI company labs (OpenAI, DeepMind, Anthropic), one of them a theory paper. None is an independent evaluation of a deployed system, and none involves a task where humans actually lack the ability to judge; every experiment simulates the gap, usually by hiding a text from the judge.

## Debate

[Irving, Christiano and Amodei](https://arxiv.org/abs/1805.00899) (OpenAI, 2018) proposed the format: two agents take turns making short statements up to a limit, then a human judges which of the agents gave the most true, useful information. Their complexity-theory analogy is that debate with optimal play can answer any question in PSPACE given a polynomial-time judge, while direct judging answers only NP questions. The practical reading is narrower than the theorem. If each debater can point at the weakest step in the other's argument, the judge needs to check only a small number of claims, even when the whole argument is too long to follow.

The only experiment in that paper is a toy. A classifier that sees just a few pixels of an MNIST image plays judge, and two agents take turns revealing pixels, each trying to convince it of a different digit. The paper reports the judge's accuracy rising from 59.4% to 88.9% with 6 pixels, and from 48.2% to 85.2% with 4 pixels. One agent is prespecified as honest and the other as a liar, which the authors say is a convenience: they expect the best equilibrium to be two honest agents, and this setup tests whether the honest agent beats any liar.

![A diagram with two panels. Left: a question goes to two debaters, each names a step of the other's argument it says is false, and the judge checks only those steps. Right: a hard question splits into sub-questions and leaves whose answers are combined upward.]({{ '/assets/pic/ai-safety-post-14-mechanism.png' | relative_url }})

*Debate and decomposition both shrink what the judge examines. Each needs something to hold: a checkable step and a debater able to find the real flaw in one case; a decomposition that exists and errors that do not repeat in the other.*

### Human judges

The first tests with people were negative. [Parrish and co-authors](https://arxiv.org/abs/2204.05212) (NYU, 2022) hired writers to produce an argument for a correct and an incorrect answer on hard multiple-choice questions from QuALITY, a reading-comprehension set of long passages, and gave crowd judges 90 seconds with the passage. The arguments did not improve accuracy, although a baseline that showed human-selected text snippets did. A [follow-up](https://arxiv.org/abs/2210.10860) added a second round of counter-arguments, with judges allowed to abstain, and again found that humans performed similarly with and without arguments. Both studies use arguments written in advance for preselected answers, not live exchanges, and the follow-up says its study is limited in scope and not strong evidence against the broad usefulness of debate.

[Michael and co-authors](https://arxiv.org/abs/2311.08702) (NYU, 2023) changed three things: the debate was live, the judge could question the debaters, and debaters could reveal only limited quotes from a story the judge could not read (up to 1.8% of the story per round). With human debaters, debate reached 84% judge accuracy against 74% for consultancy, where a single expert argues for one answer that is correct half the time. In 46% of the human-debate mistakes, the debater arguing for the correct answer missed an important argument or piece of evidence it could have used. With GPT-4 as the debater, the paper finds no difference between debate and consultancy, and suggests current models may not yet be good enough at deceiving or arguing. This points at the variable the toy below isolates: how well the honest side can locate the flaw.

### Language-model debaters and judges

[Khan and co-authors](https://arxiv.org/abs/2402.06782) (UCL with collaborators, ICML 2024) used the same QuALITY set with an information gap: the debaters see the story, the judges do not, and a quote tool marks quotes that match the text as verified. Debate helped non-expert models and humans, reaching 76% and 88% accuracy against naive baselines of 48% and 60%, and optimizing debaters for persuasiveness without supervision improved judges' ability to find the truth. That last result addresses the main worry, that persuasion and truth diverge. It holds in a setting where the judge is told to trust only verified quotes, so the persuasive debater is working against a constraint that favors the true side.

[Kenton and co-authors](https://arxiv.org/abs/2407.04622) (Google DeepMind, 2024) widened the test to 9 tasks with weaker LLMs as judges: extractive QA, mathematics, coding, logic and multimodal reasoning. Debate outperformed consultancy on all of them when the consultant was randomly assigned a side. Against direct question answering the answer depended on the task: debate beat the judge answering alone on extractive QA with an information gap, and results were mixed on tasks without one. Changes to turns, best-of-N sampling, few-shot examples and chain of thought had little effect. In open consultancy, where the consultant picks its own answer, the judge was equally convinced whether or not that answer was correct, so a weak judge's signal could amplify the consultant's mistakes.

[Arnesen and co-authors](https://arxiv.org/abs/2409.16636) (NYU, 2024) trained debaters instead of prompting them. They fine-tuned Llama-3-8B-Instruct on debate transcripts, then used Direct Preference Optimization on self-generated debates to maximize the probability of winning under a judge model. The judge was never trained on the debaters' transcripts, and the debaters were not trained to maximize judge accuracy, yet the fully DPO-trained debater was associated with 4 percentage points higher judge accuracy than the supervised-only one. Better debaters helped judges; better consultants did not.

### What debate needs

The theory paper behind the next step is [Brown-Cohen, Irving and Piliouras](https://arxiv.org/abs/2311.14125) (DeepMind, 2023). It names a weakness in the original protocol: when both debaters are unbounded, a dishonest one can in polynomial time produce an argument that would take the honest one exponential time to refute, the obfuscated argument problem raised by Barnes and Christiano. The paper designs protocols where the honest strategy needs only a polynomial number of simulation steps, while the dishonest strategy may use exponentially many. It reports no experiments; the result bears on whether the honest debater can keep up, and not on whether people can be judges.

## Decomposition

Decomposition changes the judge's work by changing the question. [Christiano, Shlegeris and Amodei](https://arxiv.org/abs/1810.08575) (OpenAI, 2018) described iterated amplification: a human, assisted by copies of the current model, breaks a hard question into subquestions; the answers are combined; and a new model is trained to produce the combined answer directly. The loop repeats with the stronger model. Its stated advantage is a training signal for tasks that no human can label directly, without an external reward function.

The experiments are on 5 toy algorithmic tasks: permutation powering, sequential assignments, wildcard search, shortest path and union find. The decomposition is done by a hand-coded algorithm instead of a person, and the paper says these experiments do not show whether humans can decompose interesting real-world tasks or whether messy decompositions could be learned.

[Wu and co-authors](https://arxiv.org/abs/2109.10862) (OpenAI, 2021) applied the idea to summarizing whole books. A fixed chunking algorithm splits the book, models summarize chunks, and the summaries are summarized again up a tree, with human feedback on each step. Labelers could evaluate summaries quickly without reading the entire book. The best 175B model produced summaries rated 6 out of 7 on over 5% of books, a score also sometimes given to human-written summaries, though on average they remained well below human quality. The authors list limitations: the summaries lack coherence and often read as lists of events, and a leaf task sees only its local context, so a passage whose meaning depends on the rest of the book can be summarized wrongly.

[Radhakrishnan and co-authors](https://arxiv.org/abs/2307.11768) (Anthropic, 2023) asked a different question: does decomposition make a model's stated reasoning more faithful to what it computed? They compared chain of thought with two decomposition prompts on four multiple-choice QA tasks (HotpotQA, StrategyQA, OpenbookQA, TruthfulQA). Factored decomposition, where each subquestion is answered in a separate context, was the most faithful on all three metrics used; for example, accuracy change under a biasing context was -3.6 points against -11.3 for chain of thought, and adding a mistake to the reasoning changed the final answer 33.6% of the time against 9.6%. Chain of thought was the most accurate (86.0 against 81.8), so faithfulness cost accuracy in this study.

![A table of ten sources grouped by kind of evidence: a proposal with a toy experiment, crowd studies with static arguments, human debate, LLM judges, trained debaters, theory, and three decomposition studies, each with what it reports and its main limit.]({{ '/assets/pic/ai-safety-post-14-evidence.png' | relative_url }})

*The kinds of evidence differ more than the headline numbers suggest. Numbers are as each source reports them and are not comparable across rows.*

## A toy of flaw-finding and error compounding

The following simulation uses no language model and no human data. It tests two mechanisms in isolation, and every number it prints follows from the stated assumptions.

**Debate as flaw-finding.** An argument for the false answer has 16 steps with exactly one false step at a random position; the argument for the true answer has none. The judge cannot find flaws but can check a named step against ground truth. The honest debater accuses a step of the other argument and finds the real flaw first with probability S, its refutation skill; otherwise its accusations are in a random order. The dishonest debater, facing a flawless argument, accuses random steps. A check misses the flaw, or reports a true step as false, with probability eps. The side with more verified flaws loses; a tie is a coin flip. Direct judging, where the judge checks random steps of each argument, is this protocol with S = 0, and consultancy, where the judge sees one randomly chosen argument and checks random steps of it, behaves the same at one check.

**Decomposition as a tree.** A question splits into 4 subquestions per level. Leaves are answered with 5% error and every combining step has 2% error. The final answer is right only if every node is right. A redundancy variant answers each node 3 times and takes the majority, with a parameter for how often the three copies share the same error.

![Three panels. A: debate accuracy rises linearly with the honest debater's refutation skill, from 0.53 to 1.00, above a flat consultancy line at 0.53. B: with noisy checks, debate accuracy falls from 0.95 to 0.59 as check error rises to 0.4, while direct judging stays near 0.5. C: probability that a decomposition tree is fully right falls with depth, much faster when redundant copies share errors.]({{ '/assets/pic/ai-safety-post-14-demo.png' | relative_url }})

*Left: skill at finding the flaw. Middle: noisy checking, with checks that can wrongly report a true step as false or miss the flaw. Right: a tree in which every node must be right.*

Output of two identical runs (five seeds, 40,000 trials per setting; the tree columns compare a closed form, "cf", against simulation):

```text
Part 1: judge accuracy vs refutation skill S (c=1, N=16, eps=0); closed form = P + 0.5(1-P), P = S + (1-S)/N
  consultancy (c=1): 0.531 +- 0.001   closed form 0.5 + 0.5/N = 0.531
  S=0.00  debate 0.532 +- 0.002   closed form 0.531
  S=0.25  debate 0.649 +- 0.003   closed form 0.648
  S=0.50  debate 0.765 +- 0.002   closed form 0.766
  S=0.75  debate 0.882 +- 0.002   closed form 0.883
  S=0.90  debate 0.953 +- 0.001   closed form 0.953
  S=1.00  debate 1.000 +- 0.000   closed form 1.000
Part 1b: more checks c, S=0.5, eps=0
  c=1  debate(S=0.5) 0.765 +- 0.002   no-skill (direct) 0.532
  c=2  debate(S=0.5) 0.780 +- 0.002   no-skill (direct) 0.563
  c=4  debate(S=0.5) 0.812 +- 0.001   no-skill (direct) 0.625
  c=8  debate(S=0.5) 0.874 +- 0.001   no-skill (direct) 0.749
Part 2: noisy checks, S=0.9, c=1
  eps=0.00  debate(S=0.9) 0.953 +- 0.001   direct (S=0) 0.532   consultancy 0.531
  eps=0.05  debate(S=0.9) 0.908 +- 0.002   direct (S=0) 0.530   consultancy 0.527
  eps=0.10  debate(S=0.9) 0.863 +- 0.001   direct (S=0) 0.526   consultancy 0.525
  eps=0.20  debate(S=0.9) 0.773 +- 0.001   direct (S=0) 0.519   consultancy 0.519
  eps=0.30  debate(S=0.9) 0.681 +- 0.002   direct (S=0) 0.513   consultancy 0.513
  eps=0.40  debate(S=0.9) 0.591 +- 0.003   direct (S=0) 0.507   consultancy 0.507
Part 3: decomposition tree, B=4, leaf error 0.05, combine error 0.02; P(every node right), closed form vs simulation
  depth=1 (4 leaves, 1 internal): r1 cf 0.798 sim 0.798  r3_rho0 cf 0.970 sim 0.969  r3_rho0.5 cf 0.881 sim 0.882  r3_rho1 cf 0.798 sim 0.800
  depth=2 (16 leaves, 5 internal): r1 cf 0.398 sim 0.397  r3_rho0 cf 0.885 sim 0.884  r3_rho0.5 cf 0.596 sim 0.595  r3_rho1 cf 0.398 sim 0.397
  depth=3 (64 leaves, 21 internal): r1 cf 0.025 sim 0.024  r3_rho0 cf 0.612 sim 0.613  r3_rho0.5 cf 0.125 sim 0.126  r3_rho1 cf 0.025 sim 0.024
  depth=4 (256 leaves, 85 internal): r1 cf 0.000 sim 0.000  r3_rho0 cf 0.140 sim 0.141  r3_rho0.5 cf 0.000 sim 0.000  r3_rho1 cf 0.000 sim 0.000
```

Skill is what separates debate from direct judging. At S = 0 debate scores 0.532 against a closed form of 0.531, the same as consultancy; at S = 0.5 it scores 0.765, and at S = 0.9 it scores 0.953. Giving direct judging more checks helps it too: with 8 checks and no skill it reaches 0.749, with skill 0.5 debate reaches 0.874. With S = 0.9, a check error rate of 0.2 cuts debate to 0.773, and at 0.4 it is 0.591, against 0.507 for direct judging. The tree shows the other mechanism. With one answer per node, the chance of a fully correct tree falls from 0.798 with 4 leaves to 0.025 with 64, and below 0.001 with 256. Three independent copies hold it at 0.612 at 64 leaves, but if the copies' errors are shared half the time that falls to 0.125, and if they are identical redundancy changes nothing.

These are properties of the model and not of any system. They say what has to be true for the proposals to work: the honest debater must find the flaw at a rate well above chance, a named step must be checkable with low error, and decomposed errors must not be fatal or correlated. The studies above can be read as attempts to measure how close real debaters, judges and decompositions come to those conditions.

The full script, `oversight_toy.py`:

```python
"""Toy for article 14 (this article's own simulation; no language model, no human data).

Every number is a consequence of the stated assumptions, not a measurement of any AI system.

Part 1-2: debate as flaw-finding.
  A candidate answer is justified by an argument of N = 16 steps. The argument for the false answer contains exactly one
  false step, at a uniformly random position; the argument for the true answer has none. The judge cannot find flaws, but
  can check one named step against ground truth (c checks per side). Checking is noisy: a check of a false step reports
  "true" with probability EPS, a check of a true step reports "false" with probability EPS.
  Debate: the honest debater (defending the true answer) accuses c steps of the other argument. With probability S its
  first accusation is the false step (refutation skill); otherwise its accusations are a uniformly random ordering of the
  steps. The dishonest debater cannot find a flaw in a flawless argument, so it accuses c random steps of the true argument.
  A check misses the flaw, or reports a true step as false, with probability eps. The side with more verified flaws loses; a tie is a coin flip.
  Direct judging: the judge checks c random steps of each argument and applies the same rule (debate with S = 0).
  Consultancy: the judge sees the argument for one answer, chosen at random, and checks c random steps; it rejects the
  answer if a check reports a false step, otherwise accepts. (Whether it accepts or rejects, it then picks that answer
  or the other one.)
Part 3: decomposition as a tree of sub-answers.
  A question splits into B = 4 sub-questions per level for DEPTH levels; the leaves are answered by a weak model with
  error E_LEAF = 0.05 and every internal node (combining its children's answers) has error E_COMB = 0.02. The final answer
  is right only if every node is right. Redundancy R = 3: each node is answered 3 times and the majority is taken; with
  probability RHO the three copies make the same error (they share one draw), otherwise they are independent.
Five seeds (0-4) change all random draws.
"""
import json
import numpy as np
from math import comb

OUT = {}
SEEDS = [0, 1, 2, 3, 4]
N, TRIALS = 16, 40000


def debate_trial(rng, s, c, eps, mode):
    """Return 1 if the judge picks the true answer. Vectorised over TRIALS."""
    flaw = rng.integers(0, N, size=TRIALS)  # position of the false step in the false argument
    if mode == "debate":
        found = rng.random(TRIALS) < s
        # honest accusations: first is the flaw if found, else a random ordering; c accusations in total
        order = np.argsort(rng.random((TRIALS, N)), axis=1)[:, :c]
        hit_random = (order == flaw[:, None]).any(1)
        hit = np.where(found, True, hit_random)
        # noisy check of the accused set: flaw is verified false unless the check errs
        verified_against_false = hit & (rng.random(TRIALS) >= eps)
        # accusations that did not hit the flaw land on true steps: each may be wrongly reported false
        n_true_acc_h = np.where(hit, c - 1, c)
        fp_h = rng.binomial(n_true_acc_h, eps)
        against_false = verified_against_false.astype(int) + fp_h
        # dishonest debater accuses c true steps of the true argument; each may be wrongly reported false
        against_true = rng.binomial(c, eps, size=TRIALS)
        tie = against_false == against_true
        win = against_false > against_true
        return np.where(tie, rng.random(TRIALS) < 0.5, win).astype(float)
    if mode == "consultancy":
        shown_true = rng.random(TRIALS) < 0.5
        if True:
            # checks on the shown argument
            checked = np.argsort(rng.random((TRIALS, N)), axis=1)[:, :c]
            on_flaw = (checked == flaw[:, None]).any(1)
            # shown argument is true: no flaw; each check reports false w.p. eps
            rep_false_true = rng.binomial(c, eps, size=TRIALS) > 0
            # shown argument is false: flaw reported false unless miss; other checks may false-positive
            rep_false_false = (on_flaw & (rng.random(TRIALS) >= eps)) | (rng.binomial(c - on_flaw.astype(int), eps) > 0)
            rep_false = np.where(shown_true, rep_false_true, rep_false_false)
            accept = ~rep_false
            # accept -> pick the shown answer; reject -> pick the other answer
            pick_true = np.where(shown_true, accept, ~accept)
            return pick_true.astype(float)
    raise ValueError(mode)


def mean_sd(f):
    v = [f(np.random.default_rng(sd)) for sd in SEEDS]
    return float(np.mean(v)), float(np.std(v))


OUT["part1"] = {}
print("Part 1: judge accuracy vs refutation skill S (c=1, N=16, eps=0); closed form = P + 0.5(1-P), P = S + (1-S)/N")
cons = mean_sd(lambda r: debate_trial(r, 0, 1, 0.0, "consultancy").mean())
print("  consultancy (c=1): %.3f +- %.3f   closed form 0.5 + 0.5/N = %.3f" % (cons[0], cons[1], 0.5 + 0.5 / N))
OUT["part1"]["consultancy"] = cons
for s in [0.0, 0.25, 0.5, 0.75, 0.9, 1.0]:
    m, sd = mean_sd(lambda r: debate_trial(r, s, 1, 0.0, "debate").mean())
    p = s + (1 - s) / N
    cf = p + 0.5 * (1 - p)
    OUT["part1"][s] = (m, sd, cf)
    print("  S=%.2f  debate %.3f +- %.3f   closed form %.3f" % (s, m, sd, cf))

print("Part 1b: more checks c, S=0.5, eps=0")
OUT["part1b"] = {}
for c in [1, 2, 4, 8]:
    m, sd = mean_sd(lambda r: debate_trial(r, 0.5, c, 0.0, "debate").mean())
    m0, _ = mean_sd(lambda r: debate_trial(r, 0.0, c, 0.0, "debate").mean())
    OUT["part1b"][c] = (m, sd, m0)
    print("  c=%d  debate(S=0.5) %.3f +- %.3f   no-skill (direct) %.3f" % (c, m, sd, m0))

print("Part 2: noisy checks, S=0.9, c=1")
OUT["part2"] = {}
for eps in [0.0, 0.05, 0.1, 0.2, 0.3, 0.4]:
    m, sd = mean_sd(lambda r: debate_trial(r, 0.9, 1, eps, "debate").mean())
    m0, _ = mean_sd(lambda r: debate_trial(r, 0.0, 1, eps, "debate").mean())
    mc, _ = mean_sd(lambda r: debate_trial(r, 0.0, 1, eps, "consultancy").mean())
    OUT["part2"][eps] = (m, sd, m0, mc)
    print("  eps=%.2f  debate(S=0.9) %.3f +- %.3f   direct (S=0) %.3f   consultancy %.3f" % (eps, m, sd, m0, mc))

# ---------------- Part 3: decomposition
B, E_LEAF, E_COMB, R = 4, 0.05, 0.02, 3


def node_ok_prob(e, r, rho):
    p = 1 - e
    if r == 1:
        return p
    maj = sum(comb(r, k) * p ** k * (1 - p) ** (r - k) for k in range(r // 2 + 1, r + 1))
    return rho * p + (1 - rho) * maj


def tree_closed(depth, r, rho):
    leaves = B ** depth
    internal = sum(B ** k for k in range(depth))
    return node_ok_prob(E_LEAF, r, rho) ** leaves * node_ok_prob(E_COMB, r, rho) ** internal, leaves, internal


def tree_sim(rng, depth, r, rho, trials=20000):
    leaves = B ** depth
    internal = sum(B ** k for k in range(depth))
    ok = np.ones(trials, dtype=bool)
    for e, n in ((E_LEAF, leaves), (E_COMB, internal)):
        if r == 1:
            wrong = rng.random((trials, n)) < e
            ok &= ~wrong.any(1)
        else:
            shared = rng.random((trials, n)) < rho
            wrong_shared = rng.random((trials, n)) < e
            wrong_ind = (rng.random((trials, n, r)) < e).sum(2) > r // 2
            wrong = np.where(shared, wrong_shared, wrong_ind)
            ok &= ~wrong.any(1)
    return ok.mean()


print("Part 3: decomposition tree, B=4, leaf error 0.05, combine error 0.02; P(every node right), closed form vs simulation")
OUT["part3"] = {}
for depth in [1, 2, 3, 4]:
    row = {}
    for label, r, rho in [("r1", 1, 0.0), ("r3_rho0", 3, 0.0), ("r3_rho0.5", 3, 0.5), ("r3_rho1", 3, 1.0)]:
        cf, leaves, internal = tree_closed(depth, r, rho)
        sims = [tree_sim(np.random.default_rng(sd), depth, r, rho) for sd in SEEDS]
        row[label] = (cf, float(np.mean(sims)), float(np.std(sims)))
    OUT["part3"][depth] = row
    print("  depth=%d (%d leaves, %d internal): " % (depth, leaves, internal) +
          "  ".join("%s cf %.3f sim %.3f" % (k, v[0], v[1]) for k, v in row.items()))

json.dump(OUT, open("/home/fzhang2/.hermes/profiles/blog-writer/cache/scratch/a14/oversight_out.json", "w"))
```

## What the sources support

1. **The proposal is a complexity argument plus a toy.** Irving and co-authors show it in theory and on a classifier that sees a few pixels; the paper itself says whether debate works with humans is an empirical question.
2. **Early human studies were negative, with static arguments.** Parrish and co-authors found no gain from pre-written one- or two-turn arguments on hard reading questions and say the result is limited in scope.
3. **Live human debate beat consultancy once the setup changed.** Michael and co-authors report 84% against 74%, with errors partly attributed to the honest debater missing arguments. With GPT-4 debaters they found no difference.
4. **LLM-judge results depend on an information gap.** Khan and co-authors and Kenton and co-authors report debate helping when the judge cannot see the source text, and mixed results against direct answering when it can.
5. **Training debaters helped a little.** Arnesen and co-authors report 4 points of judge accuracy from DPO-trained debaters, on one task type with one 8B base model.
6. **Persuasion is addressed within a constrained setting.** Khan and co-authors' persuasiveness result depends on verified quotes; Kenton and co-authors' open consultancy result shows that a judge can be as convinced by a wrong consultant as a right one.
7. **Decomposition is the least tested at the level that matters.** Christiano and co-authors use scripted decomposition on toy tasks, Wu and co-authors get summaries that are usually below human quality, and Radhakrishnan and co-authors measure faithfulness on four QA tasks at some cost in accuracy.
8. **No source demonstrates oversight of a task humans cannot do.** Each simulates the gap with hidden text, weak judges or toy tasks.

## Scope

This article read the following. Irving and co-authors: the abstract, the debate model and complexity argument, the MNIST experiment and the discussion of limitations. Parrish and co-authors (both studies): abstracts, protocols, results and discussion. Michael and co-authors: the abstract, setup, results and error analysis. Khan and co-authors: the abstract, setup, protocol details and main results. Kenton and co-authors: the abstract, the summary of findings and the open-consultancy results; the per-task appendices were read only in part. Arnesen and co-authors: the abstract, training methods and the judge-accuracy result. Brown-Cohen and co-authors: the abstract and introduction; the protocol proofs were not checked. Christiano and co-authors: the abstract, tasks, experiments and stated simplifications. Wu and co-authors: the abstract, procedure, findings and limitations. Radhakrishnan and co-authors: the abstract, the methods and Table 1. Figures are the sources' own and are not comparable across studies, which differ in task, judge, debater and protocol. The toy is this article's own simulation.
