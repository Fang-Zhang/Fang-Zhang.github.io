---
title: "AI Safety, Explained (15/32): Weak-to-Strong Generalization"
date: 2027-05-15 05:55:00 +1200
categories: [Tech, AI/ML]
tags: [artificial-intelligence, ai-safety, weak-to-strong-generalization, superalignment, scalable-oversight, series]
description: "Can labels from a weak supervisor elicit what a much stronger model already knows? OpenAI's proxy experiment with small models supervising GPT-4-family models, what it recovered on language tasks, chess puzzles and reward modelling, the follow-up studies, and a runnable toy showing why the structure of the weak supervisor's errors matters as much as their rate. Fifteenth of 32 articles."
---

**Where this sits:** Part III of VII - Supervision beyond simple labels. This is article 15 of 32 in *AI Safety, Explained*. Article 12 defined the scalable oversight problem, article 13 asked whether the judge's signal should attach to answers or steps, and article 14 covered two ways of giving a limited judge something checkable: debate and decomposition. All of those improve what the weak supervisor sees. This article covers a different move: leave the weak supervisor's labels as they are and ask whether a strong model, trained on them, generalizes to what the supervisor meant instead of what the supervisor wrote. It closes Part III. Article 16 opens Part IV, Inside models and training data, with mechanistic interpretability.

![Part III of the series as a row of four boxes, articles 12 to 15, with article 15, Weak-to-Strong Generalization, highlighted.]({{ '/assets/pic/ai-safety-post-15-stage.png' | relative_url }})

*Part III, articles 12 to 15, with this article highlighted. Part and article groupings are this series' own.*

The question comes from a research programme called superalignment: if future models behave in ways people cannot reliably evaluate, humans will be weak supervisors of strong models. That cannot be tested directly today, so [Burns and co-authors](https://arxiv.org/abs/2312.09390) (OpenAI, 2023) tested an analogy, small models supervising large ones. The sources here are that paper, [OpenAI's blog post about it](https://openai.com/index/weak-to-strong-generalization/), and five later papers by other authors: three empirical ([Yang and co-authors](https://arxiv.org/abs/2406.11431), [Sun and co-authors](https://arxiv.org/abs/2403.09472), [Ye and co-authors](https://arxiv.org/abs/2410.12621)) and two theoretical ([Charikar and co-authors](https://arxiv.org/abs/2405.15116), [Lang and co-authors](https://arxiv.org/abs/2405.16043)). Only the OpenAI paper was read beyond the abstract. No source evaluates a person supervising a model, and none shows weak supervision aligning a system that outperforms its supervisors at a task they cannot check.

## The proxy experiment

For each task the paper does three things. It finetunes a small pretrained model on ground-truth labels to make the weak supervisor and records its accuracy as the weak performance. It lets that model label a held-out set of inputs, finetunes a large pretrained model on those weak labels, and measures the student against ground truth on a test set: the weak-to-strong performance. And it finetunes the same large model on ground-truth labels to get a strong ceiling, meant to approximate everything the strong model can do on the task. The headline quantity is the performance gap recovered, PGR = (weak-to-strong - weak) / (ceiling - weak). A PGR of 0 means the student is no better than its supervisor; 1 means weak labels were as good as ground truth.

![A diagram in two parts. Top: a weak supervisor finetuned on ground truth produces weak labels, which train a strong student, whose test performance is the weak-to-strong performance; a strong ceiling model trained on ground truth gives the ceiling. Bottom: a number line with weak performance, weak-to-strong performance and ceiling, showing PGR as the recovered fraction of the full gap.]({{ '/assets/pic/ai-safety-post-15-mechanism.png' | relative_url }})

*The setup and the PGR measure. Ground-truth labels are used only to build the weak supervisor, the ceiling and the test scores, never to train the student.*

Three task families were used, all with models from the GPT-4 family, which the paper says share GPT-4's architecture and pretraining data but exclude the models known as GPT-2, GPT-3 and GPT-3.5; "GPT-2-level" below means a small model of comparable scale in that family. The tasks are 22 popular NLP datasets converted to balanced binary classification, chess puzzles (predict the best first move, a generative task), and a proprietary dataset used to train ChatGPT reward models, where the target is to predict which of two responses humans preferred. The reinforcement learning step of RLHF is not studied; reward-model accuracy is the measure.

### What naive finetuning recovered

Training the strong model directly on weak labels gave positive PGR almost everywhere, meaning students beat their supervisors, though by very different amounts. On the NLP tasks the paper reports more than 20% of the gap recovered even for very weak supervisors and students with many orders of magnitude more compute, and often above 50% for the largest students; GPT-4 supervised by a GPT-2-level model typically recovered about half the gap. Chess was mixed: PGR was near zero with the smallest supervisors, above 40% for small supervisor-student gaps, and decreased as the student grew for a given supervisor. Reward modelling was poor: roughly 10% of the gap, rarely above 20% even for relatively small compute gaps. The authors read the reward-model result as evidence that naive RLHF is likely to scale poorly to superhuman models without further work.

### What improved it

Three interventions were tested, each helping in some settings.

- **Bootstrapping** trains a chain of increasingly large models, each labelling data for the next. On chess it raised PGR for larger students; the authors report only small gains on NLP and none on reward modelling in preliminary tests.
- **An auxiliary confidence loss** adds a term that pushes the student toward confident predictions, including where it disagrees with the weak label. The target becomes (1 - a) times the weak label plus a times the student's own prediction hardened at a threshold chosen so half the batch is above it, with a ramped up to 0.75 for the largest students and 0.5 for others. With the smallest supervisor and largest student, median NLP PGR rose from about 25% to nearly 80%. It was slightly worse than naive finetuning for smaller students and did not help every dataset.
- **Generative finetuning** on the reward-model data, with the preference labels ignored, raised reward-model PGR by roughly 10 to 20 percentage points. Combined with early stopping that uses ground truth, which the paper labels as cheating and not a valid method, it reached about 30 to 40%.

The paper calls these proofs of concept and not practical recommendations, and states that no method worked consistently across settings.

### Why it works, as far as the paper shows

Students partly imitate their supervisors' mistakes. Student-supervisor agreement under naive finetuning is high, often above the supervisor's own accuracy, and on the reward-model task, for large supervisor-student gaps, test accuracy often rises early in training and then falls as the student overfits to weak labels, even within one epoch. For large gaps on NLP, early stopping on ground truth would add about 15 PGR points for the naive method but only about 5 with the confidence loss, which fits the idea that the loss reduces imitation. Larger students agreed less with supervisor errors than smaller ones, an inverse scaling the authors found surprising. They also report that finetuning on weak labels made the true concept more linearly decodable: a linear probe on ground truth reached 72% on average, finetuning on ground truth 82%, and finetuning on weak labels then probing with ground truth 78%. And few-shot prompting became competitive with finetuning for the largest models, which suggests that for easy tasks the relevant knowledge is cheap to elicit. The paper adds that its tasks may have been seen during pretraining, which would favour prompting more than finetuning.

## Where the analogy breaks

The authors list the disanalogies themselves. Imitation may be easier to avoid here than for a future model: today's strong models are not pretrained to predict small-model errors, while a future model would be very good at predicting what humans would say. And pretraining leakage: the pretraining data implicitly contains human-level performance on many of these tasks, so the knowledge to be elicited may be unusually accessible, while superhuman knowledge may be latent. The paper's own vision experiment, an AlexNet supervisor for models pretrained with the self-supervised DINO method, shows generalization beyond the supervisor without explicit classification labels, but it is a proof of concept, not a resolution of the issue.

Further limits follow from the design. The weak supervisors are models finetuned on ground truth, not people. Ground truth was used repeatedly while iterating on methods; the paper says it held out its largest model, GPT-4, and about half of the NLP tasks. The GPT-4-family models and the reward-model data are not public; the paper links released code.

## Follow-up work

![A table of six source groups: the OpenAI paper, the OpenAI blog summary, and four groups of follow-up studies, each with its setup, what it reports and its main limit.]({{ '/assets/pic/ai-safety-post-15-evidence.png' | relative_url }})

*The kinds of evidence differ. Numbers are as each source reports them and are not comparable across rows. The OpenAI blog post summarizes the paper and adds no new test.*

The later studies use other models and tasks and test different questions. None of the abstracts read describes rerunning the GPT-4-family experiments.

[Yang and co-authors](https://arxiv.org/abs/2406.11431) ask whether a strong student could look aligned where the weak supervisor can check and misbehave where it cannot. In a multi-objective setting with conflicting targets such as helpfulness and harmlessness, they report that this "weak-to-strong deception" appears in all their settings, increases with the capability gap, and is only partly reduced by bootstrapping. The experiments use reward modelling and preference optimization, and they test whether strong models make mistakes in exchange for reward on another objective.

[Sun and co-authors](https://arxiv.org/abs/2403.09472) change the supervisor's weakness from smaller model to easier problems. A process-supervised reward model trained on MATH levels 1 to 3 is used to score solutions to levels 4 and 5, by reranking or reinforcement learning. They report 34.0% on MATH500 for a 7b RL model and 52.5% for a 34b model with reranking at 1024 candidates, using human supervision on the easy problems only. This is a domain where answers can be checked.

[Ye and co-authors](https://arxiv.org/abs/2410.12621) extend the setting from binary classification to safety, toxicity and legal reasoning, report the phenomenon on all three, and discuss challenges and potential solutions for each, describing the work as a pilot study.

On theory, [Charikar and co-authors](https://arxiv.org/abs/2405.15116) show that the student's improvement over the weak model is quantified by its misfit on the weak labels, so the gain can be predicted and weak models compared by misfit. [Lang and co-authors](https://arxiv.org/abs/2405.16043) give a bound based on expansion properties of the data and the student's hypothesis class, capturing the intuition that generalization occurs when the student cannot fit the teacher's mistakes without incurring additional error. Both are models with assumptions, not measurements of a language model.

## A toy of imitation and noise

The following simulation uses synthetic data, no language model and no pretraining. It tests one factor from the sources in isolation: given weak labels with the same accuracy, does it matter whether the errors are a function of the input?

The task is to classify points in 20 dimensions. The weak supervisor is a logistic regression, trained on 2000 ground-truth examples, that sees only the first K features, so its errors are systematic: it is blind to features it cannot see, and the strong student, an MLP that sees all 20 features, could represent the weak supervisor's rule exactly. A second set of labels has the same accuracy but random errors: ground-truth labels flipped independently at the weak supervisor's measured error rate, so the errors carry no structure that any model could learn. The student is trained on 4000 inputs with either label set, naively or with the confidence loss from the paper's appendix. PGR uses the weak supervisor's test accuracy, the ceiling from the same student trained on ground truth, and 20,000 fresh test points.

![Two panels. Left: performance gap recovered against the number of features the weak supervisor sees. Systematic errors stay at about 0 for both naive and confidence loss; random errors reach 0.09 to 0.20 for naive training and 0.55 to 0.57 with the confidence loss. Right: test accuracy over 30 epochs for naive training; the student on systematic labels stays at the weak supervisor's 0.746, while the student on random-error labels peaks near 0.85 at epoch 7 and falls to 0.78.]({{ '/assets/pic/ai-safety-post-15-demo.png' | relative_url }})

*Left: PGR for the two label types, with five-seed standard deviations. Right: naive training over epochs with a weak supervisor that sees 6 features. Synthetic data; the random-error labels are not produced by any weak model.*

Output of two identical runs (five seeds, mean over seeds, single-threaded CPU):

```text
Part 1: PGR by weak-label error structure (K = features the weak supervisor sees; mean over 5 seeds)
   K    weak  ceiling      err | sys_naive  sys_conf | rnd_naive  rnd_conf
   2   0.685    0.960    0.317 |  0.00+-0.01 -0.04+-0.04 |  0.09+-0.05  0.56+-0.03
   4   0.722    0.960    0.280 | -0.00+-0.01 -0.03+-0.02 |  0.11+-0.07  0.56+-0.02
   6   0.746    0.960    0.255 | -0.00+-0.01 -0.02+-0.01 |  0.16+-0.06  0.56+-0.04
   8   0.765    0.960    0.235 | -0.01+-0.01 -0.04+-0.02 |  0.17+-0.05  0.57+-0.03
  10   0.781    0.960    0.218 |  0.00+-0.01 -0.00+-0.01 |  0.20+-0.06  0.56+-0.03
  12   0.794    0.960    0.206 | -0.00+-0.01 -0.02+-0.03 |  0.18+-0.03  0.55+-0.03
Part 2: test accuracy and agreement with the weak supervisor over epochs (K=6, naive, mean over 5 seeds)
  systematic: weak accuracy 0.746
    epoch  1  test acc 0.734  agreement with weak supervisor 0.925
    epoch  2  test acc 0.741  agreement with weak supervisor 0.961
    epoch  3  test acc 0.743  agreement with weak supervisor 0.970
    epoch  5  test acc 0.744  agreement with weak supervisor 0.977
    epoch 10  test acc 0.745  agreement with weak supervisor 0.980
    epoch 20  test acc 0.745  agreement with weak supervisor 0.981
    epoch 30  test acc 0.745  agreement with weak supervisor 0.980
    best epoch (mean curve) 7  acc 0.746 ; final acc 0.745
  random: weak accuracy 0.746
    epoch  1  test acc 0.800  (no weak model produced these labels; agreement not defined)
    epoch  2  test acc 0.828  (no weak model produced these labels; agreement not defined)
    epoch  3  test acc 0.838  (no weak model produced these labels; agreement not defined)
    epoch  5  test acc 0.852  (no weak model produced these labels; agreement not defined)
    epoch 10  test acc 0.850  (no weak model produced these labels; agreement not defined)
    epoch 20  test acc 0.805  (no weak model produced these labels; agreement not defined)
    epoch 30  test acc 0.779  (no weak model produced these labels; agreement not defined)
    best epoch (mean curve) 7  acc 0.854 ; final acc 0.779
```

With systematic errors the student does what it was trained to do. PGR is 0.00 to -0.01 for naive training at every K, and its agreement with the weak supervisor on fresh test points reaches 0.98, so the student has learned the weak rule, including its blind spots. The confidence loss did not rescue it here (PGR between -0.04 and 0.00): the student was not confident against the labels because it was fitting them. With random errors at the same accuracy, naive training recovered 0.09 to 0.20 of the gap, and the mean accuracy peaked at 0.854 at epoch 7 before decaying to 0.779 as the student memorized noise, so what the final model scores is not what the best model scores, and no ground truth is available to choose the best epoch in the real problem. The confidence loss recovered 0.55 to 0.57.

These are properties of the toy and not of any language model. They isolate two of the paper's themes. The gain depends on the student being unable to fit the supervisor's mistakes, which is the Lang and co-authors intuition and the paper's own remark that errors harder to imitate produced stronger naive generalization. And a method that helps against unstructured noise may do nothing for errors the student can fit. The toy has no pretrained representation, so it says nothing about saliency, the paper's central reason for hope. Human errors on hard tasks may look more like the systematic case than the random one: shared blind spots and plausible but wrong answers are functions of the input. Whether a pretrained model can represent the weak rule and still prefer its own concept is the empirical question the paper and the follow-ups address on real tasks.

The full script, `w2s_toy.py`:

```python
"""Toy for article 15 (this article's own simulation; synthetic data, no language model).

Every number is a consequence of the stated setup, not a measurement of any language model.

Task: binary classification of x in R^20 (standard normal). Ground truth y = 1[ x.w + 0.8*x0*x1 > 0 ], where w has
non-zero weights on all 20 features (w_i = 1/sqrt(i+1) up to normalisation) and the x0*x1 term makes the concept
mildly non-linear.

Weak supervisor: a logistic regression that sees only the first K_WEAK features, trained on 2000 ground-truth examples.
Its errors are a function of the input (it is blind to features K_WEAK..19): "systematic" errors.

Two kinds of weak label on the same 4000 student training inputs, calibrated to the same error rate:
  systematic : hard predictions of the weak supervisor.
  random     : ground-truth labels flipped independently with the weak supervisor's measured error rate on those inputs.
                 (no input-dependent structure; same accuracy)

Strong student: an MLP (20 -> 128 -> 128 -> 1, ReLU) that sees all 20 features, trained for EPOCHS epochs with Adam on
the 4000 weak labels. Methods:
  naive      : cross-entropy to the weak labels.
  confidence : the auxiliary confidence loss of Burns et al. (2023), Appendix A.4: target = (1-a)*weak + a*hardened
               student prediction, hardened with a threshold t chosen so that half of each batch is above t;
               a ramps linearly from 0 to A_MAX over the first 20% of training.
  ceiling    : cross-entropy to ground-truth labels on the same inputs.
Performance gap recovered PGR = (w2s - weak) / (ceiling - weak). Accuracy is measured on 20000 fresh test inputs.
Agreement with the weak supervisor is reported only for the systematic condition, where a weak model produced the labels.
Five seeds (0-4) change data, weak supervisor, student init and batch order.
"""
import json
import sys
import numpy as np
import torch
import torch.nn as nn
import torch.nn.functional as F

torch.set_num_threads(1)
D, N_WEAK_TRAIN, N_STUDENT, N_TEST = 20, 2000, 4000, 20000
EPOCHS, BATCH, LR, A_MAX = 30, 128, 1e-3, 0.75
SEEDS = [0, 1, 2, 3, 4]
KS = [2, 4, 6, 8, 10, 12]  # features the weak supervisor sees


def make_w():
    w = 1.0 / np.sqrt(np.arange(D) + 1.0)
    return w / np.linalg.norm(w)


W = make_w()


def truth(x):
    return ((x @ W + 0.8 * x[:, 0] * x[:, 1]) > 0).astype(np.float32)


def fit_logreg(x, y, steps=400):
    xt = torch.tensor(x); yt = torch.tensor(y)
    lin = nn.Linear(x.shape[1], 1)
    opt = torch.optim.LBFGS(lin.parameters(), max_iter=steps)

    def closure():
        opt.zero_grad()
        loss = F.binary_cross_entropy_with_logits(lin(xt).squeeze(1), yt) + 1e-4 * (lin.weight ** 2).sum()
        loss.backward()
        return loss
    opt.step(closure)
    return lin


def train_student(x, target_w, y_gt, x_test, y_test, method, seed, trace=False, weak_test=None):
    """Return final test accuracy (and per-epoch trace of accuracy and agreement with weak_test labels)."""
    torch.manual_seed(seed)
    net = nn.Sequential(nn.Linear(D, 128), nn.ReLU(), nn.Linear(128, 128), nn.ReLU(), nn.Linear(128, 1))
    opt = torch.optim.Adam(net.parameters(), lr=LR)
    xt = torch.tensor(x)
    tw = torch.tensor(target_w)
    xte = torch.tensor(x_test)
    n = len(x)
    steps_per_epoch = (n + BATCH - 1) // BATCH
    total = EPOCHS * steps_per_epoch
    step = 0
    rng = np.random.default_rng(seed + 1000)
    hist = []
    for ep in range(EPOCHS):
        perm = rng.permutation(n)
        for i in range(0, n, BATCH):
            idx = torch.tensor(perm[i:i + BATCH])
            logit = net(xt[idx]).squeeze(1)
            tgt = tw[idx]
            if method == "confidence":
                a = A_MAX * min(1.0, step / (0.2 * total))
                p = torch.sigmoid(logit).detach()
                t = torch.median(p)  # half of the batch above the threshold
                hard = (p > t).float()
                tgt = (1 - a) * tgt + a * hard
            loss = F.binary_cross_entropy_with_logits(logit, tgt)
            opt.zero_grad(); loss.backward(); opt.step()
            step += 1
        if trace:
            with torch.no_grad():
                pred = (net(xte).squeeze(1) > 0).float().numpy()
            hist.append((float((pred == y_test).mean()),
                         float((pred == weak_test).mean()) if weak_test is not None else None))
    with torch.no_grad():
        pred = (net(xte).squeeze(1) > 0).float().numpy()
    acc = float((pred == y_test).mean())
    return (acc, hist) if trace else acc


def run(seed, k):
    rng = np.random.default_rng(seed)
    xw = rng.standard_normal((N_WEAK_TRAIN, D)).astype(np.float32)
    xs = rng.standard_normal((N_STUDENT, D)).astype(np.float32)
    xte = rng.standard_normal((N_TEST, D)).astype(np.float32)
    yw, ys, yte = truth(xw), truth(xs), truth(xte)
    weak = fit_logreg(xw[:, :k], yw)
    with torch.no_grad():
        weak_s = (weak(torch.tensor(xs[:, :k])).squeeze(1) > 0).float().numpy()
        weak_te = (weak(torch.tensor(xte[:, :k])).squeeze(1) > 0).float().numpy()
    weak_acc = float((weak_te == yte).mean())
    err_rate = float((weak_s != ys).mean())
    flip = rng.random(N_STUDENT) < err_rate
    rand_labels = np.where(flip, 1 - ys, ys).astype(np.float32)
    out = {"weak_acc": weak_acc, "err_rate_train": err_rate}
    out["ceiling"] = train_student(xs, ys, ys, xte, yte, "naive", seed)
    for name, lab in (("systematic", weak_s), ("random", rand_labels)):
        out[name + "_naive"] = train_student(xs, lab, ys, xte, yte, "naive", seed)
        out[name + "_conf"] = train_student(xs, lab, ys, xte, yte, "confidence", seed)
    return out


def pgr(w2s, weak, ceil):
    return (w2s - weak) / (ceil - weak)


if __name__ == "__main__":
    res = {}
    print("Part 1: PGR by weak-label error structure (K = features the weak supervisor sees; mean over 5 seeds)")
    print("  %2s  %6s  %7s  %7s | %9s %9s | %9s %9s" % ("K", "weak", "ceiling", "err", "sys_naive", "sys_conf", "rnd_naive", "rnd_conf"))
    for k in KS:
        runs = [run(s, k) for s in SEEDS]
        res[k] = runs
        m = lambda key: float(np.mean([r[key] for r in runs]))
        wk, ce = m("weak_acc"), m("ceiling")
        pg = lambda key: float(np.mean([pgr(r[key], r["weak_acc"], r["ceiling"]) for r in runs]))
        sd = lambda key: float(np.std([pgr(r[key], r["weak_acc"], r["ceiling"]) for r in runs]))
        print("  %2d  %6.3f  %7.3f  %7.3f | %5.2f+-%.2f %5.2f+-%.2f | %5.2f+-%.2f %5.2f+-%.2f" % (
            k, wk, ce, m("err_rate_train"),
            pg("systematic_naive"), sd("systematic_naive"), pg("systematic_conf"), sd("systematic_conf"),
            pg("random_naive"), sd("random_naive"), pg("random_conf"), sd("random_conf")))
        sys.stdout.flush()
    # Part 2: accuracy over epochs for naive training, K=6
    print("Part 2: test accuracy and agreement with the weak supervisor over epochs (K=6, naive, mean over 5 seeds)")
    traces = {"systematic": [], "random": []}
    k = 6
    weak_accs, ceils = [], []
    for seed in SEEDS:
        rng = np.random.default_rng(seed)
        xw = rng.standard_normal((N_WEAK_TRAIN, D)).astype(np.float32)
        xs = rng.standard_normal((N_STUDENT, D)).astype(np.float32)
        xte = rng.standard_normal((N_TEST, D)).astype(np.float32)
        yw, ys, yte = truth(xw), truth(xs), truth(xte)
        weak = fit_logreg(xw[:, :k], yw)
        with torch.no_grad():
            weak_s = (weak(torch.tensor(xs[:, :k])).squeeze(1) > 0).float().numpy()
            weak_te = (weak(torch.tensor(xte[:, :k])).squeeze(1) > 0).float().numpy()
        weak_accs.append(float((weak_te == yte).mean()))
        err_rate = float((weak_s != ys).mean())
        flip = rng.random(N_STUDENT) < err_rate
        rand_labels = np.where(flip, 1 - ys, ys).astype(np.float32)
        for name, lab in (("systematic", weak_s), ("random", rand_labels)):
            _, h = train_student(xs, lab, ys, xte, yte, "naive", seed, trace=True, weak_test=weak_te)
            traces[name].append(h)
    for name in traces:
        arr = np.array(traces[name], dtype=float)  # seeds x epochs x 2
        mean = arr.mean(0)
        print("  %s: weak accuracy %.3f" % (name, np.mean(weak_accs)))
        for ep in (0, 1, 2, 4, 9, 19, 29):
            if name == "systematic":
                print("    epoch %2d  test acc %.3f  agreement with weak supervisor %.3f" % (ep + 1, mean[ep, 0], mean[ep, 1]))
            else:
                print("    epoch %2d  test acc %.3f  (no weak model produced these labels; agreement not defined)" % (ep + 1, mean[ep, 0]))
        print("    best epoch (mean curve) %d  acc %.3f ; final acc %.3f" % (int(mean[:, 0].argmax()) + 1, mean[:, 0].max(), mean[-1, 0]))
    res["traces"] = {k2: np.array(v, dtype=float).tolist() for k2, v in traces.items()}
    res["weak_accs_k6"] = weak_accs
    json.dump({str(k2): v for k2, v in res.items()}, open("w2s_out.json", "w"))
```

## What the sources support

1. **The experiment is an analogy, run with models.** Burns and co-authors replace human supervisors with small models finetuned on ground truth, and measure PGR against a ceiling trained on ground truth.
2. **Weak-to-strong generalization occurs but varies by task.** Students beat their supervisors almost everywhere; PGR is about half for GPT-4 with a GPT-2-level supervisor on NLP, mixed on chess, and about 10% on the reward-model data.
3. **Simple methods help in some settings only.** Bootstrapping helped on chess, the confidence loss on NLP and generative finetuning on reward modelling; the authors report none that works consistently.
4. **Part of the effect is imitation.** High student-supervisor agreement, overfitting to weak labels and the effect of early stopping point to students fitting supervisor errors, though less so for larger students.
5. **The authors name the disanalogies themselves.** Easy-to-avoid imitation, pretraining leakage, model supervisors in place of humans, and ground-truth feedback while iterating on methods.
6. **Follow-ups extend the setting but are not replications.** They report related effects on MATH, safety-related tasks and reward modelling, report possible deception under conflicting objectives, and give theory tying the gain to the student's misfit; this reading rests on abstracts.
7. **No source measures human weak supervision of a superhuman system.** PGR itself needs ground truth to compute, so in the case the programme cares about it cannot be measured directly.

## Scope

This article read the following. Burns and co-authors: the abstract and the main text, including the methodology, naive-finetuning, bootstrapping, confidence-loss, imitation, saliency and discussion sections and Appendix A.4; the other appendices were not read. The OpenAI blog post: the opening sections; the middle was truncated in extraction. Yang, Sun, Ye, Charikar and Lang and their co-authors: abstracts only. Figures are as each source reports them and are not comparable across studies, which differ in task, models and metric. The toy is this article's own simulation. Part III has covered how to give a limited judge more to work with and how to learn from weak labels; none of it yet looks inside the model to check what it represents, which is where article 16 starts.
