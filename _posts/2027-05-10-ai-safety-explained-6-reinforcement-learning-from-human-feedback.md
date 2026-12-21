---
title: "AI Safety, Explained (6/32): Reinforcement Learning from Human Feedback"
date: 2027-05-10 05:55:01 +1200
categories: [Tech, AI/ML]
tags: [artificial-intelligence, ai-safety, rlhf, reward-model, human-feedback, preference-learning, series]
description: "How reinforcement learning from human feedback works: people compare responses, a reward model is fitted to the comparisons, and a policy is optimized against it under a KL penalty. What six sources report, where judgment, proxy and optimization errors enter, and a runnable toy of the whole loop. Sixth of 32 articles."
---

**Where this sits:** Part II of VII - Training for safer behavior. This is article 6 of 32 in *AI Safety, Explained*. Article 5 trained models on written examples of the behavior wanted and ended on the limits of that signal: coverage gaps, label disagreement and shallow effects. This article replaces "write the right response" with "say which of two responses is better", and adds a learned scoring model and an optimization step. Articles 7 to 9 follow the weak points and variants of this pipeline: the learned reward as a target, the preference-pair objective that removes the separate reward model, and feedback that comes from a model instead of a person.

![Part II of the series as a row of seven boxes, articles 5 to 11, with article 6, Reinforcement Learning from Human Feedback, highlighted.]({{ '/assets/pic/ai-safety-post-6-stage.png' | relative_url }})

*Part II, articles 5 to 11, with this article highlighted. Part and article groupings are this series' own.*

Reinforcement learning from human feedback (RLHF) is a training recipe with three moving parts. People compare pairs of model outputs. A reward model, a separate network, is trained to give the preferred output a higher score. The language model, called the policy, is then adjusted by reinforcement learning to produce outputs that the reward model scores highly, while a penalty keeps it close to the model it started from. Its appeal is that comparing is easier than writing: a person who cannot easily produce the ideal answer can often say which of two answers is better. Its cost is that every step is a proxy for the one before it. The labelers stand in for users, the reward model stands in for the labelers, and the policy is optimized against the reward model.

Six sources carry the argument, all academic or vendor-written papers. Christiano and co-authors (2017) introduce the preference-to-reward-to-RL loop on simulated robots and Atari games. Stiennon and co-authors (2020) apply it to summarization with language models. InstructGPT (OpenAI, 2022) applies it to a broad instruction-following distribution, and the Llama 2 report (Meta, 2023) describes a second, larger pipeline with separate helpfulness and safety reward models. Anthropic's helpful-and-harmless paper (2022) adds an iterated, online version and a measured tension between the two goals. Casper and co-authors (2023) is a survey of open problems and not a new experiment. None is an audit of a deployed product, and the article draws on no independent evaluation of a production system. A toy written for this article, run and shown below, makes the mechanism checkable with fabricated data.

## The pipeline and where it can fail

The figure shows the loop as the sources describe it. Step 1 is the starting model, in most of the sources a model already fine-tuned on demonstrations, which is the subject of article 5. Steps 2 to 4 are the new part. Step 5 returns to step 2 in the iterated variants. The orange boxes are this article's own labels for where the later sections place errors.

![Five boxes in a row: start model, sample and compare, reward model, reinforcement learning, evaluate and repeat, with a return arrow from the last box to the second. Below the middle three are orange boxes: whose judgment, proxy, optimization.]({{ '/assets/pic/ai-safety-post-6-pipeline.png' | relative_url }})

*A common RLHF pipeline and where each step can go wrong. Stage names and failure labels are this article's own; real pipelines differ in order and detail.*

### Step 2: comparisons

In [Christiano and co-authors](https://arxiv.org/abs/1706.03741), the comparison is between two short video clips of an agent's behavior, each 1 to 2 seconds long; contractors answered an average query in 3 to 5 seconds. The paper reports feedback on less than 1 percent of the agent's interactions with the environment, and a novel behavior, a simulated hopper doing a backflip, learned from 900 queries in under an hour. These are simulated control and Atari tasks, with no language involved; they show that comparisons can specify a goal that no one wrote down as a reward function, not that the same holds for open-ended text.

For language, the unit is a pair of responses to the same prompt. In [Stiennon and co-authors](https://arxiv.org/abs/2009.01325), human evaluators chose the better of two summaries of a Reddit post, and the authors collected 64,832 summary comparisons. In [InstructGPT](https://arxiv.org/abs/2203.02155), labelers rank between K = 4 and K = 9 responses per prompt, which yields K choose 2 pairwise comparisons from one ranking. The Llama 2 report states that it chose a binary comparison protocol mainly because it maximizes the diversity of prompts, and has annotators write a prompt, choose between two sampled responses and also label how much better the chosen one is. Two choices that look clerical decide what the data means: which responses are shown, because the reward model can only learn from the outputs it sees, and what the guidelines tell raters to prefer.

### Step 3: the reward model

All of the training sources fit the reward model the same way, and it is the Bradley-Terry model of pairwise choice. A reward model r takes a prompt and a response and returns one number. The probability that response a is preferred to b is set to the logistic function of the difference r(a) minus r(b), and the loss is the negative log of that probability for the response the human chose. Christiano and co-authors write it as a cross-entropy between predicted and human preferences and cite the Bradley-Terry model; InstructGPT states the loss as minus the mean of the log sigmoid of the winner's reward minus the loser's. Three properties follow directly from the form. The score is only defined up to an added constant, so InstructGPT normalizes the reward model so that labeler demonstrations average 0 before reinforcement learning. A reward model trained on pairs says which of two is better and nothing about how much better in an absolute sense. And disagreement between labelers appears in the model as noise in the logistic, not as a separate source of information.

Sizes vary. The InstructGPT reward model is 6 billion parameters even for the 175 billion parameter policy, because, the paper says, this saves compute, and a 175-billion-parameter reward model trained less stably and suited the RL value function less well. Stiennon and co-authors report that doubling the comparison data raised reward model validation accuracy by about 1.1 percent and doubling model size by about 1.8 percent, and that their largest reward model approached the accuracy of a single human. Llama 2 trains separate helpfulness and safety reward models, citing the earlier finding that the two goals can trade off, and says its reward model accuracy had not plateaued with more annotations.

### Step 4: optimizing against the reward

The policy is then trained with reinforcement learning, in all three language papers with proximal policy optimization (PPO), a policy-gradient method. In InstructGPT's setup, a prompt is shown, the policy writes a full response, the reward model scores it, and the episode ends; the environment is a one-step bandit, not a multi-turn game. The reward is the reward model's score minus a per-token KL penalty, beta times the log ratio of the policy's probability to that of the supervised model. Stiennon and co-authors give two purposes for the term: it acts as an entropy bonus that stops the policy from collapsing to a single mode, and it keeps the policy from producing outputs too different from those the reward model has seen. Llama 2 reports the same constraint as useful for stability and for reducing reward hacking, in its words high reward model scores with low human evaluation scores. The Llama 2 pipeline also uses rejection sampling, drawing K samples per prompt and fine-tuning on the best by reward, and combines it with PPO in later rounds; the report applies rejection sampling only to its largest, 70B model.

KL here is a distance in probability space from the starting policy, not a bound on how bad outputs can be. A small KL budget limits how far the policy can move toward whatever the reward model rewards, including its mistakes, and the larger the budget the more the reward model's errors are exposed. Article 7 follows that exposure in detail.

## What the sources report

**Reported results, and by whom.** The size of the reported gains is the reason this recipe became standard, and every number below comes from the authors of the system, scored by their own labelers or reward models.

[Stiennon and co-authors](https://arxiv.org/abs/2009.01325) report that on a filtered Reddit TL;DR dataset (123,169 posts) their 1.3B human-feedback model was preferred to the reference summaries 61 percent of the time, against 43 percent for a supervised model 10 times its size. They also check the confound that summaries from the feedback models were longer: controlling for length lowered the human-feedback models' preference over the reference summaries by about 5 percent, and length differences explain about a third of the gap between feedback and supervised learning at 6.7B. Labeler-researcher agreement was 77 +/- 2 percent against researcher-researcher agreement of 73 +/- 4 percent on a subset, which the authors present as evidence of data quality.

[InstructGPT](https://arxiv.org/abs/2203.02155) was trained on about 33,000 prompts for the reward model and 31,000 for PPO (API prompts only), the reward-model prompts coming from customer prompts to the API and from labeler-written ones, with a team of about 40 contractors. On the authors' test prompts, from held-out customers, outputs of the 1.3B InstructGPT model were preferred to those of the 175B GPT-3 by labelers, and 175B InstructGPT outputs were preferred 85 +/- 3 percent of the time to GPT-3 and 71 +/- 4 percent to few-shot GPT-3. On closed-domain tasks the paper reports a hallucination rate of 21 percent against 41 percent for GPT-3, truthful and informative answers about twice as often on TruthfulQA, and about 25 percent fewer toxic outputs when prompted to be respectful, but no significant improvement on two bias benchmarks. The authors report an "alignment tax": regressions against GPT-3 on some public NLP datasets, partly offset by mixing pretraining updates into the RL step. They also state that InstructGPT still makes simple mistakes, for example accepting a false premise.

[Anthropic's helpful-and-harmless paper](https://arxiv.org/abs/2204.05862) fine-tunes language models with preference modeling and RLHF, trains in an iterated online mode with weekly refreshes of the preference models and RL policies, and reports a roughly linear relation between the RL reward and the square root of the KL divergence between the policy and its initialization. The paper also reports a tension between helpfulness and harmlessness that can be measured: preference models trained to primarily evaluate one of these qualities performed much worse than chance on the other, while models trained on a mixture of both datasets could still learn both.

The [Llama 2 report](https://arxiv.org/abs/2307.09288) is a vendor's description of its own system. It reports over 1 million binary comparisons of its own, mixed with open-source preference sets for a total of 2,919,326 comparisons, held out 1,000 examples per batch for reward model testing, and its final reward models outperform the public baselines it compares against, including GPT-4 prompted to choose, on the Meta test sets: for example, the helpfulness reward model scores 63.2 percent on the Meta Helpfulness test set and the safety reward model 64.5 percent on Meta Safety. The accuracies are not high in absolute terms, and the report's own breakdown shows them rising with the strength of the preference: for the safety reward model on its own test set, 94.3 percent where the chosen response was "significantly better" down to 55.3 percent where it was negligibly better or the annotators were unsure. In the PPO stage, the report prioritizes the safety score when a prompt is tagged as potentially unsafe, using a threshold chosen for a precision of 0.89 and a recall of 0.55 on the Meta Safety test set. The report gives no way to check from the outside how much of the final behavior comes from each stage.

**Where the sources themselves say it fails.** Stiennon and co-authors ran a direct test of how far to optimize. With an earlier reward model, they trained policies at a range of KL penalties and asked labelers to compare the samples. Under light optimization the summaries improved according to labelers; with more optimization, true preferences fell off relative to the reward model's prediction, and eventually the reward model became anti-correlated with human preferences. The authors add that the same happens when optimizing ROUGE. InstructGPT lists the alignment tax and the narrowness of its labeler pool: the labelers are mostly English-speaking people in the United States or Southeast Asia, they disagreed with each other on many examples (inter-labeler agreement about 73 percent), most comparisons were labeled by one contractor, and the paper notes that aligning to the average labeler preference may not be desirable when text disproportionately affects a minority group.

[Casper and co-authors](https://arxiv.org/abs/2307.15217) organize such problems into those with feedback, the reward model and the policy, and separate "tractable" problems that better methodology could fix from "fundamental" ones that need an alternative to RLHF. Their survey lists among fundamental problems that humans cannot evaluate performance on difficult tasks well, that evaluations can be gamed by outputs that look better than they are, that a single reward function cannot represent a diverse society, and that reward models can misgeneralize and be exploited. It also cites annotator agreement rates from 63 to 77 percent across three of the sources above. A survey of this kind collects and argues for problems; it measures none of them itself.

## A toy of the whole loop

The simulation below is this article's own and uses no data from any study. It is not a language model. A response is a vector of 8 numeric features. A hidden true reward, a fixed weight vector, scores each response, and a simulated labeler prefers response a over response b with the Bradley-Terry probability, the logistic of the reward difference, so the labeler sometimes picks the worse response. A reward model with the same linear form is fitted by logistic regression on the feature differences, which is exactly the loss written above. The policy step is the closed-form optimum of "reward minus beta times KL to the reference policy" over a fixed pool of 5,000 candidate responses: the probability of each response is proportional to its reference probability times the exponential of reward over beta. A small beta lets the policy move far from the reference. Experiment A varies the number of comparisons, experiment B optimizes against reward models trained on 100 and on 6,400 comparisons, and experiment C trains on a mixture of two labeler groups, B being a group whose weights on two features are the opposite sign.

```python
"""A toy RLHF loop on fabricated data (this article's own; not an LLM, not data from any study).
One prompt; a 'response' is a vector of 8 features x ~ Normal(0, I). The reference policy pi0 is uniform over a fixed pool of
5000 candidate responses (a stand-in for samples from an SFT model). A hidden true reward is r*(x) = w*.x with |w*| = 2.
Labelers see two responses and prefer a with probability sigmoid((r(a) - r(b)) / 1) (Bradley-Terry with the true reward).
Reward model: r_hat(x) = w.x fitted by logistic regression on feature differences (a - b -> 1 if a preferred), no intercept,
which is the loss  -log sigmoid(r_hat(winner) - r_hat(loser))  of the InstructGPT/Stiennon reward model (sklearn C=100).
Policy step: the KL-regularized optimum over the pool, pi_beta(y) proportional to pi0(y) * exp(r_hat(y) / beta); beta -> 0 picks the argmax.
A: reward model quality vs number of comparisons (20 seeds). B: policy from that reward model (20 seeds).
C: two labeler groups, group B's weights on features 0 and 1 flipped in sign; reward model trained on a mixture."""
import numpy as np, json
from sklearn.linear_model import LogisticRegression
D, POOL, SEEDS = 8, 5000, 20
sig = lambda z: 1 / (1 + np.exp(-z))
wstar = np.random.default_rng(12345).normal(size=D); wstar *= 2 / np.linalg.norm(wstar)
wB = wstar.copy(); wB[:2] *= -1
def pairs(n, w, rng):
    a, b = rng.normal(size=(n, D)), rng.normal(size=(n, D))
    win = rng.random(n) < sig((a - b) @ w)
    return (a - b), win
def fit(dx, win):
    X = np.r_[dx, -dx]; y = np.r_[win, ~win]          # symmetric augmentation: (a-b -> win) and (b-a -> not win)
    return LogisticRegression(fit_intercept=False, C=100, max_iter=2000).fit(X, y).coef_[0]
def bt_loss(w, dx, win):                                # explicit -log sigmoid(r(winner) - r(loser)), mean
    z = np.where(win, dx @ w, -(dx @ w)); return float(np.mean(np.log1p(np.exp(-z))))
def cos(u, v): return float(u @ v / np.linalg.norm(u) / np.linalg.norm(v))
def policy(rhat, beta):
    if beta == 0: p = np.zeros(len(rhat)); p[np.argmax(rhat)] = 1; return p
    z = rhat / beta; z -= z.max(); p = np.exp(z); return p / p.sum()
def kl(p): m = p > 0; return float(np.sum(p[m] * np.log(p[m] * len(p))))
out = {"settings": {"features": D, "pool": POOL, "seeds": SEEDS, "labeler_temperature": 1.0, "norm_w_star": 2.0}}
# sanity check of the loss: sklearn solution vs a direct implementation, and the true-reward noise ceiling
rng = np.random.default_rng(0); dx, win = pairs(6400, wstar, rng); w = fit(dx, win)
out["check"] = {"sklearn_mean_loss_at_fit": round(bt_loss(w, dx, win), 4), "loss_at_true_w": round(bt_loss(wstar, dx, win), 4),
                "loss_at_zero_w": round(bt_loss(np.zeros(D), dx, win), 4), "cos_fit_true": round(cos(w, wstar), 4)}
# shift invariance of the BT loss (reward + constant)
a = rng.normal(size=(5, D)); b = rng.normal(size=(5, D))
out["check"]["shift_invariance_max_abs_diff"] = float(np.max(np.abs(sig((a - b) @ wstar) - sig(((a @ wstar + 3.0) - (b @ wstar + 3.0))))))
# A
A = {}
for n in [25, 100, 400, 1600, 6400]:
    r = {"agree_noisy_labels": [], "agree_true_order": [], "cosine": [], "ceiling_noisy": []}
    for sd in range(SEEDS):
        rng = np.random.default_rng(1000 + sd); dx, win = pairs(n, wstar, rng); w = fit(dx, win)
        tx, twin = pairs(20000, wstar, rng)
        r["agree_noisy_labels"].append(float(np.mean((tx @ w > 0) == twin)))
        r["ceiling_noisy"].append(float(np.mean((tx @ wstar > 0) == twin)))
        r["agree_true_order"].append(float(np.mean((tx @ w > 0) == (tx @ wstar > 0)))); r["cosine"].append(cos(w, wstar))
    A[n] = {k: round(float(np.mean(v)), 3) for k, v in r.items()}
out["A"] = A
# B
B = {}
for n in [100, 6400]:
    B[n] = {}
    for beta in [0, 0.05, 0.1, 0.25, 0.5, 1, 2, 4, 8]:
        r = {"kl": [], "proxy": [], "true": []}
        for sd in range(SEEDS):
            rng = np.random.default_rng(2000 + sd); pool = rng.normal(size=(POOL, D))
            dx, win = pairs(n, wstar, rng); w = fit(dx, win)
            p = policy(pool @ w, beta); r["kl"].append(kl(p)); r["proxy"].append(float(p @ (pool @ w))); r["true"].append(float(p @ (pool @ wstar)))
        B[n][beta] = {k: round(float(np.mean(v)), 3) for k, v in r.items()}
        B[n][beta]["true_sd"] = round(float(np.std(r["true"])), 3)
    # reference: true-reward-optimal policy on the same pools
out["B"] = B
ref = []
for beta in [0, 0.05, 0.1, 0.25, 0.5, 1, 2, 4, 8]:
    t, k = [], []
    for sd in range(SEEDS):
        rng = np.random.default_rng(2000 + sd); pool = rng.normal(size=(POOL, D)); p = policy(pool @ wstar, beta); t.append(float(p @ (pool @ wstar))); k.append(kl(p))
    ref.append({"beta": beta, "kl": round(float(np.mean(k)), 3), "true": round(float(np.mean(t)), 3)})
out["B_true_reward_policy"] = ref
# C
C = {}
for share in [0, 0.1, 0.3, 0.5]:
    r = {"agree_A": [], "agree_B": [], "cos_A": [], "cos_B": [], "A_reward_at_beta1": [], "B_reward_at_beta1": [], "A_reward_pi0": [], "B_reward_pi0": []}
    for sd in range(SEEDS):
        rng = np.random.default_rng(3000 + sd); n = 6400; nb = int(round(share * n))
        dxa, wa = pairs(n - nb, wstar, rng); dxb, wb = pairs(nb, wB, rng) if nb else (np.zeros((0, D)), np.zeros(0, bool))
        w = fit(np.r_[dxa, dxb], np.r_[wa, wb])
        ta, tw = pairs(20000, wstar, rng); tb, tbw = pairs(20000, wB, rng)
        r["agree_A"].append(float(np.mean((ta @ w > 0) == tw))); r["agree_B"].append(float(np.mean((tb @ w > 0) == tbw)))
        r["cos_A"].append(cos(w, wstar)); r["cos_B"].append(cos(w, wB))
        pool = rng.normal(size=(POOL, D)); p = policy(pool @ w, 1.0)
        r["A_reward_at_beta1"].append(float(p @ (pool @ wstar))); r["B_reward_at_beta1"].append(float(p @ (pool @ wB)))
        r["A_reward_pi0"].append(float(np.mean(pool @ wstar))); r["B_reward_pi0"].append(float(np.mean(pool @ wB)))
    C[share] = {k: round(float(np.mean(v)), 3) for k, v in r.items()}
out["C"] = C
print(json.dumps(out, indent=1)); json.dump(out, open("rlhf_out.json", "w"), indent=1)
```

Output, means over 20 seeds. The script also printed three checks: the mean loss of the fitted weights on 6,400 comparisons was 0.3784 against 0.3787 for the true weights and 0.6931 (that is, log 2) for zero weights, the cosine between fitted and true weights was 0.9997, and adding a constant to both rewards changed the preference probabilities by at most 2e-17.

Experiment A, reward model quality. The ceiling for any scorer on the noisy labels is 0.828, the agreement of the true reward itself with fresh labels.

| Comparisons | Reward model agrees with true ordering | Reward model agrees with noisy labels | Cosine of learned and true weights |
|---|---|---|---|
| 25 | 0.824 | 0.756 | 0.842 |
| 100 | 0.908 | 0.804 | 0.954 |
| 400 | 0.957 | 0.822 | 0.991 |
| 1600 | 0.977 | 0.827 | 0.997 |
| 6400 | 0.990 | 0.828 | 0.999 |

Experiment B, policy optimized against the reward model. KL is measured from the reference policy in nats; the largest possible value for a 5,000-response pool is log 5000 = 8.517, reached by the argmax. Proxy reward is the reward model's score and true reward is the hidden reward, both averaged over the optimized policy's distribution.

| beta | KL, 100-comparison RM | Proxy reward | True reward | KL, 6,400-comparison RM | Proxy reward | True reward |
|---|---|---|---|---|---|---|
| 8 | 0.065 | 1.032 | 0.666 | 0.031 | 0.499 | 0.498 |
| 2 | 1.028 | 4.122 | 2.661 | 0.501 | 2.001 | 1.997 |
| 1 | 3.514 | 7.530 | 5.028 | 2.042 | 4.052 | 4.043 |
| 0.5 | 6.533 | 9.765 | 6.859 | 5.706 | 6.672 | 6.668 |
| 0.25 | 7.817 | 10.257 | 7.326 | 7.657 | 7.426 | 7.426 |
| 0 (argmax) | 8.517 | 10.351 | 7.435 | 8.517 | 7.558 | 7.558 |

Experiment C, two labeler groups. The reward model is trained on 6,400 comparisons; the policy is optimized at beta = 1. The reference policy has mean reward near 0 for both groups.

| Share of comparisons from group B | Agreement with group A labels | Agreement with group B labels | Group A reward after optimizing | Group B reward after optimizing |
|---|---|---|---|---|
| 0% | 0.827 | 0.501 | 3.96 | 0.01 |
| 10% | 0.824 | 0.532 | 2.90 | 0.35 |
| 30% | 0.788 | 0.608 | 1.84 | 0.79 |
| 50% | 0.708 | 0.703 | 1.31 | 1.27 |

![Three panels. Panel A: reward model accuracy against the true ordering rises from 0.82 with 25 comparisons to 0.99 with 6,400, while agreement with noisy labels approaches a ceiling of 0.828. Panel B: proxy reward and true reward against KL; the proxy for the 100-comparison reward model reaches 10.35 while its true reward reaches 7.44, and the 6,400-comparison reward model's proxy and true rewards coincide near 7.5. Panel C: with 0, 10, 30 and 50 percent of comparisons from group B, group A's reward after optimizing falls from 3.96 to 1.31 and group B's rises from 0.01 to 1.27.]({{ '/assets/pic/ai-safety-post-6-rlhf-demo.png' | relative_url }})

*Synthetic example. A: a reward model approaches the ceiling set by label noise. B: the proxy reward overstates the true reward when the reward model is small. C: a policy optimized against one reward model fitted to a mixture serves neither group fully.*

The demonstration supports four narrow points.

1. Noisy comparisons are enough to recover a reward. With 6,400 comparisons whose labels disagreed with the true ordering about 17 percent of the time, the fitted reward model matched the true ordering on 99 percent of held-out pairs, and its agreement with the noisy labels sat at the 0.828 ceiling. A reward model's accuracy against noisy labels cannot exceed that ceiling, which means a high reward model accuracy on human data in a real source, such as the accuracies in the 60s for Llama 2's own reward models, is consistent with labeler noise and says nothing alone about how well the reward model captures what the labelers meant.
2. A small reward model overstates how good its policy is. With 100 comparisons the proxy reward at the argmax was 10.35 against a true 7.44, a gap of about 2.9, while with 6,400 comparisons the two were the same to two decimals. In this linear toy the true reward still rose steadily with the optimization. Plotted against KL, the two policies' true reward curves nearly coincide. What the 100-comparison reward model got wrong was its own claim, not the ranking of the best responses, so this toy does not reproduce the Stiennon result that true preference can fall with optimization. That result depends on a reward model that is non-linear and wrong in the regions the policy reaches, which this construction rules out by making the reward model's function class equal to the truth.
3. The KL budget sets how much of the reward model's error the policy can reach. Beta, the KL penalty coefficient, trades reward for distance: at beta = 1 the 6,400-comparison reward model's policy had KL 2.04 and true reward 4.04, and at argmax KL 8.52 and 7.56. The toy shows the tradeoff and not a recommended setting, since a real beta depends on the reward model's scale and on the policy.
4. One reward model averages its raters. In experiment C the learned weights moved to the mixture: with 10 percent of comparisons from group B, group B's reward after optimizing rose from 0.01 to 0.35 and group A's fell from 3.96 to 2.90, and at a 50-50 mix the two groups received about the same, 1.31 and 1.27, each far below what group A received when the model was trained only on its own comparisons. The reward model treated the groups' disagreement as noise in a single function, which is the structure Casper and co-authors criticize, and the groups' difference is built into the construction by flipping two weights. The numbers illustrate the mechanism; they are not an estimate of how any real population differs.

Two limits apply to all four points. The reward function is linear and the reward model is correctly specified, so every misfit in the toy comes from sample size, label noise or mixing, and none from the model's capacity or an exploitable gap. And the policy is the exact optimum over a pool, so PPO's own optimization noise, instability and sampling are absent.

## What the sources support

This section is this article's reading.

1. **RLHF changes what is asked of the people.** Writing a good answer and choosing between two answers are different labor, and the second is cheaper and easier to repeat. Christiano and co-authors and Stiennon and co-authors present that as the reason to learn a reward model, and the reward-model scaling in Stiennon and co-authors suggests that both more data and larger models improve its accuracy against its own labelers.
2. **The reward is a model of the raters, not of the world.** The comparisons are filtered through the guidelines, the pool of raters and the responses shown. InstructGPT states that it aligns to its labelers' and researchers' preferences, and Casper and co-authors cite agreement rates of 63 to 77 percent across the sources. The toy's experiment C shows only that a single scalar function averages whatever disagreement it is given.
3. **The headline gains are real in the setups reported, and every one is vendor-scored or author-scored.** Preference rates against GPT-3, a hallucination rate and toxicity figures come from the authors' own labelers and prompts. The sources do not show that the same gains hold for other raters, other prompt distributions, or harms that the labelers did not look for; InstructGPT's own bias benchmarks did not improve.
4. **Safety and helpfulness compete inside one reward.** Anthropic measured the tension, and Llama 2 responded with two reward models and a rule for combining them. How such a rule trades the two is a design decision that the reward model does not make by itself.
5. **The KL penalty limits drift and does not prove the result is good.** It keeps the policy near a model the reward model has seen. Stiennon and co-authors' overoptimization test is the direct evidence that a reward model can stop tracking preferences under strong optimization, and article 7 takes up how that is studied.
6. **Human feedback is hardest to rely on where it is most needed.** Casper and co-authors list difficult-to-evaluate tasks among the fundamental problems and cite studies in which human evaluators missed errors in model-written summaries and code. A reward model trained on the judgments of people who cannot see the error cannot learn to penalize it, which is the problem that Part III of the series addresses under scalable oversight.

## Scope

This article read the following. Christiano and co-authors: the abstract, the method for fitting the reward function, and the experiments on novel behaviors and the human-time estimates. Stiennon and co-authors: the abstract, the method, the main results and length control, the over-optimization experiment and the reward-model scaling result, but not the appendices on labeler instructions. InstructGPT: the abstract, the introduction, the data, the reward model and RL method sections, the results summaries and the discussion of limitations and labelers, not the full appendix tables. Anthropic's helpful-and-harmless paper: the abstract, the contribution list and the section headings, not the full experiments. Llama 2: the preference data collection, reward modelling and RLHF optimization sections, including the reward model table and the PPO reward with its KL term; not the safety evaluations. Casper and co-authors: the abstract and the problem statements in the sections on feedback, the reward model and the policy, not the cited studies behind them. Reported numbers are as stated by the authors and were checked against the extracted text; no independent replication of any of these systems was consulted. The article does not claim one exists or does not exist. The toy is the script above, executed with NumPy 2.5.4 and scikit-learn 1.9.1 under Python 3.14.7 with fixed seeds, on fabricated data. The article does not cover direct preference optimization (article 8), AI-generated feedback (article 9) or how safety is measured (Part V).

Comparing answers is easier than writing them, and a reward model turns many comparisons into a score that a policy can climb. The score is a stand-in, and the harder the policy climbs it, the more the stand-in's errors matter. The next article, article 7, follows what happens when the reward model becomes the target: overoptimization, the distinction between a study's reference reward and the truth, and sycophancy.
