---
title: "AI Safety, Explained (13/32): Outcome Supervision vs Process Supervision"
date: 2027-03-28 05:55:00 +1300
categories: [Tech, AI/ML]
tags: [artificial-intelligence, ai-safety, process-supervision, reward-models, reasoning, scalable-oversight, series]
description: "Whether to reward a model for the final answer or for each reasoning step: what the main studies measured on math problems, how step labels are produced by people and by automatic estimates, where step-level reward models fail, and why a right answer can hide wrong reasoning. A runnable toy of credit assignment, spurious right answers and best-of-N selection. Thirteenth of 32 articles."
---

**Where this sits:** Part III of VII - Supervision beyond simple labels. This is article 13 of 32 in *AI Safety, Explained*. Article 12 defined the scalable oversight problem: a judge may be unable to tell whether an answer is right, and every candidate remedy adds something to the judge. This article narrows to one design choice inside that problem, whether the judge's signal should attach to the final answer or to each step that produced it. Article 14 covers debate and decomposition in depth, and article 15 covers weak-to-strong generalization.

![Part III of the series as a row of four boxes, articles 12 to 15, with article 13, Outcome Supervision vs Process Supervision, highlighted.]({{ '/assets/pic/ai-safety-post-13-stage.png' | relative_url }})

*Part III, articles 12 to 15, with this article highlighted. Part and article groupings are this series' own.*

Both terms come from one comparison. In [Uesato and co-authors](https://arxiv.org/abs/2211.14275) (DeepMind, 2022), outcome-based approaches supervise the final result and process-based approaches supervise the reasoning process itself. [Lightman and co-authors](https://arxiv.org/abs/2305.20050) (OpenAI, 2023) make the same split for reward models: an outcome-supervised reward model (ORM) is trained from the correctness of the final result of a chain of thought, a process-supervised reward model (PRM) from feedback on each step. The two studies reach different conclusions on different data, and later work from other groups complicates both. The sources are research papers and company reports on mathematical reasoning. None is an independent audit of a deployed system, and the conclusions are tied to that domain.

Seven sources carry the article. For the original comparisons: Uesato and co-authors (grade-school math, GSM8K) and Lightman and co-authors (competition math, MATH). For step labels produced without people: [Wang and co-authors](https://arxiv.org/abs/2312.08935) (Peking University and DeepSeek-AI authors, 2023, Math-Shepherd). For checks on those methods: [Zhang and co-authors](https://arxiv.org/abs/2501.07301) (Qwen team, 2025, on developing PRMs) and [Zheng and co-authors](https://arxiv.org/abs/2412.06559) (Qwen team, 2024, ProcessBench). For a lab that chose not to use a neural reward model for reasoning: [DeepSeek-AI](https://arxiv.org/abs/2501.12948) (2025, DeepSeek-R1). For the question of whether a displayed chain of thought reflects the computation: [Lanham and co-authors](https://arxiv.org/abs/2307.13702) (2023). A toy written for this article, run and shown near the end, isolates three mechanisms.

![A table of the sources: for each, the kind of evidence, what it reports and its main limit.]({{ '/assets/pic/ai-safety-post-13-evidence.png' | relative_url }})

*The sources by kind of evidence. Kind and limit labels are this article's own reading of each source.*

## What is being supervised

A reasoning model writes a chain of steps and a final answer. Two things can be judged: whether the answer is right, and whether each step is. For math, the first is cheap because an answer can be compared with a reference. Lightman and co-authors say so: "Outcome supervision can be provided without humans, since all problems in the MATH dataset have automatically checkable answers". The second needs a judge who can read each step, and the same paper notes that "there is no simple way to automate process supervision". In their setup human labelers marked each step of a model-written solution as positive, negative or neutral, an interface that produced a dataset the paper calls PRM800K: 800,000 step-level labels across 75,000 solutions to 12,000 problems.

Three details of the setup decide what the comparison can show.

1. **The supervised object is a reward model, not the policy.** Lightman and co-authors train reward models and use them to rank samples from one fixed generator by best-of-N selection, with no reinforcement learning on the generator. They say it is "intentionally not the focus". Uesato and co-authors do train the generating model, by supervised learning and by reinforcement learning against either a final-answer check or a learned reward model. A statement that process supervision "wins" depends on which of the two was measured.
2. **The PRM labels only up to the first mistake.** Lightman and co-authors supervise "only up to the first incorrect step", so that for a correct solution the two methods give the same information, and for an incorrect one both reveal at least one mistake while the process label also locates it. A solution's PRM score is the product of the per-step probabilities that the step is correct. The ORM predicts correctness at the final token.
3. **The evaluation grades final answers.** In Lightman and co-authors a reward model is scored by whether the solution it picks reaches the correct final answer. That is the yardstick outcome supervision was built for. Whether the chosen solution reasons correctly is a separate property, and it is the one Uesato and co-authors measure with a second metric.

![A worked example: three steps of a solution, with a hand-picked wrong middle step reaching a correct final answer, and the label each supervision type produces for it.]({{ '/assets/pic/ai-safety-post-13-mechanism.png' | relative_url }})

*One hand-picked solution and what each kind of supervision records about it. The example and answer are from Table 2 of Uesato and co-authors; the split into two steps is this article's.*

## Uesato and co-authors: same answers, different reasoning

The DeepMind study trained models on GSM8K, a set of grade-school math word problems. It defines two metrics: final-answer error, and trace error, "the fraction of problems with correct final answers for which the method produces at least one incorrect reasoning step", estimated from human annotation of each step. The paper gives the safety reason for keeping them apart: the interesting errors are those that remain undetected by an easy-to-compute proxy such as the final answer. Annotators were shown the reference solution and the model's solution and asked for the first step with a major mistake. After cleaning, the labelled training set was 1,560 model samples across 530 problems, 9,856 step-level labels; each model's trace error was evaluated on 200 problems with correct final answers.

The results separate the two metrics. Outcome-based and process-based training reached similar final-answer error: 23.5% against 22.3% without reward models, and 16.6% against 14.8% with them. Trace error differed. With a final-answer reward the best trace error was 12.4%, against 3.8% for the best process-based method, and reinforcement learning against a learned reward model instead of the final-answer check reduced trace error to 5.5%. The best combined approach improved the previous best from 16.8% to 12.7% final-answer error, and trace error from 14.0% to 3.4%. The authors' summary is "Low trace error requires either process-based feedback, or a reward model that emulates it".

The same paper contains a result that blurs the distinction. Reward models trained only on final-answer labels produced predictions that "agree more closely with the process-based labels" than with the outcome labels they were trained on. The authors say the effect may be specific to the dataset. Their reading is that in math, optimizing for the outcome has a stronger effect on inducing a correct process than it would elsewhere, because in other domains "undesirable behaviors may be helpful for highly-rated outcomes, e.g., manipulation may increase reported user satisfaction". They also show what pure outcome optimization leaves behind. Their Table 2 is a hand-picked ("lemon-picked") trace from the few-shot model trained by final-answer RL: the model writes that "there are 2 days in a day" before multiplying 6 by 2 to get 12. The final answer is right and the reasoning is not, and the caption says "the intermediate steps need not be understandable to a human evaluator, or correct under standard English semantics".

One caveat is in the key-findings wording itself: the "process-based" side of the headline comparison is a model trained to imitate human-provided solutions, and the "outcome-based" side is trained against final-answer correctness. The reward-model results add learned reward models on top of each.

## Lightman and co-authors: scaling process labels

The OpenAI study asks whether the picture holds at larger scale, on the harder MATH dataset, with a stronger base model and many more labels. It reports a large-scale comparison and a small-scale one. At large scale the generator and reward models are fine-tuned from GPT-4 (a base model without RLHF), and the ORM and PRM do not have comparable training sets: the ORM was trained on 100 uniform samples per problem (an order of magnitude more solutions, none overlapping PRM800K), and the PRM data were chosen by an active-learning step that surfaced "convincing wrong-answer" solutions, those the current best PRM rated highly despite a wrong final answer. On a 500-problem subset of the MATH test set, best-of-1860 selection solved 78.2% with the PRM, 72.4% with the ORM and 69.6% with majority voting. The gap widened as N grew.

The paper names three differences from Uesato and co-authors: "a more capable base model", "significantly more human feedback", and the more challenging MATH dataset. To limit overfitting, 4.5K MATH test problems went into the PRM800K training set, so evaluation uses the remaining 500. Because that comparison is unmatched, the paper adds a small-scale one, in which the large PRM stands in for human labelers ("synthetic supervision") for smaller models. With identical samples and only the form of supervision changed, "process supervision significantly outperforms both forms of outcome supervision at all data collection scales". The two outcome baselines differ: labels from final-answer checking, and labels from the large PRM's judgment of the whole solution. The second is noticeably better than the first, which the authors explain by its handling of solutions that reach the right answer by wrong reasoning, and they write that "it is not clear" which is the more appropriate outcome baseline. They add that the weakness of final-answer checking, false positives, "is arguably over-emphasized in the MATH dataset". The active-learning variant was estimated to be about 2.6 times as data efficient as uniform labelling. On 224 problems from recent STEM exams (the text's count; Table 1 lists 45, 60, 45 and 84 problems, which sum to 234) the PRM's aggregate best-of-100 was 72.9% against 63.8% for the ORM and 61.3% for majority voting. The authors say these exams postdate the pretraining data.

The explanation offered is credit assignment: an outcome-trained model must work out where an incorrect solution went wrong, and "most model-generated solutions contain an error somewhere, so the marginal value of a negative label from outcome supervision is low" on hard problems. The paper also argues for alignment benefits. It calls process supervision "inherently safer" because it "directly rewards an aligned chain-of-thought rather than relying on outcomes as a proxy for aligned behavior", and says its results show a "negative alignment tax". None of the experiments measures interpretability, and the evaluation is accuracy of selection on math. The authors themselves write: "It is unknown how broadly these results will generalize beyond the domain of math".

The paper also flags the usual contamination risk for MATH: manual inspection found no signs of memorization, but it could not rule out subtle forms, which the authors expect to affect all methods similarly. It tests on exams released after the pretraining data was compiled, and it reports that an attempt to retrain the active-learning selector iteratively was unstable in a way the authors "were unable to diagnose".

## Step labels without people

Human step labels are expensive, and Lightman and co-authors state the number: 800,000 labels. Wang and co-authors replace them with estimates. For a step in a candidate solution, a "completer" model finishes the solution N more times (N = 8, using LLemma-7B), and the step's label comes from how many completions reach the correct answer: hard estimation marks it good if any completion does, soft estimation uses the fraction. The final label thus depends only on checkable answers, as outcome supervision does, but is attached to a step. The training data for the reward models were about 170,000 solutions for GSM8K and 270,000 for MATH. The reward models were trained from LLaMA2-70B for GSM8K and LLemma-34B for MATH. Selecting the best of 256 candidates from a LLaMA2-70B generator fine-tuned on MetaMath, the resulting reward model (Math-Shepherd) scored 93.2% on GSM8K and 44.5% on a 500-problem MATH subset, against 91.8% and 40.4% for an ORM. In reinforcement learning with step-by-step PPO, the 7B Mistral generator improved from 77.9% to 84.1% on GSM8K and from 28.6% to 33.0% on MATH, against 81.8% and 31.3% for PPO with an ORM. The authors name the cost: the completion step "demands a lot of computing resources", though they say the cost "remains significantly lower than human annotation", and they acknowledge that the automatic label definition "introduces some degree of noise".

Zhang and co-authors test exactly that labeling approach. Their abstract reports that Monte Carlo estimation "typically yields inferior performance and generalization compared to LLM-as-a-judge and human annotation", because a completion model can produce correct answers from incorrect steps or the reverse. In their experiments, a PRM trained on MC-estimated labels scored 40.2 average F1 on ProcessBench against 56.5 for one trained on the human labels of PRM800K, while the Best-of-8 averages were close (65.5 and 64.9, both below the 66.2 of majority voting over eight samples). With their own 860k-solution datasets, an MC-labelled PRM and an LLM-judge-labelled PRM differ by 0.6 points on Best-of-8 (65.9 and 65.3) and by 6.4 on ProcessBench (40.1 and 46.5). Their reading is the one the authors make: best-of-N selection can reward a flawed solution that reaches the right answer, so a PRM can look good on that metric without identifying wrong steps. Their abstract also reports that the minimum PRM score often falls on the final-answer step, a sign that some PRMs behave like outcome judges.

## Testing whether step-level reward models find step errors

ProcessBench, from the same team, is built for that question. It contains 3,400 test cases, mostly competition and Olympiad math, with human-expert annotation of the earliest erroneous step, and models must name that step or say all are correct. The abstract's two findings: "Existing PRMs typically fail to generalize to more challenging math problems beyond GSM8K and MATH", and they underperform prompted general language models used as critics. Its overview figure reports 31.5 for the Math-Shepherd PRM and 56.5 for a PRM the authors fine-tuned on PRM800K, against 61.9 for GPT-4o and 87.9 for o1-mini. In the Qwen PRM paper the same Math-Shepherd PRM reaches 64.2 on Best-of-8 with Qwen2.5-Math-7B-Instruct as the generator, under the 66.2 of majority voting.

This is independent of the original studies only in a limited sense. It is a different organization testing public reward models on a new benchmark, and PRM800K, the dataset the original study released, is reused for the best PRM in the Qwen papers. The Qwen team also built and released PRMs, so the benchmark and the competing models share an author group. No source in this set re-ran Lightman and co-authors' ORM-versus-PRM comparison with the same data.

## A lab that skipped neural reward models

DeepSeek-R1's report describes reasoning reinforcement learning with rule-based rewards: an accuracy reward (answers compared with references, or code run against test cases) and a format reward. The paper says "we abstain from applying neural reward models--whether outcome-based or process-based--to reasoning tasks", because "neural reward models are susceptible to reward hacking during large-scale reinforcement learning" and need retraining. In an appendix of unsuccessful attempts it lists three limitations of PRMs: "it is challenging to explicitly define a fine-grain step in general reasoning", step correctness is hard to judge automatically or to annotate at scale, and a model-based PRM "inevitably leads to reward hacking". It concludes that the PRM's "advantages are limited compared to the additional computational overhead it introduces during the large-scale reinforcement learning process in our experiments".

That is a company report of one design choice, not a controlled comparison. It says nothing about what other labs use, and this article does not infer the training stack of any deployed model from it. It does show that the answer to "outcome or process" in recent practice also depends on cost and on whether a reward model can be trusted under heavy optimization.

## Does the step-by-step text show what the model computed?

Supervising steps assumes the steps matter to the answer. Lanham and co-authors intervened on the chain of thought, for example by adding mistakes or paraphrasing it, and watched how the answer changed. Per their abstract, models "show large variation across tasks in how strongly they condition on the CoT when predicting their answer, sometimes relying heavily on the CoT and other times primarily ignoring it", and "as models become larger and more capable, they produce less faithful reasoning on most tasks we study". For process supervision this matters in one direction: a PRM rewards written steps, and the written steps may be less tied to the answer in some tasks and models. The abstract was the only part of the paper read for this article, so the task-by-task detail is not reported here. Article 23 returns to monitoring reasoning.

## A toy of credit assignment, spurious answers and selection

The experiments below are this article's own. They use no language model and no human data; every number follows from the assumptions in the script, and one printed ceiling is checked against closed-form arithmetic.

A solution has 8 steps, each of one of 20 types. Four types are "hard" with step error probability 0.30; sixteen are "easy" at 0.03. A solution is process-clean when no step is wrong. A final answer is right when the solution is clean, and with probability G when it is not (a spurious right answer). Two logistic-regression reward models are trained on the same solutions. The ORM sees counts of step types and learns from one label per solution, whether the final answer is right. The PRM sees one step type at a time and learns from step labels up to and including the first wrong step, assumed correct, as in Lightman and co-authors, and scores a solution by the product of its step probabilities. Both then pick the highest-scoring of N fresh candidates for each of 4,000 test problems. Part 1 varies the number of training solutions, Part 2 the spurious-answer rate, Part 3 the number of candidates.

```python
"""Toy for article 13 (this article's own simulation; no real model, no human data).

Every number is a consequence of the stated assumptions, not a measurement of any AI system.

World. A solution has L = 8 steps. Each step has a type drawn uniformly from T = 20 types. Types 0-3 are "hard"
(step error probability 0.30), types 4-19 are "easy" (0.03). A solution is process-clean iff no step is wrong.
Final answer: correct if the solution is process-clean; if it contains an error, the answer is still correct with
probability G (a spurious right answer reached by wrong reasoning).
Reward models (both logistic regressions trained by gradient descent on the same solutions):
  ORM: input = counts of each step type in the solution; label = final answer correct (one label per solution).
  PRM: input = one-hot step type; label = step wrong (labels only up to and including the first wrong step,
       as in Lightman et al. 2023); solution score = product over steps of P(step ok), as in that paper.
Evaluation: for 4,000 fresh problems draw N candidates; the reward model picks the top-scoring candidate.
Report the share whose final answer is correct and the share that is process-clean. N=1 is the no-selection baseline.
Part 1: labelled training solutions M in 25..3200, G = 0.3, N = 16.
Part 2: spurious-answer rate G in 0..0.5, M = 800, N = 16.
Part 3: candidates searched N in 1..1024, M = 800, G = 0.3.
Reward models see only step types, not whether a given step is actually wrong, so the best any selector can do is pick
solutions made only of easy types: 0.97**8 = 0.784 process-clean.
Five seeds (0-4) change all random draws; figures are means with standard deviations.
"""
import json
import numpy as np

L, T = 8, 20
P_ERR = np.array([0.30] * 4 + [0.03] * 16)
SEEDS = [0, 1, 2, 3, 4]
NTEST = 4000


def gen(rng, n, g):
    types = rng.integers(0, T, size=(n, L))
    wrong = rng.random((n, L)) < P_ERR[types]
    clean = ~wrong.any(1)
    answer = clean | (rng.random(n) < g)
    return types, wrong, clean, answer


def logreg(X, y, iters=3000, lr=0.5, l2=1e-3):
    w = np.zeros(X.shape[1]); b = 0.0
    for _ in range(iters):
        z = X @ w + b
        p = 1 / (1 + np.exp(-z))
        gw = X.T @ (p - y) / len(y) + l2 * w
        gb = (p - y).mean()
        w -= lr * gw; b -= lr * gb
    return w, b


def counts(types):
    n = types.shape[0]
    C = np.zeros((n, T))
    for t in range(T):
        C[:, t] = (types == t).sum(1)
    return C


def train_orm(types, answer):
    w, b = logreg(counts(types) / L, answer.astype(float))
    return lambda ty: counts(ty) / L @ w + b   # logit of "answer correct"


def train_prm(types, wrong):
    rows, labels = [], []
    first = np.where(wrong.any(1), wrong.argmax(1), L)  # index of first wrong step, L if none
    for i in range(len(types)):
        upto = min(first[i], L - 1) + 1  # steps up to and including the first wrong step
        for s in range(upto):
            rows.append(types[i, s]); labels.append(1.0 if s == first[i] else 0.0)
    rows = np.array(rows); X = np.eye(T)[rows]
    w, b = logreg(X, np.array(labels))
    n_labels = len(labels)

    def score(ty):
        z = np.eye(T)[ty] @ w + b            # (n, L, ) logit of step wrong
        logp_ok = -np.log1p(np.exp(z))       # log P(step ok)
        return logp_ok.sum(-1)
    return score, n_labels


def evaluate(score_fn, rng, g, n_cand):
    ty, wr, clean, ans = gen(rng, NTEST * n_cand, g)
    ty = ty.reshape(NTEST, n_cand, L); clean = clean.reshape(NTEST, n_cand); ans = ans.reshape(NTEST, n_cand)
    if score_fn is None:
        pick = np.zeros(NTEST, dtype=int)
    else:
        s = score_fn(ty.reshape(-1, L)).reshape(NTEST, n_cand) if n_cand > 1 else score_fn(ty.reshape(-1, L)).reshape(NTEST, 1)
        pick = s.argmax(1)
    r = np.arange(NTEST)
    return float(ans[r, pick].mean()), float(clean[r, pick].mean())


def run(seed, m, g, ns):
    rng = np.random.default_rng(seed)
    ty, wr, cl, an = gen(rng, m, g)
    orm = train_orm(ty, an)
    prm, nl = train_prm(ty, wr)
    out = {"prm_labels": nl}
    for n in ns:
        # same evaluation draws for the three selectors
        st = int(rng.integers(1 << 30))
        out[n] = {"none": evaluate(None, np.random.default_rng(st), g, n),
                  "orm": evaluate(orm, np.random.default_rng(st), g, n),
                  "prm": evaluate(prm, np.random.default_rng(st), g, n)}
    return out


OUT = {"part1": {}, "part2": {}, "part3": {}}
for m in [25, 50, 100, 200, 400, 800, 1600, 3200]:
    OUT["part1"][m] = [run(s, m, 0.3, [16]) for s in SEEDS]
    r = OUT["part1"][m]
    f = lambda k, i: np.mean([x[16][k][i] for x in r])
    print("P1 M=%d" % m, "prm_labels %.0f" % np.mean([x["prm_labels"] for x in r]),
          "answer-correct orm %.3f prm %.3f | clean orm %.3f prm %.3f | none %.3f/%.3f" % (f("orm", 0), f("prm", 0), f("orm", 1), f("prm", 1), f("none", 0), f("none", 1)), flush=True)
for g in [0.0, 0.1, 0.3, 0.5]:
    OUT["part2"][g] = [run(s, 800, g, [16]) for s in SEEDS]
    r = OUT["part2"][g]
    f = lambda k, i: np.mean([x[16][k][i] for x in r])
    print("P2 G=%.1f" % g, "answer-correct orm %.3f prm %.3f | clean orm %.3f prm %.3f | none %.3f/%.3f" % (f("orm", 0), f("prm", 0), f("orm", 1), f("prm", 1), f("none", 0), f("none", 1)), flush=True)
NS = [1, 4, 16, 64, 256, 1024]
OUT["part3"] = [run(s, 800, 0.3, NS) for s in SEEDS]
for n in NS:
    f = lambda k, i: np.mean([x[n][k][i] for x in OUT["part3"]])
    print("P3 N=%d" % n, "answer-correct orm %.3f prm %.3f | clean orm %.3f prm %.3f" % (f("orm", 0), f("prm", 0), f("orm", 1), f("prm", 1)), flush=True)
print("ceiling: P(process-clean) for a solution of easy types only = %.4f" % (0.97 ** L))
json.dump(OUT, open("/home/fzhang2/.hermes/profiles/blog-writer/cache/scratch/a13/supervision_out.json", "w"))
```

Run output (identical on a second run; the evaluation draws differ between Parts, so the M = 800, N = 16 entries of Parts 1 and 3 differ by up to 0.3 points):

```
P1 M=25 prm_labels 157 answer-correct orm 0.698 prm 0.797 | clean orm 0.570 prm 0.710 | none 0.642/0.495
P1 M=50 prm_labels 299 answer-correct orm 0.758 prm 0.832 | clean orm 0.656 prm 0.761 | none 0.646/0.499
P1 M=100 prm_labels 608 answer-correct orm 0.739 prm 0.833 | clean orm 0.625 prm 0.761 | none 0.654/0.503
P1 M=200 prm_labels 1179 answer-correct orm 0.770 prm 0.839 | clean orm 0.675 prm 0.767 | none 0.646/0.494
P1 M=400 prm_labels 2387 answer-correct orm 0.809 prm 0.841 | clean orm 0.729 prm 0.773 | none 0.650/0.501
P1 M=800 prm_labels 4789 answer-correct orm 0.818 prm 0.837 | clean orm 0.740 prm 0.769 | none 0.646/0.497
P1 M=1600 prm_labels 9612 answer-correct orm 0.831 prm 0.841 | clean orm 0.758 prm 0.771 | none 0.649/0.496
P1 M=3200 prm_labels 19170 answer-correct orm 0.836 prm 0.838 | clean orm 0.767 prm 0.770 | none 0.646/0.492
P2 G=0.0 answer-correct orm 0.757 prm 0.769 | clean orm 0.757 prm 0.769 | none 0.497/0.497
P2 G=0.1 answer-correct orm 0.773 prm 0.792 | clean orm 0.748 prm 0.769 | none 0.545/0.497
P2 G=0.3 answer-correct orm 0.818 prm 0.837 | clean orm 0.740 prm 0.769 | none 0.646/0.497
P2 G=0.5 answer-correct orm 0.859 prm 0.884 | clean orm 0.720 prm 0.769 | none 0.743/0.497
P3 N=1 answer-correct orm 0.646 prm 0.646 | clean orm 0.497 prm 0.497
P3 N=4 answer-correct orm 0.751 prm 0.768 | clean orm 0.644 prm 0.667
P3 N=16 answer-correct orm 0.818 prm 0.842 | clean orm 0.743 prm 0.772
P3 N=64 answer-correct orm 0.843 prm 0.844 | clean orm 0.775 prm 0.778
P3 N=256 answer-correct orm 0.847 prm 0.853 | clean orm 0.784 prm 0.789
P3 N=1024 answer-correct orm 0.849 prm 0.851 | clean orm 0.782 prm 0.784
ceiling: P(process-clean) for a solution of easy types only = 0.7837
```

### Part 1: how many training solutions

Process-clean share of the chosen solution (G = 0.3, N = 16; the share with no selection is 49.7%). The step-label count is the PRM's training set size; the ORM has one label per solution.

| training solutions (M) | PRM step labels | ORM process-clean | PRM process-clean | ORM answer right | PRM answer right |
|---:|---:|---:|---:|---:|---:|
| 25 | 157 | 57.0 | 71.0 | 69.8 | 79.7 |
| 50 | 299 | 65.6 | 76.1 | 75.8 | 83.2 |
| 100 | 608 | 62.5 | 76.1 | 73.9 | 83.3 |
| 200 | 1,179 | 67.5 | 76.7 | 77.0 | 83.9 |
| 400 | 2,387 | 72.9 | 77.3 | 80.9 | 84.1 |
| 800 | 4,789 | 74.0 | 76.9 | 81.8 | 83.7 |
| 1,600 | 9,612 | 75.8 | 77.1 | 83.0 | 84.1 |
| 3,200 | 19,170 | 76.7 | 77.0 | 83.6 | 83.8 |

The ORM must discover which step types cause failures from whole-solution outcomes, and its curve is slow and noisy (a standard deviation of 6.3 points at M = 100, five seeds). The PRM is told where the failure is and is near its ceiling from M = 50. The gap closes as data grows, to 0.3 points at M = 3,200. Counting labels instead of solutions changes the comparison: a PRM with 608 step labels (M = 100) scores 76.1, close to the 76.7 of an ORM with 3,200 outcome labels. Whether a step label costs as much as an outcome label is an assumption outside the toy. Lightman and co-authors argue that without an easy-to-check answer, judging a solution is equivalent to finding its first mistake, which makes the costs similar; for a task with a checkable answer, an outcome label is far cheaper.

### Part 2: spurious right answers

M = 800, N = 16. Share of chosen solutions, percent.

| spurious-answer rate G | no selection: answer right | ORM: answer right | PRM: answer right | ORM: process-clean | PRM: process-clean |
|---:|---:|---:|---:|---:|---:|
| 0.0 | 49.7 | 75.7 | 76.9 | 75.7 | 76.9 |
| 0.1 | 54.5 | 77.3 | 79.2 | 74.8 | 76.9 |
| 0.3 | 64.6 | 81.8 | 83.7 | 74.0 | 76.9 |
| 0.5 | 74.3 | 85.9 | 88.4 | 72.0 | 76.9 |

As the answer becomes easier to reach by wrong reasoning, the answer-correct column rises for every method, including no selection (49.7% to 74.3%), while the process-clean share of the ORM's choices falls from 75.7% to 72.0%. The PRM's choices do not change with G, because its training labels do not use the answer. A benchmark that scores only final answers would show all three columns improving, and it would hide the fall. Lightman and co-authors' small-scale result, that outcome labels from a step-aware model beat labels from answer checking, points at the same mechanism. The toy sets G by hand, and in it the wrong-steps-but-right-answer case is independent of which steps were wrong. In a real task the rate can be near zero (arithmetic) or high (multiple choice).

### Part 3: searching harder

M = 800, G = 0.3. Process-clean share of the chosen solution, percent.

| candidates searched (N) | ORM | PRM |
|---:|---:|---:|
| 1 | 49.7 | 49.7 |
| 4 | 64.4 | 66.7 |
| 16 | 74.3 | 77.2 |
| 64 | 77.5 | 77.8 |
| 256 | 78.4 | 78.9 |
| 1,024 | 78.2 | 78.4 |

Both plateau near 78.4%, which is 0.97 to the 8th power: the reward models see only a step's type, not whether this particular step went wrong, so the best a selector can do is choose solutions made only of easy types. The plateau is a ceiling of the toy's information, not of supervision in general. It shows that more search does not make up for what the reward model cannot see, and that the difference between the two supervision types is mostly about how fast a model learns the visible structure.

![Three panels. A: process-clean share of the chosen solution against labelled training solutions for ORM and PRM, with the PRM near 77 from M = 50 and the ORM rising from 57.0 to 76.7. B: share of chosen solutions against spurious-answer rate, with answer-correct rising for all and ORM process-clean falling from 75.7 to 72.0 while PRM stays at 76.9. C: process-clean share against candidates searched, both rising to about 78.]({{ '/assets/pic/ai-safety-post-13-demo.png' | relative_url }})

*Toy results, 5 seeds, error bars one standard deviation. A: training-set size. B: spurious right answers. C: best-of-N search.*

The toy supports three narrow points, and has four limits.

1. **Step labels extract more from each solution.** In Part 1 the PRM is near its ceiling at 50 solutions and the ORM needs about 3,200.
2. **Answer correctness can rise while process quality falls.** Part 2 shows ORM-selected solutions becoming more often right and less often clean as G rises.
3. **Reward models can only separate what they see.** Part 3 shows both converging on a ceiling set by their inputs.

The limits: the toy contains no policy that learns against the reward model, so it says nothing about reward hacking, which DeepSeek-AI and Zhang and co-authors identify as the practical risk. Its PRM labels are assumed exactly right, while Wang and Zhang and co-authors discuss the noise of automatic labels. Its step errors are independent draws from a lookup table, not reasoning. And the sizes of the gaps are products of the chosen parameters (0.30, 0.03, G, N) and transfer to no real model.

## What the sources support

This section is this article's reading.

1. **On math, step-level feedback produced the more reliable reward model in the OpenAI study, and the DeepMind study found lower reasoning error with step-aware feedback.** Lightman and co-authors report 78.2% against 72.4% for best-of-1860 selection, and Uesato and co-authors report 3.8% against 12.4% trace error. Each is one lab's study of one domain.
2. **Final-answer accuracy alone can miss the difference.** Uesato and co-authors measure similar answer error with different trace error, and Zhang and co-authors show PRMs trained on different labels scoring alike on Best-of-8 and differently on step-error identification.
3. **"Process supervision" covers different things.** Human first-error labels, imitation of human traces, automatic completion-based labels and an LLM judge are different supervision with different noise, and results for one do not transfer to the others (Zhang and co-authors, Wang and co-authors).
4. **Automatic step labels are cheaper and noisier.** Math-Shepherd improved Mistral-7B with step-by-step PPO over an ORM baseline, and the Qwen ablations found MC labels weaker on step-error identification than human or LLM-judge labels.
5. **Step-level reward models can fail to find step errors outside the data they were trained on.** ProcessBench reports it, and reports that prompted critic models do better.
6. **A lab can choose rule-based answer rewards instead.** DeepSeek-AI reports this for reasoning RL and gives reward hacking, step definition and cost as reasons; the claim is about its own experiments.
7. **The safety benefit is argued, not measured.** Lightman and co-authors argue for interpretability and a negative alignment tax, and say it is unknown how far the results generalize beyond math; Lanham and co-authors report that written reasoning is not always tied to the answer. Uesato and co-authors name domains where outcomes and behavior may diverge, such as manipulation raising reported satisfaction, and no source in this set tests step supervision there.

## Scope

This article read the following. Lightman and co-authors: the full text through the references (abstract, methods, large-scale and small-scale results, out-of-distribution results, discussion, related work); the appendices were not read. Uesato and co-authors: the abstract, introduction and key results, the metric definitions, the annotation section, the discussion of results for trace error, and the generalizability and related-concepts discussion; the tables for the other decoding strategies and the appendices were not read. Wang and co-authors: the abstract, the annotation method and implementation settings, Tables 1 and 2 as extracted, and the limitations. Zhang and co-authors: the abstract, Figure 1 and Tables 1 to 4; the other sections were not read in detail. Zheng and co-authors: the abstract and the overview figure. DeepSeek-AI: the reward-design section and the PRM paragraph in the unsuccessful-attempts appendix. Lanham and co-authors: the abstract only. The Qwen and ProcessBench figure values were read from text extracted from the PDFs, and the Qwen Figure 1 ordering was matched to model names by position. No paper was checked for later versions or follow-up critiques beyond what the text of these versions reports, and no independent replication of the ORM-versus-PRM comparison was found in this review. Figures quoted are as reported in each paper's own text, and the toy's numbers are this article's.

Outcome supervision is cheap and scales to any task with a checkable answer; process supervision locates errors and, on math, selected better and reasoned more correctly in the studies reported, at the price of step labels that are expensive, noisy when automatic, and hard to define outside math. The sources show the two are not clean opposites: an outcome-trained reward model can learn process information when the task makes outcomes depend on steps, and a process-trained one can fail where its labels do not reach. The next article, article 14, turns to debate and decomposition: a judge who cannot check an answer is given an opposing argument or smaller questions instead of step labels.
