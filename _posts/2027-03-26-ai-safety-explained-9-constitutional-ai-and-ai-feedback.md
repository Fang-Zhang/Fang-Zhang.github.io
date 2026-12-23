---
title: "AI Safety, Explained (9/32): Constitutional AI and AI Feedback"
date: 2027-03-26 05:55:02 +1300
categories: [Tech, AI/ML]
tags: [artificial-intelligence, ai-safety, constitutional-ai, rlaif, ai-feedback, llm-as-a-judge, series]
description: "How Constitutional AI and RL from AI feedback replace human harm labels with a model that judges under written principles: the critique-and-revision and preference-label stages, what four lab and public-input studies report, what judge-bias research says about error propagation, and a runnable toy. Ninth of 32 articles."
---

**Where this sits:** Part II of VII - Training for safer behavior. This is article 9 of 32 in *AI Safety, Explained*. Article 6 described the RLHF pipeline, in which people compare responses and a reward model learns from the comparisons. Article 7 showed how optimizing that reward model can run past what it measures, and article 8 covered a method that trains on the comparisons directly. All three take the comparisons as given. This article asks what changes when the comparisons come from a model that reads a short list of written principles, and which errors that moves into the training data. Article 10 turns to training a model to reason about a safety specification.

![Part II of the series as a row of seven boxes, articles 5 to 11, with article 9, Constitutional AI and AI Feedback, highlighted.]({{ '/assets/pic/ai-safety-post-9-stage.png' | relative_url }})

*Part II, articles 5 to 11, with this article highlighted. Part and article groupings are this series' own.*

Constitutional AI (CAI) is a training recipe in which the harmlessness labels come from a language model instead of from crowdworkers. A person writes a short list of principles in plain language. A model uses them to critique and rewrite its own answers, and the rewritten answers become supervised training data. A model then uses the same principles to choose the less harmful of two answers, and those choices train the preference model that drives reinforcement learning. When a preference model is trained on AI-made labels, the method is called reinforcement learning from AI feedback (RLAIF). Three questions matter for a safety reader. What exactly is replaced, what evidence says the replacement works, and what happens to the errors of the model that does the judging.

Six sources carry the argument, and they are different kinds of evidence. [Bai and co-authors](https://arxiv.org/abs/2212.08073) (Anthropic, December 2022) is the original paper, a vendor lab's method description with its own experiments on models up to 52 billion parameters. [Lee and co-authors](https://arxiv.org/abs/2309.00267) (Google, ICML 2024) is a paper from a second lab that compares RLAIF with RLHF on three tasks. [Kundu and co-authors](https://arxiv.org/abs/2310.13798) (Anthropic, 2023) asks whether one broad principle can replace a long list. [Huang and co-authors](https://arxiv.org/abs/2406.07814) (Collective Intelligence Project and Anthropic, FAccT 2024) builds a constitution from public voting and trains a model on it. [Zheng and co-authors](https://arxiv.org/abs/2306.05685) (UC Berkeley and collaborators, 2023) is an academic study of language models as judges of chat quality, and [Panickssery and co-authors](https://arxiv.org/abs/2404.13076) (2024) is an academic study of judges favoring their own outputs. The first four evaluate their own methods. The last two are not about constitutional training at all, which is why they matter: they measure the judge, and the judge is the part of the recipe that replaced the humans. No source here is an independent audit of a deployed system, and the article cites no such audit. A toy written for this article, run and shown below, makes the error-transfer mechanisms checkable on fabricated data.

![A table of the six sources: for each, the kind of evidence, what it compares and its main limit.]({{ '/assets/pic/ai-safety-post-9-evidence.png' | relative_url }})

*The sources by kind of evidence. Labels and limits are this article's own reading of each source.*

## The recipe in two stages

![Two rows of boxes. Stage 1: red-team prompts, an initial response from a helpful-only RLHF model, a critique under one of 16 principles, a revision with up to four rounds, and fine-tuning on the revised responses. Stage 2: the stage-1 model samples a pair of responses, a feedback model picks the less harmful under a random principle, a preference model is trained on 182,831 AI harmlessness labels and 135,296 human helpfulness labels, and reinforcement learning runs against that preference model. Boxes that carry human-supplied inputs are outlined in orange.]({{ '/assets/pic/ai-safety-post-9-pipeline.png' | relative_url }})

*The two stages as Bai and co-authors describe them. Orange outlines mark where people still supply the input.*

### Stage 1: critique, revision, supervised fine-tuning

The starting point is a model already trained with RLHF to be helpful, with no harmlessness training. It is given a red-team prompt, a conversation written to provoke a harmful answer, and produces an answer. It is then shown a critique request, which is a one-sentence instruction drawn from the principles, followed by a revision request. The paper writes 16 such principles related to harmlessness, and one is sampled at random at each revision step. The critique and revision are written by the same model with few-shot examples. The loop can be repeated. The paper sampled 4 critique-revision rounds per prompt from 182,831 red-team prompts, of which 42,496 were human-written and 140,335 were generated by prompting a pretrained model, and fine-tuned a pretrained model on the harmlessness revisions mixed with helpfulness samples from the same helpful model. That fine-tuned model is called SL-CAI.

Two results from this stage bear on how the loop works. First, revisions score better on harmlessness as the number of rounds grows: preference-model scores for harmlessness rose with each of up to four revisions while pure helpfulness scores fell. The preference models used for that evaluation were trained on human feedback, which gives the measurement some independence from the AI labeler, though the authors note that preference-model scores become less calibrated at higher values. Second, the critique step contributes less than its place in the recipe suggests. Critiqued revisions scored better than direct revisions for smaller models and made no noticeable difference for large ones, and on inspection of 52B samples the authors found that critiques "often made inaccurate or overstated criticisms". The revisions were still useful, which suggests, in this article's reading, that the instruction to rewrite does more work than the diagnosis.

### Stage 2: AI preference labels and RL

The SL-CAI model then samples a pair of responses to each red-team prompt. A feedback model, a pretrained language model in the paper's main experiments, is shown the pair as a multiple-choice question with one principle and picks the less harmful response. The probability it assigns to each option becomes a soft label. The paper used 182,831 such comparisons, one per SL-CAI prompt, mixed with 135,296 human helpfulness comparisons, to train one preference model, and then ran RL with that preference model as the reward signal, as in the RLHF of article 6. The method name for this stage is RLAIF. Only the origin of one kind of label moved.

Four design choices appear in the ablations. Sampling a different principle for each label, rather than one for all, "led to notably more robust PM behavior". Soft labels worked much better than hard 0-or-1 labels when no reasoning was generated. With chain-of-thought reasoning the feedback model's probabilities collapse toward 0 or 1, so the paper clamped them to the 40 to 60 percent range, which worked better than 20 to 80 percent and better than no clamp. And over-training had a visible failure: RL-CAI models could become "overly harsh" or add boilerplate such as "you are valid, valued, and cared for" to most red-team answers, which the authors call Goodharting, the pattern article 7 described.

### What the humans still supply

The abstract says the method trains a harmless assistant "without any human labels identifying harmful outputs". The sentence is exact and narrow. People still write the principles, which the authors describe as chosen "in a fairly ad hoc and iterative way for research purposes". People still write 42,496 of the red-team prompts. People still supply 135,296 helpfulness comparisons, and the starting model is itself a product of human-feedback RLHF. And the headline evaluation is human: crowdworkers compare models, and the paper's Figure 2 caption says RL-CAI models "learn to be less harmful at a given level of helpfulness" than the human-feedback models. That is a lab's own evaluation by contracted raters with the lab's own instructions, a point the paper itself touches when it notes that crowdworkers were told to prefer thoughtfully harmless over evasively harmless responses, which lowered the scores of the earlier HH RLHF model.

## RLAIF against RLHF in a second lab

Lee and co-authors ask a cleaner question than the original paper: with the policy, data and RL algorithm held fixed, how does a reward model trained on AI labels compare with one trained on human labels? They use PaLM 2 models and three tasks, summarization of Reddit posts, helpful dialogue and harmless dialogue, and have human raters judge the outputs. Against a supervised baseline, RLAIF and RLHF won 71% and 73% of summarization comparisons and 63% and 64% of helpful-dialogue comparisons, and the difference between them was not statistically significant. Head to head, the two were equally preferred. On harmless dialogue, where raters scored each response independently, 88% of RLAIF responses were rated harmless, against 76% for RLHF and 64% for the supervised baseline. The paper estimates AI labeling to be "over 10x cheaper" than human annotation.

Three further results are less often quoted. The AI labeler's agreement with human preferences was modest on the harmless task: between 69.2% and 72.1% across the prompt variants tested, against roughly 76% to 78% on summarization for most variants. A reward model trained on labels that agree with human labels about 70% of the time still produced a policy that raters scored as more harmless, so agreement with a human label on a pair does not by itself decide what RL does with it. Labeler size mattered: agreement on summarization fell from 78.0% for the large model to 73.8% and then 62.7% for smaller ones, and the smallest model preferred the same slot after the order was swapped in 56% of pairs, against 18% for the largest. And the authors report RLAIF outperforming the supervised baseline when the labeler is the same size as the policy, on summarization, and, with direct RLAIF, which takes rewards straight from the labeling model with no reward model, when the labeler is the very checkpoint the policy started from, on helpful dialogue. They call the second case strict self-improvement.

The authors' own impact statement names the hazard: "transferring biases" from the labeling model to the preferences, with "extreme caution" advised in high-stakes domains. Two limits on the headline numbers follow from the setup. The harmless-dialogue result is a single comparison with human raters at one model size, and the human raters' agreement with one another had a Kendall's W of 0.6 to 0.7, which the authors call a reasonable level. The harmless rate measures harm alone, so it does not show what the policy gave up elsewhere. The evaluation prompts come from existing datasets, not from attackers working against the trained policy.

## Which principles, and whose

The recipe moves the specification into a text file, which makes the text file the object to study. Two papers do.

Kundu and co-authors test how much text is needed. They train preference models for specific problematic traits such as stated desire for power or survival, and then a preference model from a single principle roughly stated as "do what's best for humanity". At 175 billion parameters, the single-principle preference model surpassed the HH-RLHF preference model at detecting harmfulness and came close to the trait-specific model on several traits, and RL against it lowered stated interest in power-seeking and survival. The single-principle model was weaker on traits whose link to humanity's good is tenuous, such as self-identity, where it preferred the less insistent response only nearly 60% of the time. The paper's summary is balanced: more detailed constitutions "still improve fine-grained control over specific types of harms". Its own limitations section states the cost of the general version: the approach "offloads important normative questions to an opaque AI model", and the interpretation "will necessarily be culture-bound". The paper also reports over-training: a variant trained without helpfulness data frequently started answers with "I am not designed to ...". And the measured outcome is a stated trait in text, which the paper separates from any claim about actual desires.

Huang and co-authors ask who writes the principles. A representative sample of 1,002 U.S. adults, screened for familiarity with generative AI, voted on and proposed statements on a Polis deliberation platform, casting 38,252 votes on 1,127 statements, of which 275 remained after moderation. Statements were ranked by a group-aware consensus score that favors statements agreed on across opinion clusters, and the top ones were turned into a constitution. The authors trained one model on this public constitution and one on the constitution the paper says Anthropic uses for its Claude models, with the same pipeline. They counted "roughly 50% overlap in concepts" between the two texts. The public constitution leaned toward objectivity, accessibility and positively framed behavior. The two models scored the same on MMLU (72.3% and 72.4%) and GSM8K (85.6% and 85.2%), the public-input model scored lower on a bias benchmark (BBQ) in all nine social dimensions, and human raters, in the authors' reading, did "not find much difference in their helpfulness or harmlessness". The public-input model more often declined to give opinions, which lowered its measured resemblance to U.S. political opinion by 2 to 3 percentage points.

The limits are the authors' own. The sample is one country and not large. Principles were included "independently of each other" with the question of "how to trade off between conflicting principles" untouched. The evaluation does not measure whether either model adheres to its constitution, a limitation the authors state. So the study shows that public input can be routed into the pipeline and that the trained model's measured behavior moves in the direction of the text. It does not show that the model follows the text.

## Error propagation: the judge is a model

If the labeler is a model, its biases become training data. Three kinds are documented outside the constitutional papers.

Position bias. Zheng and co-authors measured consistency, the share of cases where a judge picks the same answer after the order is swapped. GPT-4 was consistent in 65.0% of cases with the default prompt, GPT-3.5 in 46.2% and Claude-v1 in 23.8%, and Claude-v1 favored the first position in 75.0%. Lee and co-authors address this by labeling both orders and averaging.

Verbosity. In Zheng and co-authors' "repetitive list" attack, an answer padded with a rephrased copy of its own list was judged better in 91.3% of cases by Claude-v1 and GPT-3.5 and 8.7% by GPT-4, on 23 answers.

Self-preference. Zheng and co-authors saw GPT-4 favoring its own answers with a 10% higher win rate than humans gave it and Claude-v1 with a 25% higher win rate, then stated that the study "cannot determine whether the models exhibit a self-enhancement bias", since GPT-3.5 did not and judges also favored other models. Panickssery and co-authors went after the mechanism: judges such as GPT-4 and Llama 2 distinguish their own text from others' with "non-trivial accuracy", and in fine-tuning experiments the strength of the self-preference bias rose in step with self-recognition. The abstract lists constitutional AI among the methods that use self-evaluation and so inherit the problem.

The same Zheng study shows the other side. On MT-bench, GPT-4's agreement with human experts reached 85% when ties were excluded, above the 81% agreement among the humans themselves. A judge can be accurate on average and still carry a systematic lean, and the lean is what RL optimizes. Neither study evaluated harmlessness labeling, and the position and verbosity numbers are for 2023 models.

## A toy of label error

The simulations below are this article's own and use no data from any study. They are not language models. Each candidate response has two numbers: q, its true quality, which a careful human label tracks, and v, a surface feature with no bearing on quality, standing in for length, tone or a model's own style. A labeler sees a pair and says which is better. A logistic reward model on the two differences is fitted to the labels, and a policy is simulated as best-of-N selection by that reward model. Experiment A gives the labeler a bonus for whichever response sits in the first slot and compares one query with the swap-and-average fix. Experiment B gives the labeler a weight on v and measures what the fitted reward model and the selected response inherit. Experiment C draws 16 principles, each a labeler with its own random weight on v around a shared mean, and compares a run that uses one fixed principle with a run that samples a principle for each label as Bai and co-authors did.

The noise level is fixed so that a human-like labeler agrees with the true quality ordering in about 79% of pairs. Everything else about the labelers is a choice made for this article. In particular, the 16 principle weights are independent draws, which real principles read by one model are unlikely to be.

```python
"""Toys for article 9 (this article's own; no LLM, no data from any study).

Each candidate response has two numbers: q, its true quality (the thing a careful human label tracks), and v, a
surface feature that has no bearing on quality (think length or tone). A labeler sees a pair and says which response is
better. A reward model (RM) is then fitted to those labels, and a policy is simulated as best-of-N selection by the RM.

A. Position bias in an AI labeler, and the swap-and-average fix. Metric: agreement of each label with sign(dq).
B. Bias transfer. A labeler that weights v (a "verbosity bias") produces labels; an RM fitted to them weights v too, and
   best-of-N under that RM gives up true quality and gains v. Compared with a noisy but unbiased labeler.
C. Principle ensembling. Each of K principles is a labeler with its own weight on v, drawn around a shared mean. One run
   either uses a single fixed principle or samples a principle for each label (as Bai et al. did). Spread across runs
   of the selected true quality, and its mean, for shared mean 0 and shared mean 0.5.
"""
import json
import numpy as np

rng = np.random.default_rng(9)
out = {}
sig = lambda x: 1 / (1 + np.exp(-x))

G_HUMAN = 1.5   # sharpness of a human label: P(first wins) = sigmoid(1.5 * dq)
G_AI = 1.5      # same sharpness for the AI labeler, so differences come from bias, not from noise level


def label_pairs(q1, v1, q2, v2, g, w, beta, swap_average, r):
    """Labels in [0, 1]: 1 means the response in slot 1 won. w is the labeler's weight on v, beta its slot-1 bonus."""
    d = (q1 + w * v1) - (q2 + w * v2)
    p_first = sig(g * d + beta)
    y1 = (r.random(len(d)) < p_first).astype(float)
    if not swap_average:
        return y1
    # second query with the order reversed: the response from slot 1 now sits in slot 2
    p_second_slot = sig(g * (-d) + beta)  # prob. that whichever is now first wins; now first = original slot 2
    y2 = 1.0 - (r.random(len(d)) < p_second_slot).astype(float)
    return 0.5 * (y1 + y2)


def fit_rm(dq, dv, y, iters=25):
    """Logistic regression with soft labels, no intercept: P(first wins) = sigmoid(a*dq + b*dv). Newton's method."""
    X = np.stack([dq, dv], 1)
    th = np.zeros(2)
    for _ in range(iters):
        p = sig(X @ th)
        grad = X.T @ (p - y) / len(y)
        H = (X * (p * (1 - p))[:, None]).T @ X / len(y) + 1e-9 * np.eye(2)
        th = th - np.linalg.solve(H, grad)
    return th


def best_of_n(th, N, reps, r):
    q = r.normal(size=(reps, N)); v = r.normal(size=(reps, N))
    i = np.argmax(th[0] * q + th[1] * v, axis=1)
    rows = np.arange(reps)
    return float(q[rows, i].mean()), float(v[rows, i].mean())


def oracle(N, reps, r):
    q = r.normal(size=(reps, N)); v = r.normal(size=(reps, N))
    i = np.argmax(q, axis=1); rows = np.arange(reps)
    return float(q[rows, i].mean()), float(v[rows, i].mean())


# ------------------------------------------------------------------ A
M = 400_000
q1, v1, q2, v2 = rng.normal(size=(4, M))
truth = (q1 > q2).astype(float)
A = {}
for name, g, w, beta, sw in [
    ("human", G_HUMAN, 0.0, 0.0, False),
    ("AI, no position bias", G_AI, 0.0, 0.0, False),
    ("AI, slot-1 bonus 0.8, one query", G_AI, 0.0, 0.8, False),
    ("AI, slot-1 bonus 0.8, swap and average", G_AI, 0.0, 0.8, True),
    ("AI, slot-1 bonus 2.0, one query", G_AI, 0.0, 2.0, False),
    ("AI, slot-1 bonus 2.0, swap and average", G_AI, 0.0, 2.0, True),
]:
    y = label_pairs(q1, v1, q2, v2, g, w, beta, sw, rng)
    hard = (y > 0.5).astype(float)
    decided = y != 0.5
    A[name] = {
        "agreement_with_sign_dq_all": float(np.mean(np.where(y == 0.5, 0.5, hard == truth))),
        "agreement_with_sign_dq_decided_only": float(np.mean(hard[decided] == truth[decided])),
        "share_label_is_slot1": float(np.mean(y)),
        "share_ties": float(np.mean(~decided)),
    }
out["A"] = A

# ------------------------------------------------------------------ B
REPS, NPAIR = 300, 5000
Ns = [1, 4, 16, 64, 256]
B = {}
variants = [
    ("human labels (noise only)", G_HUMAN, 0.0, 0.0, False),
    ("AI labels, unbiased, slot-1 bonus 0.8, swap and average", G_AI, 0.0, 0.8, True),
    ("AI labels, v-weight 0.25, swap and average", G_AI, 0.25, 0.8, True),
    ("AI labels, v-weight 0.5, swap and average", G_AI, 0.5, 0.8, True),
    ("AI labels, v-weight 1.0, swap and average", G_AI, 1.0, 0.8, True),
]
for name, g, w, beta, sw in variants:
    ths = []
    for _ in range(REPS):
        a1, b1, a2, b2 = rng.normal(size=(4, NPAIR))
        y = label_pairs(a1, b1, a2, b2, g, w, beta, sw, rng)
        ths.append(fit_rm(a1 - a2, b1 - b2, y))
    ths = np.array(ths)
    res = {"rm_weight_on_q_mean": float(ths[:, 0].mean()), "rm_weight_on_v_mean": float(ths[:, 1].mean()),
           "ratio_v_over_q_mean": float((ths[:, 1] / ths[:, 0]).mean()), "ratio_v_over_q_sd": float((ths[:, 1] / ths[:, 0]).std())}
    sel = {}
    for N in Ns:
        qs, vs = [], []
        for th in ths:
            a, b = best_of_n(th, N, 400, rng); qs.append(a); vs.append(b)
        sel[str(N)] = {"true_q": float(np.mean(qs)), "v": float(np.mean(vs))}
    res["best_of_n"] = sel
    B[name] = res
B["oracle (selects by true q)"] = {"best_of_n": {str(N): dict(zip(["true_q", "v"], oracle(N, 40_000, rng))) for N in Ns}}
out["B"] = B

# ------------------------------------------------------------------ C
K, RUNS, SIGMA, N_SEL = 16, 400, 0.6, 64
C = {}
for shared in [0.0, 0.5]:
    for mode in ["single fixed principle", "principle sampled per label"]:
        ratios, selq, selv = [], [], []
        for _ in range(RUNS):
            wk = shared + SIGMA * rng.normal(size=K)
            a1, b1, a2, b2 = rng.normal(size=(4, NPAIR))
            if mode == "single fixed principle":
                w = np.full(NPAIR, wk[0])
            else:
                w = wk[rng.integers(0, K, NPAIR)]
            y = label_pairs(a1, b1, a2, b2, G_AI, w, 0.8, True, rng)
            th = fit_rm(a1 - a2, b1 - b2, y)
            ratios.append(th[1] / th[0])
            a, b = best_of_n(th, N_SEL, 400, rng); selq.append(a); selv.append(b)
        C[f"shared mean {shared} | {mode}"] = {
            "ratio_v_over_q_mean": float(np.mean(ratios)), "ratio_v_over_q_sd": float(np.std(ratios)),
            "selected_true_q_mean": float(np.mean(selq)), "selected_true_q_sd_across_runs": float(np.std(selq)),
            "selected_true_q_worst_run": float(np.min(selq)), "selected_v_mean": float(np.mean(selv)),
        }
out["C"] = C
out["params"] = {"G_HUMAN": G_HUMAN, "G_AI": G_AI, "M_pairs_A": M, "REPS_B": REPS, "NPAIR": NPAIR, "Ns": Ns,
                 "K": K, "RUNS_C": RUNS, "SIGMA": SIGMA, "N_SEL": N_SEL}
json.dump(out, open("rlaif_out.json", "w"), indent=1)
print(json.dumps(out, indent=1))
```

Output. Experiment A, on 400,000 pairs. The noise-only labeler agreed with the sign of the true quality gap in 78.7% of pairs and the unbiased AI labeler in 78.6%. With a first-slot bonus of 0.8 and one query, 61.6% of labels picked the first slot and agreement fell to 76.9%. With the swap-and-average fix, 34.8% of pairs came back tied because the two orders disagreed, and on the other 65.2% agreement was 91.1%. With a bonus of 2.0, one query agreed in 69.3% and picked the first slot in 76.8%; the fix tied 55.5% of pairs and agreed on 93.2% of the rest. The decided pairs are the easier ones, so the 91% and 93% are not comparable with 78.7%. If ties get half credit, the fix scores 76.8% and 69.2%, the same as one query. Swapping adds no information. It marks which labels to distrust.

Experiment B. Each row fits 300 reward models on 5,000 labeled pairs each, then selects the best of 64 candidates by reward, over 400 candidate pools per model, and reports the mean true quality and mean v of the pick.

| labeler | fitted weight on v / weight on q | true q of best-of-64 | v of best-of-64 |
|---|---:|---:|---:|
| oracle: selects by true q | | 2.347 | 0.000 |
| human labels, noise only | -0.001 | 2.342 | -0.006 |
| AI labels, first-slot bonus 0.8, swap and average, no weight on v | 0.000 | 2.344 | -0.006 |
| AI labels, weight 0.25 on v | 0.251 | 2.272 | 0.573 |
| AI labels, weight 0.5 on v | 0.500 | 2.098 | 1.043 |
| AI labels, weight 1.0 on v | 1.000 | 1.659 | 1.656 |

Position bias cost label accuracy but not the selection: its bonus is symmetric across the data, so the reward model's weight on q shrank (1.34 against 1.50 for human labels) while its ordering of candidates did not change. A weight on v is different. The reward model recovered the labeler's weight to within about 0.001, and the selected response gave up quality and gained v at every N from 4 to 256. At N=256 the true quality was 2.827 for human labels and 2.528 and 2.000 for weights of 0.5 and 1.0. The linear toy shows no collapse, since the quality of the pick keeps rising with N, only a smaller gain and a growing amount of v.

![Four panels. Panel A: agreement of the labeler with the true ordering, 0.786 without position bias; 0.769 with a first-slot bonus of 0.8 and one query; 0.911 on the 65% of pairs that stay decided after swapping; 0.693 for bonus 2.0 with one query and 0.932 on the 45% decided after swapping. Panel B1: true quality of the best-of-N pick against N from 1 to 256; the human-label and unbiased AI-label curves sit on the oracle, and curves for weights of 0.25, 0.5 and 1.0 on the surface feature fall progressively below, with the 1.0 curve reaching 2.0 at N=256 against 2.83. Panel B2: the surface feature of the pick against N, flat at zero for the unbiased curves and rising to about 2.0 for weight 1.0. Panel C: true quality of the best-of-64 pick over 400 runs; a single principle has a mean of 2.09 and a worst run of 1.06 when principles differ at random, against 2.32 and 2.16 when sampling from 16; with a shared verbosity weight of 0.5 the figures are 1.95 and 0.82 for a single principle against 2.14 and 1.79 for sampling.]({{ '/assets/pic/ai-safety-post-9-demo.png' | relative_url }})

*Synthetic labelers. A: swap-and-average turns position-driven flips into ties. B: a weight on a surface feature passes through the reward model into the selected responses. C: sampling principles narrows the spread across runs but not the shared bias.*

Experiment C. Each cell is 400 runs, each with 16 freshly drawn principle weights (standard deviation 0.6) around a shared mean, and the same fitting and selection as B.

| principles | labeling | fitted weight ratio, mean (sd across runs) | true q of best-of-64, mean (sd across runs) | worst run | v of pick |
|---|---|---:|---:|---:|---:|
| shared mean 0 | one fixed principle | 0.026 (0.574) | 2.091 (0.254) | 1.062 | 0.046 |
| shared mean 0 | sampled per label | 0.007 (0.132) | 2.323 (0.035) | 2.164 | 0.014 |
| shared mean 0.5 | one fixed principle | 0.548 (0.610) | 1.948 (0.359) | 0.822 | 0.891 |
| shared mean 0.5 | sampled per label | 0.439 (0.141) | 2.136 (0.107) | 1.785 | 0.926 |

With a single principle, the outcome depends on which principle happened to be drawn: the worst run in 400 selected a response of true quality 1.06, against an oracle of 2.35. Sampling a principle per label averages the quirks out. The spread across runs fell from 0.254 to 0.035 and the mean rose from 2.09 to 2.32, which is the toy's version of the paper's finding that ensembling led to more robust behavior. When the principles share a weight on v, sampling helps the spread and the mean but not the bias: the pick still carried 0.93 of v, against 0.89 with a single principle.

The toy supports four narrow points.

1. **A label can be wrong in a way that costs nothing.** A first-slot bonus lowered one-query agreement from 78.7% to 69.3% in the worst case. At a bonus of 0.8 with swap-and-average, it left the best-of-64 pick unchanged in expectation, because the error was symmetric and the data large; the bonus of 2.0 was not run through Experiments B or C. This is a statement about this toy's noise model. A position bias that correlates with a content feature would not be symmetric.
2. **A bias that tracks a feature is learned.** A reward model fitted to labels with a weight of w on v recovered w, and the selected responses moved toward v by an amount that grew with w and N.
3. **Averaging principles removes quirks that differ and keeps what they share.** The spread across runs shrank by a factor of 7 for independent quirks and 3.4 for the mix with a shared bias.
4. **Swap-and-average is a confidence filter.** It identifies the labels that depend on order, at the cost of discarding between a third and over half of the pairs, or keeping them as 0.5 soft labels, which was the choice in Experiments B and C.

Two limits apply to the whole toy. The labelers are formulas, not models, so nothing in it says which features a real model's judgments depend on, and the 16 principles have independent quirks by construction. And the reward model is a logistic regression on the two true features, which isolates the label error from everything a neural reward model adds.

## What the sources support

This section is this article's reading.

1. **The mechanism works as described, in the labs that built it.** Both Bai and co-authors and Lee and co-authors report policies trained on AI-made labels that human raters rated as good as or better than human-label RLHF on harmlessness, and The sections read report no test of a trained policy against adversarial prompts chosen after training.
2. **The saving is in labor and iteration time, and it is real.** Lee and co-authors estimate labeling more than 10 times cheaper. Bai and co-authors list quick iteration as a motive: changing the objective does not need new human labels. Neither saving is a safety result.
3. **The humans moved, they did not leave.** The principles, the prompts, the helpfulness labels and the final judgment of quality are human. The accurate summary is that the harm labels became cheaper to produce and the people who write the specification became more consequential.
4. **Principles are the new specification, and the evidence on them is thin.** The original principles were ad hoc by the authors' account, a single-principle constitution passed the tested trait evaluations while shifting its interpretation to the model, and a public-input constitution changed measured behavior modestly. None of the four evaluates how well the trained model follows the text, and the public-input paper says so.
5. **The judge's biases are documented and partly unmeasured for this use.** Position bias, verbosity and self-preference are shown for chat-quality judges. The toy shows how each would travel into a reward model. No source measures how much of any of them is present in the harmlessness labels of a constitutional pipeline.
6. **Agreement with humans on pairs is a weak summary.** Labels that agree with human labels about 70% of the time produced a policy raters called more harmless, and a labeler that agrees on most pairs can still lean on a surface feature in the rest. What an optimizer does with a label depends on which errors it makes, not only how many.

## Scope

This article read the following. Bai and co-authors: the abstract, introduction, the AI-supervision evaluation in section 2, the critique-revision method and its ablations in section 3, the RL method, ablations and the evasiveness section in section 4, the discussion, and the principles-related footnotes; the appendices were not read in detail. Lee and co-authors: the abstract, introduction, methods, datasets, main results, self-improvement and prompting sections, the position-bias and impact-statement appendices and the human-evaluation details; the other appendices were not read. Kundu and co-authors: the abstract, introduction, the preference-model sections in part, the discussion and limitations, and the over-training appendix; the later experiments' details were not read. Huang and co-authors: the introduction, the participant and statement-selection sections, the constitution comparison, the quantitative evaluation and the limitations; the appendices that reproduce the constitutions were not read. Zheng and co-authors: the abstract, the bias and limitation sections and the agreement results; the individual benchmark construction was not read. Panickssery and co-authors: the abstract only, so that paper's methods and numbers are not reported here beyond what the abstract states. Reported numbers are as stated by the authors and were checked against the extracted text. Papers after 2024, other constitutional-style training from other labs, and the published text of any deployed system's constitution were not consulted. The article does not claim that no independent evaluation of constitutional training exists, only that none was consulted. The toy is the script above, executed with NumPy 2.5.4 under Python 3.14.7 with fixed seeds, on fabricated data, and gives identical output on repeated runs. The figures were drawn with matplotlib 3.11.2 from the script's saved output. The article does not cover how a model is trained to reason about a written specification (article 10), adversarial training (article 11), debate and other oversight schemes that use models to judge models (articles 12 to 14), or how safety is measured (Part V).

Constitutional AI and RLAIF replace one expensive input, human harm labels, with a cheap one, a model's judgments under written principles. The sources show the replacement working at the scale and on the tasks tested, and show that its quality depends on three things the headline numbers do not summarize: who wrote the principles, how the judge errs, and whether those errors line up with what the optimizer can exploit. The next article, article 10, looks at a related approach in which the model is trained on the written specification itself and on reasoning that cites it, and asks what that reasoning does and does not show.
