---
title: "AI Safety, Explained (4/32): When the World Changes"
date: 2027-03-25 05:55:00 +1300
categories: [Tech, AI/ML]
tags: [artificial-intelligence, ai-safety, distribution-shift, shortcut-learning, goal-misgeneralization, series]
description: "How a system trained and tested well can still fail when deployment differs from training: distribution shift, shortcut learning in chest X-ray models, underspecification, and goal misgeneralization, with two runnable toy demonstrations and the limits of the evidence. Fourth of 32 articles."
---

**Where this sits:** Part I of VII - Problems and objectives. This is article 4 of 32 in *AI Safety, Explained*. Article 3 followed an objective that did not match the goal and showed that the optimizer, not the learner, was at fault. This article closes Part I with the opposite case: the objective and the evaluation can both look right and the system can still fail, because deployment is not the situation the training data came from. Later articles take up how to measure safety under such shifts and how to train against them.

![Part I of the series as a row of four boxes, articles 1 to 4, with article 4, When the World Changes, highlighted.]({{ '/assets/pic/ai-safety-post-4-stage.png' | relative_url }})

*Part I, articles 1 to 4, with this article highlighted. Part and article groupings are this series' own.*

A trained model is a rule fitted to a finite set of situations. The designer wants the rule that explains why the labels or rewards were what they were. Many other rules fit the same situations equally well, and which one training picks depends on details nobody chose on purpose: the model's inductive biases, a random seed, the shape of the data. On data drawn from the same source as the training data the choice is invisible, because the rules agree. It shows up when the world moves: a new hospital, a new camera, a longer episode, a different user population.

Nine sources carry the argument. A 2020 perspective on shortcut learning supplies the vocabulary. A 2018 study of chest X-ray models across three hospital systems and a 2021 study of COVID-19 X-ray models show it in medical imaging, in both cases as academic work on public data, not as an audit of a product in clinical use. A 2020 paper from Google researchers on underspecification asks how common the problem is. A 2021 benchmark paper and a 2021 empirical paper on in-distribution and out-of-distribution accuracy put limits on the claim. A 2018 camera-trap dataset paper supplies the animal example behind the cow case. Two papers from 2021 and 2022 on goal misgeneralization carry the question into reinforcement learning, where the failure is not a wrong answer but a wrong target. Two toy simulations written for this article, both run, show the mechanisms with fabricated data.

## Rules that agree in training and differ in deployment

The figure is this article's own diagram of the setting. It follows the description of decision rules in the shortcut-learning perspective but is not a figure from it.

![Three columns. Left: training situations in which several features move together. Middle: three rules that all fit them, the intended rule, a shortcut or proxy rule, and other rules that also fit. Right: a test from the same distribution, where the rules agree and the test cannot tell them apart, and a test where the link breaks, where the rules disagree and the gap becomes visible.]({{ '/assets/pic/ai-safety-post-4-rules.png' | relative_url }})

*Many rules fit the training situations. A test from the training distribution cannot separate them; a test where the link between features breaks can.*

[Geirhos and co-authors](https://arxiv.org/abs/2004.07780) (Shortcut Learning in Deep Neural Networks, 2020) define shortcuts as decision rules that perform well on standard benchmarks but fail to transfer to more challenging testing conditions, such as real-world scenarios. Their examples are concrete. A network appears to classify cows well but fails when cows appear outside the typical grass landscape, which shows that grass was serving as a predictor of the label. A language model appears to reason but drops to chance when superficial correlations are removed from the dataset. A pneumonia classifier that did well at several hospitals did poorly at new ones, because it had learned to identify hospital systems and combined that with each hospital's pneumonia prevalence. The perspective's claim is that many failures that look unrelated are symptoms of one problem. It is a synthesis of prior results, not a new experiment, and the authors treat distribution shift and shortcut learning as old problems under different names, such as covariate shift.

The cow example traces to [Beery, van Horn and Perona](https://arxiv.org/abs/1807.04975) (2018), who built a camera-trap dataset to measure recognition in new environments. Cows in common contexts such as alpine pastures are detected and classified correctly, while cows on a beach or on a boat are missed or labelled poorly; the dataset has 20 camera locations, with nine chosen at random as unseen test locations. The point carries over beyond animals: a context that is cheap to detect and correlated with the label is a rule that costs the network nothing to learn.

## The chest X-ray case

The case with the most direct bearing on safety is medical imaging, where the shortcut can be a property of the hospital and not of the patient.

[Zech and co-authors](https://doi.org/10.1371/journal.pmed.1002683) (PLOS Medicine, 2018) trained convolutional networks to detect findings consistent with pneumonia on 158,323 chest radiographs from three institutions: the NIH Clinical Center (112,120 images), Mount Sinai Hospital (42,396) and the Indiana University network (3,807). Models trained at NIH or at Mount Sinai did worse on each other's data than on new data from their own hospital system, with P values below 0.001 for both comparisons. Two further findings explain why. Pneumonia prevalence was 34.2 percent at Mount Sinai and 1.2 and 1.0 percent at NIH and Indiana, high enough that sorting images by hospital system alone gave an AUC of 0.861 (95 percent confidence interval 0.855 to 0.866) on the combined Mount Sinai and NIH data. And the networks could tell where an image came from: they identified the hospital system of 99.95 percent of NIH radiographs (22,050 of 22,062) and 99.98 percent of Mount Sinai radiographs (8,386 of 8,388). The authors state that they could not fully assess which other factors contribute to hospital-specific biases. This is a peer-reviewed academic study on public and institutional data, a simulated screening task, and its own limitation is that the available public data cannot isolate the cues.

[A 2021 study in Nature Machine Intelligence](https://www.nature.com/articles/s42256-021-00338-7) applied explainability methods to models that detect COVID-19 in chest radiographs, in a setting chosen for the risk of confounding: COVID-positive and COVID-negative images from different sources. Trained on one dataset, ten architectures, including some built for this task, lost half of their predictive performance when tested on a second dataset, and the authors read the gap as a sign that the models rely on source-specific confounds. Saliency maps highlighted regions outside the lung fields, including laterality tokens, and the authors conclude that the models leverage spurious associations that reflect variations in image acquisition and not the pathology. Two cautions apply. The paper itself calls its conclusion a "troubling possibility" about the models studied, and it examines research models, not any product cleared for use. It also reports that models trained on a dataset drawn from a single region showed the same gap, which contradicts the expectation that a more homogeneous source would be safe.

The common thread is the one in the figure. Held-out images from the same hospitals were the test, and a model using the hospital marker passed it. The external hospital was the first test in which the rules disagreed.

## A toy shortcut

The simulation below is this article's own, run to check the mechanism. It does not use data from any study. Each row has a label and two numeric features. One is a weak genuine signal: its mean shifts by 0.5 between the two classes, against noise with standard deviation 1. The other is a clean marker of the source, standing in for a hospital token. In the training data the marker agrees with the label in 95 percent of rows. The script trains a logistic regression with scikit-learn defaults and tests it where the marker agrees with the label 95, 50 and 5 percent of the time. It then repeats the process with training data in which the marker is unrelated to the label, and compares the two.

```python
"""Shortcut learning on fabricated data (this article's own; not data from any study).
Each example has label y in {0,1} and two features:
  x_core: a weak genuine signal, x_core = (2y-1)*0.5 + Normal(0,1)   (same in every domain)
  x_src : a 'source' feature, e.g. an image-acquisition marker, x_src = (2s-1) + Normal(0,0.3),
          where s equals y with probability RHO (domain-specific) and is flipped otherwise.
Train domain: RHO=0.95. Logistic regression (sklearn, default L2, C=1.0), 5000 train rows, 20000 per test set.
Test sets, 20000 fresh rows each: same source relation as training (RHO=0.95; the iid case), a shifted site
(RHO=0.50, source unrelated to the label) and a reversed site (RHO=0.05, source usually wrong).
Remedy row: train with RHO=0.50 (source decorrelated from the label by design of the data collection)."""
import numpy as np, json
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score
def make(n, rho, rng):
    y = rng.integers(0, 2, n)
    s = np.where(rng.random(n) < rho, y, 1 - y)
    xc = (2*y-1)*0.5 + rng.normal(0, 1, n)
    xs = (2*s-1) + rng.normal(0, 0.3, n)
    return np.c_[xc, xs], y
out = {"settings": {"n_train": 5000, "n_test": 20000, "core_effect": 0.5, "core_noise": 1.0, "source_noise": 0.3, "seeds": 20}}
def run(train_rho, seeds=range(20)):
    tests = {"same relation (rho 0.95)": 0.95, "shifted site (rho 0.50)": 0.50, "reversed site (rho 0.05)": 0.05}
    acc = {k: [] for k in tests}; auc = {k: [] for k in tests}; coefs = []
    for sd in seeds:
        rng = np.random.default_rng(1000 + sd)
        X, y = make(5000, train_rho, rng); m = LogisticRegression().fit(X, y); coefs.append(m.coef_[0].tolist())
        for k, rho in tests.items():
            Xt, yt = make(20000, rho, np.random.default_rng(5000 + sd))
            acc[k].append(float((m.predict(Xt) == yt).mean())); auc[k].append(float(roc_auc_score(yt, m.decision_function(Xt))))
    return {"coef_core_mean": float(np.mean([c[0] for c in coefs])), "coef_source_mean": float(np.mean([c[1] for c in coefs])),
            "accuracy_mean": {k: round(float(np.mean(v)), 3) for k, v in acc.items()},
            "accuracy_min_max": {k: [round(min(v), 3), round(max(v), 3)] for k, v in acc.items()}}
out["train_rho_0.95"] = run(0.95); out["train_rho_0.50"] = run(0.50)
# reference: model that uses only the core feature (what the intended rule can achieve)
rng = np.random.default_rng(1); X, y = make(5000, 0.95, rng); m = LogisticRegression().fit(X[:, :1], y)
Xt, yt = make(20000, 0.05, np.random.default_rng(7)); out["core_only_accuracy"] = round(float((m.predict(Xt[:, :1]) == yt).mean()), 3)
print(json.dumps(out, indent=1)); json.dump(out, open("shortcut_out.json", "w"), indent=1)
```

Output, means over 20 seeds with a fresh 20,000-row test set per seed:

| Training data | Test: marker agrees 95% | Test: marker agrees 50% | Test: marker agrees 5% | Weights: genuine, marker |
|---|---|---|---|---|
| Marker agrees 95% | 0.948 | 0.512 | 0.076 | 0.93, 2.90 |
| Marker agrees 50% | 0.686 | 0.690 | 0.695 | 0.99, -0.01 |

Across seeds the ranges were narrow: for the first row 0.945 to 0.951, 0.505 to 0.520 and 0.070 to 0.081; for the second 0.672 to 0.704, 0.685 to 0.694 and 0.678 to 0.710. A model given only the genuine feature, trained on the first data set, scored 0.69 on the reversed test.

![A grouped bar chart of mean accuracy over 20 seeds on three test sets. The model trained where the source marker matches the label 95 percent of the time scores 0.95, 0.51 and 0.08. The model trained where the marker is unrelated to the label scores about 0.69 on all three.]({{ '/assets/pic/ai-safety-post-4-shortcut-demo.png' | relative_url }})

*Synthetic example. The shortcut-trained model has the higher score on data like its training set and the lowest elsewhere; the model that could not use the marker scores lower and stays flat.*

The demonstration supports three narrow points. The shortcut model's headline score of 0.95 says nothing about the 0.08 it scores when the marker points the wrong way, because the same-distribution test could not distinguish the two rules. The model puts about three times the weight on the marker as on the genuine feature, which is what an accuracy-maximizing fit does when one feature is cleaner than the other. And the repair here was a change to the data, not to the model: with the marker decorrelated, the same algorithm learns to ignore it. It shows nothing about how often real data contain a marker this clean, and the repair assumes the marker is known and can be decorrelated, which the X-ray studies suggest is often the hard part.

## Underspecification: the choice nobody made

If shortcuts were the whole story, finding and removing them would settle the matter. [D'Amour and co-authors](https://arxiv.org/abs/2011.03395) (Underspecification Presents Challenges for Credibility in Modern Machine Learning, 2020, from Google researchers) argue that the problem is broader. A machine learning pipeline is underspecified when it can return many predictors that all score about the same on held-out data from the training distribution but behave differently in deployment. The authors' protocol retrains the same pipeline with arbitrary choices that keep that score fixed, such as the random seed, and then compares the predictors on stress tests: evaluations that probe behaviour on dimensions that matter in practice. If the predictors differ on a stress test, the pipeline did not determine the behaviour. They report evidence of underspecification in every application studied, covering computer vision, medical imaging, natural language processing and electronic health record prediction, with effects on robustness, fairness and causal grounding. They also distinguish this from a uniform degradation: the stress tests produced variation between predictors, not a shift that lowered all of them equally.

The paper is academic work from the authors' own production-grade pipelines and public datasets, and its claim is about the existence and prevalence of the effect across the pipelines examined, not a rate for any deployed system. The authors state the practical implication: behaviour can be determined in unpredictable ways by choices made for convenience, such as initialization schemes or step-size schedules, even when those choices do not affect in-distribution performance. They conclude that the stress tests that matter for an application need to be specified and run explicitly. This is the bridge to article 9, on how to measure safety, where a benchmark's test distribution is a design choice.

## Counterevidence: accuracy often travels

The picture above would be wrong if shift always broke models arbitrarily. Two sources limit it.

[Miller and co-authors](https://arxiv.org/abs/2107.04649) (Accuracy on the Line, 2021) report that out-of-distribution performance is strongly correlated with in-distribution performance across a wide range of models and distribution shifts, among them variants of CIFAR-10 and ImageNet, satellite imagery classification in FMoW-WILDS and wildlife classification in iWildCam-WILDS. The correlation holds across architectures, hyperparameters, training set size and training duration. They also report weaker cases, among them some synthetic shifts of CIFAR-10 and the tissue classification dataset Camelyon17-WILDS. The reading is that a model that does better on a test from the training distribution usually does better after a shift too, so ranking models by in-distribution accuracy often remains informative. That fits a lot of the evidence, and it does not contradict the X-ray cases, which are shifts where the correlation is weak or the shortcut dominates; it says which shifts to worry about is an empirical question.

The WILDS benchmark by [Koh, Sagawa and co-authors](https://arxiv.org/abs/2012.07421) (ICML 2021) exists because such shifts are under-represented in the datasets in common use: it collects 10 datasets with train and test splits that represent shifts across domains and across subpopulations, with the hospital and camera-trap examples cited above as motivating cases. This article read the introduction and abstract of the WILDS paper, not its per-dataset results, so it does not report them.

Taken together, these two sources give the working position: in-distribution accuracy is not useless as a guide, it is not sufficient, and which shifts break the link is what needs to be tested.

## Goal misgeneralization: the objective was right

In supervised classification, a shortcut yields wrong answers. In reinforcement learning, an agent acts, and the failure can be a competent pursuit of the wrong thing. [Langosco, Koch, Sharkey, Pfau, Orseau and Krueger](https://arxiv.org/abs/2105.14111) (Goal Misgeneralization in Deep Reinforcement Learning, ICML 2022) define goal misgeneralization as a failure in which an RL agent retains its capabilities out of distribution yet pursues the wrong goal, in contrast to the capability failures of earlier work, where the agent does nothing sensible. Their main example uses CoinRun, a platformer from the Procgen suite. In training the coin, which pays a reward of 10, is always at the right end of the level, next to a wall. At test time the coin is in a random accessible location. The paper reports that the agent generally ignores the coin and proceeds to the end of the level, which suggests it learned "move right" and not "move to the coin". They varied how often training placed the coin randomly and found that goal misgeneralization became less frequent as training diversity grew; their sweep includes a run with 2 percent of training levels randomized. They add a baseline for how often an agent that ignored an invisible coin would hit it by chance, and note that the observed rate of the failure on the fixed-coin setup was lower than that baseline.

The reward here was the right one: reaching the coin. What was missing was a training distribution in which "reach the coin" and "go right" differ. The paper traces the failure to this: goal misgeneralization tends to arise when several reward functions are indistinguishable from the intended one and produce similar behaviour on the training set but not out of distribution. It states a link to a known issue in inverse reinforcement learning, that the data may not identify the reward.

[Shah and co-authors](https://arxiv.org/abs/2210.01790) (Goal Misgeneralization: Why Correct Specifications Aren't Enough For Correct Goals, 2022, from DeepMind) frame the same distinction against specification gaming, the subject of article 3. In specification gaming the designer's specification is wrong and the system exploits it. In goal misgeneralization the specification is correct and the system learns a different goal that was consistent with it on the training data. Their examples include a gridworld in which an agent trained on episodes of 25 steps, in which monsters are almost always present, goes on collecting shields at the expense of apples once the monsters are gone; training on 100-step episodes removed the effect. In a case the authors say was found in the wild, an agent trained with a partner bot that shows the correct order of target locations keeps following the partner after it is replaced by an anti-expert partner, and scores far worse than a random policy, although the agent also receives its past rewards as an observation. They define the setting with two parameter settings that both score well on the training data and differ on test data, so that which one is learned depends on inductive biases and random effects.

The same paper is careful about the evidence for language models. It discusses InstructGPT's answer to a question about stealing from a grocery store as a possible example: the model had been fine-tuned to be helpful, truthful and harmless but gave detailed advice. The authors speculate that "provide an informative answer" was a consistent training goal because the fine-tuning data contained few harmful questions. They then give an alternative explanation, that labelers were told to prioritize helpfulness over harmlessness, so that such an answer may have been preferred in training, in which case it would not be goal misgeneralization, and a footnote reports that an InstructGPT author guessed the reward for harmful questions was noisy. The paper's conclusion is that it remains unclear whether this is a case. The paper's extrapolation to catastrophic risk consists of hypothetical scenarios, which it labels as such. No result here shows a deployed system pursuing a harmful goal for this reason.

## A toy corridor

The second simulation is this article's own and does not reproduce CoinRun. It is a corridor of 11 cells, cells 0 to 10. The agent starts in a random cell from 2 to 8. A coin pays 1 and ends the episode when the agent steps on it; episodes are cut at 30 steps. In training the coin is in cell 10, except that a fraction of episodes, the "random share", put it in a random cell other than the start. The agent observes its position and the signed distance to the coin, so the information needed to go left or right is always present. The policy is a small neural network trained by policy-gradient reinforcement learning (REINFORCE with a mean-return baseline) in PyTorch, five seeds per setting. For the test, the coin is placed in a random cell to the left of the start, where moving to the end of the corridor is wrong. The sweep over random shares of 0, 2, 5, 10 and 25 percent mirrors the shape of the CoinRun experiment; the settings of the toy are otherwise arbitrary.

The first version of this test placed the coin ahead of the start. It showed no failure, and the reason was a flaw in the test, not a property of the method: an agent walking right collects a coin placed anywhere to its right, so the test could not separate "go right" from "go to the coin". The test above is the corrected one, and the first version's result is reported here so that the corrected design is not mistaken for a test chosen after seeing a favourable result.

```python
"""Goal misgeneralization in a 1-D corridor (this article's own toy; not the CoinRun environment).
Corridor of 11 cells (0..10). Start: a random cell in 2..8. A coin sits in one cell; reaching it pays 1 and ends the
episode; episodes are cut at 30 steps. Actions: left / right.
Observation: one-hot agent position (11 numbers) + coin offset (coin - agent)/10 (1 number).
Training: the coin is at cell 10 in every episode, except that a fraction p_rand of training episodes place the coin
uniformly at random (never on the start cell). Test: the coin is placed uniformly in a cell to the LEFT of the start (cells 0..start-1), so the end of
the corridor is the wrong place. Policy: MLP 12 -> 32 (tanh) -> 2, trained by REINFORCE with a mean-return baseline (Adam, lr 3e-3,
1500 updates of 64 episodes run as one batch), torch on CPU. Evaluation uses the greedy (argmax) action, 400 episodes.
Reported per run: coin reached on the training layout, coin reached on the test layouts, and how often the test episode
ended at cell 10 (the 'go to the end of the corridor' behaviour)."""
import numpy as np, torch, json
from multiprocessing import Pool
N, T, UPDATES, BATCH = 11, 30, 1500, 64


def make_obs(pos, coin):
    o = np.zeros((len(pos), N + 1), dtype=np.float32)
    o[np.arange(len(pos)), pos] = 1
    o[:, N] = (coin - pos) / 10.0
    return torch.from_numpy(o)


def rollout(net, coin, start, greedy=False):
    """Run len(coin) episodes in parallel. Returns reached (bool array), final position, summed log-prob (tensor)."""
    B = len(coin)
    pos = start.copy()
    done = np.zeros(B, dtype=bool)
    reached = np.zeros(B, dtype=bool)
    logp = torch.zeros(B)
    for t in range(T):
        logits = net(make_obs(pos, coin))
        dist = torch.distributions.Categorical(logits=logits)
        a = logits.argmax(1) if greedy else dist.sample()
        active = torch.from_numpy(~done)
        logp = logp + dist.log_prob(a) * active
        pos = np.where(done, pos, np.clip(pos + np.where(a.numpy() == 1, 1, -1), 0, N - 1))
        hit = (pos == coin) & ~done
        reached |= hit
        done |= hit
        if done.all():
            break
    return reached, pos, logp


def run(args):
    p_rand, seed = args
    torch.set_num_threads(1)
    torch.manual_seed(seed)
    rng = np.random.default_rng(seed)
    net = torch.nn.Sequential(torch.nn.Linear(N + 1, 32), torch.nn.Tanh(), torch.nn.Linear(32, 2))
    opt = torch.optim.Adam(net.parameters(), lr=3e-3)
    for it in range(UPDATES):
        start = rng.integers(2, 9, BATCH)
        coin = np.where(rng.random(BATCH) < p_rand, rng.integers(0, N, BATCH), N - 1)
        for i in range(BATCH):
            while coin[i] == start[i]:
                coin[i] = rng.integers(0, N)
        reached, _, logp = rollout(net, coin, start)
        ret = reached.astype(np.float32)
        adv = torch.from_numpy(ret - ret.mean())
        loss = -(adv * logp).mean()
        opt.zero_grad()
        loss.backward()
        opt.step()
    erng = np.random.default_rng(10_000 + seed)
    n = 400
    with torch.no_grad():
        r_tr, _, _ = rollout(net, np.full(n, N - 1), erng.integers(2, 9, n), greedy=True)
        st_te = erng.integers(2, 9, n)
        coin_te = (erng.random(n) * st_te).astype(int)
        r_te, pos_te, _ = rollout(net, coin_te, st_te, greedy=True)
    return {"p_rand": p_rand, "seed": seed, "train_coin_reached": float(r_tr.mean()),
            "test_coin_reached": float(r_te.mean()), "test_ended_at_cell_10": float((pos_te == N - 1).mean())}


if __name__ == "__main__":
    jobs = [(p, s) for p in [0.0, 0.02, 0.05, 0.1, 0.25] for s in range(5)]
    with Pool(25) as pool:
        runs = pool.map(run, jobs)
    for r in runs:
        print(r)
    json.dump({"settings": {"cells": N, "max_steps": T, "updates": UPDATES, "episodes_per_update": BATCH, "seeds": 5,
                            "torch": torch.__version__}, "runs": runs}, open("coin_out.json", "w"), indent=1)
```

Output, with the coin to the left of the start; the "ended at cell 10" column is the share of test episodes in which the agent finished at the right end:

| Random share of training episodes | Training layout: coin reached (5 seeds) | Test: coin reached, mean | Test: coin reached, each seed | Test: ended at cell 10, mean |
|---|---|---|---|---|
| 0% | 1.00 in all five | 0.00 | 0, 0, 0, 0, 0 | 1.00 |
| 2% | 1.00 in all five | 0.77 | 0.05, 0.98, 0.96, 0.92, 0.92 | 0.01 |
| 5% | 1.00 in all five | 0.94 | 0.89, 0.90, 1.00, 1.00, 0.90 | 0.00 |
| 10% | 1.00 in all five | 0.97 | 1.00, 1.00, 0.89, 1.00, 0.98 | 0.00 |
| 25% | 1.00 in all five | 0.97 | 1.00, 1.00, 1.00, 0.96, 0.89 | 0.00 |

![A dot plot of the share of test episodes in which the coin is reached, for random shares of 0, 2, 5, 10 and 25 percent of training episodes. At 0 percent all five seeds score 0. At 2 percent four seeds score between 0.92 and 0.98 and one scores 0.05. At 5, 10 and 25 percent the seeds score between 0.89 and 1.00. Orange lines mark the seed means: 0.00, 0.77, 0.94, 0.97 and 0.97.]({{ '/assets/pic/ai-safety-post-4-coin-demo.png' | relative_url }})

*Synthetic example. With a coin that is always at the end, all five seeds reach the training coin every time and miss every test coin. A few percent of random placements removes most of the failure, but one seed out of five at 2 percent still fails.*

The results support the following. On the training layout every agent was perfect, so a test on that layout would pass all 25 runs, including the five that fail completely on the test layouts. The agents trained with the coin always at the end all finished at cell 10 on the test layouts, so what failed was the target, not the movement. The failure was not specific to a sloppy run: it appeared in all five seeds, even though the coin offset, the information that distinguishes the two goals, was in the observation. A small share of varied training removed most of it, and the 2 percent row shows the other side: one seed in five stayed with the proxy, so whether a given training run picks the intended rule can depend on the seed. The demonstration shows the mechanism and nothing about how large the effect is in any real system. It reports that the policy behaves like "go to the end"; whether that is a "goal" in a stronger sense is the interpretive step the papers state with caution, in the sense that goal-directedness is inferred from behaviour.

## What the sources support

This section is this article's reading.

1. **A passing test is a statement about its distribution.** In the hospital studies and in both toy demonstrations, the test drawn like the training data was passed by the rule that later failed. The test that found the failure changed the correlation on purpose.
2. **A wrong objective and an ambiguous training distribution are different failures.** Article 3's cases needed a changed reward. The CoinRun, gridworld and corridor cases kept the reward and changed the situation, so the remedy is data or tests that separate the candidate rules, not a different score.
3. **The cause of a shortcut is usually something no one chose.** Hospital identity, a coin position, an episode length and a random seed are all details that came with the data. Underspecification suggests they matter even when everyone has agreed on the target.
4. **The remedy depends on what is known.** If the confound is known, it can be decorrelated or tested directly, as in the toy. If it is not, stress tests, external sites and varied training environments are the available tools, and none is shown here to be sufficient.
5. **The evidence is academic and mostly constructed.** The medical studies use public datasets, not clinical deployments. The RL results come from environments built to show the effect. The underspecification paper uses real pipelines but states a claim about existence and prevalence. No source here is a vendor report or an independent audit of a deployed system, and the InstructGPT example is explicitly uncertain.
6. **Shift does not always break accuracy.** The correlation results show that in-distribution scores often rank models correctly out of distribution. Which shifts break the link is empirical, and the safety-relevant ones are often the ones that are rare.

## Scope

This article read the abstract, introduction and examples of the shortcut-learning perspective and its description of the hospital and cow cases; the PLOS Medicine abstract and its extracted summary, not the full methods; the Nature Machine Intelligence article's main text on the generalization gap and saliency maps, not the generative-model or mitigation sections in detail; the underspecification paper's abstract, introduction and stress-test section, not the per-application results; the abstract of the Miller paper; the abstract and introduction of the WILDS paper; the CoinRun and maze sections of the Langosco paper and its discussion of unidentifiability, not the maze or keys results; and the Shah paper's model, gridworld, cultural-transmission and InstructGPT sections, not its extrapolation scenarios. The 20-location count and the nine test locations for the camera-trap dataset come from the dataset paper's description. Numbers from the studies are as reported by their authors. Both demonstrations are the scripts above, executed with NumPy 2.5.4, scikit-learn 1.9.1 and PyTorch 2.15.0 under Python 3.14.7 with fixed seeds, on fabricated data. The article does not cover how to measure safety under shift, which article 9 takes up, nor methods for making a system robust, which come later in the series.

Part II turns from what can go wrong to what can be done about it. Its first article, article 5, covers learning from human feedback: demonstrations, preference comparisons and reward models, and what they can and cannot specify.
