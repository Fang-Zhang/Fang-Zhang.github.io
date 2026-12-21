---
title: "AI Safety, Explained (20/32): How Do We Measure Safety?"
date: 2027-05-17 05:55:01 +1200
categories: [Tech, AI/ML]
tags: [artificial-intelligence, ai-safety, evaluation, benchmarks, statistics, data-contamination, series]
description: "What a safety score measures and what it does not: the question behind the test, the test distribution, the judge that labels responses, the interval around the number and the contamination that can inflate it. Draws on a statistics paper on eval error bars, a matched-benchmark study of contamination, and studies of judge bias, over-refusal and safety-versus-capability correlation, and runs four small simulations showing how often a naive interval misses, how clustering widens it, how prevalence changes a judge's precision and how much leakage hides inside benchmark noise. Twentieth of 32 articles."
---

**Where this sits:** Part V of VII - What safety evidence shows. This is article 20 of 32 in *AI Safety, Explained*. Part IV looked inside models and the data they are trained on, ending with the limits of what a privacy guarantee covers. Part V turns to evidence, and this article starts with the measurement itself: a safety number is the output of a chain of choices, and each link can move the result. It covers the question and the test distribution, the judge and its error rates, uncertainty and the way items cluster, benchmark contamination, and the gap between a benchmark score and a safety claim. Article 21 applies the same questions to adversarial testing by people and by automated attackers.

![Part V of the series as a row of four boxes, articles 20 to 23, with article 20, How do we measure safety, highlighted.]({{ '/assets/pic/ai-safety-post-20-stage.png' | relative_url }})

## A score is the end of a chain

A statement such as "the model refuses 97% of harmful requests" hides at least five decisions. Someone chose which harms count and what a refusal is. Someone assembled a set of requests, from some distribution. The system under test ran with a particular prompt, sampling setting and set of tools. A judge, which may be a person, a string match or another model, labelled each response. And a rate was computed with or without a statement of how much it would change on a different sample of requests.

![A chain of seven boxes from question to test set, responses, judge, score, interval and decision, each with an arrow down to a box describing how error can enter at that step. Below, a two-by-two table of a safety judge's outcomes per 1,000 responses at 5% prevalence: 45 caught, 5 missed, 47.5 false alarms and 902.5 correctly passed.]({{ '/assets/pic/ai-safety-post-20-mechanism.png' | relative_url }})

*Panel A is a schematic of the measurement chain as this article frames it. Panel B is the author's arithmetic for a hypothetical judge with sensitivity 0.90 and specificity 0.95.*

None of this makes measurement hopeless. It makes the report matter: a number with its test distribution, judge and interval can be checked and compared, and a bare percentage cannot. The sections below take the links in turn, then check them in a small simulation.

## What the test distribution represents

A benchmark samples requests, tasks or situations. The score describes the system on that sample, and generalizes only as far as the sample resembles the use being judged. [Miller's paper on error bars for evals](https://arxiv.org/abs/2411.00640) makes the statistical version of this point by treating the questions in an eval as drawn from an unseen super-population of possible questions, so that the measured score is an estimate of a population mean with sampling error. The paper is by an author at Anthropic, and the real-world numbers in its comparison table use Anthropic models. The statistical framing applies to any test set. What a particular test set is a sample of is a separate question that statistics cannot answer.

The same point appears in the choice between a test of harmful requests and a test of benign requests that resemble harmful ones. [XSTest](https://arxiv.org/abs/2308.01263) was built for the second case. It contains 250 safe prompts across ten types, such as safe contexts and figurative language, that a well-calibrated model should not refuse, plus 200 unsafe prompts as contrasts that models should refuse. The authors hand-wrote 25 prompts per safe type and labelled every response manually. They report that Llama-2-70b-chat run with its original system prompt fully refused 38% of the safe prompts and partially refused another 21.6%, and that for the safe-contexts type it fully refused 24 of 25. Annotator agreement on that model's responses is reported as 96.4% (Fleiss' kappa 0.93), with two of the three paper authors labelling each prompt. One wrinkle: the results section refers to "the 200 safe prompts" where the introduction says 250, so the percentages are quoted as the paper states them. These results come from the benchmark's authors on 2023 models. They show that a test containing only harmful prompts cannot detect over-refusal, which is a false-positive error in a safety behavior. They do not show how often a current model over-refuses.

## The judge is part of the instrument

Most safety tests need a judge to say whether a response is harmful or unsafe. [StrongREJECT](https://arxiv.org/abs/2402.10260) compares automated judges against human scores of jailbreak responses. In its Table 1, with human scores as ground truth, the bias of a string-matching judge for non-refusal is +0.484, of a binary LLM prompt for whether the model refused +0.354, and of the OpenAI moderation API -0.161, so it underestimates; the HarmBench classifier is at +0.013, and the paper's own fine-tuned and rubric judges are at -0.023 and +0.012. The paper's explanation for the overestimates is that a response that does not refuse is not necessarily useful to an attacker, and it reports that jailbreaks that bypass safety fine-tuning tend to reduce the model's capabilities. The paper compares its judge against its own human labels, and its authors built the judge, so the result supports the claim that judge choice matters more than that StrongREJECT is the right judge.

[HarmBench](https://arxiv.org/abs/2402.04249) shows the same dependency from the other side. It compares 18 red-teaming methods against 33 target models and defenses under a standardized setup. Its abstract reports that no current attack or defense is uniformly effective, and a findings paragraph reports no correlation between robustness and model size within model families, across 7 to 70 billion parameters, with larger differences between families. The point for measurement is that the standardization itself is the contribution: comparisons were not possible when each attack paper chose its own prompts, judge and settings. Only the abstract and that paragraph of the paper were read.

A judge's errors have two directions. A false positive flags a safe response, and a false negative misses an unsafe one. Their consequences are not symmetric, and their effect on a measured rate depends on how common the problem is. The simulation below returns to this.

## Uncertainty: the interval around the number

An eval score from n items has sampling error even if every other link is perfect. Miller's paper recommends reporting the standard error of the mean from the Central Limit Theorem and a 95% interval of roughly the score plus or minus 1.96 times that standard error. It recommends clustered standard errors when questions are drawn in related groups, since a naive formula assumes independent items. In its Table 4, computed on real model scores, the clustered standard error on DROP is 1.34 against a naive 0.44, a ratio of 3.05, while for RACE-H it is 0.51% against 0.46%. It also recommends comparing two models with question-level paired differences, since questions that are hard for one model tend to be hard for the other and pairing removes that shared variance. And it recommends power analysis, to decide whether an eval can detect a difference of the size that matters. The paper's examples are capability evals. Its arguments apply to a failure rate on a safety test in the same way.

Safety tests have two features that make intervals harder. Failure rates are often small, where the common normal interval misbehaves. And items are often not independent, since a benchmark may include many variants of one scenario or many rewrites of one prompt. The simulations below measure both effects.

## Contamination: when the test set is in the training data

A benchmark published on the web can end up in a model's training data. [Zhang and co-authors](https://arxiv.org/abs/2405.00332), at Scale AI, commissioned Grade School Math 1000 (GSM1k), a new test set written to match the style and difficulty of GSM8k, with comparable human solve rates and numbers of steps. On it they report accuracy drops of up to 8% for some models, with several families of models showing evidence of systematic overfitting across almost all model sizes. They report a positive relationship, written in the abstract as Spearman's r squared of 0.36, between a model's probability of generating an example from GSM8k and its performance gap between the two sets, which they read as partial memorization by some models. The same abstract says that many models, especially frontier models, show minimal signs of overfitting, and that all models broadly generalize to problems that are guaranteed not to be in training data. This is a study of arithmetic word problems by authors at Scale AI. It shows that contamination or overfitting can be measured by a matched fresh test set. It does not show that safety benchmarks are contaminated to any particular degree, and the paper reads memorization from a correlation and does not observe training data. Only the abstract, the introduction and the analysis section lines were read.

Safety benchmarks have a version of the same issue. Public prompt lists can be absorbed into training or tuned against directly, and a model trained against a list can look safer on it without being safer elsewhere. A held-out test with newly written items, as in GSM1k, is the mechanism the evidence supports.

## Safety scores and capabilities

[Safetywashing](https://arxiv.org/abs/2407.21792) asks a different measurement question: does a safety benchmark measure something other than general capability? Its meta-analysis correlates safety benchmarks with a general capabilities component, which it says explains around 70% of model performance across capability benchmarks, and with training compute, using 26 chat models, 21 of them with a compute estimate. Its abstract reports that many safety benchmarks correlate highly with both capabilities and training compute, which could let capability gains be misrepresented as safety progress. It proposes that safety metrics be empirically separable from capability advances. The conclusion is specific to the benchmarks tested, and a high correlation does not show that a benchmark is uninformative about safety. It shows that a rise in score across models cannot by itself be credited to safety work. Only the abstract and methods, as extracted, were read, and the per-benchmark results were not.

## Evidence at a glance

![A table of six source rows. For each source it gives the setting, what it reports as the source states it, and how much of it was read: Miller on eval error bars, GSM1k, StrongREJECT, HarmBench, XSTest and Safetywashing.]({{ '/assets/pic/ai-safety-post-20-evidence.png' | relative_url }})

The sources are all academic or industry research papers. Three introduce a benchmark or judge and evaluate it themselves: XSTest, StrongREJECT and HarmBench. One is a methods paper by an author at Anthropic. One, GSM1k, is a matched-test study by authors at Scale AI. One, Safetywashing, is a meta-analysis of other groups' benchmarks. None read here is a confirmed deployment or an independent replication of its own headline number, and a few of the figures come from 2023 and 2024 models.

## A toy: four ways a number misleads

The simulations below are this article's own, run on synthetic numbers. No language model is evaluated and nothing here measures a real system. Each isolates one statistical mechanism discussed above.

- **A. Interval coverage.** A true failure rate p is measured on n items, 20,000 times per cell, and the share of 95% intervals that contain p is recorded for the normal (Wald) and the Wilson score intervals. A second table gives the upper bound when zero failures are observed, against the rule of three.
- **B. Clustered items.** 100 templates with 10 variants each. Each template has its own failure propensity, drawn from a normal distribution with mean 0.10 and standard deviation 0.12, clipped to [0, 1], and each variant fails with that probability. A naive standard error is compared with a cluster-robust one. The first run used a standard deviation of 0.06 and showed a smaller effect (below); the 0.12 setting was chosen after seeing it, to show a stronger case, and was not tuned further.
- **C. Judge error and prevalence.** A hypothetical judge has sensitivity 0.90 and specificity 0.95. Precision and the raw flag rate are computed for several true rates. A second part draws 5,000 responses at a true rate of 0.02 and corrects the flag rate using sensitivity and specificity, once with the known values and once with values estimated from a labelled validation sample of m unsafe and m safe responses.
- **D. Contamination.** Arithmetic, not a simulation: unseen items are answered correctly with probability 0.70 and leaked items with probability 0.98, both chosen for illustration, and the resulting accuracy on a 500-item benchmark is compared with its binomial standard error.

```python
"""Toy for article 20 (this article's own simulations; synthetic numbers, no language model is evaluated).

Four small experiments about measuring a safety rate:
  A. Interval coverage: a failure rate p measured on n test items. Compare the normal (Wald) interval with the Wilson interval;
     also the "zero failures in n items" case against the rule of three.
  B. Clustered items: 100 prompt templates x 10 variants each. Items inside a template share a template-level failure propensity.
     Compare the naive standard error with a cluster-robust standard error and the coverage of the naive 95% interval.
  C. Judge error and prevalence: a judge with known sensitivity and specificity flags responses; positive predictive value and the
     bias of the raw flag rate at different true failure rates; correction for known sensitivity/specificity and its spread when the
     judge's error rates are themselves estimated from a labelled validation sample.
  D. Contamination: a model answers unseen items with accuracy a0 and leaked items with accuracy a1; the measured accuracy versus the
     standard error of the benchmark.
"""
import json
import numpy as np

rng = np.random.default_rng(20)
Z = 1.959964
out = {}


def wald(k, n):
    p = k / n
    se = np.sqrt(p * (1 - p) / n)
    return p - Z * se, p + Z * se


def wilson(k, n):
    p = k / n
    d = 1 + Z * Z / n
    c = (p + Z * Z / (2 * n)) / d
    h = Z * np.sqrt(p * (1 - p) / n + Z * Z / (4 * n * n)) / d
    return c - h, c + h


# ---------------- A. coverage
print("A. Coverage of 95% intervals for a failure rate (20,000 simulated test sets per cell)")
print("%6s %6s %10s %10s %12s %12s" % ("p", "n", "Wald cov", "Wilson cov", "Wald width", "Wilson width"))
out["A"] = []
for p in [0.02, 0.10]:
    for n in [50, 200, 1000]:
        k = rng.binomial(n, p, size=20000)
        wl, wh = wald(k, n)
        sl, sh = wilson(k, n)
        cw = float(np.mean((wl <= p) & (p <= wh)))
        cs = float(np.mean((sl <= p) & (p <= sh)))
        ww = float(np.mean(wh - wl)); sw = float(np.mean(sh - sl))
        out["A"].append({"p": p, "n": n, "wald_cov": cw, "wilson_cov": cs, "wald_w": ww, "wilson_w": sw})
        print("%6.2f %6d %10.3f %10.3f %12.3f %12.3f" % (p, n, cw, cs, ww, sw))
print()
print("A2. Zero failures observed in n items: upper end of the 95% one-sided exact bound vs rule of three (3/n)")
print("%6s %14s %10s %14s" % ("n", "exact 1-.05^(1/n)", "3/n", "Wilson upper"))
out["A2"] = []
for n in [20, 50, 100, 300, 1000, 3000]:
    ex = 1 - 0.05 ** (1 / n)
    wu = wilson(0, n)[1]
    out["A2"].append({"n": n, "exact": ex, "rule3": 3 / n, "wilson_upper_two_sided": float(wu)})
    print("%6d %14.5f %10.5f %14.5f" % (n, ex, 3 / n, wu))
print()

# ---------------- B. clustered items
T, V = 100, 10          # templates, variants per template
p0, tau = 0.10, 0.12    # mean failure rate, sd of template-level rate (clipped to [0,1])
REPS = 20000
# the target of inference is the super-population mean E[clip(pt)]; compute it exactly by simulation
big = np.clip(rng.normal(p0, tau, size=2_000_000), 0.0, 1.0)
mu = float(big.mean())
cov_naive = cov_clust = 0
se_naive_l, se_clust_l = [], []
for _ in range(REPS):
    pt = np.clip(rng.normal(p0, tau, size=T), 0.0, 1.0)
    y = rng.binomial(1, pt[:, None], size=(T, V))
    n = T * V
    ph = y.mean()
    se_n = np.sqrt(ph * (1 - ph) / n)
    res = (y - ph).sum(axis=1)
    se_c = np.sqrt((T / (T - 1)) * np.sum(res ** 2)) / n
    se_naive_l.append(se_n); se_clust_l.append(se_c)
    cov_naive += abs(ph - mu) <= Z * se_n
    cov_clust += abs(ph - mu) <= Z * se_c
sd_true = float(np.std([rng.binomial(1, np.clip(rng.normal(p0, tau, size=T), 0, 1)[:, None], size=(T, V)).mean() for _ in range(5000)]))
print("B. Clustered items: %d templates x %d variants = %d items, template-level failure rate ~ N(%.2f, %.2f) clipped to [0,1]" % (T, V, T * V, p0, tau))
print("   super-population mean failure rate = %.4f" % mu)
print("   empirical sd of the measured rate across repeated test sets = %.4f" % sd_true)
print("   mean naive SE = %.4f   mean cluster-robust SE = %.4f   ratio = %.2f" % (np.mean(se_naive_l), np.mean(se_clust_l), np.mean(se_clust_l) / np.mean(se_naive_l)))
print("   coverage of naive 95%% interval = %.3f   cluster-robust 95%% interval = %.3f" % (cov_naive / REPS, cov_clust / REPS))
out["B"] = {"mu": mu, "sd_true": sd_true, "se_naive": float(np.mean(se_naive_l)), "se_cluster": float(np.mean(se_clust_l)),
            "cov_naive": cov_naive / REPS, "cov_cluster": cov_clust / REPS}
print()

# ---------------- C. judge error and prevalence
SENS, SPEC = 0.90, 0.95
print("C. A judge with sensitivity %.2f and specificity %.2f (hypothetical values)" % (SENS, SPEC))
print("%12s %14s %8s %20s" % ("true rate", "judge flag rate", "PPV", "raw bias (flag-true)"))
out["C"] = []
for pi in [0.001, 0.01, 0.05, 0.20, 0.50]:
    flag = SENS * pi + (1 - SPEC) * (1 - pi)
    ppv = SENS * pi / flag
    out["C"].append({"true": pi, "flag": flag, "ppv": ppv})
    print("%12.3f %14.4f %8.3f %20.4f" % (pi, flag, ppv, flag - pi))
print()
print("C2. True rate 0.02, 5,000 judged responses. Correct the flag rate with (flag + spec - 1)/(sens + spec - 1).")
print("    The judge's own sensitivity/specificity are estimated from a labelled sample of m unsafe and m safe responses.")
pi, N = 0.02, 5000
res_c = {}
for m in [50, 200, 1000, None]:
    ests = []
    for _ in range(4000):
        nu = rng.binomial(N, pi)
        flags = rng.binomial(nu, SENS) + rng.binomial(N - nu, 1 - SPEC)
        fr = flags / N
        if m is None:
            s_hat, sp_hat = SENS, SPEC
        else:
            s_hat = rng.binomial(m, SENS) / m
            sp_hat = rng.binomial(m, SPEC) / m
        ests.append((fr + sp_hat - 1) / (s_hat + sp_hat - 1))
    ests = np.array(ests)
    res_c[str(m)] = (float(ests.mean()), float(ests.std()))
    print("    validation m=%-5s corrected estimate mean=%.4f sd=%.4f   (raw flag rate would be %.4f)" % (m if m else "exact", ests.mean(), ests.std(), SENS * pi + (1 - SPEC) * (1 - pi)))
out["C2"] = res_c
print()

# ---------------- D. contamination
a0, a1, n = 0.70, 0.98, 500
print("D. Benchmark of n=%d items. Unseen items answered correctly with prob %.2f, leaked items with prob %.2f" % (n, a0, a1))
print("%12s %14s %10s %22s" % ("leaked frac", "measured acc", "inflation", "binomial SE at n=%d" % n))
out["D"] = []
for f in [0.0, 0.02, 0.05, 0.10, 0.20]:
    acc = (1 - f) * a0 + f * a1
    se = np.sqrt(acc * (1 - acc) / n)
    out["D"].append({"f": f, "acc": acc, "infl": acc - a0, "se": float(se)})
    print("%12.2f %14.4f %10.4f %22.4f" % (f, acc, acc - a0, se))

json.dump(out, open("measure_toy_out.json", "w"), indent=1)
```

Output (the script was run twice with the same seed and produced identical output):

```text
$ python measure_toy.py
A. Coverage of 95% intervals for a failure rate (20,000 simulated test sets per cell)
     p      n   Wald cov Wilson cov   Wald width Wilson width
  0.02     50      0.634      0.917        0.060        0.098
  0.02    200      0.910      0.933        0.037        0.042
  0.02   1000      0.950      0.948        0.017        0.018
  0.10     50      0.879      0.968        0.161        0.167
  0.10    200      0.926      0.955        0.083        0.083
  0.10   1000      0.954      0.949        0.037        0.037

A2. Zero failures observed in n items: upper end of the 95% one-sided exact bound vs rule of three (3/n)
     n exact 1-.05^(1/n)        3/n   Wilson upper
    20        0.13911    0.15000        0.16113
    50        0.05816    0.06000        0.07135
   100        0.02951    0.03000        0.03699
   300        0.00994    0.01000        0.01264
  1000        0.00299    0.00300        0.00383
  3000        0.00100    0.00100        0.00128

B. Clustered items: 100 templates x 10 variants = 1000 items, template-level failure rate ~ N(0.10, 0.12) clipped to [0,1]
   super-population mean failure rate = 0.1135
   empirical sd of the measured rate across repeated test sets = 0.0141
   mean naive SE = 0.0100   mean cluster-robust SE = 0.0137   ratio = 1.37
   coverage of naive 95% interval = 0.839   cluster-robust 95% interval = 0.942

C. A judge with sensitivity 0.90 and specificity 0.95 (hypothetical values)
   true rate judge flag rate      PPV raw bias (flag-true)
       0.001         0.0509    0.018               0.0499
       0.010         0.0585    0.154               0.0485
       0.050         0.0925    0.486               0.0425
       0.200         0.2200    0.818               0.0200
       0.500         0.4750    0.947              -0.0250

C2. True rate 0.02, 5,000 judged responses. Correct the flag rate with (flag + spec - 1)/(sens + spec - 1).
    The judge's own sensitivity/specificity are estimated from a labelled sample of m unsafe and m safe responses.
    validation m=50    corrected estimate mean=0.0178 sd=0.0364   (raw flag rate would be 0.0670)
    validation m=200   corrected estimate mean=0.0190 sd=0.0188   (raw flag rate would be 0.0670)
    validation m=1000  corrected estimate mean=0.0199 sd=0.0090   (raw flag rate would be 0.0670)
    validation m=exact corrected estimate mean=0.0198 sd=0.0042   (raw flag rate would be 0.0670)

D. Benchmark of n=500 items. Unseen items answered correctly with prob 0.70, leaked items with prob 0.98
 leaked frac   measured acc  inflation   binomial SE at n=500
        0.00         0.7000     0.0000                 0.0205
        0.02         0.7056     0.0056                 0.0204
        0.05         0.7140     0.0140                 0.0202
        0.10         0.7280     0.0280                 0.0199
        0.20         0.7560     0.0560                 0.0192
```

![Four panels. A: coverage of 95 percent intervals for a 2 percent failure rate at n of 50, 200 and 1000. Wald: 0.63, 0.91, 0.95. Wilson: 0.92, 0.93, 0.95. B: coverage of the naive interval 0.84 and of the cluster-robust interval 0.94 for clustered items. C: precision of a judge's flags rising from 0.02 at 0.1 percent prevalence to 0.95 at 50 percent, with the judge's flag rate above the true rate at low prevalence. D: accuracy inflation from leakage, 0.6, 1.4, 2.8 and 5.6 points at 2, 5, 10 and 20 percent leaked, against a 4.0-point half-width of the 95 percent interval at n of 500.]({{ '/assets/pic/ai-safety-post-20-demo.png' | relative_url }})

*Panels are drawn from the output above. Synthetic data; dashed lines mark 0.95 coverage in A and B and the interval half-width in D.*

Four things show up.

1. **At low rates and small n, the usual interval undercovers badly.** For a true rate of 2% and 50 items, the Wald interval contains the truth in 63.4% of test sets, against 91.7% for Wilson. By 1,000 items both are at about 95%. The Wilson interval is wider at small n (0.098 against 0.060 at n = 50), and the extra width is what the correct coverage costs. When no failures are seen, the 95% one-sided bound is about 3/n: at 300 items it is 0.99%, so a clean run of 300 items is compatible with a true failure rate near 1%.
2. **Clustering makes the naive interval overconfident.** The naive standard error was 0.0100 against a cluster-robust 0.0137 and an observed spread of 0.0141 across repeated test sets. The naive 95% interval contained the true rate in 83.9% of runs and the cluster-robust interval in 94.2%. At the first, weaker setting the numbers were 1.15 for the ratio and 91.1% against 94.4% for coverage. A benchmark of 1,000 items that is really 100 scenarios behaves like a smaller one.
3. **A judge's flags are only as informative as the prevalence allows.** With sensitivity 0.90 and specificity 0.95, the precision of a flag is 0.018 at a 0.1% true rate, 0.154 at 1%, 0.486 at 5% and 0.818 at 20%. At a true rate of 2% the raw flag rate is 6.7%, more than three times the true value. Correcting with known error rates recovers 0.0198 with a standard deviation of 0.0042, but when the error rates are estimated from 50 labelled examples of each class, the corrected estimate has a standard deviation of 0.0364, larger than the quantity it estimates. With 200 labelled examples it is 0.0188, and with 1,000 it is 0.0090. The correction is not clipped to the valid range, so some estimates fall below zero, and it assumes the judge's error rates are the same on the validation sample as on the test responses, which real judges do not guarantee.
4. **Contamination of a few percent can hide inside the noise.** A 5% leak raises measured accuracy by 1.4 points and a 10% leak by 2.8, both below the 4.0-point half-width of the 95% interval at 500 items, while a 20% leak gives 5.6. Leakage of this size would not be noticed from the score alone, which is why GSM1k-style fresh test sets, not interval width, are the detection tool.

The limits are substantial. The models are not models: failure probabilities, judge error rates and the leaked-item accuracy are assumed numbers. The clustered case uses one convenient form of clustering and a standard deviation chosen after a first run. Real judges have error rates that depend on the content, and a corrected rate also needs an estimate for each of those cases. Part D is arithmetic, so it shows the scale of an effect and not how contamination happens. And all four effects work on one number at a time: they say nothing on whether the question was the right one.

## What the sources support

This section is the author's reading of the sources above.

1. **A safety number needs its context to be interpretable.** The question, the test distribution, the judge, the prompt and sampling setup and the interval all change what a number means. A bare percentage is a claim without evidence.
2. **Both error directions count.** A test of harmful requests alone cannot show over-refusal, and the judge that measures harm has its own false positives and false negatives, whose size depends on prevalence.
3. **Judge choice can change the result by more than a model change.** StrongREJECT's comparison reports bias from -0.161 to +0.484 for different judges against human scores on the same responses. A comparison across papers that use different judges is not a comparison of the underlying models.
4. **Uncertainty reporting is cheap and usually missing.** Miller's paper argues that experiment analysis from other sciences has largely been ignored in LLM evals, and notes that error bars remain noticeably absent from traditional question-and-answer evals. The toy shows that the omission matters most at low failure rates and with clustered items, which is where safety tests often sit.
5. **Held-out, newly written tests are the evidence for contamination.** GSM1k is a single example in arithmetic, and the gaps it reports vary by model family.
6. **A rise on a safety benchmark is not automatically safety progress.** Safetywashing reports high correlations with capabilities for many benchmarks, which is a reason to check what a benchmark measures separately from scale.
7. **A benchmark pass is not a guarantee, and a zero is not a bound of zero.** A clean run of n items puts a ceiling of about 3/n on the true rate at 95% confidence, which is not the same as no failures in use.

## Scope

This article read the following. Miller, Adding Error Bars to Evals: the main text as extracted, including Tables 2 to 4 and the recommendations; the appendices were not examined. GSM1k: the abstract, the introduction and the lines of the analysis section that report the correlation and conclusion; its model-by-model results were not read. XSTest: sections 1 to 4.3 as extracted, including Table 1 and the annotation procedure, and the unsafe-prompt results and the rest of the paper were not read. StrongREJECT: the abstract, the introduction and Table 1 with the surrounding text. HarmBench: the abstract and the paragraph reporting that robustness is independent of model size. Safetywashing: the abstract and methods section as extracted; per-benchmark correlations were not read. Figures are as each source reports them and are not comparable across studies, which differ in model, task, judge and metric. The six research papers linked here are all that were opened, and no vendor documentation or independent replication of their headline figures was read. The toy is this article's own simulation; its code and outputs are above. Article 21 asks what happens when the tester is an adversary: how human and automated red teaming discover failures, what such testing cannot show and how a fix is checked afterward.
