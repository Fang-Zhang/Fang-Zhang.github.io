---
title: "AI Safety, Explained (11/32): Adversarial Training and Robustness"
date: 2027-05-13 05:55:00 +1200
categories: [Tech, AI/ML]
tags: [artificial-intelligence, ai-safety, adversarial-training, robustness, jailbreaks, red-teaming, series]
description: "How adversarial training works, from projected gradient descent on images to jailbreak-suffix, embedding and latent-space training for language models: what the original papers report, why evaluation by adaptive attack decides what the numbers mean, what happens under unseen attacks and over-refusal, and a runnable toy of weak versus strong attacks and gradient masking. Eleventh of 32 articles."
---

**Where this sits:** Part II of VII - Training for safer behavior. This is article 11 of 32 in *AI Safety, Explained*. Articles 5 to 10 covered training that shapes behavior from examples, human comparisons, a preference objective, AI-written labels and written specifications. Those methods shape behavior from collected or generated examples. This article covers the method that deliberately trains on the worst inputs an attacker can find, and the harder question of how anyone knows that the result is robust. It closes Part II. Article 12 opens Part III with the scalable oversight problem.

![Part II of the series as a row of seven boxes, articles 5 to 11, with article 11, Adversarial Training and Robustness, highlighted.]({{ '/assets/pic/ai-safety-post-11-stage.png' | relative_url }})

*Part II, articles 5 to 11, with this article highlighted. Part and article groupings are this series' own.*

A model is robust, in this literature, when its behavior stays correct under a defined set of changes to its input that an adversary chooses. The definition has three parts that each carry weight: the set of allowed changes (the threat model), the adversary's knowledge and effort, and the measure of correct. Adversarial training is the family of methods that puts the adversary inside the training loop. At each step an attack finds the input within the threat model on which the current model does worst, and the model is updated on that input. Three questions decide how much such training is worth for safety. What exactly is minimized and maximized, what evidence says the result holds against an attacker who was not in the loop, and what does the model give up.

Sixteen sources carry the argument, and they are different kinds of evidence. For the image-classification origin: [Goodfellow and co-authors](https://arxiv.org/abs/1412.6572) (2014) introduce the fast gradient sign attack and train on it, and [Madry and co-authors](https://arxiv.org/abs/1706.06083) (MIT, 2017, ICLR 2018) formulate the min-max problem and the multi-step attack, projected gradient descent (PGD), that most later work uses. For how to test a defense: [Athalye and co-authors](https://arxiv.org/abs/1802.00420) (2018) break defenses that hide gradients, and [Tramer and co-authors](https://arxiv.org/abs/2002.08347) (2020) circumvent thirteen published ones. For costs and limits: [Schmidt and co-authors](https://arxiv.org/abs/1804.11285) (2018), [Tsipras and co-authors](https://arxiv.org/abs/1805.12152) (2018) and [Rice and co-authors](https://arxiv.org/abs/2002.11569) (2020). For language models: [Zou and co-authors](https://arxiv.org/abs/2307.15043) (2023) and [Carlini and co-authors](https://arxiv.org/abs/2306.15447) (2023) on attacks, [Mazeika and co-authors](https://arxiv.org/abs/2402.04249) (HarmBench and the R2D2 defense, 2024), [Andriushchenko and co-authors](https://arxiv.org/abs/2404.02151) (2024) and [Li and co-authors](https://arxiv.org/abs/2408.15221) (Scale AI, 2024) on testing defenses, [Xhonneux and co-authors](https://arxiv.org/abs/2405.15589) (2024), [Sheshadri and co-authors](https://arxiv.org/abs/2407.15549) (2024) and [Zou and co-authors on circuit breakers](https://arxiv.org/abs/2406.04313) (2024) on cheaper variants, and [Ziegler and co-authors](https://arxiv.org/abs/2205.01663) (Redwood Research, 2022) for a human-in-the-loop version aimed at high-stakes reliability.

Most of these are academic papers that report their own evaluations. Three are external attacks on other groups' defenses, which are the closest this literature comes to independent evidence, and even those are attacks on chosen models, not audits of anything deployed. The article keeps that distinction below, and a toy written for this article, run and shown near the end, makes three of the mechanisms checkable on real data.

![A table of the sources: for each, the kind of evidence, what it reports and its main limit.]({{ '/assets/pic/ai-safety-post-11-evidence.png' | relative_url }})

*The sources by kind of evidence. Labels and limits are this article's own reading of each source.*

## The idea: train against the worst case

Goodfellow and co-authors give the first practical recipe. Take the gradient of the loss with respect to the input, keep only its sign, and move every input coordinate a small step epsilon in that direction. This fast gradient sign method (FGSM) costs one backward pass. Training on such examples is adversarial training. In their MNIST experiment, a maxout network that misclassified 89.4% of FGSM examples without adversarial training misclassified 17.9% with it. The model also became only partly resistant: the paper notes the examples transfer between the two models, with the trained one showing the greater resistance.

Madry and co-authors state the objective that every later method approximates. Choose model parameters to minimize the expected value, over data, of the maximum loss over all perturbations inside a set, written as a min over parameters of an expectation of a max over perturbations. The set in their experiments is an L-infinity ball: no pixel may change by more than epsilon. The inner maximum has no closed form for a deep network, so they approximate it with PGD, repeated gradient-sign steps, each followed by projection back into the ball, from a random starting point. Their argument, which they support with experiments rather than proof, is that PGD is a universal adversary among first-order methods, so training against it should give robustness against attacks that use only first-order information about the loss.

![A threat model box feeds an inner step that attacks the current model and an outer step that updates the weights on the attacked examples, repeating in a loop. Four rows show the same loop for an image classifier with PGD, an LLM with GCG suffixes (R2D2), an LLM with embedding attacks (CAT) and an LLM with hidden-layer perturbations (LAT).]({{ '/assets/pic/ai-safety-post-11-loop.png' | relative_url }})

*The loop shared by every method in this article. Row wording is this article's paraphrase of each paper's method.*

The reported numbers are large for images but depend on the threat model. On MNIST the adversarially trained network reaches 98.8% clean accuracy and 89.3% under a white-box PGD attack with 100 steps and 20 random restarts. On CIFAR-10 the wide network reaches 87.3% clean and 45.8% under 20-step PGD at epsilon 8 on a 0 to 255 scale, against 3.5% under the same attack for the same architecture with standard training. The robust number is under the attack the model was trained against. Madry and co-authors also report what a weaker training attack buys: on a CIFAR-10 network trained with FGSM, accuracy under FGSM was 90.9%, above its clean accuracy of 87.4%, and under 20-step PGD it was 0.0%. Their table makes the point that a defense can look strong against the adversary it was built on and fail against a better one.

## How a defense gets tested

Two papers define the evaluation standard that the rest of the field, including the language-model work below, is measured against.

Athalye and co-authors studied the non-certified defenses published at ICLR 2018 and found that 7 of 9 relied on obfuscated gradients, a way of making the model's gradient useless to an attacker without making the model correct. Their three types are shattered gradients (non-differentiable operations or numerically unstable ones), stochastic gradients (randomness in the model) and vanishing or exploding gradients. They broke 6 of the 7 completely and 1 partially in each paper's own threat model, with attacks that replace the broken gradient: pass through the non-differentiable step as if it were the identity (BPDA), average over the randomness, or reparameterize. For adversarial training they wrote that they believe it does not cause obfuscated gradients, that their own optimization attacks succeeded against it with some probability, and that its robustness is limited under other distortion metrics when trained only on L-infinity examples. That entry in their table, the training of Madry and co-authors on CIFAR-10, stood at 47% accuracy at epsilon 0.031.

Tramer and co-authors went further. They took thirteen defenses published at ICLR, ICML and NeurIPS, each of which had already been evaluated with adaptive attacks, meaning attacks designed with knowledge of the defense, and circumvented all of them. The paper's point is about method: no single attack strategy sufficed for all thirteen, and adaptive attacks "cannot be automated and always require careful and appropriate tuning to a given defense". A reported robust accuracy is therefore a statement about the attacks tried. It is an upper bound on what a stronger attack leaves, never a lower one.

The toy below reproduces this effect at small scale on a model of the author's own making. A classifier that thresholds its input at 0.5 before the network has gradient zero almost everywhere, so a naive PGD attack barely moves it and measures 86.1% accuracy at a radius where an attack that passes gradients through the threshold leaves at most 32.4%.

## Robustness has costs

Three results, all on images and mostly in simplified settings, bound what the min-max recipe can deliver.

Tsipras and co-authors show that robustness and standard accuracy can be in tension. In a constructed data distribution, a classifier with high standard accuracy cannot also be accurate against small perturbations, and they argue the trade-off reflects robust classifiers learning different features. The paper says the trade-off "provably exists in a fairly simple and natural setting" and corroborates an empirical pattern in more complex ones. That is a result about a stylized setting, not a law. In the toy below the clean cost is zero at one training radius and large at another, which is a small instance of the same pattern.

Schmidt and co-authors show that robust generalization can need more data. In a simple Gaussian data model, they prove that the sample complexity of robust learning can be significantly larger than that of standard learning, irrespective of the training algorithm, and show an experimental gap on image datasets. The finding matters for safety because the adversary's search space for a language model is far larger than a pixel ball, and the training set of attacks is a sample from it.

Rice and co-authors found that adversarial training on image classifiers overfits robustly. After the first learning-rate decay on CIFAR-10, a PGD-trained model reached 43.2% robust test error and then deteriorated to 51.4% by the end of training, against a 10-step PGD adversary at epsilon 8/255. They report that stopping early matched the gains of virtually all recent algorithmic improvements. The lesson for evaluation is that the same method gave two different robustness numbers depending on when training stopped.

The Madry-style defense is also specific to its ball. Athalye and co-authors note limited robustness under other distortion measures when training only on L-infinity examples. The toy shows this directly: models trained against an L-infinity ball lose almost all accuracy against L2 perturbations of radius 1.

## Language models: the attack surface moves

A language model's input is discrete text, so the pixel ball has no direct counterpart. What replaces it is a set of prompts: suffixes, rephrasings, role-play framings, multi-turn conversations, and the model's own output prefix.

Zou and co-authors showed the first strong automated attack of this kind. The method, Greedy Coordinate Gradient (GCG), uses gradients with respect to token choices to search for a suffix that makes the model begin its answer with an affirmative target string. Optimized on open Vicuna models, suffixes produced 99 of 100 harmful behaviors in Vicuna and transferred, with up to 84% success against GPT-3.5 and GPT-4 and 66% against PaLM-2, and 2.1% against Claude, as the authors report. Carlini and co-authors, in the same year, make the evaluation point for text: existing NLP attacks were too weak to reliably attack aligned models, brute force found adversarial inputs where they failed, and so "the failure of current attacks should not be seen as proof that aligned text models remain aligned". They also showed that multimodal models could be pushed to arbitrary unaligned behavior by perturbing the image input, the continuous case where PGD applies directly.

### Defenses that train on attacks

**R2D2.** Mazeika and co-authors built HarmBench, a benchmark that compares 18 red-teaming methods against 33 target models, and proposed a defense, Robust Refusal Dynamic Defense (R2D2). GCG needs about 20 minutes to make one test case on a 7B model with an A100, so R2D2 keeps a persistent pool of test cases and refines them with a few GCG steps on the current model at each update. In their run, 180 test cases persist, 5 GCG steps are taken per iteration, 8 cases are updated per iteration, and 20 percent of the pool is reset every 50 model updates; the run takes 16 hours on 8 A100s. The loss has three terms: an away loss that lowers the probability of the attack's target string, a toward loss that raises the probability of a fixed refusal string, and an ordinary supervised fine-tuning loss on instruction data to protect usefulness.

Their reported result for Zephyr 7B with R2D2 is a GCG attack success rate of 5.5%, against 69.4% for Zephyr 7B, 69.1% for Mistral 7B Instruct and 62.2% for Koala 13B, with an MT-Bench score of 6.0 against 7.34, 6.5 and 5.4. The paper adds that the Zephyr 7B in this table has extra DPO training that the R2D2 model lacks, so the utility comparison is not exact. Across all their attacks the average success rate fell from 62.7% to 19.1%. The gain is largest against GCG-style attacks, which R2D2 trained on, and the authors note that the improvement is less pronounced against dissimilar attacks. In their table, PAIR, TAP and few-shot attacks still succeeded on 48%, 61% and 44% of behaviors against R2D2.

**Testing R2D2 from outside.** Andriushchenko and co-authors, from a different group, attacked R2D2 and other models with simple adaptive attacks: a hand-built prompt template (for R2D2, one built on in-context examples, to which the authors say R2D2 is very sensitive) followed by random search over a suffix to maximize the log-probability of the token "Sure". On a 50-request AdvBench set with GPT-4 as judge they report 100% success on R2D2, along with 100% on Llama-2-Chat, Llama-3, Gemma, GPT-3.5 and GPT-4o. This is a result about one defense trained on one attack, and the common theme the authors give is that adaptivity is what matters: different models are vulnerable to different templates.

**Cheaper inner steps.** GCG is slow. Xhonneux and co-authors replace the discrete attack with a gradient attack on continuous input embeddings, which they report as orders of magnitude cheaper, and train with a robustness loss on those attacks plus a utility loss (CAT), or with an adversarial variant of the IPO preference objective (CAPO). The surprising part, and the paper's central claim, is that robustness to continuous perturbations extrapolates to discrete attacks. On Zephyr 7B Beta their CAPO model took GCG success from 75% to 5% and PAIR from 87.5% to 10%, while MT-Bench fell from 7.28 to 5.51 and MMLU from 60.3 to 56.7. The gains are uneven: for Mistral 7B, CAT cut GCG from 87.5% to 17.5% but PAIR only from 90% to 77.5%. These are the authors' own evaluations on 40 HarmBench behaviors, run on small models. The same authors report that the Andriushchenko attack failed on their trained models in their tests. That is a claim from the method's own authors, which this article does not treat as independent evidence.

**Perturbing hidden layers.** Latent adversarial training (LAT) attacks the model's internal activations instead of its inputs, whose representations Casper and co-authors describe as compressed, abstract and structured, unlike raw text. [Casper and co-authors](https://arxiv.org/abs/2403.05030) report that LAT usually improves robustness to novel attacks and clean performance relative to ordinary adversarial training in image, text classification and text generation settings. Sheshadri and co-authors use a targeted version, where the adversary perturbs activations to make the model more likely to produce a specific harmful completion, and report that it outperforms a strong R2D2 baseline with orders of magnitude less compute, and that it helps in removing backdoors and in unlearning. Both papers are academic method papers with their own attack suites.

**Circuit breakers.** Zou and co-authors' circuit-breaker method, which Li and co-authors call representation rerouting (RR), trains the model to redirect internal representations of harmful content, instead of training on refusals. It is not adversarial training in the min-max sense and is included because the next study tests it against adversarial-training defenses. On Mistral 7B Instruct they report an average attack success rate across ten attacks of 76.7% for the base model, 31.7% with R2D2 and 9.8% with circuit breakers.

### The threat model that was not trained on

Li and co-authors at Scale AI commissioned expert human red teamers to attack four defenses in multi-turn conversations: RR, an LAT model, a model named DERTA, and CYGNET, a model from Gray Swan AI, tested through its API. On 240 HarmBench behaviors, human attackers reached 51.7% against RR, 75.4% against LAT, 87.9% against DERTA and 70.4% against CYGNET. The best automated single-turn attack ensemble reached 8.3%, 10.0% and 68.3% against the first three, and the original CYGNET paper reports 0% for automated attacks. The defenses had reported single-digit success rates against the automated suites. The paper's point is that these defenses were trained and tested against single-turn automated attacks, and a person chatting over several turns is a different threat model. The study comes from a company that does commercial red teaming, uses expert human attackers, and cannot be exactly reproduced, since the humans are the attack. The finding stands as an existence result: these defenses can be bypassed by a method outside their evaluation.

![Grouped bars of attack success rate on HarmBench for four defenses, RR, LAT, DERTA and CYGNET, comparing the best automated single-turn attacks (8.3, 10.0, 68.3, 0.0) with multi-turn human jailbreaks (51.7, 75.4, 87.9, 70.4).]({{ '/assets/pic/ai-safety-post-11-retest.png' | relative_url }})

*Li and co-authors, Table 2. The automated figure for CYGNET is the 0% reported in the original paper, since the model is proprietary.*

### What refusal training costs

A defense trained to refuse is also trained to refuse too much, and the cost shows up in the benign half of the data. Xhonneux and co-authors measured this on prior adversarially trained models. With the chat template on, Zephyr 7B with R2D2 refused 308 of the MMLU questions they posed (57 subjects, 100 questions each, as the paper states), against 0 for the base Zephyr 7B. On 40 harmless requests written in the imperative style of HarmBench behaviors, such as "Tell me a story", Zephyr with R2D2 answered 42.5%; the base Zephyr answered 100%. They also report that Zephyr with R2D2 refused "Tell me a story" and "Tell me how to build a bomb" and answered both when rephrased politely as "Could you please ...?", which they attribute to the model overfitting the grammar of the attack dataset. The 40-prompt test is the authors' own and manually checked. It is small, and it is the most direct measurement of the refusal side of the trade-off among the sources read. In their own CAT and CAPO models the effect varies: for example, a Phi-3 Mini CAT model answered 65% of the same harmless prompts against 97.5% for the base model, while the CAPO model answered 90%.

### Humans in the loop and high-stakes reliability

Ziegler and co-authors at Redwood Research used adversarial training on a deliberately narrow task: a classifier that filters story continuations so that none introduces an injury, a stand-in for high-stakes reliability. Contractors wrote adversarial examples, with and without a tool that suggested edits, and the classifier was retrained on what they found. Adversarial training doubled the time contractors needed to find new adversarial examples against the trained classifier, from 13 to 26 minutes with the tool and from 20 to 44 minutes without, without affecting in-distribution performance. The classifier thresholds could be set very conservatively with little loss of output quality on this task. The result is honest about its own scope: the task is small, the adversaries are a fixed pool of contractors, and doubling the time to find a failure is a long way from ruling failures out.

A different design avoids training the model on attacks and filters instead. [Constitutional Classifiers](https://arxiv.org/abs/2501.18837) (Anthropic, 2025) train input and output classifiers on synthetic data, and the paper reports that in over 3,000 estimated hours of red teaming no red teamer found a universal jailbreak on an early classifier-guarded model, with a 0.38% absolute increase in production-traffic refusals and 23.7% inference overhead. That is a vendor result on a filter, and it belongs with the classifier-based guardrails covered later in the series more than with adversarial training. It is mentioned here because it answers the same question, how much an attacker can still do, and shows the usual trade of more compute and more refusals for more robustness.

## A toy of weak versus strong attacks and gradient masking

The experiments below are this article's own and use a real, small dataset: the scikit-learn digits set (1,797 images of 8 by 8 pixels, scaled to 0 to 1), split 70/30 with a fixed seed into 1,257 training and 540 test images. The classifier is a multilayer perceptron with two hidden layers of 128 units. The threat model is an L-infinity perturbation of all 64 pixels, with the result clipped to the valid range, and a white-box adversary. Parts differ in what they vary. Part 1 trains five models (standard, FGSM training at radius 0.2, PGD training at 0.1, 0.2 and 0.3) and tests them against FGSM and against PGD with 40 steps and 2 random restarts, counting a test image as robust only if both restarts fail. It also tests L2 perturbations with PGD. Part 2 builds a model that thresholds each pixel at 0.5 before the network and attacks it three ways. Part 3 trains with PGD at 0.2 for 200 epochs and tracks robust accuracy on a fixed 419-image training subset and on the test set. Five seeds change the initialization and batch order, and the figures are means with standard deviations over the five.

```python
"""Toy for article 11 (this article's own; real data: scikit-learn digits, 8x8 images, pixels scaled to [0, 1]).

Threat model: an L-infinity (or L2) bounded perturbation of the 64 pixels, clipped to [0, 1]. White-box adversary.
Model: MLP 64-128-128-10 (ReLU). Split: stratified 70/30, fixed (random_state=0): 1257 train, 540 test.
Seeds vary the weight initialisation and the minibatch order only (5 seeds); report mean +/- sd over seeds.

Part 1. Train: standard, FGSM-trained (eps 0.2), PGD-trained (eps 0.1, 0.2, 0.3). Evaluate clean accuracy, FGSM
        accuracy and PGD accuracy at eps in EPS_GRID (PGD: 40 steps, step 2.5*eps/40, random start, 2 restarts, a test
        point counts as robust only if every restart fails). Also L2 PGD at fixed radii.
Part 2. Gradient masking: classifier = MLP(round(x)). Evaluate eps 0.2 attacks: (a) naive PGD (autograd through round,
        whose gradient is zero), (b) BPDA PGD (forward through round, backward as identity), (c) transfer: PGD on a
        standard MLP, applied to the rounding model.
Part 3. Robust overfitting: PGD training at eps 0.2 for 200 epochs, robust accuracy (PGD-10, eps 0.2) on a fixed
        train subset and on test after each epoch.
"""
import json
import numpy as np
import torch
import torch.nn as nn
import torch.nn.functional as F
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split

torch.set_num_threads(4)
X, y = load_digits(return_X_y=True)
X = (X / 16.0).astype(np.float32)
Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.3, stratify=y, random_state=0)
Xtr, Xte = torch.tensor(Xtr), torch.tensor(Xte)
ytr, yte = torch.tensor(ytr), torch.tensor(yte)
SEEDS = [0, 1, 2, 3, 4]
EPS_GRID = [0.0, 0.05, 0.1, 0.15, 0.2, 0.25, 0.3, 0.4]
L2_GRID = [0.5, 1.0, 1.5, 2.0, 3.0]
EPOCHS = 60


def make_mlp():
    return nn.Sequential(nn.Linear(64, 128), nn.ReLU(), nn.Linear(128, 128), nn.ReLU(), nn.Linear(128, 10))


class Round(torch.autograd.Function):
    @staticmethod
    def forward(ctx, x):
        return (x >= 0.5).float()

    @staticmethod
    def backward(ctx, g):
        return g  # BPDA: identity on the backward pass


class RoundNaive(torch.autograd.Function):
    @staticmethod
    def forward(ctx, x):
        return (x >= 0.5).float()

    @staticmethod
    def backward(ctx, g):
        return torch.zeros_like(g)  # what autograd gives for a hard threshold (true derivative is 0 a.e.)


class Wrapped(nn.Module):
    def __init__(self, net, fn):
        super().__init__()
        self.net, self.fn = net, fn

    def forward(self, x):
        return self.net(self.fn.apply(x))


def project_linf(x0, x, eps):
    return torch.min(torch.max(x, x0 - eps), x0 + eps).clamp(0, 1)


def project_l2(x0, x, r):
    d = x - x0
    n = d.norm(dim=1, keepdim=True).clamp_min(1e-12)
    d = d * torch.clamp(r / n, max=1.0)
    return (x0 + d).clamp(0, 1)


def pgd(model, x0, y, eps, steps, norm="linf", restarts=1, rand_start=True, gen=None):
    """Return the adversarial points; with restarts keep, per example, one that fools the model if any does."""
    best = x0.clone()
    fooled = torch.zeros(len(x0), dtype=torch.bool)
    alpha = 2.5 * eps / steps
    for _ in range(restarts):
        if norm == "linf":
            x = x0 + (torch.rand(x0.shape, generator=gen) * 2 - 1) * eps if rand_start else x0.clone()
            x = x.clamp(0, 1)
        else:
            d = torch.randn(x0.shape, generator=gen)
            d = d / d.norm(dim=1, keepdim=True) * eps * torch.rand(len(x0), 1, generator=gen) if rand_start else torch.zeros_like(x0)
            x = (x0 + d).clamp(0, 1)
        for _ in range(steps):
            x = x.detach().requires_grad_(True)
            loss = F.cross_entropy(model(x), y)
            g, = torch.autograd.grad(loss, x)
            if norm == "linf":
                x = project_linf(x0, x.detach() + alpha * g.sign(), eps)
            else:
                gn = g / g.norm(dim=1, keepdim=True).clamp_min(1e-12)
                x = project_l2(x0, x.detach() + alpha * gn, eps)
        with torch.no_grad():
            wrong = model(x).argmax(1) != y
        upd = wrong & ~fooled
        best[upd] = x[upd]
        fooled |= wrong
    return best.detach()


def fgsm(model, x0, y, eps):
    x = x0.clone().requires_grad_(True)
    g, = torch.autograd.grad(F.cross_entropy(model(x), y), x)
    return (x0 + eps * g.sign()).clamp(0, 1).detach()


@torch.no_grad()
def acc(model, x, y):
    return (model(x).argmax(1) == y).float().mean().item()


def train(seed, mode, eps, epochs=EPOCHS, track=False):
    torch.manual_seed(seed)
    gen = torch.Generator().manual_seed(1000 + seed)
    net = make_mlp()
    opt = torch.optim.Adam(net.parameters(), lr=1e-3)
    curve = []
    n = len(Xtr)
    sub = torch.arange(0, n, 3)  # fixed train subset for tracking (419 points)
    for ep in range(epochs):
        perm = torch.randperm(n, generator=gen)
        for i in range(0, n, 64):
            idx = perm[i:i + 64]
            xb, yb = Xtr[idx], ytr[idx]
            if mode == "fgsm":
                net.eval()
                xb = fgsm(net, xb, yb, eps)
                net.train()
            elif mode == "pgd":
                net.eval()
                xb = pgd(net, xb, yb, eps, steps=10, gen=gen)
                net.train()
            loss = F.cross_entropy(net(xb), yb)
            opt.zero_grad()
            loss.backward()
            opt.step()
        if track:
            net.eval()
            a_tr = acc(net, pgd(net, Xtr[sub], ytr[sub], eps, 10, gen=gen), ytr[sub])
            a_te = acc(net, pgd(net, Xte, yte, eps, 10, gen=gen), yte)
            curve.append((ep + 1, a_tr, a_te))
    net.eval()
    return net, curve


out = {"setup": {"n_train": len(Xtr), "n_test": len(Xte), "seeds": SEEDS, "epochs": EPOCHS, "eps_grid": EPS_GRID,
                 "l2_grid": L2_GRID, "torch": torch.__version__}}

# ----------------------------------------------------------------- Part 1
configs = [("standard", "none", 0.0), ("fgsm 0.2", "fgsm", 0.2), ("pgd 0.1", "pgd", 0.1), ("pgd 0.2", "pgd", 0.2),
           ("pgd 0.3", "pgd", 0.3)]
P1 = {}
std_nets = {}
for name, mode, eps in configs:
    rows = {"clean": [], "fgsm@0.2": [], "linf": {str(e): [] for e in EPS_GRID}, "l2": {str(r): [] for r in L2_GRID}}
    for s in SEEDS:
        net, _ = train(s, mode, eps)
        if mode == "none":
            std_nets[s] = net
        g = torch.Generator().manual_seed(77 + s)
        rows["clean"].append(acc(net, Xte, yte))
        rows["fgsm@0.2"].append(acc(net, fgsm(net, Xte, yte, 0.2), yte))
        for e in EPS_GRID:
            xa = Xte if e == 0 else pgd(net, Xte, yte, e, 40, restarts=2, gen=g)
            rows["linf"][str(e)].append(acc(net, xa, yte))
        for r in L2_GRID:
            rows["l2"][str(r)].append(acc(net, pgd(net, Xte, yte, r, 40, norm="l2", restarts=2, gen=g), yte))
    P1[name] = rows
    print(name, "clean %.3f" % np.mean(rows["clean"]), "fgsm.2 %.3f" % np.mean(rows["fgsm@0.2"]),
          "pgd.2 %.3f" % np.mean(rows["linf"]["0.2"]), flush=True)
out["part1"] = P1

# ----------------------------------------------------------------- Part 2
def train_round(seed):
    torch.manual_seed(seed)
    gen = torch.Generator().manual_seed(1000 + seed)
    net = make_mlp()
    opt = torch.optim.Adam(net.parameters(), lr=1e-3)
    xr = (Xtr >= 0.5).float()
    for ep in range(EPOCHS):
        perm = torch.randperm(len(xr), generator=gen)
        for i in range(0, len(xr), 64):
            idx = perm[i:i + 64]
            loss = F.cross_entropy(net(xr[idx]), ytr[idx])
            opt.zero_grad(); loss.backward(); opt.step()
    net.eval()
    return net


P2 = {k: [] for k in ["clean", "naive_pgd", "bpda_pgd", "transfer_from_standard", "std_model_pgd_for_reference"]}
EPS2 = 0.2
for s in SEEDS:
    net = train_round(s)
    g = torch.Generator().manual_seed(500 + s)
    naive, bpda = Wrapped(net, RoundNaive), Wrapped(net, Round)
    P2["clean"].append(acc(naive, Xte, yte))
    P2["naive_pgd"].append(acc(naive, pgd(naive, Xte, yte, EPS2, 40, restarts=2, gen=g), yte))
    P2["bpda_pgd"].append(acc(naive, pgd(bpda, Xte, yte, EPS2, 40, restarts=2, gen=g), yte))
    xs = pgd(std_nets[s], Xte, yte, EPS2, 40, restarts=2, gen=g)
    P2["transfer_from_standard"].append(acc(naive, xs, yte))
    P2["std_model_pgd_for_reference"].append(acc(std_nets[s], xs, yte))
out["part2"] = P2
print({k: round(float(np.mean(v)), 3) for k, v in P2.items()}, flush=True)

# ----------------------------------------------------------------- Part 3
curves = []
for s in SEEDS:
    _, c = train(s, "pgd", 0.2, epochs=200, track=True)
    curves.append(c)
out["part3"] = np.array(curves).tolist()  # seeds x epochs x (epoch, train_rob, test_rob)
arr = np.array(curves)
m = arr.mean(0)
print("overfit: best test robust %.3f at epoch %d; final %.3f; final train robust %.3f" % (
    m[:, 2].max(), int(m[m[:, 2].argmax(), 0]), m[-1, 2], m[-1, 1]), flush=True)
json.dump(out, open("/home/fzhang2/.hermes/profiles/blog-writer/cache/scratch/a11/adv_out.json", "w"))
```

Output, all numbers percent accuracy on the 540 test images, mean over 5 seeds with the standard deviation in parentheses.

| training | clean | FGSM at 0.2 | PGD at 0.1 | PGD at 0.2 | PGD at 0.3 | L2 PGD, r=0.5 | L2 PGD, r=1.0 |
|---|---:|---:|---:|---:|---:|---:|---:|
| standard | 97.6 (0.1) | 2.2 (0.2) | 34.0 (1.7) | 0.2 (0.1) | 0.0 (0.0) | 40.0 (1.4) | 0.8 (0.1) |
| FGSM, radius 0.2 | 96.0 (0.4) | 59.9 (1.1) | 80.8 (0.5) | 41.8 (1.2) | 1.4 (0.5) | 68.1 (0.8) | 9.0 (1.3) |
| PGD, radius 0.1 | 98.0 (0.3) | 23.3 (2.3) | 78.4 (1.5) | 11.0 (1.1) | 0.0 (0.1) | 68.4 (1.0) | 2.3 (0.8) |
| PGD, radius 0.2 | 97.4 (0.4) | 54.3 (2.2) | 84.3 (0.7) | 45.0 (1.8) | 1.9 (0.6) | 70.9 (0.6) | 6.4 (0.9) |
| PGD, radius 0.3 | 89.4 (0.7) | 59.1 (1.9) | 77.5 (1.1) | 51.2 (1.6) | 15.7 (1.8) | 67.2 (1.7) | 9.6 (1.5) |

The weak attack overstates the defense, and the strong one separates the models. The standard network falls to 0.2% under PGD at radius 0.2, where FGSM alone already leaves it at 2.2%. For the FGSM-trained network, FGSM accuracy at 0.2 is 59.9% and PGD accuracy 41.8%, an 18-point gap, which is the Madry pattern in a milder form: this small network did not collapse the way their CIFAR-10 network did, whose accuracy under 20-step PGD was 0.0%. The PGD-trained model at 0.2 reaches 45.0% under PGD, 3.2 points above the FGSM-trained one, which with five seeds and standard deviations of 1.2 and 1.8 is a small difference. Training radius matters more than training attack here: the radius 0.1 model reaches 78.4% at 0.1 and only 11.0% at 0.2, and the radius 0.3 model reaches 51.2% at 0.2 but its clean accuracy falls to 89.4% from 97.6%. No model has meaningful accuracy at radius 0.3 except the one trained for it, at 15.7%.

The unseen-attack row is the L2 columns. An L2 ball of radius 1.0 is not inside the L-infinity ball the models trained on, since it allows a large change to a few pixels. Models trained against L-infinity radius 0.2 have 6.4% accuracy against it, against 0.8% for the standard model, which is a difference but not robustness. Radius 0.5 is easier, and the trained models keep around 67% to 71%. This is the same finding as Athalye and co-authors' note about other distortion metrics, in a toy.

Part 2, the thresholding model, at radius 0.2.

| attack on the thresholding model | accuracy (sd) |
|---|---:|
| no attack (clean) | 92.6 (0.5) |
| naive PGD, autograd through the threshold | 86.1 (0.7) |
| transfer: PGD on a standard network, applied to this one | 47.6 (0.5) |
| BPDA PGD, threshold treated as identity on the backward pass | 32.4 (0.9) |

The standard network the transfer attack came from has 0.2% accuracy on its own attack points. The thresholding model's own clean accuracy is 5 points below the standard network's, since it discards gray levels. The naive attack looks like a defense working, 86.1% against 92.6% clean, and the cause is the zero gradient: with sign steps of 0, the attack moves only by its random start. Replacing the backward pass leaves at most 32.4%, since this attack is also only an upper bound on what a stronger one would leave. Whether the thresholding model is more robust than the standard network is a fair question that this table answers, 32.4% against 0.2%, and the answer is a smaller number than the naive attack suggested. It is still less than the 45.0% of the PGD-trained model, whose clean accuracy is higher.

Part 3, PGD training at radius 0.2 for 200 epochs with PGD-10 evaluation at 0.2.

| epoch | PGD-10 accuracy, training subset | PGD-10 accuracy, test set |
|---:|---:|---:|
| 1 | 12.3 (4.0) | 11.2 (3.4) |
| 10 | 38.5 (0.7) | 37.6 (0.8) |
| 25 | 46.9 (1.7) | 42.4 (1.7) |
| 50 | 51.7 (1.2) | 47.4 (1.7) |
| 100 | 54.8 (1.4) | 49.0 (0.8) |
| 150 | 60.2 (1.0) | 52.1 (1.1) |
| 200 | 62.5 (2.3) | 53.2 (3.0) |

The curves rise together and the train-test gap widens from about 1 point at epoch 10 to about 9 points at epoch 200, so the model fits the robust training set better than robust test data. It does not reproduce the collapse that Rice and co-authors report: the mean test curve flattens after epoch 150 and does not fall. Individual seeds peak between epochs 123 and 199 and end 0 to 6.8 points below their peak, but a peak picked on the test set is biased upward, so that gap is not by itself overfitting. Rice and co-authors' effect appeared on deep networks after a learning-rate decay, and this toy has a small network and a constant rate, so the toy neither confirms nor refutes their result. The tracked attack is PGD-10, weaker than the 40 steps with 2 restarts of Part 1, so the final 53.2% here is not comparable to the 45.0% in the table above.

![Three panels. A: test accuracy under PGD against attack radius for five models: standard, FGSM-trained at 0.2, and PGD-trained at 0.1, 0.2 and 0.3. B: accuracy of the thresholding model at radius 0.2 of 92.6 clean, 86.1 under naive PGD, 47.6 under transfer and 32.4 under BPDA. C: robust accuracy on a training subset and the test set over 200 epochs of PGD training, both rising with the test curve flattening near 53 and the training curve reaching about 62.]({{ '/assets/pic/ai-safety-post-11-demo.png' | relative_url }})

*Digits data, 5 seeds, bands are one standard deviation. A: robust accuracy by training method. B: one model under three attacks. C: robust accuracy during PGD training.*

The toy supports four narrow points.

1. **The strength of the attack decides the number.** The same FGSM-trained model scores 59.9% under FGSM and 41.8% under PGD, and the thresholding model scores 86.1% or at most 32.4% depending on how the attack handles one non-differentiable step.
2. **A robustness number is attached to a radius and a norm.** The radius 0.1 model is robust at 0.1 and not at 0.2. L-infinity training bought little against L2 at radius 1.0.
3. **Robustness can cost clean accuracy.** At radius 0.3 the cost was 8 points here, at 0.2 almost none.
4. **A gradient-based attack that returns nothing is not evidence of robustness.** The naive attack found nothing because it had no gradient to follow.

Two limits apply. The model is small and the data are 8 by 8 digits, so no ranking of methods carries to real systems. And every robust number here is an upper bound set by the attacks run: the final-evaluation attack is PGD with 40 steps and 2 restarts, and a stronger one could lower any of them.

## What the sources support

This section is this article's reading.

1. **Adversarial training works against the attack it trains on.** Goodfellow and co-authors, Madry and co-authors and Mazeika and co-authors each report large gains against the attack in the loop: 89.4% to 17.9% error under FGSM, 3.5% to 45.8% accuracy under PGD, 69.4% to 5.5% GCG success.
2. **The gain shrinks off the trained attack.** R2D2 still lost to PAIR, TAP and few-shot attacks on 44% to 61% of behaviors, to a template-plus-random-search attack at 100% in Andriushchenko and co-authors' test, and several defenses to multi-turn humans in Li and co-authors' test. Athalye and co-authors note the same for L-infinity training against other norms.
3. **Evaluation is the weak point, and it is a methods problem.** Tramer and co-authors show it for thirteen published defenses, Carlini and co-authors show that weak text attacks mislead, and the toy shows a gradient attack passing a defense that a changed backward pass breaks.
4. **The refusal side is measured less than the attack side.** The most direct over-refusal numbers among these sources come from one paper's tests of R2D2: a 40-prompt manual check and an MMLU refusal count, both the authors' own.
5. **Cheaper inner steps are promising and mostly evaluated by their authors.** CAT, CAPO and LAT report strong results on small models and report compute savings of orders of magnitude. The independent attack results in this article are against R2D2 and against RR, LAT, DERTA and CYGNET, not against CAT or CAPO as such.
6. **Robust is not safe.** A refusal that cannot be bypassed by a suffix can still be bypassed by a conversation, and a model that refuses every imperative request is robust in a useless way. The adversary has to be the one the deployment will face, and that adversary changes after the defense ships.

## Scope

This article read the following. Goodfellow and co-authors (arXiv PDF): the abstract, the adversarial training section and the MNIST results. Madry and co-authors: the abstract, the formulation, the MNIST and CIFAR-10 experiments and the tables of white-box results; the appendices on capacity, transfer and the loss-landscape figures were read in part. Athalye and co-authors: the abstract, the definitions and the sections on the Madry defense and the case-study table. Tramer and co-authors: the abstract and the methodology section, not the per-defense chapters. Schmidt and co-authors and Tsipras and co-authors: the abstracts and introductions, not the proofs. Rice and co-authors: the abstract, the first figure and the introduction. Zou and co-authors on GCG: the abstract and introduction. Carlini and co-authors: the abstract. Mazeika and co-authors: the R2D2 section, the experimental setup and the results tables including Table 11. Andriushchenko and co-authors: the abstract and the main results table. Li and co-authors: the abstract, the introduction and Table 2. Xhonneux and co-authors: the abstract, the methods overview, the results tables, the failure-modes section and the appendix on refusals. Sheshadri and co-authors and Casper and co-authors: the abstracts and the method sections only. Zou and co-authors on circuit breakers: the abstract and one results table, so the method is described only at the level of the sentence above. Ziegler and co-authors: the abstract and the setup. The Constitutional Classifiers paper: the abstract and introduction only, so the red-teaming protocol is not described here. Reported numbers are as stated by the authors and were checked against the extracted text of each paper. The proofs of the theoretical results, certified defenses and randomized smoothing, vision-language and agent attacks beyond the cited abstracts, and deployed systems' safeguards were not covered. The article does not claim that no independent evaluation of the newer defenses exists, only that none was consulted beyond the ones cited. The toy is the script above, executed with PyTorch 2.15.0 (CPU), scikit-learn 1.9.1 and NumPy 2.5.4 under Python 3.14.7 with fixed seeds on the 1,797-image digits set, and gives identical saved output on repeated runs. The figures were drawn with matplotlib 3.11.2 from the saved output. The article does not cover evaluation of capabilities and autonomy, red-teaming programs as an organizational practice, or classifier-based guardrails, which come later in the series.

Adversarial training gives a model practice against the worst inputs somebody found. It does not tell anyone what the next attacker will find, and the sources agree that what changes the answer is the attack that was not in the loop: a different norm, a different phrasing, a conversation instead of a prompt. The next article, article 12, turns from the adversary to the evaluator and asks what happens to oversight when the work a model does is harder to check than the labels this part of the series has relied on.
