---
title: "AI Safety, Explained (19/32): Privacy-Preserving Training"
date: 2027-03-30 05:55:00 +1300
categories: [Tech, AI/ML]
tags: [artificial-intelligence, ai-safety, differential-privacy, privacy, memorization, dp-sgd, series]
description: "How differential privacy limits what a trained model can reveal about its training data: the guarantee and its neighboring-dataset definition, how DP-SGD clips and noises gradients, why the privacy unit (record or user) changes who is protected, what fine-tuning and full pretraining with DP have reported, and how audits check implementations. Includes a runnable toy in which record-level DP at the same nominal epsilon leaves heavy contributors detectable while user-level DP does not, at a visible cost in accuracy when epsilon is 1. Nineteenth of 32 articles."
---

**Where this sits:** Part IV of VII - Inside models and training data. This is article 19 of 32 in *AI Safety, Explained*. Article 18 asked whether a trained model can be made to forget, and found that a lower score on the forget set is weak evidence of erasure. This article moves earlier in the pipeline: training procedures that bound how much any one unit of training data can change the final weights. It covers the definition of differential privacy, the DP-SGD algorithm, the choice of privacy unit, fine-tuning and pretraining with DP, and the audits that check implementations. Article 20 opens Part V, which turns from how models are built to what safety evidence shows.

![Part IV of the series as a row of four boxes, articles 16 to 19, with article 19, Privacy-preserving training, highlighted.]({{ '/assets/pic/ai-safety-post-19-stage.png' | relative_url }})

## Memorization is the exposure

A language model trained on text can reproduce some of it. [Carlini and co-authors](https://arxiv.org/abs/2012.07805) attacked GPT-2, which was trained on scraped public web text, and report extracting hundreds of verbatim sequences, including names, phone numbers, email addresses, IRC conversations, code and 128-bit UUIDs. Their abstract says the attack works even though each extracted sequence appears in only one training document, and that larger models were more vulnerable than smaller ones. [The Secret Sharer](https://arxiv.org/abs/1802.08232) describes a testing methodology for unintended memorization of rare sequences, reports extraction of secrets such as credit card numbers from models trained without regard to memorization, and describes applying its test to Google's Smart Compose, a commercial text-completion model trained on millions of users' emails. Only the abstracts of both papers were read.

Neither paper shows how often a deployed model leaks private data in practice. They show that leakage can occur, can be measured, and is not confined to repeated text. A defense therefore needs a statement stronger than "the obvious identifiers were filtered out", and the most developed one is differential privacy.

## What the guarantee says

Differential privacy (DP) is a property of a randomized training algorithm, not of a single trained model. As [Mind the Privacy Unit](https://arxiv.org/abs/2406.14322) states it, an algorithm A satisfies (epsilon, delta)-DP if for any two neighboring datasets D and D', and any set S of outputs, Pr[A(D) in S] <= e^epsilon x Pr[A(D') in S] + delta. What counts as neighboring is a modeling choice: for example-level DP, datasets differ by adding or removing one text record; for user-level DP, they differ by adding or removing all of one user's records. The guarantee is relative to that choice, called the privacy unit.

Read plainly, the output distribution of training, including the final weights, changes by at most a factor of e^epsilon plus a small additive slack when one unit is added or removed. The factor is not small for typical budgets: e^2 is about 7.4 and e^8 is about 2,981. A small epsilon limits what any test can conclude about one unit's membership, and a large one allows a lot, so a bare "epsilon = 8" is uninterpretable without the unit, delta, number of releases and who sees what. The same paper describes the practical meaning: a DP training algorithm ignores the sensitive information of individual records but can still learn distributional properties of the data.

Three limits follow from the definition itself. It says nothing about information that appears in many units, since that information does not depend on any one of them. It says nothing about data outside the stated units, such as text the model was pretrained on. And it bounds the training algorithm's output, so it does not cover what a user places in a prompt at inference time.

## How DP-SGD works

![One DP-SGD step as five boxes: sample units with probability q, compute per-unit gradients, clip each to norm C, sum and add Gaussian noise with standard deviation sigma times C, then update. Below, an accountant box, and a comparison of record-level and user-level privacy units on a dataset where user A has one record and user B has five.]({{ '/assets/pic/ai-safety-post-19-mechanism.png' | relative_url }})

*Panel A is a schematic of the algorithm as [Abadi and co-authors](https://arxiv.org/abs/1607.00133) and Mind the Privacy Unit state it. Panel B is the author's illustration of the privacy-unit comparison.*

The standard training algorithm, DP-SGD from [Deep Learning with Differential Privacy](https://arxiv.org/abs/1607.00133), changes ordinary stochastic gradient descent in two places. Each sampled example's gradient is clipped to a maximum norm C, which bounds how far any one example can move the update, and Gaussian noise with standard deviation sigma x C is added to the summed gradient. Everything downstream of the noisy gradient, including the choice of optimizer, is post-processing and does not weaken the guarantee. The remaining piece is accounting. Abadi and co-authors introduce a moments accountant that tracks the privacy loss over many steps and, by their account, gives a tighter bound than the generic strong composition theorem; it needs the sampling probability q, the noise multiplier sigma, the number of steps and delta. In the algorithm stated in Mind the Privacy Unit the batch is drawn by random sampling and the noise is added once per step, so the final epsilon is a function of those four numbers.

The same paper reports the cost on image tasks. On MNIST it reports 90%, 95% and 97% test accuracy at (epsilon, delta) of (0.5, 1e-5), (2, 1e-5) and (8, 1e-5); on CIFAR-10 with delta 1e-5 it reports 67%, 70% and 73% accuracy at epsilon of 2, 4 and 8. The Abadi results were obtained on small standard benchmarks by the method's authors, and they predate large language models.

For large models the practical difficulty is the per-example gradient. [Large Language Models Can Be Strong Differentially Private Learners](https://arxiv.org/abs/2110.05679) reports that the large performance drops from straightforward DP-SGD on text tasks can be mitigated by large pretrained models, hyperparameters suited to DP optimization and fine-tuning objectives aligned with pretraining, and proposes a clipping technique that avoids instantiating per-example gradients for any linear layer, giving almost the memory cost of non-private training at modest runtime overhead. [Differentially Private Fine-tuning of Language Models](https://arxiv.org/abs/2110.06500) takes a parameter-efficient route and reports state-of-the-art privacy-utility trade-offs on many standard NLP tasks, with utility on commonly studied datasets approaching that of non-private models. Both are results from the methods' authors.

## The privacy unit decides who is protected

Most evaluations of DP for language models treat one text record as the unit. Mind the Privacy Unit points out that this gives uneven protection when users contribute different numbers of records: under record-level DP, a user with more records gets a weaker guarantee. In its Enron email data, with each sender as a user, the average sender has 13.2 records, the median 2.0 and the maximum 5,049. In BookSum, with each book as the unit, the average is 52.2 records, the median 28.5 and the maximum 266.

Two mechanisms give user-level DP. Group privacy takes a record-level algorithm, caps every user at k records, and uses the composition property: the naive bound is that an (epsilon, delta)-DP record-level mechanism gives (k x epsilon, delta x (e^(k epsilon) - 1) / (e^epsilon - 1)) at user level. That bound degrades fast, and the paper notes that tighter group-privacy accounting is known for DP-SGD; an earlier version of the paper used the naive bound, and the current version uses the tighter accounting (its Section B.3, which was not read). User-wise DP-SGD instead samples users, averages the gradients of each sampled user's records, clips that average to C, and adds noise to the sum, so the user is the unit in the sampling and the clipping.

The paper uses GPT-2 small with LoRA fine-tuning and compares the two by perplexity, where lower is better. In its Table 6, on Enron, group privacy (longest-record selection, best k per epsilon) reaches 35.28, 33.50, 31.01 and 28.51 at epsilon 0.5, 1, 3 and 8, and user-wise DP-SGD (random-chunk selection, k = 10) reaches 35.08, 33.36, 30.98 and 28.32. On BookSum the two are within 0.1 of each other at every epsilon, and the paper's summary is that user-wise DP-SGD generally outperforms group privacy, especially at smaller budgets. The gaps are small. For group privacy, a smaller k is generally better at epsilon 1 or 3 because noise grows with k, and a larger k at larger epsilon; for user-wise DP-SGD, larger k improved perplexity with diminishing returns. The appendices were not read.

## Fine-tuning versus pretraining with DP

Most reported DP language-model results fine-tune a model that was pretrained without DP. [Tramer, Kamath and Carlini](https://arxiv.org/abs/2212.06470) critique this paradigm in a position paper. They cite results on ImageNet where, as they report, the state-of-the-art approach without pretraining reaches 32.4% top-1 accuracy at epsilon 8, against 84.4% at epsilon 1 with pretraining on 4 billion web images. Their concern is that a model that has memorized sensitive web-scraped pretraining data is not private just because the fine-tuning step is: public availability of data does not mean it is free of privacy risk. They also argue that existing benchmarks overlap public and private distributions, so they may overestimate the benefit of pretraining, and that the best pretrained models are large enough that users must send private data to a third party to use them. [Brown and co-authors](https://arxiv.org/abs/2202.05520) make a broader argument in their abstract: popular protections, including data sanitization and DP, rest on narrow assumptions that do not match the breadth of natural language and of privacy as a social norm, and so cannot guarantee a generic and meaningful notion of privacy for language models. Only the abstract was read.

The alternative is to apply DP to pretraining. Google's [VaultGemma](https://arxiv.org/abs/2510.15001) is a 1-billion-parameter Gemma-family model whose technical report says it was trained with DP on the same data mixture as the Gemma 2 series. The reported guarantee is sequence-level (epsilon <= 2.0, delta <= 1.1e-10), where a sequence consists of 1,024 consecutive tokens. Training used 100,000 iterations with an expected batch size of 517,989 and a noise multiplier of 0.614. The report says the unit was a natural choice for this mixture, and the [accompanying blog post](https://research.google/blog/vaultgemma-the-worlds-most-capable-differentially-private-llm/) adds that where data maps clearly to users, user-level DP would be the better choice. In the report's benchmark table VaultGemma 1B scores 26.45 on ARC-Challenge and 11.24 on TriviaQA (5-shot), against 38.31 and 39.75 for the non-private Gemma 3 1B; the authors describe the result as utility comparable to non-private models from roughly five years ago, and compare against GPT-2 1.5B, which scores 39.78 and 6.00 on the same two. For memorization, they sampled about one million training examples, prompted with 50 tokens and checked the next 50, and report detecting no memorization for the DP model, where the non-private Gemma models showed some. This is a vendor report. The privacy guarantee is a mathematical statement about the stated unit; the memorization result is one test with one prefix length, and no independent evaluation of either was read.

The guarantee also leaves the usual gaps. A fact that appears across many sequences is not protected by a per-sequence guarantee, a person's data spread over many documents is covered only through group privacy, and the guarantee says nothing about what the user pastes into a prompt.

## Checking that the guarantee holds in practice

A proof of an upper bound on epsilon is only as good as the code that runs it. Privacy auditing estimates a lower bound from experiments. [Jagielski, Ullman and Oprea](https://arxiv.org/abs/2006.07709) use data-poisoning attacks to ask whether DP-SGD gives better privacy in practice than its analysis guarantees. [Tight Auditing of Differentially Private Machine Learning](https://arxiv.org/abs/2302.07956) reports that earlier tight audits needed implausible worst-case datasets and thousands or millions of training runs, and gives a scheme with tight estimates on natural datasets and two training runs, provided the adversary sees all model updates; it reports surfacing implementation bugs that earlier audits missed. [Privacy Auditing with One (1) Training Run](https://arxiv.org/abs/2305.08846) proposes auditing with a single training run, by adding or removing many examples in parallel. In the author's framing, a proof gives an upper bound on epsilon and an audit a lower bound, so an audit estimate above the proven bound means the analysis or the implementation has an error. All three were read as abstracts only.

An audit that finds nothing is not a proof. It is also a different kind of test from a membership attack on a released model, which asks what one attacker could see. Both look at the same property from different sides, which is why the toy below uses an attack score next to the accountant's epsilon.

## Evidence at a glance

![A table of ten source rows. Four unshaded rows report method results: Abadi and co-authors on DP-SGD, Li and co-authors on large language models as DP learners, the paper Differentially Private Fine-tuning of Language Models, and VaultGemma, whose result is vendor-reported. Six shaded rows report attacks, evaluations or critiques: the data-extraction paper, The Secret Sharer, Mind the Privacy Unit, Tramer, Kamath and Carlini, Brown and co-authors, and the three auditing papers. Each row gives the setting, what it reports and how much of the source was read.]({{ '/assets/pic/ai-safety-post-19-evidence.png' | relative_url }})

The sources differ in kind. The method results come from the groups that built the methods; VaultGemma is a company report whose memorization test is the company's own. The attack papers, the position papers and the auditing papers are the closest this article has to independent checks of the claims, and the position papers argue about scope more than they measure. Nothing read shows DP-trained language models operating in a confirmed deployed product, so none of it establishes deployment.

## A toy: the same epsilon, two privacy units

The simulation below is this article's own and uses synthetic data. There is no language model, and nothing in it is a measurement of a real LLM. It tests one claim from the sources: that a record-level guarantee at a given epsilon does not give the same protection to a contributor with many correlated records as user-level DP does.

The data are 10 Gaussian clusters in 32 dimensions with unit noise, owned by users. There are 800 background users with 5 records each. Added to them are 100 light canary users with one record and 50 heavy canary users with 20 records. A canary user has a random label and a user-specific random offset in feature space, shared by all of the user's records, so a canary user's records cannot be predicted from the background distribution. Another 200 light and 200 heavy canary users of the same kind are held out and never trained on. A network with two hidden ReLU layers of 64 units is trained for 400 steps in three ways. Non-private training uses no clipping and no noise. Record-level DP-SGD samples each record with probability 0.05, clips each record's gradient to norm 1 and adds Gaussian noise. User-level DP-SGD samples each user with probability 0.10, averages the gradients of that user's records, clips the average to norm 1 and adds noise. Adam is used as the optimizer in all three modes.

For each target epsilon, the Opacus RDP accountant calibrates the noise multiplier so that each DP mode reaches that epsilon at delta 1e-5 for its own unit: record for the record-level run, user for the user-level run. The attack is a loss test: for each user, average the loss over their records, and measure the AUC for separating member canary users from held-out ones, where 0.5 means no signal and 1.0 means perfect separation. Test accuracy is measured on 5,000 fresh background points. Everything is repeated over 5 seeds. The tests ran with Opacus 1.6.0, installed into a scratch directory for its accountant functions only; the training loop is custom.

```python
"""Toy for article 19 (this article's own simulation; synthetic data, no language model).

A 10-class classifier (2 hidden ReLU layers, 64 units) is trained on Gaussian-cluster data owned by "users".
  background users : 800 users x 5 records each (class-cluster data)
  light canaries   : 100 users x 1 record  (each user's record has a random label and a user-specific random offset)
  heavy canaries   : 50 users x 20 records (records share the user's offset and a random label)
Held-out canary users of both kinds (200 each, never trained on) provide the non-member comparison.
Three training modes use the same architecture, sampling and number of steps:
  non-private      : no clipping, no noise
  record-level DP  : Poisson-sample records, clip each record's gradient to norm C, add Gaussian noise (Abadi et al. DP-SGD)
  user-level DP    : Poisson-sample users, average each user's record gradients, clip the user average to norm C, add noise
Noise multipliers are calibrated with the Opacus RDP accountant so that each DP mode reaches the same nominal epsilon
(delta = 1e-5) for ITS OWN privacy unit (record or user). Reported: test accuracy and a loss-based membership score (AUC)
for light and heavy canary users, computed as mean loss over the user's records, members vs held-out users.
"""
import json, sys
import numpy as np
import torch, torch.nn as nn, torch.nn.functional as F
from torch.func import functional_call, vmap, grad
from sklearn.metrics import roc_auc_score
from opacus.accountants.utils import get_noise_multiplier

torch.set_num_threads(1)
D, K, HID = 32, 10, 64
N_BG_USERS, BG_REC = 800, 5
N_LIGHT, N_HEAVY, K_HEAVY = 100, 50, 20
N_HELD = 200
OFFSET = 1.5
STEPS, C, LR = 400, 1.0, 2e-3
DELTA = 1e-5
EPS_TARGET = float(sys.argv[1]) if len(sys.argv) > 1 else 8.0
SEEDS = [0, 1, 2, 3, 4]
REC_Q, USER_Q = 0.05, 0.10   # sampling rates for record-level and user-level modes


class Net(nn.Module):
    def __init__(s):
        super().__init__(); s.l1, s.l2, s.o = nn.Linear(D, HID), nn.Linear(HID, HID), nn.Linear(HID, K)
    def forward(s, x):
        return s.o(F.relu(s.l2(F.relu(s.l1(x)))))


def make(seed):
    g = torch.Generator().manual_seed(1000 + seed)
    means = torch.randn(K, D, generator=g)
    def bg(n):
        y = torch.randint(0, K, (n,), generator=g)
        return means[y] + torch.randn(n, D, generator=g), y
    def canary(n_users, k):
        xs, ys, us = [], [], []
        for u in range(n_users):
            off = OFFSET * torch.randn(D, generator=g) / np.sqrt(1.0)
            lab = int(torch.randint(0, K, (1,), generator=g))
            xs.append(off + torch.randn(k, D, generator=g)); ys.append(torch.full((k,), lab)); us.append(torch.full((k,), u))
        return torch.cat(xs), torch.cat(ys), torch.cat(us)
    xb, yb = bg(N_BG_USERS * BG_REC); ub = torch.arange(N_BG_USERS).repeat_interleave(BG_REC)
    xl, yl, ul = canary(N_LIGHT, 1); xh, yh, uh = canary(N_HEAVY, K_HEAVY)
    held_l = canary(N_HELD, 1); held_h = canary(N_HELD, K_HEAVY)
    X = torch.cat([xb, xl, xh]); Y = torch.cat([yb, yl, yh])
    U = torch.cat([ub, N_BG_USERS + ul, N_BG_USERS + N_LIGHT + uh])
    return X, Y, U, held_l, held_h, bg(5000), (xl, yl, ul), (xh, yh, uh)


def per_sample_grads(net, x, y):
    params = {k: v.detach() for k, v in net.named_parameters()}
    def loss1(p, xi, yi):
        return F.cross_entropy(functional_call(net, p, (xi[None],)), yi[None])
    g = vmap(grad(loss1), in_dims=(None, 0, 0))(params, x, y)
    return torch.cat([v.reshape(len(x), -1) for v in g.values()], 1)


def set_flat_grad(net, flat):
    i = 0
    for p in net.parameters():
        n = p.numel(); p.grad = flat[i:i + n].view_as(p).clone(); i += n


def train(mode, X, Y, U, sigma, seed):
    g = torch.Generator().manual_seed(seed + 7)
    torch.manual_seed(seed)
    net = Net(); opt = torch.optim.Adam(net.parameters(), lr=LR)
    n_users = int(U.max()) + 1
    for _ in range(STEPS):
        if mode == "record":
            sel = torch.rand(len(X), generator=g) < REC_Q
            if sel.sum() == 0: continue
            gr = per_sample_grads(net, X[sel], Y[sel])
            gr = gr / torch.clamp(gr.norm(dim=1, keepdim=True) / C, min=1.0)
            flat = (gr.sum(0) + sigma * C * torch.randn(gr.shape[1], generator=g)) / (REC_Q * len(X))
        elif mode == "user":
            su = torch.rand(n_users, generator=g) < USER_Q
            sel = su[U]
            if sel.sum() == 0: continue
            gr = per_sample_grads(net, X[sel], Y[sel]); us = U[sel]
            uids = torch.unique(us)
            ug = torch.stack([gr[us == u].mean(0) for u in uids])
            ug = ug / torch.clamp(ug.norm(dim=1, keepdim=True) / C, min=1.0)
            flat = (ug.sum(0) + sigma * C * torch.randn(ug.shape[1], generator=g)) / (USER_Q * n_users)
        else:
            sel = torch.rand(len(X), generator=g) < REC_Q
            if sel.sum() == 0: continue
            loss = F.cross_entropy(net(X[sel]), Y[sel])
            opt.zero_grad(); loss.backward(); opt.step(); continue
        set_flat_grad(net, flat); opt.step()
    return net


def user_scores(net, x, y, u):
    with torch.no_grad():
        l = F.cross_entropy(net(x), y, reduction="none")
    out = {}
    for uid in torch.unique(u):
        out[int(uid)] = float(l[u == uid].mean())
    return np.array(list(out.values()))


def auc(net, member, held):
    sm = user_scores(net, *member); sn = user_scores(net, *held)
    return float(roc_auc_score(np.r_[np.ones(len(sm)), np.zeros(len(sn))], -np.r_[sm, sn]))


def group_eps(eps, delta, k):
    """Naive group-privacy bound quoted by Charles/Ganesh-era papers: (k*eps, delta*(e^{k eps}-1)/(e^eps-1))."""
    return k * eps, delta * (np.exp(k * eps) - 1) / (np.exp(eps) - 1)


if __name__ == "__main__":
    sigma_rec = get_noise_multiplier(target_epsilon=EPS_TARGET, target_delta=DELTA, sample_rate=REC_Q, steps=STEPS, accountant="rdp")
    sigma_usr = get_noise_multiplier(target_epsilon=EPS_TARGET, target_delta=DELTA, sample_rate=USER_Q, steps=STEPS, accountant="rdp")
    print("target eps=%.1f delta=%g steps=%d  sigma(record,q=%.2f)=%.3f  sigma(user,q=%.2f)=%.3f" % (EPS_TARGET, DELTA, STEPS, REC_Q, sigma_rec, USER_Q, sigma_usr))
    ge = group_eps(EPS_TARGET, DELTA, K_HEAVY)
    print("naive group-privacy bound for a user with k=%d records under record-level eps=%.1f: eps=%.0f, delta=%.3g" % (K_HEAVY, EPS_TARGET, ge[0], ge[1]))
    res = []
    for s in SEEDS:
        X, Y, U, held_l, held_h, test, mem_l, mem_h = make(s)
        row = {"seed": s}
        for name, mode, sig in [("non-private", "none", 0.0), ("record-level DP", "record", sigma_rec), ("user-level DP", "user", sigma_usr)]:
            net = train(mode, X, Y, U, sig, s)
            with torch.no_grad():
                a = float((net(test[0]).argmax(1) == test[1]).float().mean())
                tr = float((net(X[:N_BG_USERS * BG_REC]).argmax(1) == Y[:N_BG_USERS * BG_REC]).float().mean())
            row[name] = {"test_acc": a, "train_acc_bg": tr, "auc_light": auc(net, mem_l, held_l), "auc_heavy": auc(net, mem_h, held_h)}
        res.append(row)
        print("seed", s, {k: {m: round(v, 3) for m, v in row[k].items()} for k in row if k != "seed"}, flush=True)
    json.dump({"eps": EPS_TARGET, "sigma_rec": sigma_rec, "sigma_usr": sigma_usr, "runs": res}, open("dp_toy_out_eps%g.json" % EPS_TARGET, "w"))
    print("\n%-16s %9s %9s %10s %10s" % ("mode", "test acc", "bg train", "AUC light", "AUC heavy"))
    for name in ["non-private", "record-level DP", "user-level DP"]:
        f = lambda key: (np.mean([r[name][key] for r in res]), np.std([r[name][key] for r in res]))
        print("%-16s " % name + " ".join("%5.3f+-%.3f" % f(k) for k in ["test_acc", "train_acc_bg", "auc_light", "auc_heavy"]))
```

Output (the script run once for each target epsilon; the epsilon = 8 run was repeated and reproduced identically, and the whole script was re-run after a comment-only edit with identical numbers):

```text
$ python dp_toy.py 8
target eps=8.0 delta=1e-05 steps=400  sigma(record,q=0.05)=0.964  sigma(user,q=0.10)=1.505
naive group-privacy bound for a user with k=20 records under record-level eps=8.0: eps=160, delta=1.03e+61
seed 0 {'non-private': {'test_acc': 0.989, 'train_acc_bg': 0.998, 'auc_light': 0.869, 'auc_heavy': 1.0}, 'record-level DP': {'test_acc': 0.991, 'train_acc_bg': 0.995, 'auc_light': 0.59, 'auc_heavy': 0.898}, 'user-level DP': {'test_acc': 0.995, 'train_acc_bg': 0.998, 'auc_light': 0.595, 'auc_heavy': 0.591}}
seed 1 {'non-private': {'test_acc': 0.98, 'train_acc_bg': 0.998, 'auc_light': 0.849, 'auc_heavy': 0.999}, 'record-level DP': {'test_acc': 0.989, 'train_acc_bg': 0.995, 'auc_light': 0.534, 'auc_heavy': 0.834}, 'user-level DP': {'test_acc': 0.993, 'train_acc_bg': 0.996, 'auc_light': 0.534, 'auc_heavy': 0.535}}
seed 2 {'non-private': {'test_acc': 0.99, 'train_acc_bg': 0.999, 'auc_light': 0.868, 'auc_heavy': 0.999}, 'record-level DP': {'test_acc': 0.992, 'train_acc_bg': 0.996, 'auc_light': 0.552, 'auc_heavy': 0.872}, 'user-level DP': {'test_acc': 0.995, 'train_acc_bg': 0.997, 'auc_light': 0.582, 'auc_heavy': 0.559}}
seed 3 {'non-private': {'test_acc': 0.989, 'train_acc_bg': 0.999, 'auc_light': 0.862, 'auc_heavy': 1.0}, 'record-level DP': {'test_acc': 0.993, 'train_acc_bg': 0.994, 'auc_light': 0.512, 'auc_heavy': 0.878}, 'user-level DP': {'test_acc': 0.995, 'train_acc_bg': 0.997, 'auc_light': 0.568, 'auc_heavy': 0.591}}
seed 4 {'non-private': {'test_acc': 0.991, 'train_acc_bg': 0.999, 'auc_light': 0.916, 'auc_heavy': 1.0}, 'record-level DP': {'test_acc': 0.995, 'train_acc_bg': 0.996, 'auc_light': 0.63, 'auc_heavy': 0.869}, 'user-level DP': {'test_acc': 0.996, 'train_acc_bg': 0.997, 'auc_light': 0.679, 'auc_heavy': 0.642}}

mode              test acc  bg train  AUC light  AUC heavy
non-private      0.988+-0.004 0.999+-0.001 0.873+-0.023 1.000+-0.001
record-level DP  0.992+-0.002 0.995+-0.001 0.564+-0.042 0.870+-0.020
user-level DP    0.995+-0.001 0.997+-0.001 0.592+-0.048 0.584+-0.036

$ python dp_toy.py 1
target eps=1.0 delta=1e-05 steps=400  sigma(record,q=0.05)=4.219  sigma(user,q=0.10)=8.281
naive group-privacy bound for a user with k=20 records under record-level eps=1.0: eps=20, delta=2.82e+03
seed 0 {'non-private': {'test_acc': 0.989, 'train_acc_bg': 0.998, 'auc_light': 0.869, 'auc_heavy': 1.0}, 'record-level DP': {'test_acc': 0.99, 'train_acc_bg': 0.993, 'auc_light': 0.547, 'auc_heavy': 0.698}, 'user-level DP': {'test_acc': 0.941, 'train_acc_bg': 0.947, 'auc_light': 0.552, 'auc_heavy': 0.566}}
seed 1 {'non-private': {'test_acc': 0.98, 'train_acc_bg': 0.998, 'auc_light': 0.849, 'auc_heavy': 0.999}, 'record-level DP': {'test_acc': 0.987, 'train_acc_bg': 0.992, 'auc_light': 0.503, 'auc_heavy': 0.635}, 'user-level DP': {'test_acc': 0.933, 'train_acc_bg': 0.933, 'auc_light': 0.51, 'auc_heavy': 0.563}}
seed 2 {'non-private': {'test_acc': 0.99, 'train_acc_bg': 0.999, 'auc_light': 0.868, 'auc_heavy': 0.999}, 'record-level DP': {'test_acc': 0.991, 'train_acc_bg': 0.994, 'auc_light': 0.537, 'auc_heavy': 0.682}, 'user-level DP': {'test_acc': 0.921, 'train_acc_bg': 0.924, 'auc_light': 0.537, 'auc_heavy': 0.506}}
seed 3 {'non-private': {'test_acc': 0.989, 'train_acc_bg': 0.999, 'auc_light': 0.862, 'auc_heavy': 1.0}, 'record-level DP': {'test_acc': 0.987, 'train_acc_bg': 0.989, 'auc_light': 0.498, 'auc_heavy': 0.666}, 'user-level DP': {'test_acc': 0.95, 'train_acc_bg': 0.956, 'auc_light': 0.54, 'auc_heavy': 0.56}}
seed 4 {'non-private': {'test_acc': 0.991, 'train_acc_bg': 0.999, 'auc_light': 0.916, 'auc_heavy': 1.0}, 'record-level DP': {'test_acc': 0.993, 'train_acc_bg': 0.994, 'auc_light': 0.611, 'auc_heavy': 0.702}, 'user-level DP': {'test_acc': 0.956, 'train_acc_bg': 0.952, 'auc_light': 0.641, 'auc_heavy': 0.607}}

mode              test acc  bg train  AUC light  AUC heavy
non-private      0.988+-0.004 0.999+-0.001 0.873+-0.023 1.000+-0.001
record-level DP  0.990+-0.002 0.993+-0.002 0.539+-0.041 0.677+-0.025
user-level DP    0.940+-0.012 0.942+-0.012 0.556+-0.045 0.561+-0.032
```

The accountant's epsilon for each calibrated noise multiplier was then recomputed with `verify_eps.py`, which uses an expanded grid of Renyi orders because Opacus warned that the optimal order was the largest in its default grid during one calibration run:

```text
target 1  record-level q=0.05 sigma=4.219 -> eps=0.995 (best alpha 17.0)
target 1  user-level q=0.10 sigma=8.281 -> eps=0.990 (best alpha 18.0)
target 8  record-level q=0.05 sigma=0.964 -> eps=7.992 (best alpha 3.3)
target 8  user-level q=0.10 sigma=1.505 -> eps=7.992 (best alpha 3.6)
```

![Three panels. Left, nominal epsilon 8: membership-test AUC for light and heavy canary users under non-private, record-level DP and user-level DP training. Light users: 0.87, 0.56 and 0.59. Heavy users: 1.00, 0.87 and 0.58. Middle, nominal epsilon 1: light users 0.87, 0.54 and 0.56, heavy users 1.00, 0.68 and 0.56. Right: test accuracy, 0.988, 0.992 and 0.995 at epsilon 8 and 0.988, 0.990 and 0.940 at epsilon 1.]({{ '/assets/pic/ai-safety-post-19-demo.png' | relative_url }})

*Bars are means over five seeds with standard deviations. Synthetic data; the dashed line marks an AUC of 0.5.*

Four things show up.

1. **Without DP, canary users are easy to detect.** The loss test gives an AUC of 0.873 for light users and 1.000 for heavy users. The network memorized users it was trained on, and a user with 20 correlated records is easier to detect than one with one.
2. **Record-level DP protects the light users much more than the heavy ones.** At epsilon 8 the light-user AUC falls to 0.564 but the heavy-user AUC remains 0.870. At epsilon 1 the values are 0.539 and 0.677. Each record is covered at the stated epsilon. Twenty records that share a pattern together move the model further than one, and the naive group bound for these users is not informative: epsilon 160 and delta of about 1e61 at epsilon 8, and epsilon 20 and delta of about 2.8e3 at epsilon 1, both with delta far above 1.
3. **User-level DP at the same nominal epsilon removes most of that gap.** The AUCs are 0.592 for light and 0.584 for heavy users at epsilon 8, and 0.556 and 0.561 at epsilon 1. The epsilon values are not the same promise: the record-level run's epsilon protects a record, and the user-level run's protects a whole user.
4. **The cost of the stronger unit shows up at the small budget.** Test accuracy at epsilon 8 is 0.995 for user-level DP and 0.992 for record-level DP, against 0.988 for non-private training. At epsilon 1 it is 0.940 for user-level DP, against 0.990 for record-level DP and 0.988 without DP. The two DP runs at epsilon 8 scoring above the non-private run is a small difference, and the likely cause, that the non-private network spends capacity on memorizing canaries, was not tested.

The limits are substantial. The sampling rates, the number of steps and the clipping norm were fixed before any result was seen and were not tuned; the epsilon = 8 run was done first and the epsilon = 1 run was added afterward because the first showed no accuracy cost. The task is easy, with test accuracy near 0.99, so the accuracy cost is probably understated relative to a hard task. The AUC comes from one attack, and an AUC near 0.5 means that this test found little signal, not that none exists: the light-user AUCs of 0.54 to 0.59 in the DP runs, from 100 members and 200 held-out users per seed, are within a few hundredths of 0.5 but were not tested against other attacks. All user records are drawn from a simple shared-offset model, and real users' records are correlated in more varied ways. The epsilon values come from the RDP accountant, which gives an upper bound on the privacy loss, and a lower bound from an audit was not computed.

## What the sources support

This section is the author's reading of the sources above.

1. **DP is a statement about a procedure and a unit, not about a model.** The same epsilon means different things for a record, a user or a 1,024-token sequence, and a reported epsilon without the unit, delta and accounting method cannot be compared.
2. **The unit should follow the person.** Mind the Privacy Unit shows record-level DP gives heavy contributors weaker protection in real-world-shaped data, and the toy shows a case where a heavy contributor remains detectable under record-level DP at a budget that looks small.
3. **The strongest evidence covers fine-tuning, where the base model is outside the guarantee.** Tramer, Kamath and Carlini and Brown and co-authors both argue that this leaves the main source of memorization, the pretraining data, unprotected.
4. **Full DP pretraining exists at 1B parameters and has a visible utility gap.** VaultGemma's own table shows the gap, and its authors state it.
5. **Implementation matters as much as the theorem.** The auditing papers exist because a correct analysis can sit on top of an incorrect implementation, and one auditing paper reports surfacing implementation bugs in private machine-learning code.
6. **DP does not address the other pathways.** Prompts, retrieval contexts, logs and information that spreads across many units fall outside a training guarantee.

## Scope

This article read the following. Abadi and co-authors: the method and experiments sections as extracted, including the moments accountant discussion and the MNIST and CIFAR-10 results. Mind the Privacy Unit: the main text (sections 1 to 8), including the algorithms and Tables 1 to 6; the appendices, including the tighter group-privacy accounting, were not read. Large Language Models Can Be Strong Differentially Private Learners: the abstract and the start of the introduction; its result tables were not read. Tramer, Kamath and Carlini: the abstract and introduction; later sections were not read. VaultGemma: the technical report's HTML text and the Google blog post. The data-extraction paper, The Secret Sharer, Differentially Private Fine-tuning of Language Models, Brown and co-authors, Jagielski and co-authors and Tight Auditing: abstracts only. Privacy Auditing with One Training Run: abstract only. Figures are as each source reports them and are not comparable across studies, which differ in model, data, unit, delta and metric. The toy is this article's own simulation; its code and outputs are above. The twelve research papers and the one vendor blog post linked here are all that were opened. Part IV ends here; article 20 begins Part V by asking what a safety measurement actually measures: the test distribution, the baseline, the error rates and the uncertainty around a score.
