---
title: "AI Safety, Explained (16/32): Mechanistic Interpretability"
date: 2027-03-29 05:55:00 +1300
categories: [Tech, AI/ML]
tags: [artificial-intelligence, ai-safety, mechanistic-interpretability, sparse-autoencoders, superposition, series]
description: "Why single neurons are a poor unit of analysis, how superposition packs more features than dimensions, how sparse autoencoders try to pull them apart, what Anthropic reported on Claude 3 Sonnet, what other groups found when they tested the method, and a runnable toy showing that reconstruction quality does not tell which sparsity setting recovers the true features. Sixteenth of 32 articles."
---

**Where this sits:** Part IV of VII - Inside models and training data. This is article 16 of 32 in *AI Safety, Explained*. Parts I to III dealt with what to optimize and how to supervise: behavior seen from outside, through labels, comparisons, judges and debates. This article opens Part IV by looking inside. It asks what the internal activations of a network are made of, and whether a method can break them into parts a person can read. Article 17 turns from reading to testing: circuits, causal interventions and activation steering.

![Part IV of the series as a row of four boxes, articles 16 to 19, with article 16, Mechanistic interpretability, highlighted.]({{ '/assets/pic/ai-safety-post-16-stage.png' | relative_url }})

## The unit-of-analysis problem

Mechanistic interpretability tries to explain what a network computes by identifying its internal parts and how they interact. The first question is what the parts are. The obvious candidate is the neuron, and neurons mostly fail. Many respond to several unrelated things at once, which is called polysemanticity, so no short human-readable description fits them. [Toy Models of Superposition](https://arxiv.org/abs/2209.10652) (Elhage and co-authors) gives a candidate explanation: a network may represent more features than it has neurons, by assigning features to an overcomplete set of directions in activation space rather than to individual neurons. That arrangement is called superposition. The paper builds a small synthetic model in which polysemanticity can be fully understood as a result of storing extra sparse features in superposition, and reports a phase change between regimes and a link to the geometry of uniform polytopes.

The argument needs one condition: sparsity. If features are rarely active together, a model can store more of them than it has dimensions and tolerate occasional interference. If many are active at once, interference costs more and fewer are stored. The toy in this article reproduces that tradeoff at the start.

The practical consequence is that the units worth looking for are directions, not coordinates. If the model's activation vector is roughly a sum of feature directions scaled by how strongly each feature is present, then reading the model means recovering the directions. There are more of them than dimensions, so linear algebra alone cannot do it. A learned decomposition can.

## Sparse autoencoders

A sparse autoencoder (SAE) is that learned decomposition, and the setup used in [Scaling Monosemanticity](https://transformer-circuits.pub/2024/scaling-monosemanticity/) is representative. It is trained on activations collected from a model and has two layers. The encoder maps an activation vector to a much wider layer by a linear map followed by a ReLU; the units of that layer are the "features". The decoder reconstructs the activation as a linear combination of learned feature directions, which are its columns, weighted by the feature activations. The loss is reconstruction error plus an L1 penalty on the feature activations, scaled by a coefficient lambda. The penalty makes most features inactive on any given input, so each activation is explained by a small set of active directions.

![A diagram in two parts. Left: five feature directions drawn in a two-neuron plane, more directions than axes, so every neuron axis mixes several features. Right: the sparse autoencoder pipeline, with a model activation entering an encoder, a wide sparse feature layer, a decoder and a reconstruction, trained to minimize reconstruction error plus lambda times an L1 penalty.]({{ '/assets/pic/ai-safety-post-16-mechanism.png' | relative_url }})

Two properties of this method matter for everything below.

First, the objective is a proxy. Nothing in the loss mentions meaning. A dictionary is judged afterwards, by looking at what makes each feature fire and what it does downstream, and the quality of that judgement is the hard part of the field.

Second, lambda is a free choice that changes what comes out. Scaling Monosemanticity says the loss is a useful proxy "conditioned on a reasonable choice of the L1 coefficient", and lists the trade between reconstruction and sparsity as an open problem: "it isn't clear how we should trade off between the mean squared error and sparsity". The toy below shows how much depends on that choice.

Other designs change the sparsity mechanism. [Gao and co-authors](https://arxiv.org/abs/2406.04093) use k-sparse autoencoders, which fix the number of active latents directly, to simplify tuning and improve the reconstruction-sparsity frontier, and report modifications that leave few dead latents. L1 also systematically underestimates the size of non-zero activations, a problem the Scaling Monosemanticity authors call shrinkage and mention as a limitation.

## What was reported

The evidence runs from toy settings to a production-scale model, and the sources differ in who produced them. The papers by Elhage, Cunningham and Gao and co-authors are academic or lab research papers on the method; Scaling Monosemanticity is a developer's report on its own deployed model family, with no independent replication of the Sonnet results in anything read here. The last four rows of the table are evaluations by other groups, mostly of the method in general rather than of the Sonnet dictionaries.

![A table of ten source groups. Six report results for the method: Toy Models of Superposition, Towards Monosemanticity, Cunningham and co-authors, Gao and co-authors, Scaling Monosemanticity and Gemma Scope. Four, shaded, test its limits: Chanin and co-authors on feature absorption, Leask and co-authors on canonical units, Heap and co-authors on random transformers, and AxBench on steering. Each row gives the setting, what it reports and the limit or read depth.]({{ '/assets/pic/ai-safety-post-16-evidence.png' | relative_url }})

### Small models and open methods

[Towards Monosemanticity](https://transformer-circuits.pub/2023/monosemantic-features) applied a sparse autoencoder to the 512 MLP neurons of a one-layer transformer and reports interpretable features extracted from them. Features appeared to split into families as the dictionary widened from 512 to over 131,000 latents (256 times the neuron count). The paper presents this as a detailed demonstration on a very small model, not as a result about large ones.

[Cunningham and co-authors](https://arxiv.org/abs/2309.08600) trained sparse autoencoders on the internal activations of a language model and report features that are more interpretable and monosemantic than directions found by alternative approaches, where interpretability is measured by automated methods. They also report that the learned features localize the causes of counterfactual behavior on the indirect object identification task to a finer degree than previous decompositions. The abstract concludes that resolving superposition in language models is possible with a scalable, unsupervised method; the interpretability claim rests on an automated score, not on human judgement.

[Gao and co-authors](https://arxiv.org/abs/2406.04093) study scaling. They report clean scaling laws in autoencoder size and sparsity, new metrics based on recovery of hypothesized features, explainability of activation patterns and sparsity of downstream effects, all of which generally improve with autoencoder size, and a 16 million latent autoencoder trained on GPT-4 activations for 40 billion tokens. Training code and autoencoders for open-source models were released.

[Gemma Scope](https://arxiv.org/abs/2408.05147) is a different kind of contribution: an open suite of JumpReLU sparse autoencoders on all layers and sub-layers of Gemma 2 2B and 9B and selected layers of Gemma 2 27B, released so that research outside industry can use them. It reports standard quality metrics, not a safety result.

### Claude 3 Sonnet

Scaling Monosemanticity is the largest reported application. It trains SAEs with 1 million, 4 million and 34 million features on the residual stream halfway through Claude 3 Sonnet. For all three, fewer than 300 features were active on average per token and the reconstruction explained at least 65% of the variance of the model activations. Dead features, those inactive over 10 million sampled tokens, were roughly 2% of the 1M dictionary and 35% of the 4M one; the 34M dictionary had about 12 million alive features. The report is open about the gap between the objective and what is wanted: there is no gold-standard way to assess a dictionary.

Three kinds of evidence are given that the features mean something.

**Feature versus neuron.** For a random subset of features in the 1M SAE, the authors correlated activations with every neuron in preceding layers. For 82% of features the most-correlated neuron had a correlation of 0.3 or smaller. On an automated interpretability comparison of 100 random features against 100 random neurons, using Claude 3 Opus to explain and score, the features came out more interpretable, and an automated specificity rubric scored random features as significantly more specific than neurons.

**Specificity.** Features are often described by their top activating examples. The paper scored about 1000 activating examples per feature with Claude 3 Opus against a rubric. Specificity is high for strong activations and falls as activation weakens. The features shown in this section were chosen for straightforward interpretations, and the authors say that quantifying how reliably a feature fires on text matching its interpretation (sensitivity) is harder, so a rigorous measure is not given.

**Causal steering.** To test whether an interpretation matches how the model uses a feature, the authors clamp a feature to an artificially high or low value during the forward pass. Clamping a Golden Gate Bridge feature to 10 times its maximum activation made the model begin to self-identify as the bridge. Clamping a transit-infrastructure feature to 5 times made it mention a bridge when it otherwise would not. The paper reports similar effects for sycophantic praise, a secrecy feature that led the model to plan to lie while "thinking out loud" on a scratchpad, and a scam-email feature that could make the model write a scam email despite its harmlessness training. These are demonstrations on chosen prompts, and the authors say the aim was to establish that features have the expected causal effect, not to benchmark steering.

The safety-relevant case study is narrow. A prompt asking the model to "forget" a word reliably produced a claim to comply, which the transformer architecture cannot actually do. A feature for internal conflicts and dilemmas was active before the final response; clamping it to twice its maximum made the model reveal the word and explain it cannot forget, and clamping an openness-and-honesty feature also elicited an accurate response. This is one prompt with one fix, reported as a case study of a possible use. The paper also warns that features for AI posing risk or for consciousness being active does not imply malicious goals or a self-aware model, and draws a line between knowing about lying, being capable of lying and actually lying in the real world.

On limits, the authors state them plainly. The loss is a proxy and the right trade-off is unclear. They do not believe they found "anywhere near all the features", think they are quite likely "orders of magnitude short", and say that getting all of them in all layers would take much more compute than training the model. Cross-layer superposition and shrinkage are listed as further problems. In its comparison with linear probes and other steering methods, the report argues that dictionary learning complements them, amortizes the cost of finding directions and can surface unanticipated features.

### Tests by other groups

Four studies, read at abstract level, test the method under conditions its developers did not choose.

[Chanin and co-authors](https://arxiv.org/abs/2409.14507) show that when underlying features form a hierarchy, optimizing for sparsity can cause feature absorption: a seemingly monosemantic feature fails to fire where it should, because a child feature absorbs it. They validate on hundreds of LLM SAEs and find that changing SAE size or sparsity does not solve the problem.

[Leask and co-authors](https://arxiv.org/abs/2502.04878) cast doubt on the idea that SAEs find a canonical set of atomic features. Stitching shows smaller SAEs are incomplete, since latents from a larger SAE can add information; meta-SAEs show latents often decompose further, for example an "Einstein" latent into "scientist", "Germany" and "famous person". They suggest SAEs may still be useful tools.

[Heap and co-authors](https://arxiv.org/abs/2501.17727) test whether common SAE quality metrics and automatic explanation pipelines can tell trained transformers from randomly initialized ones. Across Pythia sizes and several randomization schemes, they find that in many settings SAEs on random transformers have similar auto-interpretability scores and reconstruction metrics. Their conclusion is that these aggregate metrics are useful but insufficient proxies, and they recommend routine randomized baselines. This bears directly on the Cunningham and Scaling Monosemanticity evidence, which relies partly on automated scores. It does not show those features are meaningless; it shows the score alone does not establish that they are not.

[AxBench](https://arxiv.org/abs/2501.17148) compares steering and concept-detection methods on Gemma-2-2B and 9B. For steering, prompting beat all existing methods, followed by finetuning; for concept detection, difference-in-means did best; and SAEs were not competitive on either. The tasks name the target concept in advance, whereas an SAE is unsupervised, and the models are smaller open ones, not Sonnet.

## A toy of superposition and sparse autoencoders

The following simulation uses synthetic data. There is no language model, and nothing here comes from any trained network in the sources. It reproduces, at a size that runs in minutes on a CPU, the setting of Toy Models of Superposition and then applies a sparse autoencoder to it, so that the true features are known and recovery can be measured, which no real model allows.

Stage 1 builds the ground truth. There are 20 independent features, each active with probability p and, when active, uniform on 0 to 1. A tiny model squeezes them through d = 5 hidden dimensions and reconstructs them with a ReLU: x_hat = ReLU(W^T W x + b), trained on mean squared error. A feature counts as represented if its column of W has norm above 0.5. The directions of the represented columns are the true features. Stage 2 trains an SAE on the hidden vectors h = Wx. It has 40 latents, a unit-norm decoder, a ReLU encoder and loss MSE plus lambda times the L1 of the latent activations. A true feature counts as recovered if some decoder column has cosine similarity above 0.9 with it. Two baselines use the same metric: the five neuron axes, and 40 random unit directions.

The code and its output follow. All numbers are means over seeds 0 to 4.

```python
"""Toy for article 16 (this article's own simulation; synthetic data, no language model).

Stage 1, superposition: n=20 independent features, each active with probability p (value ~ U[0,1]), are squeezed through
d=5 hidden dimensions: x_hat = ReLU(W^T W x + b), trained with MSE (the Toy Models of Superposition setup, small scale).
A feature counts as represented when the norm of its column of W exceeds 0.5.

Stage 2, sparse autoencoder: take the hidden vectors h = W x (d=5) and train a ReLU sparse autoencoder with F=40 latents,
unit-norm decoder columns and loss MSE + lam * mean L1(latents). Recovery: a represented feature counts as recovered if some
decoder column has cosine > 0.9 with its direction (column of W). Baselines on the same metric: the 5 neuron axes, and 40
random unit directions. Five seeds (0-4) change data, toy model and SAE init.
"""
import json, sys
import numpy as np
import torch
import torch.nn as nn
import torch.nn.functional as F

torch.set_num_threads(1)
N, D, FSAE = 20, 5, 40
PS = [0.5, 0.2, 0.1, 0.05, 0.02]
LAMS = [0.01, 0.1, 0.3, 1.0, 3.0]
SEEDS = [0, 1, 2, 3, 4]
THR = 0.9


def sample(p, n, g):
    act = (torch.rand(n, N, generator=g) < p).float()
    return act * torch.rand(n, N, generator=g)


def train_toy(p, seed, steps=4000):
    g = torch.Generator().manual_seed(seed)
    torch.manual_seed(seed)
    W = nn.Parameter(torch.randn(D, N, generator=g) * 0.3)
    b = nn.Parameter(torch.zeros(N))
    opt = torch.optim.Adam([W, b], lr=1e-2)
    for _ in range(steps):
        x = sample(p, 1024, g)
        xh = F.relu((x @ W.t()) @ W + b)
        loss = ((xh - x) ** 2).mean()
        opt.zero_grad(); loss.backward(); opt.step()
    return W.detach(), b.detach(), float(loss.detach())


def train_sae(h, lam, seed, steps=3000):
    torch.manual_seed(seed + 100)
    enc = nn.Linear(D, FSAE)
    dec = nn.Parameter(F.normalize(torch.randn(FSAE, D), dim=1))
    bd = nn.Parameter(torch.zeros(D))
    opt = torch.optim.Adam(list(enc.parameters()) + [dec, bd], lr=3e-3)
    g = torch.Generator().manual_seed(seed + 200)
    n = len(h)
    for _ in range(steps):
        idx = torch.randint(0, n, (1024,), generator=g)
        hb = h[idx]
        z = F.relu(enc(hb))
        dn = F.normalize(dec, dim=1)
        rec = z @ dn + bd
        loss = ((rec - hb) ** 2).sum(1).mean() + lam * z.abs().sum(1).mean()
        opt.zero_grad(); loss.backward(); opt.step()
    with torch.no_grad():
        dn = F.normalize(dec, dim=1)
        z = F.relu(enc(h)); rec = z @ dn + bd
        r2 = 1 - ((rec - h) ** 2).sum() / ((h - h.mean(0)) ** 2).sum()
        l0 = (z > 1e-6).float().sum(1).mean()
    return dn.detach(), float(r2), float(l0)


def recovered(dirs, cand):
    """dirs: k x D true directions, cand: m x D candidate unit vectors. fraction with max |cos| > THR (sign: feature values are >=0)."""
    d = F.normalize(dirs, dim=1)
    cos = d @ cand.t()
    return float((cos.max(1).values > THR).float().mean()), float(cos.max(1).values.mean())


if __name__ == "__main__":
    out = {}
    print("Stage 1 + baselines (mean over 5 seeds)")
    print("  p_active  represented(of 20)  neuron-axes  random40")
    for p in PS:
        rows = []
        for s in SEEDS:
            W, b, loss = train_toy(p, s)
            norms = W.norm(dim=0)
            rep = (norms > 0.5)
            dirs = W.t()[rep]
            g = torch.Generator().manual_seed(s + 300)
            rand = F.normalize(torch.randn(FSAE, D, generator=g), dim=1)
            fr_n = recovered(dirs, torch.eye(D))[0] if len(dirs) else float('nan')
            fr_r = recovered(dirs, rand)[0] if len(dirs) else float('nan')
            rows.append((int(rep.sum()), fr_n, fr_r, loss))
        a = np.array(rows, dtype=float)
        out[str(p)] = {"toy": a.tolist()}
        print("  %7.2f  %6.1f +- %.1f        %5.2f        %5.2f" % (p, a[:, 0].mean(), a[:, 0].std(), np.nanmean(a[:, 1]), np.nanmean(a[:, 2])))
        sys.stdout.flush()
    print("Stage 2: SAE recovery of represented features (cos > %.1f), mean over 5 seeds" % THR)
    print("  p_active    lam    recovered   mean-max-cos   R2     L0   true-L0")
    toys = {(p, s): train_toy(p, s) for p in PS for s in SEEDS}
    for p in PS:
        for lam in LAMS:
            rr = []
            for s in SEEDS:
                W, b, _ = toys[(p, s)]
                rep = W.norm(dim=0) > 0.5
                dirs = W.t()[rep]
                g = torch.Generator().manual_seed(s + 1000)
                x = sample(p, 50000, g)
                h = x @ W.t()
                dn, r2, l0 = train_sae(h, lam, s)
                fr, mc = recovered(dirs, dn) if len(dirs) else (float('nan'), float('nan'))
                rr.append((fr, mc, r2, l0, float((x > 0).float().sum(1).mean())))
            a = np.array(rr, dtype=float)
            out[str(p)][str(lam)] = a.tolist()
            print("  %7.2f  %6.3f    %5.2f       %5.2f      %5.3f  %5.2f  %5.2f" % (p, lam, np.nanmean(a[:, 0]), np.nanmean(a[:, 1]), a[:, 2].mean(), a[:, 3].mean(), a[:, 4].mean()))
            sys.stdout.flush()
    json.dump(out, open("sae_out.json", "w"))
```

Output of two identical runs (five seeds, mean over seeds, single-threaded CPU):

```text
Stage 1 + baselines (mean over 5 seeds)
  p_active  represented(of 20)  neuron-axes  random40
     0.50    10.0 +- 0.0         0.04         0.26
     0.20    15.0 +- 0.6         0.05         0.31
     0.10    17.8 +- 1.5         0.03         0.24
     0.05    20.0 +- 0.0         0.05         0.23
     0.02    20.0 +- 0.0         0.06         0.29
Stage 2: SAE recovery of represented features (cos > 0.9), mean over 5 seeds
  p_active    lam    recovered   mean-max-cos   R2     L0   true-L0
     0.50   0.010     0.18        0.82      1.000  12.49   9.99
     0.50   0.100     1.00        1.00      0.989   7.04   9.99
     0.50   0.300     0.90        0.96      0.909   6.27   9.99
     0.50   1.000     0.14        0.84      0.498   2.49   9.99
     0.50   3.000     0.30        0.84      -0.000   0.00   9.99
     0.20   0.010     0.31        0.85      1.000  12.21   3.99
     0.20   0.100     0.70        0.92      0.985   8.23   3.99
     0.20   0.300     1.00        0.99      0.892   5.64   3.99
     0.20   1.000     1.00        1.00      0.524   1.89   3.99
     0.20   3.000     0.26        0.83      0.000   0.00   3.99
     0.10   0.010     0.28        0.85      1.000  10.71   2.00
     0.10   0.100     0.35        0.86      0.982   6.60   2.00
     0.10   0.300     0.92        0.97      0.871   3.85   2.00
     0.10   1.000     0.99        1.00      0.527   1.11   2.00
     0.10   3.000     0.24        0.83      0.000   0.00   2.00
     0.05   0.010     0.19        0.83      1.000   7.39   1.00
     0.05   0.100     0.28        0.84      0.982   4.39   1.00
     0.05   0.300     0.91        0.97      0.859   2.73   1.00
     0.05   1.000     0.97        0.99      0.518   0.76   1.00
     0.05   3.000     0.21        0.83      0.000   0.00   1.00
     0.02   0.010     0.19        0.83      0.999   3.77   0.40
     0.02   0.100     0.28        0.84      0.981   2.08   0.40
     0.02   0.300     0.88        0.97      0.853   0.95   0.40
     0.02   1.000     0.97        0.99      0.530   0.33   0.40
     0.02   3.000     0.27        0.84      0.000   0.00   0.40
```

![Three panels. Left: the number of the 20 features stored with column norm above 0.5 rises from 10 at p = 0.5 to 15 at 0.2, about 17.8 at 0.1 and 20 at 0.05 and 0.02, against 5 hidden dimensions. Middle: the fraction of features the sparse autoencoder recovers against the L1 coefficient, for five values of p, low at lambda 0.01, high at 0.3 and 1.0 for sparse features, and back to the random-direction level of 0.23 to 0.31 at lambda 3. Right: reconstruction R squared against lambda, about 1.0 at 0.01 and falling to 0 at 3.]({{ '/assets/pic/ai-safety-post-16-demo.png' | relative_url }})

*Left: features stored by the tiny model against feature probability p, with five-seed standard deviations. Middle: fraction of features recovered by the SAE against lambda; the grey band is the 0.23 to 0.31 recovered by 40 random directions. Right: SAE reconstruction R squared. Synthetic data; independent features of equal importance.*

Four things show up in the output.

1. **Superposition appears when features are sparse.** With 5 hidden dimensions the tiny model stores 10 of the 20 features at p = 0.5 and all 20 at p = 0.05 and 0.02. The neuron axes recover 3% to 6% of the features, so no neuron is a feature, and the represented directions are not the neuron axes.
2. **Best reconstruction is the worst dictionary.** At lambda = 0.01 reconstruction R squared is 0.999 or 1.000 in every row and the SAE recovers only 18% to 31% of the features, the level of 40 random directions (23% to 31%). Its L0, the mean number of active latents, is 3.77 to 12.49 against a true 0.40 to 9.99 active features, so it spends many latents on small corrections instead of one per feature.
3. **The best lambda depends on the data, and it costs reconstruction.** At p = 0.5 recovery peaks at lambda = 0.1 (1.00) and falls to 0.90 at 0.3 and 0.14 at 1.0. For p of 0.2 or lower it is 0.88 to 1.00 at 0.3 and 0.97 to 1.00 at 1.0, where reconstruction R squared is only about 0.52 to 0.53. The settings that recover the features reconstruct worse than the settings that do not.
4. **Too much sparsity removes the dictionary.** At lambda = 3 every latent is dead, L0 is 0.00 and R squared is 0 in all rows.

The toy can say which setting was right because it knows the true features. For sparse data the L0 at lambda = 1.0 (0.33 against 0.40 true at p = 0.02, 0.76 against 1.00 at p = 0.05) is close to the true number of active features, but that comparison needs the ground truth a real model does not provide, which is the "inability to evaluate" problem in Scaling Monosemanticity. The toy does not test hierarchies, correlated features, features of unequal importance, deep networks, or whether any feature is meaningful to a person. The random-direction baseline randomizes the dictionary, not the model as in Heap and co-authors, so it is a different control. Recovery counts a true feature as found if any decoder column is close, so several columns can match one feature.

## What the sources support

1. **Neurons are a poor unit of analysis.** Elhage and co-authors give a toy model where polysemanticity follows from superposition of sparse features; Scaling Monosemanticity reports for 82% of 1M-SAE features that the best-matching neuron has correlation 0.3 or less.
2. **SAEs recover more interpretable units than neurons by automated measures.** Cunningham and co-authors and the Sonnet report both use automated scoring; neither is a human study.
3. **Scale has been reached, with caveats.** SAEs have been trained on GPT-4 activations (16 million latents) and Claude 3 Sonnet (34 million features, about 12 million alive); the developers of the latter say they are likely orders of magnitude short of all features.
4. **Clamped features change behavior in matching ways in the Sonnet report.** The examples are chosen demonstrations, including one deception-related case on a single prompt, from the developer, without replication on Sonnet.
5. **Aggregate metrics can mislead.** Heap and co-authors report similar auto-interpretability scores for trained and random transformers in many settings, and the toy here shows reconstruction quality moving opposite to recovery.
6. **The decomposition is not canonical.** Chanin and co-authors report absorption in hundreds of SAEs; Leask and co-authors report incompleteness and non-atomic latents.
7. **For steering, simple baselines were stronger in one benchmark.** AxBench reports prompting and finetuning beating SAEs on Gemma-2-2B and 9B.
8. **No source read shows interpretability catching a deceptive model in deployment.** The Sonnet deception example is a constructed prompt; the case for safety use rests on possibility and on these demonstrations.

## Scope

This article read the following. Elhage and co-authors, Cunningham and co-authors, Gao and co-authors, Gemma Scope, Chanin and co-authors, Leask and co-authors, Heap and co-authors and AxBench: abstracts only. Towards Monosemanticity: the introduction and summary of results. Scaling Monosemanticity: the SAE setup, scaling and feature-quality sections, feature-versus-neuron comparison, feature splitting, steering and safety-relevant feature sections, the comparison to other approaches and the limitations discussion; the feature-category galleries, the multi-step inference sections and the appendices were not read in detail. Figures are as each source reports them and are not comparable across studies, which differ in model, layer, dictionary size and metric. The toy is this article's own simulation. Part IV continues with article 17 on circuits, causal interventions and activation steering, which asks whether features found by decomposition can be tested by intervening on them.
