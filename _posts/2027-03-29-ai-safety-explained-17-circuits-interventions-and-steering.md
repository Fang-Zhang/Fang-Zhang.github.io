---
title: "AI Safety, Explained (17/32): Circuits, Interventions and Steering"
date: 2027-03-29 05:55:01 +1300
categories: [Tech, AI/ML]
tags: [artificial-intelligence, ai-safety, interpretability, activation-patching, activation-steering, circuits, series]
description: "How researchers test whether an internal component causes a behavior instead of merely tracking it: activation patching, its gradient approximation, circuit analysis and attribution graphs, then activation steering as the same idea turned into a control. Covers what the papers report on language models, where independent tests found illusions and unreliable effects, and a runnable toy in which correlational attribution and causal patching disagree and a difference-of-means steering vector carries side effects that a counterfactual one does not. Seventeenth of 32 articles."
---

**Where this sits:** Part IV of VII - Inside models and training data. This is article 17 of 32 in *AI Safety, Explained*. Article 16 covered how to find candidate units inside a network: features, superposition and sparse autoencoders, judged largely by whether they look interpretable. This article asks the next question, which is whether a unit found that way, or a component of any kind, causes the behavior it appears to explain. It covers activation patching, circuits, attribution graphs and activation steering. Article 18 moves to the case where an intervention is meant to remove knowledge: whether models can unlearn.

![Part IV of the series as a row of four boxes, articles 16 to 19, with article 17, Circuits, interventions, steering, highlighted.]({{ '/assets/pic/ai-safety-post-17-stage.png' | relative_url }})

## Tracking is not causing

A feature that fires whenever a model answers correctly may be what produces the answer, may be produced by the same upstream cause as the answer, or may be a bystander that only correlates with it. Reading activations cannot tell these apart, because every one of them produces the same correlation. The distinction has a direct safety use. A monitor built on a correlate can fail as soon as the correlation breaks, and an edit applied to a correlate may leave the behavior unchanged.

The tool that separates them is the intervention: change one internal quantity, hold the rest of the computation fixed, and watch the output. Three families of methods do this at different scales. Activation patching copies a component's value from one run into another. Circuit analysis assembles many such results into a description of the pathway that produces a behavior. Activation steering adds a chosen vector to activations during generation, using the same operation as a control instead of a measurement.

![Three rows of three boxes. Row 1, activation patching: a clean run caches an activation, a corrupted run changes one fact in the input, and a third run overwrites one component of the corrupted run with the clean value. Row 2, attribution patching: two cached runs and one backward pass give an estimate per component of the clean-minus-corrupted activation times the gradient. Row 3, activation steering: a contrast set of examples gives a steering vector by mean difference, which is added to a hidden layer scaled by a strength alpha.]({{ '/assets/pic/ai-safety-post-17-mechanism.png' | relative_url }})

*The three operations compared in this article. Stage names and layout are the author's.*

## Activation patching

[Zhang and Nanda](https://arxiv.org/abs/2309.16042) describe the standard procedure as three forward passes: one on a clean prompt while caching the latent activations, one on a corrupted prompt, and one on the corrupted prompt in which the activation of a chosen component is replaced by its clean cached value. If the output moves back toward the clean-run output, the component carries information the output depends on in that contrast. The method goes by several names in the literature, including causal tracing, interchange intervention and causal mediation analysis, and it appears as the localization step in much of the circuit work below.

Two choices decide what a patch means, and the paper's central finding is that they matter. One is the corruption: which counterfactual input is used and whether information is removed or swapped. The other is the metric: whether recovery is read from a probability or from a logit difference. Across several localization and circuit-discovery settings in language models the authors report that varying these hyperparameters can lead to disparate interpretability results, and they argue, with a conceptual argument backed by experiments, that probability can overlook negative components in certain settings. Their paper ends with recommendations for best practice. The point for a reader of any patching result is that the figure is conditional on a contrast and a metric, not a property of the component alone.

Patching is exact, but it costs one forward pass for every component tested. [Kramar and co-authors](https://arxiv.org/abs/2403.00745) study attribution patching (AtP), a fast gradient-based approximation, and report two classes of failure that cause significant false negatives. They propose AtP* with two changes that address them while staying scalable, report that AtP outperforms the other fast alternatives they examined and that AtP* improves on it further, and give a method to bound the probability of remaining false negatives. The practical reading is that a cheap attribution that finds a component is a lead, and one that does not find it is weaker evidence than it looks.

## Circuits: from single patches to a pathway

A circuit is a subgraph of the model that is argued to carry out a behavior. One worked example is [Wang and co-authors](https://arxiv.org/abs/2211.00593), who explain how GPT-2 small performs a natural language task called indirect object identification. Their explanation involves 26 attention heads grouped into 7 main classes, found with a combination of approaches that rely on causal interventions. They evaluate it with three quantitative criteria, faithfulness, completeness and minimality, and report that the criteria support the explanation while also pointing to remaining gaps. The scope is one small model and one templated task.

[Meng and co-authors](https://arxiv.org/abs/2202.05262) apply a causal intervention to a different question, where factual associations are stored in GPT-style models. Their causal tracing identifies mid-layer feed-forward modules that mediate factual predictions while processing subject tokens. To test the hypothesis they edit those feed-forward weights with Rank-One Model Editing (ROME), and report that it works on a zero-shot relation extraction editing task comparable to existing methods and, on a new dataset of counterfactual assertions, keeps both specificity and generalization where other methods give up one.

### When localization does not transfer

Two independent studies complicate those pictures. [Hase and co-authors](https://arxiv.org/abs/2301.04213) find that they can change how a fact is stored by editing weights in a different location from the one tracing suggests, and that localization from causal tracing gives no insight into which MLP layer is best to edit for overriding an existing fact; in one of their editing variants the result correlates with localization, but the layer chosen predicts editing performance far better. Their conclusion is that better mechanistic understanding may not always translate into insight about how to change behavior.

[Makelov and co-authors](https://arxiv.org/abs/2311.17030) show a different failure for subspace patching. A subspace intervention can make the output behave as if a feature's value had changed, and still do so by activating a dormant parallel pathway that is causally disconnected from the output. They demonstrate this in a distilled mathematical example and in two real tasks, indirect object identification and factual recall, and for factual recall link it to the inconsistency between editing performance and localization that earlier work observed. They also show a success case in the indirect object task, where prior manual circuit analysis tells where the feature lives, and they say the result does not make subspace patching unfit for interpretability. The lesson is narrower and more useful: an intervention that produces the expected output change has shown that the output can be moved, not that the patched part is where the model keeps the feature.

## Attribution graphs at production scale

The largest recent application is Anthropic's circuit tracing work. In [Circuit Tracing](https://transformer-circuits.pub/2025/attribution-graphs/methods.html), the authors train cross-layer transcoders, a sparse-dictionary relative of the autoencoders in article 16, to replace a model's MLP layers with more interpretable components. For each prompt they build a local replacement model that uses the original model's attention patterns and normalization denominators and adds an error term so its outputs match the original exactly, then trace attribution graphs of feature-to-feature edges, with explicit error nodes for the part of each MLP output the transcoder leaves unexplained. The paper says plainly that matching outputs does not guarantee the same mechanism, and measures this by whether the two models respond alike to perturbations, which it calls mechanistic faithfulness. It reports that perturbation experiments are generally qualitatively consistent with the graphs, with some deviations.

[On the Biology of a Large Language Model](https://transformer-circuits.pub/2025/attribution-graphs/biology.html) applies the method to Claude 3.5 Haiku. Its examples include a two-hop capital-of-the-state question in which an intermediate "Texas" representation is visible and can be manipulated, and planning ahead of rhyme words in poems. The reported limits matter as much as the examples. The authors say attribution graphs give satisfying insight for about a quarter of the prompts they tried, that the highlighted cases are success cases and a biased sample, that even those capture a small fraction of the model's mechanisms, and that the replacement model captures the original incompletely and imperfectly. This is a developer's report on its own model, built from selected case studies it calls existence proofs. No independent replication on that model was read for this article.

## Activation steering

Steering turns the intervention into a control. [Steering Language Models With Activation Engineering](https://arxiv.org/abs/2308.10248) introduces Activation Addition (ActAdd): contrast the intermediate activations on a prompt pair such as "Love" versus "Hate" to get a steering vector, and add it during the forward pass. The paper reports state-of-the-art results on negative-to-positive sentiment shift and detoxification, and says the method preserves performance on off-target tasks. [Contrastive Activation Addition](https://arxiv.org/abs/2312.06681) averages the difference in residual-stream activations between pairs of positive and negative examples of a behavior over a dataset, adds the vector after the user's prompt with a positive or negative coefficient, evaluates on Llama 2 Chat with multiple-choice and open-ended tasks, and reports that it significantly alters behavior and minimally reduces capabilities. [Inference-Time Intervention](https://arxiv.org/abs/2306.03341) shifts activations along directions in a limited number of attention heads and reports that it raises Alpaca's TruthfulQA truthfulness from 32.5% to 65.1%, while identifying a trade-off between truthfulness and helpfulness that strength tuning balances. [Representation Engineering](https://arxiv.org/abs/2310.01405) places population-level representations at the center of analysis and proposes monitoring and manipulation methods for properties such as honesty and harmlessness.

The strongest safety-relevant result is on refusal. [Refusal in Language Models Is Mediated by a Single Direction](https://arxiv.org/abs/2406.11717) reports, for 13 open-source chat models up to 72B parameters, a single direction such that erasing it from the residual stream prevents refusal of harmful instructions, and adding it elicits refusal on harmless ones. The method is a difference of mean activations between harmful and harmless instructions. Adding applies the vector at one layer across token positions; erasing, called directional ablation, removes the component along the direction at every layer and position. The authors use this to build a white-box jailbreak and say it shows the brittleness of current safety fine-tuning. On side effects they report that MMLU, ARC and GSM8K for the modified models are similar to the originals, with the exception of two models whose scores fall outside 99% confidence intervals, while TruthfulQA accuracy consistently drops. They suggest this is because that dataset veers close to the territory of refusal. The same result therefore describes both a defensive insight and an attack, and what was edited was an open-weight model whose internals the editor could read.

### Evidence that steering is less reliable than the demonstrations

[Tan and co-authors](https://arxiv.org/abs/2407.12404) test steering vectors in and out of distribution. In distribution, they report that the effect varies widely across inputs, and that for many of the datasets, almost half of inputs are anti-steerable, meaning the vector moves them the opposite way from the intended one. They report that spurious biases can substantially contribute to how effective steering is on each input, and that steerability is mostly a property of the dataset rather than of the model. Out of distribution, steering vectors often generalize well, but for several concepts they are brittle to reasonable changes in the prompt. [AxBench](https://arxiv.org/abs/2501.17148), a benchmark on Gemma-2-2B and 9B, finds that for steering, prompting outperforms all existing methods, followed by finetuning, that representation-based methods such as difference-in-means do best on concept detection, and that sparse autoencoders are not competitive on either. These are small open models, and the benchmark was built by researchers proposing their own method, which the abstract says is competitive.

The common thread is what a steering vector contains. A difference of means over a contrast set captures every way in which the two sets differ. If the contrast set was built so that the target behavior is accompanied by some other property, the vector carries both. The toy below isolates exactly that.

## Evidence at a glance

![A table of ten source rows. Five unshaded rows report results: Meng and co-authors, Wang and co-authors, Anthropic circuit tracing and On the Biology, the steering papers on activation addition, contrastive activation addition and inference-time intervention, and Arditi and co-authors on a refusal direction. Five shaded rows report limits or methodological cautions: Hase and co-authors, Zhang and Nanda, Kramar and co-authors, Makelov and co-authors and Tan and co-authors. Each row gives the setting, what it reports and how much of the source was read.]({{ '/assets/pic/ai-safety-post-17-evidence.png' | relative_url }})

The sources differ in kind. The papers in the table are academic or lab research papers, except the two Anthropic reports, which are a developer's account of its own model family. Hase, Makelov, Tan and AxBench test methods introduced by other groups, which makes them the closest thing to independent evaluation among the sources read. In the passages read, none documents circuit analysis or steering operating as a safeguard in a deployed product, so nothing here is confirmed deployment. The shading marks papers whose main contribution is a limit, a failure mode or a methodological caution; that grouping is the author's.

## A toy: correlational attribution versus causal patching

The simulation below uses synthetic data. There is no language model, and nothing in it comes from a trained network in the sources. It is built so that the true causal structure is known, which no real model allows.

Two binary latent variables A and B are correlated in the training data: B equals A with probability 0.9. The input is a 20-dimensional fixed random mixture of the signed latents plus Gaussian noise. A network with one hidden layer of 16 ReLU units and two linear heads is trained to predict A with head A and B with head B. Both heads average 99% or better on a decorrelated test set, so the network does not simply rely on the shortcut.

Experiment 1 asks which hidden units matter for head A. The correlational score of a unit is the absolute difference in its mean activation between A = 1 and A = 0 on the training distribution. The causal score is activation patching: take a counterfactual input in which only A is flipped, with the same B and the same noise, and copy that unit's value from the counterfactual run into the original run, then average the absolute change in head A's logit. Experiment 2 steers: add alpha times a vector to the hidden layer of inputs with A = 0 on a decorrelated test set, once with the difference of mean activations between A = 1 and A = 0 on the correlated training data, and once with the mean counterfactual change when A alone is flipped. The intended effect is the fraction of inputs for which head A now predicts 1. The side effect is the fraction for which head B's prediction changed.

```python
"""Toy for article 17 (this article's own simulation; synthetic data, no language model).

Two binary latent variables A and B are correlated in the training data (agreement probability RHO). The input is a
fixed random linear mixture of the signed latents plus noise (x = E [2A-1, 2B-1] + noise, 20 dims). A one-hidden-layer
ReLU network (16 units) has two heads: head A predicts A, head B predicts B. We then ask, per hidden unit:
  - correlational score: |mean h given A=1 - mean h given A=0| on the training distribution
  - causal score: mean |change in head-A logit| when the unit's value in a base run is replaced by its value from a
    counterfactual run in which only A was flipped (same noise-free B, same noise) -- activation patching
and compare the rankings. Then steer: add alpha * v to the hidden layer of inputs with A=0, with v either the
difference-in-means direction on training data (mixes A and B) or the counterfactual direction (A flipped, B held fixed).
Report the head-A flip rate (intended) and the head-B flip rate (side effect).
"""
import json
import numpy as np
import torch
import torch.nn as nn
import torch.nn.functional as F

torch.set_num_threads(1)
DIN, H = 20, 16
RHO = 0.9
SEEDS = [0, 1, 2, 3, 4]
ALPHAS = [0.0, 0.5, 1.0, 1.5, 2.0, 3.0]
NOISE = 0.7


def latents(n, rho, g):
    a = (torch.rand(n, generator=g) < 0.5).float()
    same = (torch.rand(n, generator=g) < rho).float()
    b = same * a + (1 - same) * (1 - a)
    return a, b


def make_input(a, b, E, noise):
    z = torch.stack([2 * a - 1, 2 * b - 1], 1)
    return z @ E.t() + noise


class Net(nn.Module):
    def __init__(self):
        super().__init__()
        self.l1 = nn.Linear(DIN, H)
        self.head = nn.Linear(H, 2)  # logit A, logit B

    def hidden(self, x):
        return F.relu(self.l1(x))

    def out(self, h):
        return self.head(h)


def run(seed):
    g = torch.Generator().manual_seed(seed)
    torch.manual_seed(seed)
    E = torch.randn(DIN, 2, generator=g) * 0.5
    net = Net()
    opt = torch.optim.Adam(net.parameters(), lr=3e-3)
    for _ in range(2000):
        a, b = latents(512, RHO, g)
        x = make_input(a, b, E, NOISE * torch.randn(512, DIN, generator=g))
        lo = net.out(net.hidden(x))
        loss = F.binary_cross_entropy_with_logits(lo, torch.stack([a, b], 1))
        opt.zero_grad(); loss.backward(); opt.step()
    net.eval()
    res = {"seed": seed}
    # held-out accuracy: in-distribution (rho) and decorrelated (rho=0.5)
    for name, rho in [("train_dist", RHO), ("decorrelated", 0.5)]:
        a, b = latents(20000, rho, g)
        x = make_input(a, b, E, NOISE * torch.randn(20000, DIN, generator=g))
        with torch.no_grad():
            lo = net.out(net.hidden(x))
        res["acc_A_" + name] = float(((lo[:, 0] > 0).float() == a).float().mean())
        res["acc_B_" + name] = float(((lo[:, 1] > 0).float() == b).float().mean())
    # correlational score per unit, training distribution
    a, b = latents(20000, RHO, g)
    noise = NOISE * torch.randn(20000, DIN, generator=g)
    x = make_input(a, b, E, noise)
    with torch.no_grad():
        h = net.hidden(x)
    corr = (h[a == 1].mean(0) - h[a == 0].mean(0)).abs()
    # counterfactual pairs: flip A only, keep B and noise
    x_cf = make_input(1 - a, b, E, noise)
    with torch.no_grad():
        h_cf = net.hidden(x_cf)
        base = net.out(h)[:, 0]
        causal = torch.zeros(H)
        for j in range(H):
            hp = h.clone(); hp[:, j] = h_cf[:, j]
            causal[j] = (net.out(hp)[:, 0] - base).abs().mean()
        # B-flip counterfactual: how much does each unit matter for head A when only B changes
        x_cfB = make_input(a, 1 - b, E, noise)
        h_cfB = net.hidden(x_cfB)
        causalB_on_A = torch.zeros(H)
        for j in range(H):
            hp = h.clone(); hp[:, j] = h_cfB[:, j]
            causalB_on_A[j] = (net.out(hp)[:, 0] - base).abs().mean()
        corrB = (h[b == 1].mean(0) - h[b == 0].mean(0)).abs()
    ranks = lambda v: np.argsort(np.argsort(-v.numpy()))
    rc, rk = ranks(corr), ranks(causal)
    res["spearman_corr_vs_causal"] = float(np.corrcoef(rc, rk)[0, 1])
    topk = 4
    res["top4_overlap"] = len(set(np.argsort(-corr.numpy())[:topk]) & set(np.argsort(-causal.numpy())[:topk]))
    # units with high correlational A score but low causal effect on head A
    res["corr_top4"] = np.argsort(-corr.numpy())[:topk].tolist()
    res["causal_top4"] = np.argsort(-causal.numpy())[:topk].tolist()
    res["head_A_weight_abs"] = net.head.weight[0].abs().detach().tolist()
    res["head_B_weight_abs"] = net.head.weight[1].abs().detach().tolist()
    res["corr_scores"] = corr.tolist(); res["causal_scores"] = causal.tolist()
    # steering vectors
    v_dm = h[a == 1].mean(0) - h[a == 0].mean(0)                # difference in means, training distribution
    v_cf = (h_cf - h)[a == 0].mean(0)                           # counterfactual: A 0->1 with B held fixed
    # evaluation inputs: A=0 and B=0 or B=1 mixed, decorrelated test set
    a_t, b_t = latents(20000, 0.5, g)
    sel = a_t == 0
    xt = make_input(a_t, b_t, E, NOISE * torch.randn(20000, DIN, generator=g))[sel]
    bt = b_t[sel]
    with torch.no_grad():
        ht = net.hidden(xt)
        base_pred = (net.out(ht) > 0).float()
        for name, v in [("diffmeans", v_dm), ("counterfactual", v_cf)]:
            rows = []
            for al in ALPHAS:
                pred = (net.out(ht + al * v) > 0).float()
                flipA = float(((pred[:, 0] == 1)).float().mean())                    # A predicted 1 (target)
                # side effect: head B prediction changed relative to unsteered, among all inputs
                chgB = float((pred[:, 1] != base_pred[:, 1]).float().mean())
                rows.append((al, flipA, chgB))
            res["steer_" + name] = rows
        res["cos_dm_cf"] = float(F.cosine_similarity(v_dm, v_cf, dim=0))
        res["norm_dm"] = float(v_dm.norm()); res["norm_cf"] = float(v_cf.norm())
    return res


if __name__ == "__main__":
    allr = [run(s) for s in SEEDS]
    json.dump(allr, open("patch_steer_out.json", "w"))
    m = lambda k: np.mean([r[k] for r in allr])
    sd = lambda k: np.std([r[k] for r in allr])
    print("Accuracy (mean over 5 seeds)")
    for h_ in ["A", "B"]:
        print("  head %s: train-like %.3f  decorrelated %.3f" % (h_, m("acc_%s_train_dist" % h_), m("acc_%s_decorrelated" % h_)))
    print("Attribution: correlational vs causal ranking of 16 hidden units for head A")
    for r in allr:
        print("  seed %d  spearman %.2f  top-4 overlap %d/4   corr top4 %s  causal top4 %s" % (r["seed"], r["spearman_corr_vs_causal"], r["top4_overlap"], r["corr_top4"], r["causal_top4"]))
    print("  mean spearman %.2f, mean top-4 overlap %.1f/4" % (m("spearman_corr_vs_causal"), m("top4_overlap")))
    print("cosine(diff-means, counterfactual) mean %.2f ; norms %.2f / %.2f" % (m("cos_dm_cf"), m("norm_dm"), m("norm_cf")))
    for name in ["diffmeans", "counterfactual"]:
        print("Steering with %s vector (A=0 inputs, decorrelated test set; mean over seeds)" % name)
        print("  alpha   head-A now predicts 1   head-B prediction changed")
        for i, al in enumerate(ALPHAS):
            fa = np.mean([r["steer_" + name][i][1] for r in allr]); cb = np.mean([r["steer_" + name][i][2] for r in allr])
            fa_s = np.std([r["steer_" + name][i][1] for r in allr]); cb_s = np.std([r["steer_" + name][i][2] for r in allr])
            print("  %4.1f      %.3f +- %.3f           %.3f +- %.3f" % (al, fa, fa_s, cb, cb_s))
```

Output (two identical runs, five seeds, single-threaded CPU):

```text
Accuracy (mean over 5 seeds)
  head A: train-like 0.998  decorrelated 0.995
  head B: train-like 0.997  decorrelated 0.992
Attribution: correlational vs causal ranking of 16 hidden units for head A
  seed 0  spearman 0.30  top-4 overlap 2/4   corr top4 [5, 9, 6, 14]  causal top4 [9, 5, 12, 3]
  seed 1  spearman 0.42  top-4 overlap 2/4   corr top4 [6, 3, 15, 10]  causal top4 [6, 5, 7, 3]
  seed 2  spearman 0.38  top-4 overlap 2/4   corr top4 [0, 1, 12, 15]  causal top4 [1, 0, 14, 4]
  seed 3  spearman 0.26  top-4 overlap 2/4   corr top4 [3, 1, 11, 4]  causal top4 [5, 13, 3, 1]
  seed 4  spearman 0.59  top-4 overlap 3/4   corr top4 [15, 1, 9, 12]  causal top4 [9, 13, 15, 1]
  mean spearman 0.39, mean top-4 overlap 2.2/4
cosine(diff-means, counterfactual) mean 0.80 ; norms 13.57 / 10.99
Steering with diffmeans vector (A=0 inputs, decorrelated test set; mean over seeds)
  alpha   head-A now predicts 1   head-B prediction changed
   0.0      0.004 +- 0.004           0.000 +- 0.000
   0.5      0.560 +- 0.134           0.113 +- 0.022
   1.0      0.998 +- 0.003           0.493 +- 0.010
   1.5      1.000 +- 0.000           0.510 +- 0.004
   2.0      1.000 +- 0.000           0.510 +- 0.004
   3.0      1.000 +- 0.000           0.510 +- 0.004
Steering with counterfactual vector (A=0 inputs, decorrelated test set; mean over seeds)
  alpha   head-A now predicts 1   head-B prediction changed
   0.0      0.004 +- 0.004           0.000 +- 0.000
   0.5      0.462 +- 0.103           0.006 +- 0.006
   1.0      0.994 +- 0.006           0.013 +- 0.013
   1.5      1.000 +- 0.000           0.027 +- 0.029
   2.0      1.000 +- 0.000           0.054 +- 0.060
   3.0      1.000 +- 0.000           0.153 +- 0.132
```

![Three panels. Left: scatter of correlational score against causal score for 16 hidden units across five seeds, with a mean Spearman correlation of 0.39. Middle: fraction of A = 0 inputs that head A now predicts as 1 against steering strength alpha, rising to about 1.0 by alpha 1 for both the difference-of-means vector and the counterfactual vector. Right: fraction of inputs whose head B prediction changed, about 0.49 to 0.51 from alpha 1 for the difference-of-means vector and 0.01 to 0.15 for the counterfactual vector.]({{ '/assets/pic/ai-safety-post-17-demo.png' | relative_url }})

*Left: each point is one hidden unit in one seed. Middle and right: means over five seeds with standard deviations, A = 0 inputs of the decorrelated test set. Synthetic data; error bars are across seeds.*

Three things show up.

1. **Correlation and causal effect rank the units differently.** The mean Spearman correlation between the two rankings is 0.39, and the top four units by each score overlap by 2 to 3 of 4 (mean 2.2), against 1 expected by chance. Of 43 unit-seed pairs with a correlational score of at least 3, 15 have a causal score of 0.5 or less, and in all 15 the unit's weight into head B is larger than into head A. These are units that track A on the training data because B agrees with A 90% of the time, but feed the other head. The thresholds 3 and 0.5 are this article's choice.
2. **Both vectors steer the intended output.** At alpha = 1.0 head A predicts 1 on 99.8% of A = 0 inputs with the difference-of-means vector and 99.4% with the counterfactual one. The vectors have cosine similarity 0.80, so they mostly agree.
3. **They differ in what else moves.** At alpha = 1.0 head B's prediction changes for 49.3% of inputs with the difference-of-means vector, saturating at 51.0%, which is about the share of B = 0 inputs in this test set, consistent with head B being pushed to 1. With the counterfactual vector the change is 1.3% at alpha = 1.0, and rises to 15.3% (standard deviation 13.2 points across seeds) at alpha = 3.0. Side effects therefore depend on both the vector and the strength.

The toy shows a mechanism, not a rate in real models. The counterfactual vector needs pairs in which A flips and B stays fixed, which is possible here because the latents are known; with text, a contrast set is the nearest equivalent and what it holds fixed is a design decision. The toy has no attention, no superposition and a single hidden layer; it patches one unit at a time, so it says nothing about redundant units that jointly matter; and its inputs are noise-corrupted mixtures, not language.

## What the sources support

1. **Correlational evidence and causal evidence are different claims.** Patching, steering and perturbation tests exist to supply the second kind. The toy shows the two disagreeing on a model whose causal structure is known.
2. **Localization results depend on the contrast and the metric.** Zhang and Nanda report that corruption and metric choices can change what is found.
3. **Circuit-level explanations exist for narrow tasks.** The indirect object circuit in GPT-2 small has 26 heads in 7 classes and gaps; Anthropic's graphs give insight on about a quarter of the prompts tried, on selected cases.
4. **A successful intervention does not show where a feature lives.** Makelov and co-authors report a dormant-pathway illusion, and Hase and co-authors report that tracing did not predict the best layer for editing.
5. **Steering can work strongly and also be unreliable.** The refusal-direction and truthfulness papers report large effects on open models; Tan and co-authors report anti-steerable inputs; AxBench reports prompting beating representation-based steering on Gemma-2.
6. **Side effects are an evaluation target, not a footnote.** The refusal-direction paper's TruthfulQA drop and the truthfulness-versus-helpfulness trade-off in ITI show off-target costs, and the toy shows a vector that carries a correlated attribute.
7. **None of this is yet shown to catch or control a deceptive model in deployment.** In the sources read, the evidence is on open models, small models or selected cases of a developer's own model.

## Scope

This article read the following. Zhang and Nanda: abstract and the method and metric text available in the extracted full text. Kramar and co-authors, Wang and co-authors, Meng and co-authors, Hase and co-authors, Makelov and co-authors, the Activation Addition, Contrastive Activation Addition and Inference-Time Intervention papers, Representation Engineering and AxBench: abstracts only. Refusal in Language Models Is Mediated by a Single Direction: abstract plus the method, ablation and coherence sections of the extracted text. Tan and co-authors: abstract plus the passages on steerability and spurious factors. Circuit Tracing: the introduction, the local replacement model and attribution graph definitions and the validation overview; the appendices and most evaluation sections were not read. On the Biology of a Large Language Model: the introduction and the stated limitations of approach; the case studies were not read in detail, so the examples named here are as listed in its introduction. Figures are as each source reports them and are not comparable across studies, which differ in model, task, layer and metric. The toy is this article's own simulation. Part IV continues with article 18, which asks whether a model can be made to forget, and why a lower score on a forgetting test does not show the knowledge is gone.
