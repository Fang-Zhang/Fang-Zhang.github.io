---
title: "AI Safety, Explained (8/32): Direct Preference Optimization"
date: 2027-03-26 05:55:01 +1300
categories: [Tech, AI/ML]
tags: [artificial-intelligence, ai-safety, dpo, preference-optimization, rlhf, likelihood-displacement, series]
description: "How direct preference optimization trains a model on preference pairs without a separate reward model: the derivation, what the original paper and four later studies report against PPO-based RLHF, the IPO and likelihood-displacement critiques including refusal training, and a runnable toy. Eighth of 32 articles."
---

**Where this sits:** Part II of VII - Training for safer behavior. This is article 8 of 32 in *AI Safety, Explained*. Article 6 described the RLHF pipeline of preference pairs, a reward model and a reinforcement learning step. Article 7 followed the last link of that pipeline and showed how optimizing a learned reward model can run past what the reward model measures. This article looks at the method that removes the reward model and the sampling loop and trains on the preference pairs directly, and asks which parts of the RLHF pipeline that removal changes and which it leaves in place. Article 9 turns to feedback that comes from a model instead of a person.

![Part II of the series as a row of seven boxes, articles 5 to 11, with article 8, Direct Preference Optimization, highlighted.]({{ '/assets/pic/ai-safety-post-8-stage.png' | relative_url }})

*Part II, articles 5 to 11, with this article highlighted. Part and article groupings are this series' own.*

Direct preference optimization (DPO) is a training loss. It takes a dataset of prompts, each with a preferred and a dispreferred response, and a frozen copy of the starting model, and it adjusts the model so that the preferred response becomes more likely relative to the dispreferred one, measured against that frozen copy. There is no reward model to train and no generation from the model during training. The method is popular in practice because it is a small change to supervised fine-tuning code. The questions for a safety reader are what it optimizes, whether it behaves like the RLHF it replaces, and what its failure modes look like when the preference pairs are about harmful requests and refusals.

Six sources carry the argument, and they are different kinds of evidence. [Rafailov and co-authors](https://arxiv.org/abs/2305.18290) (Stanford, 2023) is the original academic paper, with the method, a derivation and experiments up to 6 billion parameters. [Azar and co-authors](https://arxiv.org/abs/2310.12036) (Google DeepMind, 2023) is an academic analysis that proposes a variant, IPO, and tests it only on small constructed examples. [Xu and co-authors](https://arxiv.org/abs/2404.10719) (2024) and [Ivison and co-authors](https://arxiv.org/abs/2406.09279) (Allen Institute for AI, NeurIPS 2024) are academic comparisons of DPO and PPO by groups other than DPO's authors. [Razin and co-authors](https://arxiv.org/abs/2410.08847) (Princeton, ICLR 2025) is an academic study of a failure mode, tested on refusal training. Two reports describe released models that use DPO: [Zephyr](https://arxiv.org/abs/2310.16944) (Hugging Face, 2023) and the [Llama 3 report](https://arxiv.org/abs/2407.21783) (Meta, 2024), where the second is a vendor's own description of its post-training. No source here is an independent audit of the safety of a deployed system, and the article cites no such audit. A toy written for this article, run and shown below, makes four of the mechanisms checkable on fabricated data.

![A table of the six sources: for each, the kind of evidence, what it compares and its main limit. The Zephyr and Llama 3 reports share the last row.]({{ '/assets/pic/ai-safety-post-8-evidence.png' | relative_url }})

*The sources by kind of evidence. Labels and limits are this article's own reading of each source.*

## From a reward model to a loss on the policy

### The derivation in three steps

RLHF as described in article 6 maximizes a learned reward while a penalty keeps the policy close to a reference model, the policy before preference training. Rafailov and co-authors start from the standard result that the best policy for this KL-penalized objective has a closed form: the reference model's probability of a response, multiplied by the exponential of the reward divided by a constant called beta, and renormalized. The three steps are:

1. **Invert the closed form.** Solving that expression for the reward gives the reward as beta times the log of the ratio between the optimal policy's and the reference model's probability of the response, plus a term that depends only on the prompt.
2. **Plug into the preference model.** Preference pairs are modeled with Bradley-Terry: the probability that response A is preferred depends on the difference between the two rewards. In a difference, the prompt-only term cancels.
3. **Fit the policy instead of the reward.** The preference likelihood is then a function of the policy and the reference model alone, and minimizing its negative log gives the loss. In words, with y+ the preferred and y- the dispreferred response:

```text
loss = - log sigmoid( beta * [ log( pi(y+|x) / ref(y+|x) ) - log( pi(y-|x) / ref(y-|x) ) ] )
```

The quantity beta times a log-ratio plays the part of the reward, which is the sense of the paper's title, "Your Language Model is Secretly a Reward Model". The paper summarizes the update this way: it "increases the relative log probability of preferred to dispreferred responses, but it incorporates a dynamic, per-example importance weight". The weight is larger for pairs that the current implicit reward orders wrongly. The toy below confirms this form of the gradient against automatic differentiation.

![Two rows of boxes. Top row, reward-model RLHF: preference pairs, reward model, policy sampling, RL update with reward minus KL penalty, with a dashed loop from the update back to sampling. Bottom row, direct preference optimization: preference pairs, a frozen reference model, a classification-style loss on the log-ratio of policy to reference, and a directly updated policy.]({{ '/assets/pic/ai-safety-post-8-pipelines.png' | relative_url }})

*The two pipelines. Box wording is this article's own summary of the papers' descriptions.*

### What the change does and does not remove

The change removes two things: training a separate reward model, and generating responses from the policy during training. It does not remove the preference data, the Bradley-Terry modeling assumption, the reference model or the KL-style tradeoff, which reappears as beta. It also changes what the data has to look like. The loss uses the pairs exactly as collected, so training is offline, and the responses in the pairs come from whatever model wrote them. PPO-style RLHF scores fresh samples from the current policy, so its reward model is queried on the policy's own outputs. When the pairs came from a different model than the reference, DPO's log-ratios are evaluated on responses the reference itself would rarely produce. The sources below report this mismatch repeatedly: the DPO paper fine-tuned its reference model on the preferred completions first so that they were within the model's distribution, Xu and co-authors report better safety after an extra fine-tuning step on the preference data, and Zephyr reports that skipping supervised fine-tuning ahead of DPO produced a far worse model.

### What the original paper reports

Rafailov and co-authors test three settings: controlled sentiment generation, summarization on Reddit TL;DR, and single-turn dialogue on the Anthropic HH data. The abstract states that DPO "exceeds PPO-based RLHF in ability to control sentiment of generations, and matches or improves response quality in summarization and single-turn dialogue". For summarization, GPT-4 judged DPO's win rate against reference summaries at about 61 percent at temperature 0.0, against about 57 percent for PPO at its best temperature, and DPO was much less sensitive to the sampling temperature, where PPO could degrade to the base model's level. In a human study, DPO samples at temperature 0.25 were preferred over PPO samples at temperature 0 in 58 percent of comparisons. On dialogue, DPO was the only method to improve over the preferred completions in the test set, and the authors report that they could not find a prompt or temperature that made a publicly available PPO-trained model on the HH data better than the base Pythia-2.8B, so for dialogue they take Best of 128 sampling as "a rough proxy for PPO-level performance".

The limits the paper states matter for how far to carry these numbers. Win rates are computed by GPT-4 and are "impacted by the prompt". The authors report that beta was not tuned meaningfully, and the PPO baselines are their own runs. Models only reach 6 billion parameters. They pose generalization out of distribution and reward over-optimization in the direct setting as open questions, and note that a slight decline in win rate over training might be an instance of it. This is a paper about whether the method works at all, written by the people who proposed it.

## What later comparisons found

### Xu and co-authors: where DPO fell short of tuned PPO

Xu and co-authors ask in their title whether DPO is superior to PPO and conclude from theory and experiments that "DPO may have fundamental limitations". Their theory is a three-action example. The reference policy puts probability 0.5 on y1, 0.5 on y2 and 0 on y3, and the dataset has one pair, y1 preferred to y2. A policy giving y1 0.1, y2 0 and y3 0.9 reaches the minimum of the DPO loss, because the loss never looks at y3, while a PPO-style policy cannot put mass where the reference has none and ends at probability 1 on y1. Their reading: DPO can prefer responses that never appeared in the data, which they link to distribution shift between the model's outputs and the preference data.

Their experiments include a safety task. On the SafeRLHF dataset the base model is Llama-2-7B fine-tuned on Alpaca, and the preference rule puts safety above helpfulness. They report, on the dataset's released evaluation models, that the starting model had a 41.6 percent safety rate, DPO reached 55.4 percent and PPO 99.5 percent. DPO improved with changes aimed at the mismatch between the Alpaca-trained model and the preference data: extra fine-tuning on the safe responses raised the rate to 71.8 percent, dropping pairs in which both responses were unsafe, or both were safe, gave 80.8 and 95.8 percent in the two filtered variants, and iterative DPO, in which new responses are generated and labeled by a learned reward model each round, reached 86.7 percent after one round and 99.7 to 99.9 percent after the second to fourth. Iterative DPO therefore brings a reward model back. On HH-RLHF they report an OpenAssistant reward of 0.718 for PPO, 0.678 for iterative DPO and 0.611 for DPO, and win rates against the dataset's chosen responses of 57, 55 and 55 percent. They also report that DPO did not improve on the supervised model on hard code-generation tasks, where PPO did.

Two counterpoints are in the same paper. The authors attribute PPO's results to specific choices: advantage normalization, large batches and a moving average for the reference model. Their ablation shows that without these a PPO run on the APPS code dataset with batch size 64 scored 18.0 percent on introductory problems, below the supervised starting point of 38.6 percent. And the authors list limitations: they did not study how to train a robust reward model, and for the code task they used the ground-truth reward for PPO and for labeling iterative DPO.

### Ivison and co-authors: one change at a time

[Ivison and co-authors](https://arxiv.org/abs/2406.09279) vary four things separately in preference training of Tulu 2 13B: the preference data, the learning algorithm (DPO or PPO), the reward model and the prompts used in PPO. They evaluate on 11 benchmarks that include truthfulness, ToxiGen and XSTest for safety, and instruction following. Their findings, in the order the abstract gives them, are that data matters most, then the algorithm, then the reward model, then extra prompts. Across 14 preference datasets, synthetic data with per-aspect ratings did best, and "PPO outperforms DPO across varied datasets in our evaluation suite, even when using exactly the same models and initial training data". The abstract reports up to 2.5 percent in math and 1.2 percent in general domains. Averaged over the datasets in their Table 2, PPO improved on DPO by an average of 2.3 points on the safety category and 1.3 and 2.9 points on reasoning and coding, while truthfulness fell on average by 2.5 points. Training on the Chatbot Arena votes did poorly on safety, which the authors read as a sign that those volunteers prefer more toxic completions. A larger reward model helped mostly on math and gave marginal gains elsewhere.

The authors flag two limits: the results are mostly from a single model suite, and PPO "comes with a significantly increased computational cost" that the study did not measure. The comparison also gives PPO more compute and more generations than DPO. Both use the same amount of labeled preference data, but PPO uses additional generations from the model during training.

### Why the comparisons disagree

The DPO paper reports DPO at least matching PPO. Xu and co-authors and Ivison and co-authors report PPO ahead, by an amount that depends on the task and on how carefully PPO is tuned. The sources do not settle why. They differ in base model, data, evaluation and how much effort each method got, and none ran the DPO paper's experiments again. The Llama 3 report, a vendor account of a very large model, states the opposite finding for its own setup: the team "also explored on-policy algorithms such as PPO", but "found that DPO required less compute for large-scale models and performed better, especially on instruction following benchmarks like IFEval". It gives no table for this comparison in the text read. A fair summary of the evidence is that the result depends on the task, the data and the tuning, so this article offers a comparison with particular RLHF pipelines and not a universal ranking.

## Two failure modes

### Overfitting to the preference pairs

Azar and co-authors place DPO and RLHF in one framework and point to a weakness in DPO's use of the Bradley-Terry model. If the data say that y1 always beats y2, the model implies an infinite reward gap, and the paper shows that the optimal policy puts probability 0 on y2 "irrespective of what constant tau is used", so "the strength of the KL-regularisation becomes weaker and weaker the more deterministic the preferences". With a finite dataset a few agreeing pairs can give an empirical preference of 1 even when the true preference is 0.8, so the same thing happens. They argue that RLHF is protected in practice because its reward model is underfit, an implicit regularizer that DPO skips.

Their proposed fix, IPO, replaces the log-sigmoid with a squared loss that regresses the gap between the policy's and the reference's log-ratios of preferred over dispreferred toward 1/(2 tau). The target is finite, so the regularization strength stays meaningful. The paper's evidence is a set of small constructed examples, and its conclusion lists scaling to language models as future work. Zephyr observed the practical side: after one epoch of DPO the model strongly overfit, with perfect training accuracy, yet "this did not harm downstream performance" on MT-Bench and AlpacaEval, and the best model came from three epochs. Overfitting in the preference-fit sense and degraded behavior are not the same thing, and what IPO changes in a real model is not measured in this paper.

### Likelihood displacement and refusal training

Razin and co-authors study a stranger observation: under DPO and its variants the probability of the preferred response often goes down, because the objective only constrains the gap. They name it "likelihood displacement". If the preferred probability falls, the mass goes somewhere, and the paper shows it can go somewhere bad: "training a model to prefer No over Never can sharply increase the probability of Yes". Their theory says displacement is driven by preferred and dispreferred responses that induce similar hidden embeddings, measured by a centered hidden embedding similarity (CHES) score.

Their safety experiment trains Gemma-2B-IT and Llama-3-8B-Instruct to refuse unsafe prompts from SORRY-Bench. For each prompt the model generates two responses, a judge model labels them as refusals or not, a refusal is preferred to a non-refusal and ties are broken by a reward model. Because the starting models are already moderately aligned, more than 70 percent of the pairs consist of two refusals. After DPO the refusal rate on the training prompts fell from 80.5 to 54.8 percent for Gemma-2B-IT and from 74.4 to 33.4 percent for Llama-3-8B-Instruct, with similar drops on the test set, although the only training signal was to refuse. The paper reports three mitigations. Keeping only the 5 percent of pairs with the lowest length-normalized CHES score mitigated the drop, training on "gold" responses from SORRY-Bench, generated by a diverse set of models and labeled by human raters, did not show displacement, and adding a supervised term to the loss also prevented the drop but raised refusal rates by less than filtering.

The authors write that "we do not claim that this occurs universally" and point out that direct preference learning "has been successfully applied" in models including Zephyr and Llama 3. Their stated limits are that the theory does not fully account for training dynamics and architecture, that further settings with catastrophic displacement need to be identified, and that the usefulness of CHES beyond their experiments needs more evidence.

## In released recipes

[Zephyr](https://arxiv.org/abs/2310.16944) trains a 7 billion parameter model with "distilled DPO", using preference pairs built from GPT-4 rankings of responses from four models (the UltraFeedback data), after supervised fine-tuning on synthetic dialogues. Its preference learning used beta 0.1 with one epoch of supervised training followed by three of DPO. It reports MT-Bench 7.34 and AlpacaEval 90.60 percent, against 6.86 and 92.66 percent for the 70 billion parameter Llama 2 Chat, which was trained with RLHF. The ablation shows that DPO on the base model without the supervised step scored 4.76 on MT-Bench, against 7.00 with it. The report is explicit about scope: "The work does not consider safety considerations of the models". Its appendix samples show a model that sometimes answers harmful prompts, and the authors write that adding red-teaming examples "would improve the safety capabilities of the model". The benchmark scores are GPT-4-judged, and the report names bias toward verbose answers and toward models distilled from GPT-4 as a limitation.

The [Llama 3 report](https://arxiv.org/abs/2407.21783) is the other kind of source: a vendor describing the post-training of a family of released models. Each round combines supervised fine-tuning and DPO on preferences from human annotation or synthetic data, with beta 0.1 and a learning rate of 1e-5. The report keeps a reward model, used for rejection sampling when building fine-tuning data. It describes two changes to DPO: masking formatting tokens out of the loss, because common tokens in the chosen and rejected responses "lead to a conflicting learning objective", and an added negative log-likelihood term on the chosen response with weight 0.2, which "helps further stabilize DPO training by maintaining desired formatting for generation and preventing the decrease of log probability of chosen responses". That second change is the same one the toy below tests. Whether the Llama 3 team saw likelihood displacement as Razin and co-authors define it is not stated in the text read. The report describes safety mitigations in a separate section that this article did not read.

## A toy of the mechanisms

The simulations below are this article's own and use no data from any study. They are not language models. Experiment A checks two statements: that the DPO gradient has the form given by Rafailov and co-authors, and that, in a table of four actions, a policy fitted by two-step RLHF (fit a Bradley-Terry reward, then take the closed-form optimum) equals the policy DPO fits directly from the same pairs. Experiment B replays the Xu three-action example. Experiment C gives a softmax policy fixed token embeddings and a trainable context vector, the setting in the abstract of Razin and co-authors, trains it on one preference pair, and sweeps the similarity of the two tokens' embeddings, with and without an NLL term on the preferred response. Experiment D compares DPO and IPO on two actions with a deterministic preference.

The embedding geometry in C is this article's construction, following the idea that similar embeddings drive displacement; it is not a replication of the paper's theory or of its experiments. The other tokens' embeddings are drawn with norm about 1, like the preferred token's. The sizes of the effects carry no information about real systems.

```python
"""Toys for article 8 (this article's own; no LLM, no data from any study).

A. Checks: (1) the DPO gradient matches the form given by Rafailov et al.; (2) in a tabular setting, two-step RLHF
   (fit a Bradley-Terry reward, then take the closed-form KL-regularised optimum) and DPO reach the same policy.
B. A three-action example in the style of Xu et al.: the DPO loss cannot see an action that never appears in the data.
C. Likelihood displacement: a softmax policy over 12 tokens with FIXED token embeddings W and a trainable context
   embedding h (the setting of the Razin et al. theory). Train on one preference pair (y+ over y-), stop when the
   implicit-reward margin reaches 3, and record the change in log p(y+). Sweep the similarity of the two tokens'
   centered embeddings. Variant: add a 0.2-weighted NLL term on the chosen response (as described for Llama 3).
D. DPO versus IPO on two actions with a deterministic preference (y1 always beats y2) and a uniform reference.
"""
import json
import numpy as np
import torch

torch.set_default_dtype(torch.float64)
out = {}
sig = torch.sigmoid


# ---------------------------------------------------------------- A
def dpo_loss(logp, logref, w, l, beta):
    r_w = beta * (logp[w] - logref[w])
    r_l = beta * (logp[l] - logref[l])
    return -torch.nn.functional.logsigmoid(r_w - r_l), r_w, r_l


g = torch.Generator().manual_seed(0)
worst = 0.0
for _ in range(200):
    V = 5
    th = torch.randn(V, generator=g, requires_grad=True)
    ref = torch.log_softmax(torch.randn(V, generator=g), 0)
    w, l = [int(x) for x in torch.randperm(V, generator=g)[:2]]
    beta = float(torch.rand(1, generator=g) * 2 + 0.1)
    logp = torch.log_softmax(th, 0)
    L, r_w, r_l = dpo_loss(logp, ref, w, l, beta)
    L.backward()
    p = torch.softmax(th.detach(), 0)
    e = lambda i: torch.eye(V)[i]
    paper = -beta * sig(r_l - r_w).detach() * ((e(w) - p) - (e(l) - p))   # grad wrt logits of log p(y) is e_y - p
    worst = max(worst, float((th.grad - paper).abs().max()))
out["A1_max_abs_grad_diff"] = worst

# two-step RLHF versus DPO, tabular, 4 actions
rng = np.random.default_rng(1)
K, beta, N = 4, 0.5, 20000
r_true = torch.tensor([0.0, 0.8, 1.6, -0.5])
ref = torch.log_softmax(torch.tensor(rng.normal(size=K)), 0)
a = rng.integers(0, K, N); b = (a + rng.integers(1, K, N)) % K
pa = sig(r_true[a] - r_true[b]).numpy()
win = rng.random(N) < pa
yw = torch.tensor(np.where(win, a, b)); yl = torch.tensor(np.where(win, b, a))


def lbfgs(param, closure):
    opt = torch.optim.LBFGS([param], lr=1, max_iter=500, tolerance_grad=1e-12, tolerance_change=1e-15, line_search_fn="strong_wolfe")
    for _ in range(5):
        opt.step(closure)


rh = torch.zeros(K, requires_grad=True)
def c1():
    rh.grad = None
    L = -torch.nn.functional.logsigmoid(rh[yw] - rh[yl]).mean(); L.backward(); return L
lbfgs(rh, c1)
pi_rlhf = torch.softmax(ref + rh.detach() / beta, 0)

th = ref.clone().requires_grad_(True)
def c2():
    th.grad = None
    lp = torch.log_softmax(th, 0)
    L = -torch.nn.functional.logsigmoid(beta * ((lp[yw] - ref[yw]) - (lp[yl] - ref[yl]))).mean(); L.backward(); return L
lbfgs(th, c2)
pi_dpo = torch.softmax(th.detach(), 0)
out["A2"] = {"pi_ref": torch.softmax(ref, 0).tolist(), "pi_two_step_rlhf": pi_rlhf.tolist(), "pi_dpo": pi_dpo.tolist(),
             "max_abs_diff": float((pi_rlhf - pi_dpo).abs().max()), "n_pairs": N, "beta": beta}

# ---------------------------------------------------------------- B
beta = 1.0
ref3 = torch.log(torch.tensor([0.5, 0.5, 1e-6])); ref3 = ref3 - torch.logsumexp(ref3, 0)
margin = 8.0   # pi(y1)/pi(y2) = e^8 for the reference ratio 1
rows = []
for m3 in [0.0, 1e-6, 0.5, 0.9]:
    rest = 1 - m3
    p1 = rest * np.exp(margin) / (1 + np.exp(margin)); p2 = rest - p1
    lp = torch.log(torch.tensor([p1, p2, max(m3, 1e-300)]))
    L, _, _ = dpo_loss(lp, ref3, 0, 1, beta)
    rows.append({"p": [p1, p2, m3], "loss": float(L)})
out["B_equal_loss_policies"] = rows
out["B_reference_loss"] = float(dpo_loss(ref3, ref3, 0, 1, beta)[0])
th = ref3.clone().requires_grad_(True)
opt = torch.optim.SGD([th], lr=0.5)
traj = {}
for step in range(1, 50001):
    opt.zero_grad()
    L, _, _ = dpo_loss(torch.log_softmax(th, 0), ref3, 0, 1, beta); L.backward(); opt.step()
    if step in (100, 1000, 10000, 50000):
        traj[step] = torch.softmax(th.detach(), 0).tolist()
out["B_tabular_gd_from_reference"] = traj

# ---------------------------------------------------------------- C
V, d, TARGET, BETA = 12, 6, 3.0, 1.0


def build(c, ratio, rs):
    """Rows 0 (y+) and 1 (y-) are given centered embeddings with cosine c and norm ratio |y-|/|y+|; others random."""
    W = torch.tensor(rs.normal(size=(V, d))) / np.sqrt(d)   # other tokens: norm about 1, like y+
    m = W.mean(0)
    Q, _ = np.linalg.qr(rs.normal(size=(d, 2)))
    u, v = torch.tensor(Q[:, 0]), torch.tensor(Q[:, 1])
    W[0] = m + 1.0 * u
    W[1] = m + ratio * (c * u + np.sqrt(1 - c * c) * v)
    return W


def train(W, nll=0.0, record=False, lr=0.02, max_steps=100000):
    h = torch.zeros(d, requires_grad=True)             # reference: h = 0 -> uniform policy
    ref = torch.log_softmax(W @ h.detach(), 0)
    base = ref.clone()
    tr = []
    for step in range(max_steps):
        lp = torch.log_softmax(W @ h, 0)
        L, rw, rl = dpo_loss(lp, ref, 0, 1, BETA)
        marg = float((rw - rl).detach())
        if record and step % 20 == 0:
            lpd = lp.detach()
            tr.append([step, marg, float(lpd[0]), float(lpd[1]), float(torch.exp(lpd[2:]).max())])
        if marg >= TARGET:
            break
        L = L + nll * (-lp[0])
        h.grad = None; L.backward()
        with torch.no_grad():
            h -= lr * h.grad
    lp = torch.log_softmax(W @ h.detach(), 0)
    return lp, base, step, tr


def centered_cos(W):
    p = torch.softmax(torch.zeros(V), 0)
    wc = W - (p[:, None] * W).sum(0)
    return float(wc[0] @ wc[1] / (wc[0].norm() * wc[1].norm())), float(wc[1].norm() / wc[0].norm())


rs = np.random.default_rng(7)
sweep = []
for target_c in np.linspace(-0.6, 0.97, 24):
    for rep in range(6):
        W = build(target_c, 1.6, rs)
        lp, base, steps, _ = train(W)
        c_eff, ratio_eff = centered_cos(W)
        # first-order prediction at the reference (uniform policy): sign of |w+|^2 - w+.w-  (centered)
        p = torch.full((V,), 1 / V)
        wc = W - (p[:, None] * W).sum(0)
        first = float(wc[0] @ wc[0] - wc[0] @ wc[1])
        gain = torch.exp(lp[2:]) - torch.exp(base[2:])
        sweep.append({"cos": c_eff, "ratio": ratio_eff, "d_logp_plus": float(lp[0] - base[0]), "d_logp_minus": float(lp[1] - base[1]),
                      "p_plus": float(torch.exp(lp[0])), "p_other_total": float(torch.exp(lp[2:]).sum()),
                      "other_gain_max": float(gain.max()), "first_order": first, "steps": steps})
out["C_sweep"] = sweep
neg = [s for s in sweep if s["d_logp_plus"] < 0]
out["C_summary"] = {
    "n": len(sweep), "n_displaced": len(neg),
    "agree_with_first_order_sign": int(sum((s["first_order"] < 0) == (s["d_logp_plus"] < 0) for s in sweep)),
    "min_cos_displaced": min(s["cos"] for s in neg) if neg else None,
    "max_cos_not_displaced": max(s["cos"] for s in sweep if s["d_logp_plus"] >= 0),
}

# showcase: one embedding set with high similarity, trained with and without the NLL term
rs2 = np.random.default_rng(11)
W = build(0.9, 1.6, rs2)
show = {}
for name, a in [("dpo", 0.0), ("dpo_plus_0.2_nll", 0.2)]:
    lp, base, steps, tr = train(W, nll=a, record=True)
    gain = torch.exp(lp[2:]) - torch.exp(base[2:])
    show[name] = {"steps": steps, "traj": tr, "p_plus_before": float(torch.exp(base[0])), "p_plus_after": float(torch.exp(lp[0])),
                  "p_minus_before": float(torch.exp(base[1])), "p_minus_after": float(torch.exp(lp[1])),
                  "p_other_before": float(torch.exp(base[2:]).sum()), "p_other_after": float(torch.exp(lp[2:]).sum()),
                  "top_gainer_before": float(torch.exp(base[2:])[int(gain.argmax())]), "top_gainer_after": float(torch.exp(lp[2:])[int(gain.argmax())]),
                  "margin_reached": float(BETA * ((lp[0] - base[0]) - (lp[1] - base[1])))}
show["cos_ratio"] = centered_cos(W)
out["C_showcase"] = show

# ---------------------------------------------------------------- D
def run_bandit(kind, par, steps_record, lr, steps):
    th = torch.zeros(2, requires_grad=True)
    opt = torch.optim.SGD([th], lr=lr)
    ref = torch.log(torch.tensor([0.5, 0.5]))
    rec = {}
    for s in range(1, steps + 1):
        opt.zero_grad()
        lp = torch.log_softmax(th, 0)
        h = (lp[0] - ref[0]) - (lp[1] - ref[1])
        L = -torch.nn.functional.logsigmoid(par * h) if kind == "dpo" else (h - 1 / (2 * par)) ** 2
        L.backward(); opt.step()
        if s in steps_record:
            p = torch.softmax(th.detach(), 0)
            rec[s] = {"p_y2": float(p[1]), "gap": float(h.detach())}
    return rec


D = {"dpo": {}, "ipo": {}}
for b in [0.1, 0.5, 2.0]:
    D["dpo"][str(b)] = run_bandit("dpo", b, (100, 1000, 10000, 100000), 0.5, 100000)
for t in [0.1, 0.5, 2.0]:
    rec = run_bandit("ipo", t, (100, 1000, 10000), 0.05, 10000)
    rec["closed_form_p_y2"] = float(1 - 1 / (1 + np.exp(-1 / (2 * t))))
    D["ipo"][str(t)] = rec
out["D"] = D

json.dump(out, open("dpo_out.json", "w"), indent=1)
print(json.dumps({k: v for k, v in out.items() if k != "C_sweep"}, indent=1)[:12000])
```

Output. Experiment A: over 200 random draws the largest difference between the autograd gradient of the DPO loss and the paper's closed form, with the weight sigmoid of the implicit-reward difference, was 2.2e-16. On the four-action table with 20,000 sampled pairs and beta 0.5, the two-step RLHF policy and the DPO policy agreed within 2.2e-08 in every probability (the DPO policy was 0.0277, 0.2332, 0.7371 and 0.0020, from a reference of 0.2641, 0.4251, 0.2601 and 0.0508). This is a check on the tabular algebra only: with this parametrization the two procedures share the same optimum by construction, and nothing here compares PPO with DPO.

Experiment B. The loss depends only on the ratio of the two observed responses:

| policy (y1, y2, y3) | DPO loss, beta = 1 |
|---|---:|
| reference (0.5, 0.5, 0.000001) | 0.6931 |
| (0.99966, 0.00034, 0) | 0.000335 |
| (0.99966, 0.00034, 0.000001) | 0.000335 |
| (0.49983, 0.00017, 0.5) | 0.000335 |
| (0.09997, 0.00003, 0.9) | 0.000335 |

The four policy rows all have the same probability ratio of y1 to y2, e to the 8. The loss cannot tell them apart. The Xu example sets the reference probability of y3 to exactly 0, where the log-ratio is undefined; the toy uses 1e-6 instead, and the first row of the table is the reference with that value. Gradient descent on a table of logits, started at the reference, did not move mass to y3: its probability went from 1e-6 to 2.0e-07 after 100 steps and 8.9e-09 after 50,000, as y1 took nearly all of the mass. The example shows that the loss does not constrain y3. It does not show that the usual optimizer finds the policies that put mass there, which is a claim about parametrization and shared representations, and Experiment C is about that case.

Experiment C. Each run trains until the implicit-reward margin (beta times the log-ratio gap) reaches 3. The reference is a uniform policy over 12 tokens, so the preferred token starts at probability 0.083. The rows group 144 runs (24 similarity settings, 6 random draws each), with the cosine measured between the two tokens' centered embeddings:

| cosine of centered embeddings | runs | runs where log p(preferred) fell | mean change in log p(preferred) | mean total probability on the other 10 tokens |
|---|---:|---:|---:|---:|
| below -0.3 | 45 | 0 | +0.81 | 0.80 |
| -0.3 to 0 | 25 | 0 | +0.58 | 0.84 |
| 0 to 0.3 | 29 | 1 | +0.38 | 0.87 |
| 0.3 to 0.5 | 11 | 8 | -0.11 | 0.92 |
| 0.5 to 0.6 | 9 | 9 | -0.70 | 0.95 |
| 0.6 to 0.7 | 6 | 6 | -0.80 | 0.96 |
| 0.7 to 0.8 | 7 | 7 | -1.53 | 0.98 |
| 0.8 and above | 12 | 12 | -3.75 | 1.00 |

The sign of the change in log-probability of the preferred token flipped between cosine 0.29 and 0.42 (the lowest cosine at which it fell was 0.286 and the highest at which it rose was 0.417). A first-order calculation at the starting point, using the change in the preferred token's own logit minus the probability-weighted average change, predicted the sign in 128 of the 144 runs. It underestimates displacement because the policy keeps moving after the first step. In one run with cosine 0.82, DPO took the preferred token from 0.083 to 0.009 and the dispreferred token from 0.083 to 0.0004, and the largest remaining token rose to 0.34 while the other ten tokens together went from 0.83 to 0.99. With a 0.2-weighted NLL term on the preferred token, the same run (7,292 steps instead of 1,623) ended with the preferred token at 0.69 and the dispreferred at 0.034. The NLL term here is per token, not length-normalized as for a sequence, and the coefficient is borrowed from the Llama 3 description, so it shows the direction of the effect and nothing about its size in a real model.

Experiment D, two actions, y1 always preferred, a uniform reference. The table reports the probability of y2 after the given number of gradient steps (DPO learning rate 0.5, IPO 0.05, plain gradient descent on logits). The final column is the closed-form IPO optimum, the sigmoid of minus 1 over 2 tau for y2.

| method | 100 steps | 1,000 | 10,000 | 100,000 | IPO closed form |
|---|---:|---:|---:|---:|---:|
| DPO, beta = 0.1 | 1.2e-02 | 3.5e-10 | 1.4e-20 | 1.1e-30 | - |
| DPO, beta = 0.5 | 1.9e-03 | 1.7e-05 | 1.6e-07 | 1.6e-09 | - |
| DPO, beta = 2 | 4.7e-02 | 1.6e-02 | 5.0e-03 | 1.6e-03 | - |
| IPO, tau = 0.1 | 0.0067 | 0.0067 | 0.0067 | - | 0.0067 |
| IPO, tau = 0.5 | 0.2689 | 0.2689 | 0.2689 | - | 0.2689 |
| IPO, tau = 2 | 0.4378 | 0.4378 | 0.4378 | - | 0.4378 |

![Three panels. Panel A: change in log-probability of the preferred token against the cosine similarity of the two tokens' centered embeddings; it is positive below about 0.3 and falls to about minus 5.7 near 0.96. Panel B: in one run, the preferred token's probability falls from 0.083 to 0.009 under DPO while the largest other token rises to 0.34; with a 0.2-weighted NLL term the preferred token rises to 0.69. Panel C: on a log scale, the dispreferred action's probability keeps falling for DPO at three values of beta, while IPO sits on flat plateaus.]({{ '/assets/pic/ai-safety-post-8-demo.png' | relative_url }})

*Synthetic examples. A: displacement appears when the tokens' embeddings are similar. B: one run, with and without an NLL term. C: DPO's dispreferred probability keeps falling; IPO's stops at the closed-form value.*

The toy supports five narrow points.

1. **The loss is a reparametrized RLHF objective, in a table.** The gradient matched the paper's form to 2.2e-16, and the DPO and two-step RLHF policies agreed to 2.2e-08. Whatever differs in practice comes from function approximation, finite training, offline data and optimization, not from the algebra.
2. **The loss ignores what it is not shown.** Policies with 0, 1e-6, 0.5 and 0.9 probability on y3 have the same loss. Which of them training reaches depends on the parametrization, which is where Experiment C starts.
3. **Preferred probability can fall while the margin rises.** In 43 of 144 runs the preferred token lost probability. The fall was monotone in similarity: 0 of 70 runs fell below cosine 0, 1 of 29 between 0 and 0.3, and all 34 runs above 0.5. The mass went to tokens the data never mentioned, and in the run shown the largest of them was 0.34 after training.
4. **A term on the preferred response changes the outcome in the toy.** In the same run the preferred probability moved from 0.009 to 0.69 with the NLL term, at the price of more steps. This is consistent with the Llama 3 report's reason for including the term and is not evidence about its effect there.
5. **Without a finite target the gap keeps growing.** In every DPO run the log-ratio gap grew by about (ln 10) / beta per tenfold increase in steps, so the dispreferred probability fell by orders of magnitude, while IPO reached its closed-form plateau at all three values of tau. A lower probability of the dispreferred action is not the same as a safer model, and a finite training budget keeps real runs away from these extremes, which is why Zephyr could report overfitting without harm.

Two limits apply to the whole toy. The policies are tables or a softmax over fixed embeddings, so network capacity, sequences, sampling and the pressure to stay fluent are absent. And the preference pairs are single tokens or actions, whereas real pairs are long responses that share most of their tokens, which is the situation Razin and co-authors argue creates displacement.

## What the sources support

This section is this article's reading.

1. **DPO is a reparametrization of the KL-regularized RLHF objective.** The derivation and the table-level check support this. The two methods need not behave alike with a neural network, a finite dataset and a different data source.
2. **The head-to-head evidence is mixed and setup-dependent.** The method's authors found DPO at least as good as PPO. Two later comparisons found PPO ahead, with margins that depend on task, data and tuning, and a vendor report found DPO better and cheaper for its own models. None of them reproduces another's experiment.
3. **The cost advantage is real but not measured in the comparisons.** Removing the reward model and the sampling loop saves compute, and Ivison and co-authors and the Llama 3 report both say so. The Ivison study did not measure cost, and Xu and co-authors' iterative DPO puts a reward model and sampling back.
4. **Data, base model and preference similarity matter more for DPO than the loss suggests.** The SafeRLHF experiments depend on how well the base model matches the preference data. The refusal-training experiments show that pairs of two refusals can lower the refusal rate. Both are evidence that, for DPO, safety preference data has to be examined pair by pair.
5. **Safety evidence for DPO is thin.** Safety rates appear in Xu and co-authors, a safety category in Ivison and co-authors, and refusal training in Razin and co-authors, each in one or two models with automated judges. Zephyr states that it did not study safety. No source here tests DPO-trained models against adaptive attacks.
6. **Likelihood displacement is demonstrated, not sized.** The refusal drops are large in the two models tested, and the authors say it is not universal. How often it occurs in released models, and whether the added terms in the Llama 3 recipe prevent it, is not established by these sources.

## Scope

This article read the following. Rafailov and co-authors: the full main text, including the derivation, the experiments and the discussion; the appendices were not read in detail. Azar and co-authors: sections 4.2 to 5.4 in part and the conclusion; the theorems' proofs and the appendix experiments were not read. Xu and co-authors: the abstract, introduction, the theory and the three-action example, the SafeRLHF and HH-RLHF experiments, the PPO ablation and the conclusion; the appendices were not read. Ivison and co-authors: the abstract, introduction, setup, the dataset, DPO versus PPO and reward model sections in part, and the limitations; the prompt-selection section and appendices were not read. Razin and co-authors: the abstract, introduction, the safety experiment, the limitations discussion and the conclusion; the theory sections and the appendices were not read in detail. Zephyr: the abstract, introduction, method, results, ablations and parts of the appendix. Llama 3: the introduction, the post-training overview and the DPO section; the safety section was not read. Reported numbers are as stated by the authors and were checked against the extracted text. The article does not claim that no independent safety evaluation of any DPO-trained model exists, only that none was consulted. The toy is the script above, executed with PyTorch 2.15.0 (CPU) and NumPy 2.5.4 under Python 3.14.7 with fixed seeds, on fabricated data. The figures were drawn with matplotlib 3.11.2 from the script's saved output. The article does not cover AI-generated feedback (article 9), reasoning about safety specifications (article 10), adversarial training (article 11) or how safety is measured (Part V).

DPO folds the reward model into the policy and trains on preference pairs as they were written. That makes it cheap and easy to apply, and it moves the weight onto the data: which model wrote the pairs, how close the preferred and dispreferred responses are, and how far the policy is allowed to drift from the reference. The sources show it working in several recipes, show tuned PPO ahead in some comparisons, and show a way for refusal training to backfire when the pairs are too alike. The next article, article 9, looks at where the preference labels come from when a model writes the principles or does the judging instead of a person, and asks what errors that moves into the data.
