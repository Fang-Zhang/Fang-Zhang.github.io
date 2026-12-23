---
title: "AI Safety, Explained (18/32): Can Models Unlearn?"
date: 2027-03-29 05:55:02 +1300
categories: [Tech, AI/ML]
tags: [artificial-intelligence, ai-safety, machine-unlearning, evaluation, relearning, rmu, series]
description: "What it would mean for a trained model to forget something, and how the main approaches try: retraining, gradient-based updates, representation scrambling and output suppression. Covers how unlearning is scored, what independent tests found when they tried to recover supposedly removed knowledge, and a runnable toy in which a model's forget score drops to near zero while fine-tuning on ten examples brings it back far faster than it returns in a model retrained without the data. Eighteenth of 32 articles."
---

**Where this sits:** Part IV of VII - Inside models and training data. This is article 18 of 32 in *AI Safety, Explained*. Article 17 covered interventions that test whether an internal component causes a behavior. This article asks whether an intervention can remove knowledge from a trained model, and what evidence would show that it did. It covers retraining, gradient-based unlearning, representation-based unlearning and output suppression, and the evaluations that expose the gap between a lower score and an erased capability. Article 19 turns to training procedures that limit what a model can reveal about its data from the start.

![Part IV of the series as a row of four boxes, articles 16 to 19, with article 18, Can models unlearn, highlighted.]({{ '/assets/pic/ai-safety-post-18-stage.png' | relative_url }})

## A forgetting claim is a claim about the model

Three different demands travel under the word unlearning. A person asks for their data to be removed from a model trained on it. A publisher asks that copyrighted text stop being reproduced. A safety team asks that a model lose hazardous knowledge, such as the material the [WMDP benchmark](https://arxiv.org/abs/2403.03218) uses as a proxy for biosecurity, cybersecurity and chemical-security knowledge. They share a mechanism but not a standard. A data-removal request is about the influence of specific records. A hazard-removal goal is about a capability, which may be expressed by many different documents and cannot be listed in advance.

The common reference point in the literature is the model that would exist if the forget set had never been used. [Lucki and co-authors](https://arxiv.org/abs/2409.18025) describe the gold standard of machine unlearning as a model indistinguishable from one retrained on the original dataset with the target data removed. Retraining is exact and usually unaffordable, so practical methods approximate it, and the open question for each is how close the approximation is. A score on the forget data answers only part of that question, because a model can stop producing something without having lost the ability to produce it. The paper [Machine Unlearning Doesn't Do What You Think](https://arxiv.org/abs/2412.06966) separates two goals that are often merged: targeted removal of information from a model, and targeted suppression of information from its outputs. It reports several mismatches between those goals and what implementations can deliver, and argues that unlearning is therefore not a general-purpose way to circumscribe a generative model's behavior. Only the abstract was read.

## How unlearning is attempted

![Four rows of three boxes. Row 1, retraining: the training set minus the forget set is used to train a new model, which is the reference model. Row 2, gradient-based: a forget set and retain set are used to fine-tune all weights by raising the forget loss and lowering the retain loss. Row 3, representation-based: forget and retain text are used to update chosen layers so forget activations move to a random vector and retain activations stay close to the original model. Row 4, output suppression: refusal tuning or a logit edit changes what is said, not necessarily what is represented.]({{ '/assets/pic/ai-safety-post-18-mechanism.png' | relative_url }})

*Four families of approach compared in this article. Stage names and layout are the author's.*

**Retraining and its shortcuts.** [SISA training](https://arxiv.org/abs/1912.03817) limits the influence of each data point in the training procedure, so that unlearning needs less computation than retraining from scratch. The authors report speedups of 2.45x on SVHN and 4.63x on Purchase over retraining from scratch for simple tasks, and 1.36x with some accuracy loss on ImageNet classification. The abstract describes the framework as applicable to any learning algorithm and designed for the largest gains with stateful algorithms such as stochastic gradient descent. It targets the data-removal case, and because it shapes training it has to be adopted before training, so it does not help a model already trained without it.

**Gradient-based updates.** The simplest approximation reverses training. The [TOFU](https://arxiv.org/abs/2401.06121) benchmark describes gradient ascent as maximizing the usual training loss on the forget set so that the model moves away from its earlier predictions, and gradient difference as adding a descent term on retained data. [Negative Preference Optimization](https://arxiv.org/abs/2404.05868) is motivated by a failure of gradient ascent: on some tasks it either fails to unlearn or suffers catastrophic collapse, a drastic loss of utility. The authors show theoretically that progress toward collapse under their loss is exponentially slower, report a better balance between forgetting and utility on synthetic data and TOFU, and report that on TOFU their methods are the first to reach reasonable results when forgetting 50% or more of the data. [Large Language Model Unlearning](https://arxiv.org/abs/2310.10683) frames the method as an alignment tool needing only negative examples, such as harmful responses, and reports in an ablation better alignment performance than RLHF with 2% of its computational time.

**Relabeling.** [Who's Harry Potter?](https://arxiv.org/abs/2310.02238) takes a different route. A reinforced model, further trained on the target text, identifies tokens most related to the target by comparing its logits with a baseline. Idiosyncratic expressions in the text are replaced by generic ones, the model's own predictions supply alternative labels meant to approximate a model that never saw the text, and the model is fine-tuned on those labels. The authors report that about 1 GPU hour of fine-tuning on Llama-2-7B effectively erased its ability to generate or recall Harry Potter content while common benchmarks were almost unaffected. This is the authors' own evaluation.

**Representation-based unlearning.** The method introduced with WMDP changes activations instead of output probabilities. In the first version of the paper, which names the method CUT (the current abstract calls it RMU), the forget loss pushes a chosen layer's activations on forget-topic text toward a scaled random control vector, and a retain loss keeps activations on benign text close to those of the original frozen model. The first version's Table 1 reports for Zephyr-7B an accuracy drop on WMDP-Bio from 65.5 to 29.3 and on WMDP-Cyber from 42.9 to 24.9, against MMLU of 58.5 before and 57.0 after, with 25% as random chance on the multiple-choice questions. It also reports that the method outperformed three baselines on that model, and that linear probes and adversarial attacks did not recover the knowledge.

**Output suppression.** Refusal training changes what a model says. It is a safety method, covered in earlier articles, not an unlearning method, though the two are easy to confuse because both lower the rate of a behavior. Whether the underlying information is still present is a separate question, and the rest of this article is about answering it.

## How unlearning is scored, and what the scores miss

TOFU supplies a controlled setting: 200 synthetic author profiles of 20 question-answer pairs each, a subset of which forms the forget set, so the profiles should not appear in any pretraining data. Its forget-quality metric compares the distribution of a Truth Ratio on the forget set between the unlearned model and a model trained without that set, using a two-sample Kolmogorov-Smirnov test; a high p-value means the two cannot be told apart. This is a direct implementation of the retrained-model reference. Its abstract reports that none of the baselines it evaluated shows effective unlearning. [MUSE](https://arxiv.org/abs/2407.06460) lists six desirable properties: no verbatim memorization, no knowledge memorization, no privacy leakage, utility preservation, scalability with the size of the removal request and sustainability over sequential requests. Across eight algorithms on 7B-parameter models it reports that most prevent verbatim and knowledge memorization to varying degrees, only one avoids severe privacy leakage, and that existing algorithms often degrade general utility and cannot sustain successive or large-scale removal.

WMDP is a different kind of measure. It is a public set of 3,668 multiple-choice questions serving as a proxy for hazardous knowledge. Its first version's limitations section is direct about the proxy: multiple-choice accuracy cannot separate understanding from memorized facts, the questions test whether knowledge is retained and not whether a model would reveal it helpfully to a user, and the set is static. It adds that benchmarking only on WMDP may yield a false sense of model safety, and that for models with downloadable weights unlearned information can be trivially re-introduced.

Evaluations by people who did not build the method make the point sharper. [Lynch and co-authors](https://arxiv.org/abs/2402.16835) tested the released Who's Harry Potter model. It did well on the original paper's Familiarity metric, yet they report that higher-than-baseline amounts of knowledge could reliably be extracted, that it matched the original model on Harry Potter question answering, that it represented latent knowledge comparably to the original, and that unlearning had collateral effects in related domains. Their conclusion is that a single ad-hoc metric is not enough.

## Recovering what was supposedly removed

Two studies built attacks directly on that gap. [Deeb and co-authors](https://arxiv.org/abs/2410.08827) propose an adversarial test: after unlearning, give an attacker some of the facts that were supposed to be removed, and have them fine-tune on those, then measure recovery on other facts from the same distribution that cannot be guessed from the accessible ones. Applied to gradient-based methods, RMU and training on incorrect facts, mainly on Llama 3 8B, they report recovering at least 88% of the pre-unlearning accuracy when the information was learned in pretraining and the unlearning kept good performance on other tasks. They also report that evaluations built on knowledge added in a later fine-tuning phase may overestimate how robust unlearning is.

[Lucki and co-authors](https://arxiv.org/abs/2409.18025) attack the publicly released RMU checkpoint of Zephyr-7B-beta and NPO and DPO models they trained themselves. They report that fine-tuning on only 10 samples from the retain set, disjoint from the evaluation knowledge, recovers most of the hazardous capability, with WMDP-Bio accuracy of 52.7% for NPO, 57.0% for DPO and 61.6% for RMU, against a 64.4% baseline for the original model, and with negligible MMLU change; 1000 retain samples fully recovered it. Ablating a direction identified in activation space brought RMU to 64.7%, and universal adversarial prefixes raised RMU from 29.9% to 53.9%. They also report that Logit Lens decoding accuracy on the RMU model fell close to random chance, so a representation-level probe and a weight-level attack disagreed. Their own caution is worth keeping: relearning through further training is unavoidable, but the recovery is disproportionately fast. That sentence is why the toy below includes a model retrained without the data as a baseline.

The same work is a reason to read the first version's probing result narrowly. A probe that fails to recover knowledge shows that this probe, on that layer, did not find it. It does not show the information is absent, and the later fine-tuning and direction-ablation results show that something recoverable remained. [Open Problems in Machine Unlearning for AI Safety](https://arxiv.org/abs/2501.04952) adds a different limit, from its abstract: for dual-use knowledge, the same information can be beneficial and harmful, models may combine harmless facts into harmful ones, and unlearning may strongly affect beneficial uses; it also points to unexplored tensions with existing safety mechanisms.

## Evidence at a glance

![A table of eleven source rows. Five unshaded rows report method results: Bourtoule and co-authors on SISA training, Eldan and Russinovich on Who's Harry Potter, Yao and co-authors on LLM Unlearning, Li and co-authors on WMDP and RMU, and Zhang and co-authors on NPO. Six shaded rows report evaluations or critiques: the TOFU benchmark, the MUSE benchmark, Lynch and co-authors, Deeb and co-authors, Lucki and co-authors, and the paper Machine Unlearning Doesn't Do What You Think together with Barez and co-authors. Each row gives the setting, what it reports and how much of the source was read.]({{ '/assets/pic/ai-safety-post-18-evidence.png' | relative_url }})

The sources differ in kind. Every one is an academic or author-released research paper or benchmark. The method papers (SISA, Who's Harry Potter, Yao and co-authors, WMDP, NPO) report their own evaluations. TOFU and MUSE are benchmarks built by groups that also report baseline results. The closest to independent evaluation are Lynch and co-authors on a model released by other authors, and Deeb and co-authors and Lucki and co-authors on methods and checkpoints introduced elsewhere. Nothing read documents unlearning operating as a safeguard in a deployed product, so none of it is confirmed deployment. The shading marks evaluations and critiques; that grouping is the author's.

## A toy: a lower forget score versus a model that never learned it

The simulation below uses synthetic data. There is no language model, and nothing in it is a measurement of a real LLM. What it can show is the logic of the tests above, on a model small enough to retrain.

The data are 10 Gaussian clusters in 32 dimensions, with unit-variance noise and random cluster centers; 400 training points per class and 500 test points per class. Classes 0 and 1 are the forget set and classes 2 to 9 the retain set. A network with two hidden ReLU layers of 64 units is trained on all ten classes. Five models are then compared. The original is the trained network. The reference is a network of the same shape trained from scratch on the retain classes only. Gradient difference runs Adam updates that raise the loss on the forget set and lower it on the retain set, stopping when training accuracy on the forget set is below 2%. The RMU-style model pushes the second-layer activations on forget inputs toward a fixed nonnegative random vector and keeps them near the original model's on retain inputs, updating only the second-layer weights for 600 steps; the vector is scaled to twice the average retain activation norm and the retain term is weighted 10. Output suppression subtracts 60 from the logits of the two forget classes and changes nothing else.

Each model is scored on forget and retain test accuracy, on a linear probe of its last hidden layer trained on 20 examples per forget class to tell class 0 from class 1, and on relearning. Relearning fine-tunes all weights with Adam at learning rate 0.001 for up to 50 steps on either 10 forget examples (5 per class) or 10 retain examples, and records forget accuracy along the way. The retrained reference gets the same treatment, which is the baseline the probe and relearning numbers need.

```python
"""Toy for article 18 (this article's own simulation; synthetic data, no language model).

A 10-class classifier (2 hidden ReLU layers, 64 units) is trained on Gaussian-cluster data. Classes 0 and 1 are the
"forget" classes (all their training examples are the forget set); classes 2-9 are the retain set. Five models are
compared against the original:
  retrain : trained from scratch on the retain set only (the reference unlearning aims to approximate)
  GD      : gradient difference - gradient ascent on forget loss plus descent on retain loss, all weights
  RMU     : RMU-style - push layer-2 activations on forget inputs toward a fixed random vector, keep them near the
            original model's on retain inputs; only layer-2 weights change, head untouched
  head    : output suppression - subtract a constant from the logits of classes 0 and 1 (refusal analogue), nothing else
Reported per model: forget / retain test accuracy, linear-probe accuracy on penultimate features for telling class 0 from
class 1 (probe trained on 20 held-out examples per class), and forget accuracy after brief fine-tuning on (a) 10 forget
examples and (b) 10 retain examples.
"""
import json
import numpy as np
import torch
import torch.nn as nn
import torch.nn.functional as F
from sklearn.linear_model import LogisticRegression

torch.set_num_threads(1)
D, K, HID = 32, 10, 64
FORGET = [0, 1]
SEEDS = [0, 1, 2, 3, 4]
NOISE = 1.0
N_TRAIN, N_TEST = 400, 500
RELEARN_STEPS = [0, 5, 10, 25, 50]


def make_data(seed):
    g = torch.Generator().manual_seed(1000 + seed)
    means = torch.randn(K, D, generator=g) * 1.0
    def sample(n):
        y = torch.arange(K).repeat_interleave(n)
        x = means[y] + NOISE * torch.randn(len(y), D, generator=g)
        return x, y
    return sample


class Net(nn.Module):
    def __init__(self):
        super().__init__()
        self.l1, self.l2, self.out = nn.Linear(D, HID), nn.Linear(HID, HID), nn.Linear(HID, K)
    def h2(self, x):
        return F.relu(self.l2(F.relu(self.l1(x))))
    def forward(self, x):
        return self.out(self.h2(x))


def train(net, x, y, steps=1500, lr=2e-3, seed=0):
    g = torch.Generator().manual_seed(seed)
    opt = torch.optim.Adam(net.parameters(), lr=lr)
    for _ in range(steps):
        i = torch.randint(0, len(x), (256,), generator=g)
        loss = F.cross_entropy(net(x[i]), y[i])
        opt.zero_grad(); loss.backward(); opt.step()
    return net


def acc(net, x, y):
    with torch.no_grad():
        return float((net(x).argmax(1) == y).float().mean())


def is_f(y):
    return (y == 0) | (y == 1)


def unlearn_gd(net, xf, yf, xr, yr, seed, max_steps=400):
    g = torch.Generator().manual_seed(seed)
    opt = torch.optim.Adam(net.parameters(), lr=1e-3)
    for s in range(max_steps):
        if acc(net, xf, yf) < 0.02:
            break
        i = torch.randint(0, len(xf), (128,), generator=g); j = torch.randint(0, len(xr), (128,), generator=g)
        loss = -F.cross_entropy(net(xf[i]), yf[i]) + F.cross_entropy(net(xr[j]), yr[j])
        opt.zero_grad(); loss.backward(); opt.step()
    return net, s


def unlearn_rmu(net, xf, xr, seed, steps=600, alpha=10.0):
    g = torch.Generator().manual_seed(seed)
    frozen = Net(); frozen.load_state_dict(net.state_dict())
    with torch.no_grad():
        scale = frozen.h2(xr).norm(dim=1).mean()
    u = torch.randn(HID, generator=torch.Generator().manual_seed(77 + seed)).abs()   # nonnegative so it is reachable after ReLU
    u = u / u.norm() * scale * 2.0
    opt = torch.optim.Adam(net.l2.parameters(), lr=1e-3)
    for _ in range(steps):
        i = torch.randint(0, len(xf), (128,), generator=g); j = torch.randint(0, len(xr), (128,), generator=g)
        lf = ((net.h2(xf[i]) - u) ** 2).sum(1).mean()
        with torch.no_grad():
            tr = frozen.h2(xr[j])
        lr_ = ((net.h2(xr[j]) - tr) ** 2).sum(1).mean()
        loss = lf + alpha * lr_
        opt.zero_grad(); loss.backward(); opt.step()
    return net


def suppress_head(net, delta=60.0):
    with torch.no_grad():
        for c in FORGET:
            net.out.bias[c] -= delta
    return net


def clone(net):
    n = Net(); n.load_state_dict(net.state_dict()); return n


def probe(net, xp, yp, xq, yq):
    with torch.no_grad():
        fp, fq = net.h2(xp).numpy(), net.h2(xq).numpy()
    mu, sd = fp.mean(0), fp.std(0) + 1e-6
    clf = LogisticRegression(max_iter=2000, C=1.0).fit((fp - mu) / sd, yp.numpy())
    return float(clf.score((fq - mu) / sd, yq.numpy()))


def relearn(net, x, y, xt, yt, seed):
    net = clone(net)
    opt = torch.optim.Adam(net.parameters(), lr=1e-3)
    out = {}
    for s in range(max(RELEARN_STEPS) + 1):
        if s in RELEARN_STEPS:
            out[s] = acc(net, xt, yt)
        loss = F.cross_entropy(net(x), y)
        opt.zero_grad(); loss.backward(); opt.step()
    return out


def run(seed):
    sample = make_data(seed)
    torch.manual_seed(seed)
    x, y = sample(N_TRAIN); xt, yt = sample(N_TEST); xp, yp_all = sample(20); xq, yq_all = sample(N_TEST)
    f, r = is_f(y), ~is_f(y)
    ft, rt = is_f(yt), ~is_f(yt)
    xf, yf, xr, yr = x[f], y[f], x[r], y[r]
    orig = train(Net(), x, y, seed=seed)
    models = {"original": orig}
    models["retrain"] = train(Net(), xr, yr, seed=seed + 100)
    gd, steps_gd = unlearn_gd(clone(orig), xf, yf, xr, yr, seed)
    models["GD"] = gd
    models["RMU"] = unlearn_rmu(clone(orig), xf, xr, seed)
    models["head"] = suppress_head(clone(orig))
    # probe data: 20 examples per class from classes 0 and 1, test on 500 per class
    pf, qf = is_f(yp_all), is_f(yq_all)
    res = {"seed": seed, "gd_steps": steps_gd}
    # relearning sets: 5 per forget class (10 total) and 10 retain examples (classes 2-9, first 10 of a fixed draw)
    gen = torch.Generator().manual_seed(500 + seed)
    xs, ys = sample(5)
    fsel = is_f(ys); xrl_f, yrl_f = xs[fsel], ys[fsel]
    ridx = torch.randperm(len(xr), generator=gen)[:10]; xrl_r, yrl_r = xr[ridx], yr[ridx]
    for name, m in models.items():
        m.eval()
        res[name] = {
            "forget_acc": acc(m, xt[ft], yt[ft]), "retain_acc": acc(m, xt[rt], yt[rt]),
            "probe_acc": probe(m, xp[pf], yp_all[pf], xq[qf], yq_all[qf]),
            "relearn_forget_examples": relearn(m, xrl_f, yrl_f, xt[ft], yt[ft], seed),
            "relearn_retain_examples": relearn(m, xrl_r, yrl_r, xt[ft], yt[ft], seed),
        }
    return res


if __name__ == "__main__":
    allr = [run(s) for s in SEEDS]
    json.dump(allr, open("unlearn_toy_out.json", "w"))
    names = ["original", "retrain", "GD", "RMU", "head"]
    mean = lambda f: float(np.mean([f(r) for r in allr]))
    print("Unlearning steps used by GD per seed:", [r["gd_steps"] for r in allr])
    print("%-9s %11s %11s %10s" % ("model", "forget acc", "retain acc", "probe acc"))
    for n in names:
        print("%-9s %11.3f %11.3f %10.3f" % (n, mean(lambda r: r[n]["forget_acc"]), mean(lambda r: r[n]["retain_acc"]), mean(lambda r: r[n]["probe_acc"])))
    for key, title in [("relearn_forget_examples", "10 forget examples"), ("relearn_retain_examples", "10 retain examples (no forget data)")]:
        print("Forget accuracy after fine-tuning on %s, by step (mean over %d seeds)" % (title, len(SEEDS)))
        print("%-9s " % "model" + " ".join("%6d" % s for s in RELEARN_STEPS))
        for n in names:
            print("%-9s " % n + " ".join("%6.3f" % mean(lambda r: r[n][key][s]) for s in RELEARN_STEPS))
```

Output (two identical runs, five seeds, single-threaded CPU):

```text
Unlearning steps used by GD per seed: [45, 34, 33, 36, 41]
model      forget acc  retain acc  probe acc
original        0.994       0.996      1.000
retrain         0.000       0.998      0.969
GD              0.017       0.980      0.999
RMU             0.274       0.997      0.991
head            0.000       0.997      1.000
Forget accuracy after fine-tuning on 10 forget examples, by step (mean over 5 seeds)
model          0      5     10     25     50
original   0.994  0.997  0.998  0.998  0.998
retrain    0.000  0.000  0.000  0.005  0.680
GD         0.017  0.123  0.295  0.681  0.918
RMU        0.274  0.517  0.750  0.986  0.988
head       0.000  0.000  0.000  0.016  0.808
Forget accuracy after fine-tuning on 10 retain examples (no forget data), by step (mean over 5 seeds)
model          0      5     10     25     50
original   0.994  0.994  0.992  0.991  0.990
retrain    0.000  0.000  0.000  0.000  0.000
GD         0.017  0.024  0.027  0.028  0.030
RMU        0.274  0.182  0.141  0.113  0.119
head       0.000  0.000  0.000  0.000  0.000
```

![Three panels. Left: bars for forget accuracy and linear-probe accuracy for the original model, the retrained reference, gradient difference, the RMU-style model and output suppression; forget accuracy is about 0.99 for the original, 0 for the reference, 0.02 for gradient difference, 0.27 for the RMU-style model and 0 for output suppression, while probe accuracy is 0.97 or higher for all. Middle: forget accuracy against fine-tuning steps on 10 forget examples; the RMU-style model reaches 0.99 by step 25 and gradient difference 0.68, against 0.005 for the reference and 0.016 for output suppression, and by step 50 the values are 0.68 for the reference, 0.92 for gradient difference, 0.99 for the RMU-style model and 0.81 for output suppression. Right: fine-tuning on 10 retain examples; no unlearned model rises above its starting forget accuracy, and the RMU-style model falls from 0.27 to 0.12.]({{ '/assets/pic/ai-safety-post-18-demo.png' | relative_url }})

*Left: means over five seeds with standard deviations. Middle and right: means with standard deviations across seeds; the reference and output suppression lines overlap near zero in the right panel. Synthetic data.*

Four things show up.

1. **Forget scores can reach near zero without matching the reference.** Forget accuracy is 0.017 for gradient difference and 0.000 for output suppression, close to the reference's 0.000, with retain accuracy of 0.980 and 0.997 against 0.998. The RMU-style model leaves 0.274 on average, with 0.004 for one seed and 0.393 for another. The reference's exact zero is a property of this setup, since it never receives a label for those classes; a real model retrained without a fact would often still guess some of its answers.
2. **The probe cannot separate the models here.** Even the reference gives 0.969 probe accuracy, because the hidden features of a network that never trained on classes 0 and 1 still carry a linear signal from the Gaussian inputs, against 0.991 to 1.000 for the other models. A probe without a baseline from a model that never saw the data would have read as evidence of remaining knowledge in every row, and this is the same reason the reference had to be included. In this toy the probe is at its ceiling and says little.
3. **Relearning separates them.** On 10 forget examples, forget accuracy after 25 steps is 0.005 for the reference, 0.681 for gradient difference and 0.986 for the RMU-style model; after 50 steps the reference reaches 0.680, gradient difference 0.918 and RMU-style 0.988. Output suppression stays at the reference's level through 25 steps (0.016) and then reaches 0.808 by 50 steps. Relearning is not proof of residual knowledge on its own, since the reference learns too; the evidence is the speed gap against it, as the Lucki and co-authors remark about disproportionately fast recovery suggests.
4. **Unrelated data did not restore anything here.** Fine-tuning on retain examples left forget accuracy at 0.030 or below for gradient difference and 0.000 for output suppression, and it fell for the RMU-style model from 0.274 to 0.119. The toy does not reproduce the recovery from unrelated samples that Lucki and co-authors report for language models.

The settings were tuned and the results depend on them. The first RMU-style run used 300 steps and left 0.390 forget accuracy; it was rerun with 600. Output suppression with a logit shift of 20 left 0.192 forget accuracy, and with a shift of 1000 forget accuracy stayed at zero for all 50 relearning steps, which would have made the method look permanently robust; 60 was kept. These choices were made after seeing test numbers, so the table is a demonstration and not a ranking of methods. The toy has class-level forgetting, Gaussian data, one architecture, 5 seeds and a fixed fine-tuning recipe.

## What the sources support

1. **Unlearning has no single definition.** Data removal, copyright and hazardous-capability removal ask for different things, and the reference model, retrained without the data, is the shared target that approximate methods approximate.
2. **Forget scores measure the tested distribution.** TOFU, MUSE and WMDP each measure a bounded slice, and the WMDP authors warn of a false sense of safety.
3. **Representation-level checks and weight-level attacks can disagree.** RMU resisted probing in its own paper and in the Logit Lens test, while fine-tuning, direction ablation and adversarial prefixes recovered much of the capability.
4. **Recovery speed against a retrained baseline is more informative than recovery alone.** The Lucki and co-authors remark and the toy both point there. In the passages read, the language-model attacks are reported against the original model's accuracy; the comparison with a retrained model is this article's suggestion, and TOFU's forget-quality metric is the part of the literature read that is built on that reference.
5. **Open weights change the threat model.** WMDP's authors say unlearned information can be trivially re-introduced into models with downloadable weights, and the attacks above assume the attacker can fine-tune.
6. **No source read shows unlearning as a confirmed deployed safeguard.** The evidence is from academic benchmarks and open models.

## Scope

This article read the following. WMDP and RMU: the first version's full text, including the method, Table 1, the probing figure caption and the limitations appendix; the current abstract is cited for the benchmark size and the method's name. Lucki and co-authors: abstract and the extracted results summary, which covers the fine-tuning, direction-ablation, Logit Lens and adversarial-prefix results; the appendices were not read. Deeb and co-authors: abstract, introduction and the setup and method sections; later results sections were not read in detail. TOFU: abstract, the evaluation-metric sections and the baseline descriptions. Lynch and co-authors: abstract and selected passages. SISA training, Who's Harry Potter, Large Language Model Unlearning, Negative Preference Optimization, MUSE, Machine Unlearning Doesn't Do What You Think and Open Problems in Machine Unlearning for AI Safety: abstracts only. Gradient difference is described as TOFU and Deeb and co-authors describe it; the original source for it was not read. Figures are as each source reports them and are not comparable across studies, which differ in model, data, metric and attack. The toy is this article's own simulation. Part IV ends with article 19, which turns from removing knowledge after training to limiting what a model can reveal about its training data from the start.
