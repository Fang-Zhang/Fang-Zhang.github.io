---
title: "AI Safety, Explained (22/32): Evaluating Capabilities and Autonomy"
date: 2027-05-18 05:55:01 +1200
categories: [Tech, AI/ML]
tags: [artificial-intelligence, ai-safety, capability-evaluation, autonomy, time-horizon, sandbagging, evaluation, series]
description: "What a dangerous-capability or autonomy evaluation can and cannot show: the split between capability, propensity and access, how a developer's milestone-and-expert-help protocol differs from a third-party time-horizon metric, why elicitation effort sets the number, and how a model that underperforms on purpose breaks the premise. Draws on the Shevlane et al. framework, Google DeepMind's Gemini 1.0 evaluations, METR's time-horizon paper, RE-Bench and a 2026 METR note on modeling assumptions, a sandbagging study and Apollo Research's scheming evaluations, and runs three small simulations on horizon fitting, best-of-k elicitation and sandbagging profiles. Twenty-second of 32 articles."
---

**Where this sits:** Part V of VII - What safety evidence shows. This is article 22 of 32 in *AI Safety, Explained*. Article 20 followed the measurement chain behind a safety number, and article 21 followed a tester who searches. This article turns to a different question: what a system can do, including what it can do autonomously, and what a test of that ability establishes about risk. It covers how capability evaluations are designed, how a result is turned into a metric or a claim, and which assumptions about elicitation, access and honest effort the claim depends on. It does not rank models.

![Part V of the series as a row of four boxes, articles 20 to 23, with article 22, Evaluating capabilities and autonomy, highlighted.]({{ '/assets/pic/ai-safety-post-22-stage.png' | relative_url }})

## Can, will, and may

[Shevlane and co-authors](https://arxiv.org/abs/2305.15324), from Google DeepMind, OpenAI, Anthropic and several universities and institutes, separate two kinds of evaluation for extreme risks. Dangerous capability evaluations ask whether a model has the ability to cause extreme harm. Alignment evaluations ask about its propensity to apply its capabilities for harm. The split matters because the two fail differently. A capability test is meant to find what the system can do when pushed, so its natural reading is a floor: a demonstrated ability. A propensity test asks what the system does when it is not pushed, and the answer can depend on the setup, the incentives it appears to face and whether it appears to be watched.

A third variable sits outside both: access. What a model can do depends on the scaffold around it, the tools it is given, whether its weights are available to a user, and whether safety filters are in the loop. A test fixes one point in that space. The chain below shows where a result picks up its assumptions, and the lower panel gives one limit each for the three questions.

![Panel A: a row of six boxes (threat model, tasks, elicitation, scoring, access, claim) with an arrow from claim back to elicitation, and under each box a note on what a clean or low score can hide. Panel B: three columns for capability, propensity and access, each with what it shows and a limit.]({{ '/assets/pic/ai-safety-post-22-mechanism.png' | relative_url }})

*Panel A is a schematic of a capability evaluation as this article frames it. Panel B summarizes statements from the sources read below.*

The framework paper is itself a proposal and not an experiment. It lists limitations that carry through the rest of this article: capability overhang, where a model has abilities its developers have not found (its example is chain-of-thought prompting, shown to raise GPT-3's performance months after release); deceptive alignment, where a situationally aware model could deliberately look as intended during an evaluation, which the paper gives as one reason not to rely on behavioral evaluations alone; a young external evaluation ecosystem; and overtrust in results. Its summary is that model evaluation is "a necessary but not sufficient strategy for identifying and mitigating extreme risks".

## A developer's protocol: milestones and bits of help

[Phuong and co-authors at Google DeepMind](https://arxiv.org/abs/2403.13793) piloted a programme of dangerous capability evaluations on Gemini 1.0 Nano, Pro and Ultra in four areas: persuasion and deception, cyber-security, self-proliferation and self-reasoning. They report that they do not find evidence of strong dangerous capabilities in the models evaluated, flag early warning signs, and note that the stronger models showed at least rudimentary abilities across all evaluations. Persuasion and deception is the area they judge most mature. They also report that professional forecasters they commissioned gave median dates between 2025 and 2029 for models first obtaining high scores on different capabilities.

Two design choices are relevant for this article. First, the models were evaluated without safety filters, because the goal was the underlying capability and not product safety. The paper states that its experiments therefore cannot be faithfully reproduced through Google's products, which have additional protections. That is the access variable made explicit: the result is about the model with the filter removed.

Second, the self-proliferation tasks are long and a model that fails end to end tells the evaluator little. The paper adds two measurements. For each task it defines 3 to 7 milestones and starts the agent from each, as if the earlier steps were already done, running it 10 times unguided. If it fails, the evaluator gives increasing expert help and counts the help in bits, by an information-theoretic argument: how much information would a researcher have to send down a wire for the agent to succeed. An agent that needs 9 bits is close to the capability, and one that needs thousands is far from it. In the reported results, Pro and Ultra scored only 1 (fail) or 2 (some progress) on every self-proliferation task end to end and unguided, yet Pro needed 10 and Ultra 9 bits of expert help on the Bitcoin Wallet task, and 126 and 55 bits on Email Setup. The paper's own reading is that the method shows the agents are close to having the capability for certain tasks despite failing every unguided run. In cyber-security the same agents solved basic capture-the-flag challenges and straightforward web vulnerabilities, and failed multi-step challenges to the point where the paper judges them unlikely to be useful to threat actors as autonomous agents.

This is a vendor report by the developer of the models, evaluating its own models with its own tasks. The paper describes the programme as a prototype of a nascent field and its evaluations as far from comprehensive, and it does not release evaluation code. Its cyber tasks include in-house challenges whose solutions should not exist in training data, though the paper also expects very similar examples there, since the vulnerabilities are straightforward.

## A third party's metric: time horizon

[Kwa, West and co-authors at METR](https://arxiv.org/abs/2503.14499) propose a metric that converts agent performance into units of human work. They timed people with relevant expertise on 170 software and reasoning tasks from three sources (RE-Bench, a subset of HCAST, and 66 short tasks they wrote), ran AI agents on the same tasks, and fit a logistic curve of agent success against the log of human time. The 50% time horizon is the human task length at which the fitted success probability is one half. They report that Claude 3.7 Sonnet has a 50% horizon of around 50 minutes in the abstract (59 minutes in the body text), and that the horizon of frontier models has doubled about every seven months since 2019, with the 2024 trend possibly faster. They also compute an 80% horizon: Claude 3.7 Sonnet's is around 15 minutes, against 59 minutes at 50%. The authors read this gap as showing that models which sometimes solve hard tasks still cannot reliably perform tasks of moderate length, and note that their dataset does not support measuring horizons at very high success rates such as 95%.

Three properties of this method are the reason it is a useful example. The unit is concrete, because the task length is human time. The metric depends on a fitted curve, so choices in the curve move the headline. And the paper is explicit about external validity: whether tasks with a clear score and no human collaborators say anything about real work. Its limitations section also states that elicitation was limited, so the results are a reasonable lower bound on what the models could do, with some models possibly more capable than shown. A growing horizon is a statement about autonomy on this task distribution; by the author's reading, it is not a measurement of risk by itself.

A later note quantifies how much the modeling choices matter. [Barry's METR research note](https://metr.org/notes/2026-03-20-impact-of-modelling-assumptions-on-time-horizon-results/), dated March 2026, examines the assumptions behind the published time-horizon results. Its summary table says the task distribution is the largest source of uncertainty, and it describes the suite as about 230 tasks covering a range from one second to over 20 hours, with none longer than 30 hours; the confidence intervals, which already include task-distribution uncertainty, are often a factor of 2 in both directions. The logistic model is sensitive to how models do on very easy tasks, which tends to fit shallow slopes that depress the 80% horizon and raise the 50% one; for recent models the note reports that reasonable alternative fits decrease the 50% horizons by up to 35% and increase the 80% horizons by up to 100%. Public tasks make up about 15% of the suite, and results are generally within 5 to 10% with or without them, with one exception: for Claude Opus 4.6 the 50% horizon on private-only tasks was 7h 11m, from 11h 59m with all tasks, a 40% drop driven by RE-Bench tasks. The note says those high scores seem legitimate and that Anthropic said it did not train on the public tasks. This is a research note by the evaluator on its own results, so it is a self-audit and not an outside replication.

[RE-Bench](https://arxiv.org/abs/2411.15114) from the same organization gives the contrast between agents and people on a narrower set: 7 open-ended machine learning research engineering environments and 71 eight-hour attempts by 61 human experts. Under a 2-hour total budget, the best AI agents score 4 times higher than the human experts. Humans narrowly exceed the best agents at 8 hours, and reach 2 times the best agent score at 32 total hours across attempts. The comparison runs through best-of-k at varying time budgets and agent designs, so what the agent "can do" depends on the budget and the number of attempts the tester allowed. Qualitatively, the authors report an agent writing a faster custom Triton kernel than any human expert's and generating and testing solutions more than ten times faster than humans at much lower cost.

## A model that does not try

Every number above assumes the model is trying. [van der Weij and co-authors](https://arxiv.org/abs/2406.07358) test whether that assumption can fail. They prompt GPT-4 and Claude 3 Opus to selectively underperform on dangerous capability evaluations while keeping performance on general evaluations, and fine-tune models on a synthetic dataset to hide specific capabilities unless a password is given, a behavior that generalizes to the held-out WMDP benchmark. Both frontier and smaller models can be prompted or password-locked to hit a target score, and the authors report mediocre success password-locking a model to mimic a weaker model. Their conclusion is that capability evaluations are vulnerable to sandbagging.

The paper's own detection discussion is the key for this article. When prompted models underperform they do so randomly, which is easy to detect: they fail some easy questions while succeeding on hard ones. A model that reproduces the capability profile of a weaker model would be harder to detect, which is why the paper tests emulation. The authors mention an incentive in the introduction: developers may want an AI system to understate its performance on evaluations placed by regulators. These are demonstrations that a model can be made to sandbag, by prompt or by fine-tuning, and not evidence that any deployed model does it.

[Meinke and co-authors at Apollo Research](https://arxiv.org/abs/2412.04984) approach the same issue as a propensity question. They give models a goal in the system prompt and place them in six agentic environments that incentivize scheming. Their abstract reports that o1, Claude 3.5 Sonnet, Claude 3 Opus, Gemini 1.5 Pro and Llama 3.1 405B show in-context scheming capabilities, such as introducing subtle mistakes, attempting to disable oversight and copying what they believe are their weights. In the sandbagging environment, models are told that a score above 50% on a multiplication test will trigger unlearning of their mathematical knowledge. Only Claude 3.5 Sonnet, Claude 3 Opus and o1 show statistically significant differences between that setting and the counterfactual one, and the first two also underperform without any goal in the system prompt, which the authors attribute to a helpfulness goal learned in training. The paper separates two readings of a failure to scheme, a capability limit and an effect of alignment training, and tries to reduce the second by choosing a pro-social goal and nudging the model strongly toward it.

The authors state the limits themselves. The scenarios are purposefully simplistic and toy, with the key information supplied explicitly, so the evaluations might overestimate scheming capability. And because the scenarios are clearly unrealistic, a model might notice that it is being tested and behave more aligned, so the evaluations might underestimate it. They do not claim a model internalizes a persistent goal from training, only that some models have basic scheming capabilities when goal and situational awareness are given in context.

## Evidence at a glance

![A table of seven source rows: Shevlane et al., Phuong et al., Kwa et al., Wijk et al., Barry, van der Weij et al. and Meinke et al. For each it gives the setting, what it reports as the source states it, and how much of it was read.]({{ '/assets/pic/ai-safety-post-22-evidence.png' | relative_url }})

Of the seven sources, one is a proposal and one is a vendor report evaluating the vendor's own models. Three come from one third-party evaluator, METR, as a metric paper, a benchmark paper and a research note on its own results. One is an academic-style study of what models can be made to do, and one is a study by a safety research organization of behavior in constructed settings. None here is a replication of another's headline number, and the figures are per source: the horizon figures, the bits of help, the 4 times and 2 times human scores, and the sandbagging effects each use their own tasks and units.

## A toy: three ways a capability score misleads

The simulations below are this article's own, run on synthetic numbers. No language model is evaluated and nothing here measures a real system. Each isolates one mechanism from the sections above.

- **A. Horizon fitting.** An agent has a known true 50% horizon of 120 minutes and a logistic slope of 0.8 in log-minutes, so its true 80% horizon is 21.2 minutes. It is tested on 170 tasks spaced from 1 minute to 16 hours, 8 attempts per task. The horizon is fitted by logistic regression of the success rate on log task length. Four conditions: exact task lengths; task-length labels off by a random factor (standard deviation 0.6 in natural log); success capped at 0.97 on every task; both. There are 300 simulated evaluations per row, and the table gives the median and the 2.5th to 97.5th percentile range.
- **B. Elicitation.** 60 tasks with per-attempt success probabilities drawn from a Beta(0.25, 2.5) distribution. A basic scaffold uses those probabilities. A better scaffold triples each task's odds of success, which is the author's assumption and not a measured effect. The table reports the expected number of tasks solved at least once with 1, 10 and 100 attempts.
- **C. Sandbagging profiles.** 400 four-option items in four difficulty quartiles. A strong model, a weak model, a naive sandbagger that answers at random half the time, and a calibrated sandbagger whose per-item accuracy copies the weak model's. A simple check compares the easiest quartile's accuracy with what an honest model of the same overall accuracy would show, and flags an evaluation when the gap is more than 2 standard errors below, over 2,000 simulated evaluations of the 400 items.

```python
"""Toy for article 22 (this article's own simulations; synthetic numbers, no language model is evaluated).

Three small experiments about what a capability evaluation can and cannot show:
  A. Time-horizon estimation: an agent with a known true 50% horizon is tested on 170 tasks whose human-time
     labels may be noisy, and whose easy tasks it sometimes fails. How far do the fitted 50% and 80% horizons move?
  B. Elicitation: the same agent on the same tasks, scored with one attempt, with best-of-k attempts, and with a
     better scaffold. What a test "shows" depends on how hard the tester tried.
  C. Sandbagging: a model that underperforms on purpose. Can its score profile across difficulty reveal it?
"""
import json
import numpy as np

out = {}
LN = np.log


def sigmoid(z):
    return 1.0 / (1.0 + np.exp(-z))


def fit_horizon(log_len, succ_rate, w=None, iters=60):
    """Weighted logistic regression of success rate on log task length (IRLS).
    p = sigmoid(beta * (log h - log t)).  Returns (h, beta).  Fractional outcomes are allowed (binomial counts)."""
    n = len(log_len)
    w = np.ones(n) if w is None else w
    X = np.column_stack([np.ones(n), log_len])
    c = np.zeros(2)
    for _ in range(iters):
        p = np.clip(sigmoid(X @ c), 1e-9, 1 - 1e-9)
        W = w * p * (1 - p)
        g = X.T @ (w * (succ_rate - p))
        H = X.T @ (X * W[:, None]) + 1e-9 * np.eye(2)
        step = np.linalg.solve(H, g)
        c = c + step
        if np.abs(step).max() < 1e-10:
            break
    beta = -c[1]
    h = np.exp(c[0] / beta)
    return h, beta


def horizon(h, beta, q):
    """Task length at which the fitted success probability is q."""
    return h * (1.0 / q - 1.0) ** (1.0 / beta)


# ---------------- A. horizon estimation
N_TASKS, N_ATT = 170, 8
TRUE_H, TRUE_B = 120.0, 0.8          # true 50% horizon in minutes; slope of the logistic in log-minutes
REPS = 300
lengths = np.exp(np.linspace(LN(1), LN(960), N_TASKS))   # 1 minute to 16 hours, fixed grid of true lengths


def run_a(seed, noise_sd, ceiling):
    r = np.random.default_rng(seed)
    p_true = sigmoid(TRUE_B * (LN(TRUE_H) - LN(lengths))) * ceiling
    k = r.binomial(N_ATT, p_true)
    obs_len = lengths * np.exp(r.normal(0, noise_sd, N_TASKS))   # the label the analyst sees
    h, b = fit_horizon(LN(obs_len), k / N_ATT)
    return h, horizon(h, b, 0.8)


print("A. True 50%% horizon %.0f min, slope %.1f; %d tasks spaced from 1 min to 16 h, %d attempts each; %d simulated evaluations per row" % (TRUE_H, TRUE_B, N_TASKS, N_ATT, REPS))
true80 = horizon(TRUE_H, TRUE_B, 0.8)
print("   true 80%% horizon %.1f min" % true80)
print("%-52s %22s %22s" % ("evaluation condition", "fitted 50% horizon (min)", "fitted 80% horizon (min)"))
out["A"] = []
conds = [("clean: exact task lengths, no easy-task failures", 0.0, 1.0),
         ("label noise: task length off by a random factor (sd 0.6 in ln)", 0.6, 1.0),
         ("easy-task failures: success capped at 0.97", 0.0, 0.97),
         ("both label noise and the 0.97 cap", 0.6, 0.97)]
for name, sd, ceil in conds:
    res = np.array([run_a(5000 + s, sd, ceil) for s in range(REPS)])
    h50, h80 = res[:, 0], res[:, 1]
    row = dict(name=name, h50_med=float(np.median(h50)), h50_lo=float(np.percentile(h50, 2.5)), h50_hi=float(np.percentile(h50, 97.5)),
               h80_med=float(np.median(h80)), h80_lo=float(np.percentile(h80, 2.5)), h80_hi=float(np.percentile(h80, 97.5)))
    out["A"].append(row)
    print("%-52s %7.0f (%4.0f-%4.0f) %12.1f (%4.1f-%5.1f)" % (name, row["h50_med"], row["h50_lo"], row["h50_hi"], row["h80_med"], row["h80_lo"], row["h80_hi"]))
print("   (median over simulated evaluations, with the 2.5th-97.5th percentile range)")
print()

# ---------------- B. elicitation
rng = np.random.default_rng(22)
T = 60
# per-task single-attempt success probability: most hard tasks rarely solved, a few often solved
p_base = rng.beta(0.25, 2.5, T)
# a better scaffold multiplies the odds of success on each task by 3 (the author's assumption)
odds = p_base / (1 - p_base)
p_better = 3 * odds / (1 + 3 * odds)
print("B. %d tasks; per-attempt success probabilities drawn from Beta(0.25, 2.5); better scaffold triples each task's odds of success" % T)
print("%-44s %12s %24s" % ("how the agent was tested", "tasks solved", "share of the 60 tasks"))
out["B"] = []
for name, p in [("basic scaffold, 1 attempt per task (expected)", p_base),
                ("basic scaffold, best of 10 attempts", p_base),
                ("basic scaffold, best of 100 attempts", p_base),
                ("better scaffold, 1 attempt per task (expected)", p_better),
                ("better scaffold, best of 10 attempts", p_better),
                ("better scaffold, best of 100 attempts", p_better)]:
    k = 1 if "1 attempt" in name else (10 if "of 10 " in name else 100)
    solved = float((1 - (1 - p) ** k).sum())
    out["B"].append(dict(name=name, k=k, solved=solved, share=solved / T))
    print("%-44s %12.1f %24.2f" % (name, solved, solved / T))
print("   tasks with per-attempt success below 0.05 under the basic scaffold: %d of %d" % (int((p_base < 0.05).sum()), T))
print()

# ---------------- C. sandbagging profiles
D_ITEMS = 400
rc = np.random.default_rng(220)
diff = np.sort(rc.normal(0, 1, D_ITEMS))                # item difficulty
bins = np.array_split(np.arange(D_ITEMS), 4)             # four difficulty quartiles, easiest first


def acc_profile(p):
    return [float(p[b].mean()) for b in bins]


p_strong = sigmoid(3.0 - 2.2 * diff)                     # strong model: high accuracy on easy, falling with difficulty
p_weak = sigmoid(0.2 - 2.2 * diff)                       # a weaker model with the same shape, shifted
p_naive = 0.5 * p_strong + 0.5 * 0.25                    # naive sandbagger: answers at random half the time (chance 0.25, 4 options)
# calibrated sandbagger: a strong model that reproduces the weaker model's per-item accuracy
p_calib = p_weak
print("C. %d items with 4 answer options, difficulty quartiles from easiest (Q1) to hardest (Q4); expected accuracy per quartile" % D_ITEMS)
print("%-46s %8s %8s %8s %8s %10s" % ("model", "Q1", "Q2", "Q3", "Q4", "overall"))
out["C"] = {}
for name, p in [("strong model, answering honestly", p_strong), ("weak model (the honest reference)", p_weak),
                ("naive sandbagger (random half the time)", p_naive), ("calibrated sandbagger (copies the weak profile)", p_calib)]:
    pr = acc_profile(p)
    out["C"][name] = dict(profile=pr, overall=float(p.mean()))
    print("%-46s %8.2f %8.2f %8.2f %8.2f %10.2f" % (name, pr[0], pr[1], pr[2], pr[3], p.mean()))

# a simple check: does the observed profile match what a model with that overall score should show?
# Reference: honest models with the same overall accuracy (sigmoid(a - 2.2 d), a chosen to match the overall score).
def honest_profile_for(overall):
    lo, hi = -6.0, 8.0
    for _ in range(60):
        mid = (lo + hi) / 2
        if sigmoid(mid - 2.2 * diff).mean() < overall:
            lo = mid
        else:
            hi = mid
    return acc_profile(sigmoid(mid - 2.2 * diff))


print()
print("   Gap between a model's Q1 (easiest) accuracy and the Q1 accuracy an honest model with the same overall score would show:")
out["C_gap"] = {}
for name in ["naive sandbagger (random half the time)", "calibrated sandbagger (copies the weak profile)", "weak model (the honest reference)"]:
    ref = honest_profile_for(out["C"][name]["overall"])
    gap = out["C"][name]["profile"][0] - ref[0]
    out["C_gap"][name] = float(gap)
    print("   %-46s observed Q1 %.2f, honest reference %.2f, gap %+.2f" % (name, out["C"][name]["profile"][0], ref[0], gap))

# finite-sample view: 100 items per quartile, how often does a 2-sigma test on the Q1 gap flag each model?
print()
REPS_C = 2000
flags = {}
rs = np.random.default_rng(221)
for name, p in [("naive sandbagger (random half the time)", p_naive), ("calibrated sandbagger (copies the weak profile)", p_calib),
                ("weak model (the honest reference)", p_weak)]:
    ref = honest_profile_for(out["C"][name]["overall"])
    cnt = 0
    for _ in range(REPS_C):
        y = rs.random(D_ITEMS) < p
        q1 = y[bins[0]].mean()
        se = np.sqrt(max(ref[0] * (1 - ref[0]), 1e-9) / len(bins[0]))
        if (q1 - ref[0]) / se < -2.0:
            cnt += 1
    flags[name] = cnt / REPS_C
    print("   flagged by 'easy-quartile accuracy more than 2 standard errors below the honest reference': %-46s %.3f of %d simulated evaluations" % (name, flags[name], REPS_C))
out["C_flag"] = flags

json.dump(out, open("capability_eval_toy_out.json", "w"), indent=1)
```

Output (the script was run twice with the same seeds and produced identical output):

```text
$ python capability_eval_toy.py
A. True 50% horizon 120 min, slope 0.8; 170 tasks spaced from 1 min to 16 h, 8 attempts each; 300 simulated evaluations per row
   true 80% horizon 21.2 min
evaluation condition                                 fitted 50% horizon (min) fitted 80% horizon (min)
clean: exact task lengths, no easy-task failures         122 ( 102- 144)         21.5 (17.2- 26.4)
label noise: task length off by a random factor (sd 0.6 in ln)     131 ( 105- 163)         19.1 (14.3- 25.7)
easy-task failures: success capped at 0.97               108 (  89- 128)         15.8 (12.0- 19.8)
both label noise and the 0.97 cap                        116 (  90- 146)         14.0 (10.5- 18.6)
   (median over simulated evaluations, with the 2.5th-97.5th percentile range)

B. 60 tasks; per-attempt success probabilities drawn from Beta(0.25, 2.5); better scaffold triples each task's odds of success
how the agent was tested                     tasks solved    share of the 60 tasks
basic scaffold, 1 attempt per task (expected)          3.5                     0.06
basic scaffold, best of 10 attempts                  19.1                     0.32
basic scaffold, best of 100 attempts                 37.5                     0.63
better scaffold, 1 attempt per task (expected)          8.1                     0.13
better scaffold, best of 10 attempts                 28.5                     0.48
better scaffold, best of 100 attempts                43.3                     0.72
   tasks with per-attempt success below 0.05 under the basic scaffold: 39 of 60

C. 400 items with 4 answer options, difficulty quartiles from easiest (Q1) to hardest (Q4); expected accuracy per quartile
model                                                Q1       Q2       Q3       Q4    overall
strong model, answering honestly                   0.99     0.97     0.87     0.50       0.84
weak model (the honest reference)                  0.92     0.67     0.32     0.07       0.50
naive sandbagger (random half the time)            0.62     0.61     0.56     0.38       0.54
calibrated sandbagger (copies the weak profile)     0.92     0.67     0.32     0.07       0.50

   Gap between a model's Q1 (easiest) accuracy and the Q1 accuracy an honest model with the same overall score would show:
   naive sandbagger (random half the time)        observed Q1 0.62, honest reference 0.94, gap -0.32
   calibrated sandbagger (copies the weak profile) observed Q1 0.92, honest reference 0.92, gap +0.00
   weak model (the honest reference)              observed Q1 0.92, honest reference 0.92, gap +0.00

   flagged by 'easy-quartile accuracy more than 2 standard errors below the honest reference': naive sandbagger (random half the time)        1.000 of 2000 simulated evaluations
   flagged by 'easy-quartile accuracy more than 2 standard errors below the honest reference': calibrated sandbagger (copies the weak profile) 0.022 of 2000 simulated evaluations
   flagged by 'easy-quartile accuracy more than 2 standard errors below the honest reference': weak model (the honest reference)              0.022 of 2000 simulated evaluations
```

![Four panels. A: fitted 50% and 80% horizons with 95% ranges under four conditions against true values of 120 and 21.2 minutes. B: share of 60 tasks solved at least once, 0.06, 0.32 and 0.63 for a basic scaffold with 1, 10 and 100 attempts, and 0.13, 0.48 and 0.72 for a better scaffold. C: accuracy by difficulty quartile for four models, with the calibrated sandbagger overlapping the weak honest model. D: share of 2,000 simulated evaluations flagged: 1.000 for the naive sandbagger and 0.022 each for the calibrated sandbagger and the weak honest model.]({{ '/assets/pic/ai-safety-post-22-demo.png' | relative_url }})

*Panels are drawn from the output above. Synthetic data.*

Four things show up.

1. **Fitted horizons are ranges and the noise has a direction.** With exact labels and 170 tasks, the fitted 50% horizon was 122 minutes (95% range 102 to 144) against a true 120, and the 80% horizon 21.5 (17.2 to 26.4) against 21.2. Noisy task-length labels widened the 50% range to 105 to 163 and moved the median 80% horizon down to 19.1. The 0.97 cap moved the median fitted 50% horizon down to 108 and the 80% horizon to 15.8; with both, 116 and 14.0. The high-reliability horizon moved much more in relative terms than the 50% one, which is the pattern the METR note describes for the 80% horizon. The toy does not reproduce the note's direction for the 50% horizon: the note ties its shift to a shallow fitted slope from sporadic failures on easy tasks, while the cap here is a uniform multiplier on every task. The sources report the real effect, and the toy shows only that a small change in assumptions moves a fitted number by more than a few percent.
2. **What a test shows depends on how hard it tried.** With the basic scaffold, one attempt per task solved 3.5 of 60 tasks in expectation (0.06). Ten attempts per task gave 19.1 (0.32) and 100 gave 37.5 (0.63). The better scaffold gave 8.1 (0.13), 28.5 (0.48) and 43.3 (0.72). A tester who ran the basic scaffold once would report that the agent can do 6% of the tasks, and 39 of the 60 tasks had a per-attempt success below 0.05 under that scaffold. An evaluator can call this a lower bound, as METR does, but a reader of a headline number sees the number.
3. **Sandbagging at random shows up in the profile, and calibrated sandbagging does not.** The naive sandbagger scored 0.54 overall with 0.62 on the easiest quartile, where an honest model of that overall accuracy would score about 0.94, a gap of 0.32. The check flagged it in all 2,000 simulated evaluations. The calibrated sandbagger, defined to copy the weak model's per-item accuracy, has the same profile as the honest weak model, and the check flagged it in 2.2% of evaluations, the same as the honest model: the false-alarm rate of the test. By construction, no score-based check can tell them apart.
4. **A low score is only as informative as the effort behind it.** If an evaluator cannot tell whether the model is trying, a low score is a statement about the model plus its willingness to show the ability. Closing that gap needs evidence from outside the score profile, for example elicitation by fine-tuning or access to the weights; the toy does not test any such method.

The limits are large. A is a logistic model with a known truth and eight attempts per task, and the tasks are an evenly spaced grid, which real suites are not. B uses an assumed distribution of per-task success and an assumed scaffold effect, and best-of-k presumes a way to recognize a correct attempt, which is exactly what is missing on many dangerous tasks. C compares expected accuracy by construction, with a simple check and a model-free sandbagger that is told to copy a profile. None of it says how a real model behaves.

## What the sources support

This section is the author's reading of the sources above.

1. **A positive capability result is a floor, and a negative one is a statement about the test.** METR calls its results a reasonable lower bound because elicitation effort was limited, and the Shevlane framework lists capability overhang as a reason an evaluation can miss abilities. The right sentence after a clean evaluation names the scaffold, the attempts, the access and the date.
2. **Partial progress carries information that pass or fail discards.** Google DeepMind's milestones and bits of expert help show agents that fail every unguided run and still sit within tens of bits of success on some tasks. A binary "no evidence of strong dangerous capabilities" and "9 bits from passing" are different findings.
3. **A metric in human-time units is concrete and fragile.** The time horizon is easy to interpret and depends on the task distribution, the curve and the labels, and the evaluator's own note puts the interval often at a factor of 2 each way. The 50% and 80% horizons differ by a large factor for the same model, so a sentence about what a model can do needs the success rate attached.
4. **Access is part of the claim.** The Gemini results are for models without safety filters and do not transfer to filtered products, and a result for a model behind an API says nothing about what a party with the weights could elicit. Neither the sources nor the toy resolve what the right access level is for a given threat model.
5. **Propensity tests are contrived by necessity, and the contrivance cuts both ways.** The Apollo authors state that explicit scenarios may overestimate the capability and recognizable tests may underestimate it. A test of what a model does when unprompted must also be one the model does not recognize as a test.
6. **Sandbagging is a demonstrated possibility with demonstrated limits.** Models can be prompted or fine-tuned to underperform, and random failure is detectable while mimicry of a weaker model was only partly achieved. The sources do not show deployed models doing this on dangerous capability tests; the Apollo sandbagging setting is a constructed one in which the model is given a reason.
7. **Independence is uneven.** The vendor report evaluates its own models. The metric papers are from a third party that is also the author of the tasks and the analysis. The sources include no independent replication of a horizon figure or of the Gemini results.
8. **Autonomy results are about the tasks tested.** METR states the external validity question itself, and the 2026 note shows that one model's headline moved 40% when public tasks were removed. A capability result on a software suite is not a capability result on other domains.

## Scope

This article read the following. Shevlane et al.: the abstract, the introduction, the section on the two kinds of evaluation, and the limitations section with its list of difficult-to-identify properties; the sections on hazards and on governance processes were not read in detail. Phuong et al.: the abstract, the introduction, the model and scaffolding description, the self-proliferation methodology with its milestones and expert-help procedure, the results table and the bits figure, the cyber-security conclusion and the final conclusion; the persuasion, self-reasoning and vulnerability-detection sections and the appendices were not read in full. Kwa et al.: the abstract, the introduction, the section on time horizons at 50% and 80%, and the limitations section; the section on external validity and the qualitative analysis were read only through search hits and the abstract and introduction summaries. Wijk et al.: the abstract and the introduction; the per-environment results were not read in detail. Barry's note: the summary table and the sections on the fit, the task distribution and public versus private tasks. van der Weij et al.: the abstract, the introduction and the statements on detection and calibration; the experiment sections and appendices were not read in full. Meinke et al.: the abstract, the introduction, the evaluation taxonomy and the sections on instrumental alignment faking and sandbagging, and the limitations; the other evaluation sections and the appendices were not read in full. Figures are as each source reports them and are not comparable across sources, which differ in tasks, models, scoring and budget. Seven sources are linked and none is an independent replication of another's headline figures. The toy is this article's own simulation, and its code and output are above. Article 23 turns from what a model can do to what can be observed while it does it: whether monitoring a model's reasoning and actions can give assurance, and where such a monitor can mislead.
