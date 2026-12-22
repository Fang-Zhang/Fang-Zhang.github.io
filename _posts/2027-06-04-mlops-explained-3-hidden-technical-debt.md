---
title: "MLOps, Explained (3/24): Hidden Technical Debt"
date: 2027-06-04 05:55:00 +1200
categories: [Tech, AI/ML]
tags: [mlops, machine-learning, technical-debt, data-dependencies, feedback-loops, entanglement, ml-test-score, series]
description: "Why a model that is cheap to build is expensive to keep. Cunningham's debt metaphor, the Sculley et al. catalogue (entanglement, data dependencies, feedback loops, glue code, configuration) and the Breck et al. test rubric are read for what they claim and what they measure; four synthetic experiments then run the mechanisms: a silent, ranking-preserving upstream update cut net value in 20 of 20 runs (768 to 568 units per 1000 orders), a legacy feature was nearly free to remove and cheap to lose, and a model retrained on labels its own actions had changed lost 55 percent of the value of a frozen one. Third of 24 articles."
---

**Where this sits:** Part I of VI - From Model to System. This is article 3 of 24 in *MLOps, Explained*. Article 2, *The Life of a Model*, followed one model from objective to retirement as a sequence of decisions. This article asks what makes each of those decisions harder than it looks: the costs that accumulate around a model while it runs. Article 4 then asks when a model should be built at all.

![The six parts of the series as a row of boxes, with Part I, From Model to System, highlighted, above a strip of twenty-four numbered cells with cells 1 to 4 lightly highlighted and cell 3 in darker yellow.]({{ '/assets/pic/mlops-explained-post-3-stage.png' | relative_url }})
_The series in six parts and twenty-four articles. Part I, highlighted, covers articles 1 to 4; this is article 3. The grouping is this series' own._

A model is quick to build and slow to retire. A first version can be trained in an afternoon, and the work that follows is what takes years: keeping its inputs meaning what they meant, knowing who uses its output, changing it without breaking something else, and noticing when it has started to teach itself the wrong lesson. This article reads the three sources that frame the cost and then runs four of the mechanisms on a small synthetic system, so that each claim is paired with a number from code that can be rerun.

## The setting and its conditions

- **Scope.** The same predictive system as articles 1 and 2: a model fitted to data that produces a score or a class. This article is about the cost of keeping such a system running and changeable, not about its accuracy at launch.
- **Sources read.** [Cunningham, "The WyCash Portfolio Management System" (OOPSLA 1992 experience report)](https://c2.com/doc/oopsla92.html): the c2.com copy, about four thousand characters, in full; the ACM version was not opened. [Sculley et al., "Hidden Technical Debt in Machine Learning Systems" (NeurIPS 2015)](https://papers.nips.cc/paper_files/paper/2015/hash/86df7dcfd896fcaf2674f757a2463eba-Abstract.html): sections 1 to 9 in full text from the proceedings PDF, including its single figure's caption; the reference list was not read, so statements the paper attributes to its references (for example the Knight Capital loss) are reported as the paper's and not checked. [Breck et al., "The ML Test Score" (IEEE Big Data 2017)](https://research.google/pubs/the-ml-test-score-a-rubric-for-ml-production-readiness-and-technical-debt-reduction/): the introduction, the seven data tests and seven model tests, the first four infrastructure tests, monitoring tests 1 to 3 and 5 to 7, the scoring section and the survey discussion through its dependency and framework findings. The remaining tests were read as headings only, and the numerical results in the paper's Figure 4 were not read.
- **Kinds of source.** Cunningham's report is a single-product experience report that introduced a metaphor. Sculley and colleagues, all at Google, argue from the authors' experience; the text read contains one schematic figure and no measurements, and says its aim is awareness, not novel algorithms. Breck and colleagues, also at Google, propose a rubric drawn from production systems and report an interview survey of 36 internal teams. None of the three is an independent evaluation, and none measures whether following its advice lowers cost.
- **Own calculations.** The experiments below were written and run for this article. Data, costs and thresholds are synthetic and invented. They show that a mechanism exists and how large it is in one small setting. They say nothing about how often these failures occur or how much they cost in real systems.

## Debt as a metaphor, and where it stops fitting

Cunningham's report, written about a portfolio-management product, uses the metaphor in one passage: "Shipping first time code is like going into debt. A little debt speeds development so long as it is paid back promptly with a rewrite." It adds: "The danger occurs when the debt is not repaid." The point of the metaphor is that speed is borrowed and that the interest is paid later, on every change.

Sculley and colleagues attribute the metaphor to Cunningham in 1992 and carry it to machine learning. Their introduction states the observation that motivates the paper: "developing and deploying ML systems is relatively fast and cheap, but maintaining them over time is difficult and expensive". They name what is special about ML: it has "all of the maintenance problems of traditional code plus an additional set of ML-specific issues", and the debt "may be difficult to detect because it exists at the system level rather than the code level". The ordinary payments, refactoring, tests, deleting dead code, tighter APIs, remain useful but "are not sufficient" for the system-level part.

The metaphor has a limit that the paper itself states in its conclusion: "Technical debt is a useful metaphor, but it unfortunately does not provide a strict metric that can be tracked over time." Its remedy is a list of questions, not a number: how easily an entirely new algorithmic approach can be tested at full scale, what the transitive closure of all data dependencies is, how precisely the impact of a change can be measured, whether improving one model or signal degrades others, and how quickly new members can be brought up to speed. It adds that "a team is still able to move quickly" is not evidence of low debt, since the cost becomes visible only over time.

## The catalogue: what the paper claims, by where the debt sits

The paper's claims group by the part of the system they concern. The figure maps them, and marks which this article exercises in code.

![A central yellow box labelled model, fit and predict, surrounded by boxes for data dependencies, entanglement, consumers, upstream producers, feedback loops, pipelines and glue, configuration, and monitoring and the external world. Boxes for data dependencies, entanglement and feedback loops are green, the others grey. Arrows run from upstream producers to the model and from the model to feedback loops, and a dashed arc returns from feedback loops to upstream producers labelled recorded outcomes become future training data.]({{ '/assets/pic/mlops-explained-post-3-debt-map.png' | relative_url }})
_Categories of ML technical debt from Sculley et al., arranged around one model. Green boxes are exercised by an experiment in this article (letters match the results below); grey boxes are described from the sources only. The arrangement is the author's._

**Entanglement and boundaries.** The paper argues that strong abstraction boundaries are hard to keep in ML because "ML is required in exactly those cases when the desired behavior cannot be effectively expressed in software logic without dependency on external data". Its entanglement claim is the CACE principle, "Changing Anything Changes Everything": changing the input distribution of one feature may change "the importance, weights, or use of the remaining n − 1 features", and "No inputs are ever really independent". The paper says this applies equally to hyperparameters, sampling and thresholds. It adds that ensembles, a proposed mitigation, can themselves entangle, because they work when component errors are uncorrelated, so that improving one component can make the system worse. Two further patterns concern boundaries: correction cascades, where a model is trained on top of another model's output to solve a slightly different problem, creating "an improvement deadlock" in which improving a component harms the system, and undeclared consumers, where a prediction is used by systems the owner does not know about, which makes any change to the model costly even if it is an improvement.

**Data dependencies.** The paper claims data dependencies "carry a similar capacity for building debt" as code dependencies "but may be more difficult to detect", since there is no compiler-like static analysis for them. It separates two kinds. An unstable dependency is an input signal that changes behaviour over time, because it comes from another model that updates, from a lookup table, or because another team owns it. The paper warns that "improvements" to such a signal "may have arbitrary detrimental effects in the consuming system" and gives the mechanism: a model fitted to a mis-calibrated signal "will have sudden ramifications" when the signal is corrected. Its mitigation is a versioned, frozen copy of the signal, at the price of staleness and of maintaining several versions. An underutilized dependency is an input that adds little, kept as a legacy feature, in a bundle, as an epsilon-feature, or as a correlated stand-in. The paper says these "can be detected via exhaustive leave-one-feature-out evaluations".

**Feedback loops.** A direct loop is one where "a model may directly influence the selection of its own future training data". The paper notes that bandit algorithms are the theoretically correct tool but "do not necessarily scale well" to large action spaces, and that "some amount of randomization" or isolating part of the data from the model can mitigate the effect. A hidden loop is one where two systems influence each other through the world, for example two stock-market prediction models at different companies, and may exist "between completely disjoint systems".

**Pipelines, configuration, the world.** The paper describes glue code, pipeline jungles and dead experimental code paths as the result of wrapping general-purpose packages and adding signals incrementally. Its quantitative-sounding statement is hedged: "a mature system might end up being (at most) 5% machine learning code and (at least) 95% glue code". It is a statement of possibility attributed to the authors' experience, not a measured share. On configuration, it says the number of lines "can far exceed the number of lines of the traditional code", and lists principles such as making it easy to see the difference in configuration between two models and checking configuration into a repository after code review. On the external world it names fixed thresholds in dynamic systems (a manually set threshold goes stale when the model updates) and monitoring: prediction bias, action limits and upstream producers. Section 8 adds data testing, reproducibility, process management and cultural debt, the last meaning teams should reward "deletion of features, reduction of complexity" as much as accuracy gains.

What the paper does not do is show how common any of this is, how large the costs are, or that its mitigations work; it says it hopes to raise awareness. The claims are plausible and widely repeated, and each is checkable on a small system, which the experiments below do for four of them.

## Turning the catalogue into tests: the ML Test Score

Breck and colleagues move from a catalogue to a rubric. Their paper states that ML training can be seen as analogous to compilation, "where the source is both code and training data", so that data need tests like code and a trained model needs production practices like a binary. It lists 28 tests in four groups of seven (features and data, model development, ML infrastructure, monitoring), each written as an assertion to be checked.

Several map directly to the catalogue. The data test "All features are beneficial" suggests training a set of models each with one of k features removed, the leave-one-feature-out check of Sculley et al. The monitoring test "Dependency changes result in notification" explains why unstable dependencies escape ordinary alarms: changes in a source system "can radically change the feature's meaning ... without necessarily producing values that are strange enough to trigger other monitoring", and its remedy is organisational, to subscribe to the dependency's announcements and make sure its owner knows the data is used. The monitoring test on prediction quality offers a label-free check, comparing the average prediction with the observed rate, with the caveat that "knowing that a model is unbiased is not enough to know it is any good".

The scoring rule is short. Each test earns half a point if run manually with documented results and a full point if automated and repeated. Points are summed per group, and the final score is the minimum of the four group sums, chosen because "all four sections are important". The paper's interpretation table runs from 0 ("more of a research project than a productionized system") to above 5, and says it was "calibrated against a number of internal ML systems". In its survey, "none of these tests was implemented by more than 80% of teams", and it calls the training/serving skew test "perhaps the most important and least implemented test". That is the paper's reading of 36 internal teams. It does not show that a higher score predicts fewer incidents, and no external validation was read.

## A small system to run the mechanisms on

The experiments reuse the synthetic order system of articles 1 and 2 (`system.py`, unchanged, SHA-256 61329bda4fc0d319...) and the same invented objective: flagging an order for an extra check costs 3 units and prevents a return worth 10, so a model should flag orders whose predicted return probability exceeds 0.3, and a policy is judged by net value per 1000 orders. Three things are added. A hidden customer-history factor `z` enters the return rule with weight 0.8, which raises the return rate from 0.27 to about 0.29. A `legacy_segment` column copies `is_new_customer` but disagrees on 5 percent of orders. An `avg_item_price` column is basket value divided by item count, correlated with `basket_value`. The model is a scikit-learn standardisation plus logistic regression. Each run uses 6,000 training orders and 20,000 evaluation orders drawn from distinct seeds. Seed 0 is shown in detail and seeds 1 to 20 are repeats of the whole procedure. Environment: Python 3.14.7, scikit-learn 1.9.1, NumPy 2.5.4, pandas 3.1.1, SciPy 1.18.1; `debt.py` SHA-256 67198445960080d6....

**Tests.** The experiment code carries sixteen unit tests. They check the value arithmetic by hand, determinism, the schema contract, that the legacy column disagrees on about 5 percent of rows, that the upstream update preserves ranking while improving calibration, that a model without the legacy column ignores it and a model with it reacts when it is zeroed, that removing a feature moves other coefficients more when features are correlated than when they are independent, that recorded labels never exceed true labels for checked orders, and that runs are reproducible:

```text
test_base_features_match_schema_contract (__main__.DataTests.test_base_features_match_schema_contract) ... ok
test_deterministic (__main__.DataTests.test_deterministic) ... ok
test_legacy_segment_disagrees_about_five_percent (__main__.DataTests.test_legacy_segment_disagrees_about_five_percent) ... ok
test_value_by_hand (__main__.DataTests.test_value_by_hand) ... ok
test_correlated_features_move_more_than_independent_ones (__main__.EntanglementTests.test_correlated_features_move_more_than_independent_ones) ... ok
test_independent_features_barely_move_when_one_is_removed (__main__.EntanglementTests.test_independent_features_barely_move_when_one_is_removed) ... ok
test_regularisation_change_moves_other_coefficients_most (__main__.EntanglementTests.test_regularisation_change_moves_other_coefficients_most) ... ok
test_frozen_policy_is_stable_in_stationary_world (__main__.FeedbackTests.test_frozen_policy_is_stable_in_stationary_world) ... ok
test_holdout_leaves_ten_percent_unchecked (__main__.FeedbackTests.test_holdout_leaves_ten_percent_unchecked) ... ok
test_recorded_labels_never_positive_for_checked_orders (__main__.FeedbackTests.test_recorded_labels_never_positive_for_checked_orders) ... ok
test_runs_deterministic (__main__.FeedbackTests.test_runs_deterministic) ... ok
test_model_with_legacy_reacts_when_it_is_zeroed (__main__.UnderutilisedTests.test_model_with_legacy_reacts_when_it_is_zeroed) ... ok
test_model_without_legacy_ignores_it (__main__.UnderutilisedTests.test_model_without_legacy_ignores_it) ... ok
test_pinned_signal_is_reproducible (__main__.UpstreamTests.test_pinned_signal_is_reproducible) ... ok
test_silent_update_changes_decisions_for_unchanged_consumer (__main__.UpstreamTests.test_silent_update_changes_decisions_for_unchanged_consumer) ... ok
test_v2_has_same_ranking_and_better_calibration (__main__.UpstreamTests.test_v2_has_same_ranking_and_better_calibration) ... ok

----------------------------------------------------------------------
Ran 16 tests in 0.722s

OK
```

### A. Changing one thing changes the others

Sculley and colleagues' CACE claim is tested on a model with six features, the four base features plus the two correlated extras. Four changes are made, each followed by a refit: removing `avg_item_price`, removing `legacy_segment`, training on data where `basket_value` is scaled by 1.5, and changing the regularisation strength from C = 1 to C = 0.001. For each, the table gives the largest change in any other feature's standardised coefficient and the share of evaluation orders whose flag decision flipped. A control removes `n_items` from the four independent base features.

```text
A. Change one thing, refit, measure what else moves (6 features, 20 seeds; seed 0 in brackets)
change                                                max |coef change|, other features  decisions flipped
remove avg_item_price                                  0.031 [0.025]                 0.74% [0.66%]
remove legacy_segment                                  0.042 [0.068]                 0.43% [0.75%]
basket_value distribution x1.5 in training data        0.060 [0.052]                 1.90% [1.55%]
regularisation C 1 -> 0.001                            0.338 [0.313]                 3.03% [3.37%]
control, drop n_items from the 4 independent base features: max |coef change| 0.008 [0.006]
```

The mechanism is real and, for ordinary changes, small here. Removing a correlated feature moves the other coefficients by 0.03 to 0.04, four to five times the 0.008 seen when an independent feature is removed (which is sampling noise), and flips under 1 percent of decisions. Changing the training distribution of one feature moves others by 0.06 and flips 1.9 percent. The large mover is a setting, regularisation, which shifts another coefficient by 0.34 and flips 3.0 percent of decisions. Net value moved by only a few units per 1000 orders in seed 0 (585.6 at baseline, 574.8 to 587.5 after the changes), so in this model the entanglement shows up as unstable explanations and individual decisions, not as lost value. The statement is limited to a regularised linear model with two deliberately correlated features. The paper's claim covers models in general, and a model with interactions, such as a tree ensemble, may entangle more.

### B1. A signal that gets better and a consumer that gets worse

A downstream model consumes `upstream_score`, a propensity score produced by another team. Version 1 of the signal is a documented but mis-calibrated score: the square of the calibrated propensity. Version 2 is the calibrated propensity. Squaring is monotone, so the ranking and the AUC of the signal are identical; only its scale changes, and its log loss against the observed returns improves. The consumer is trained on version 1 and then receives version 2 without notice:

```python
def upstream_score(df, version):
    """Upstream signal. v1 is a documented but miscalibrated score (the square of the
    calibrated propensity); v2 is the calibrated propensity. Same ranking, different scale."""
    return df["history_p"].values ** 2 if version == "v1" else df["history_p"].values
```

```text
B1. Upstream signal v1 -> v2 (same ranking, calibrated), consumer left unchanged (20 seeds; seed 0 in brackets)
upstream AUC v1 / v2 on returned                        0.676 / 0.676 [0.672 / 0.672]
upstream log loss v1 / v2 on returned                   0.808 / 0.571 [0.832 / 0.581]
consumer flag rate, signal v1 / v2                      34.8% / 66.3% [35.0% / 67.5%]
consumer mean predicted return prob., v1 / v2           0.288 / 0.456 [0.288 / 0.460]
consumer AUC, v1 / v2                                   0.768 / 0.774 [0.762 / 0.769]
observed return rate                                            0.288 [0.295]
consumer net value per 1000 orders (synthetic units):
  pinned to signal v1 (what it was trained on)           768.0 (min 710.2, max 809.1) [771.2]
  silent update to v2, consumer unchanged                568.4 (min 490.1, max 622.2) [611.0]
  consumer retrained on v2                               791.5 (min 725.0, max 842.6) [803.9]
  silent update minus pinned: mean -199.6, worst -251.1, best -162.9; worse in 20 of 20 seeds
```

The upstream team's change is an improvement by its own measures: the same ranking and a log loss that falls from 0.808 to 0.571. For the consumer it is a regression in every run. Its flag rate doubles from 34.8 to 66.3 percent, its mean predicted return probability rises to 0.456 against an observed 0.288, and its net value falls by 199.6 units per 1000 orders on average (range 162.9 to 251.1). The consumer's own AUC does not show it: it rises from 0.768 to 0.774, because the ranking metric ignores the scale that the decision threshold depends on. Two cheap checks would have caught it. The Breck prediction-bias check (mean prediction against the observed rate) shows 0.456 against 0.288 at once, once labels arrive, and pinning the signal to the version the model was trained on, the paper's frozen copy, removes the change entirely. A retrained consumer recovers and does slightly better than before (791.5), but retraining needs labels, which in this system arrive weeks later (article 19), and the pinned copy has the cost the paper names: staleness, and a second version to maintain. The simulation does not say how often upstream signals change in practice.

### B2. A legacy feature that nobody needs

`legacy_segment` is a near-duplicate of `is_new_customer`. A model trained with it puts a small weight on it (0.073 against 0.203 for the real column in seed 0). Leave-one-feature-out, the paper's detection method, is applied to every feature, and the legacy feature is then switched off by filling it with 0, as would happen if the code that populates it were deleted:

```text
B2. An underused legacy feature (20 seeds; seed 0 in brackets)
held-out AUC lost when one feature is removed and the model refit:
  basket_value                                 0.0105 [0.0098]
  days_since_last_order                        0.1046 [0.1021]
  n_items                                      0.0102 [0.0060]
  is_new_customer                              0.0023 [0.0035]
  legacy_segment                              -0.0001 [-0.0004]
  is_new_customer+legacy_segment together      0.0111 [0.0157]
coefficients, seed 0 (standardised units): is_new_customer 0.203, legacy_segment 0.073
net value per 1000 orders (synthetic units), before / after the legacy feature stops being populated (filled with 0):
  model that uses legacy_segment           573.9 ->   572.1   [584.8 -> 571.1]; change mean -1.8, worst -20.1
  model without legacy_segment             574.4 ->   574.4   [586.4 -> 586.4]; change mean 0.0, worst 0.0
```

Leave-one-out identifies the legacy feature as dispensable (a mean AUC loss of -0.0001, that is, none), and the model refit without it is unaffected when the column disappears. The model that kept it loses 1.8 units per 1000 on average when the column is zeroed and 20.1 in the worst run. That is a small cost in this toy, because the model leaned on the legacy column weakly, and it does not reproduce the catastrophic case the paper imagines. What it does show is the structure of the risk: the dependency existed, was invisible in accuracy, and was removable at no cost. It also shows a limit of the detection method. `is_new_customer` looks nearly as dispensable on its own (AUC loss 0.0023), because its twin covers for it, while removing both costs 0.0111. One-at-a-time leave-one-out can clear every member of a correlated group, which is the correlated-features pattern the paper lists separately.

### C. A model that shapes its own labels

Sculley and colleagues' direct feedback loop is run in one specific form. Each round, 5,000 orders arrive and the model flags those above 0.3. A flagged order is checked and its return is prevented, so the recorded label is 0, an assumption made here that checks always work. Three policies are compared on the true net value (counting returns that would have happened): a frozen model that is never retrained; a naive model retrained every round on that round's recorded labels; and a model that leaves a random 10 percent of orders unchecked and retrains only on that subset, whose labels are true. The holdout is the paper's "some amount of randomization", not a bandit algorithm. The core of the label construction is:

```python
        hold = rng.random(len(df)) < HOLD if policy == "holdout" else np.zeros(len(df), bool)
        acted = flag & ~hold
        y = df["returned"].values
        rows.append({"round": r, "flag_rate": float(acted.mean()), "value": value_per_1000(y, acted),
                     "mean_pred": float(p.mean()), "true_return_rate": float(y.mean()),
                     "recorded_return_rate": float(np.where(acted, 0, y).mean())})
        if policy == "naive":
            rec = df.copy(); rec["returned"] = np.where(acted, 0, y)
            model = fit(rec, BASE, seed=seed)
        elif policy == "holdout":
            model = fit(df[hold], BASE, seed=seed)
```

```text
C. Feedback through recorded labels: 12 rounds of 5000 orders (true net value per 1000 orders; flag rate)
seed 0, per round:
round     frozen value   frozen flag     naive value    naive flag   holdout value  holdout flag
    1            592.2         35.5%           592.2         35.5%           537.8         32.1%
    2            512.6         34.6%            -3.6          0.1%           435.0         36.9%
    3            574.8         35.8%           593.4         35.0%           520.0         33.4%
    4            586.8         35.6%             0.0          0.0%           569.6         34.1%
    5            552.8         35.4%           539.6         37.3%           480.4         33.5%
    6            588.4         34.9%             0.0          0.0%           516.2         32.5%
    7            600.0         36.0%           594.8         37.4%           537.2         32.8%
    8            561.2         35.4%             0.0          0.0%           443.8         31.7%
    9            488.6         35.6%           494.0         35.0%           404.2         31.3%
   10            493.2         35.4%             0.0          0.0%           449.6         28.1%
   11            555.4         34.0%           558.8         30.8%           451.2         21.8%
   12            560.6         35.6%             0.0          0.0%           489.0         39.3%
20 seeds, mean over rounds 2-12 of true value per 1000 orders, mean of seeds (min, max across seeds):
  frozen   567.2 (min 544.7, max 588.1)   rounds with flag rate under 1%: mean 0.0 of 12 per run
  naive    256.5 (min 243.2, max 262.9)   rounds with flag rate under 1%: mean 6.0 of 12 per run
  holdout  494.5 (min 474.8, max 513.5)   rounds with flag rate under 1%: mean 0.0 of 12 per run
```

![Three panels. Left: bars for a consumer's net value per 1000 orders, pinned to upstream signal v1, after a silent update to v2, and retrained on v2, with whiskers for the range over 20 seeds. Middle: bars for the largest change in another feature's coefficient after four changes, with a dashed control line near zero. Right: lines over 12 rounds for three policies; the naive policy alternates between about 500 to 600 and 0.]({{ '/assets/pic/mlops-explained-post-3-experiments.png' | relative_url }})
_Synthetic experiments, not production data. Left (B1) and middle (A) show means of 20 seeds; right (C) shows seed 0. Net values are in invented units._

The naive policy oscillates. In a round in which the model flags a third of the orders, their recorded labels are all 0, so the next model learns that the high-risk region is safe, flags almost nothing, and earns about zero; the following round's labels are true again and the cycle restarts. Over rounds 2 to 12 its mean true value is 256.5 against 567.2 for the frozen model, a loss of 55 percent, and on average 6 of the 12 rounds in a run had a flag rate under 1 percent (none did for the other two policies). The holdout policy never collapsed to zero, and cost 72.7 units per 1000 compared with the frozen model (494.5 against 567.2), which is the price of leaving 10 percent of orders unchecked and of training on 500 orders a round. In this stationary world the frozen model is simply best; the world in article 2's simulation was not stationary, and a frozen model decays there. The oscillation depends on this simulation's choices: that every check succeeds, that the naive model trains only on the latest round, and that no feature separates checked from unchecked orders. Training on cumulative data would damp it, and was not tested. Hidden feedback loops between separate systems, the paper's second case, are not simulated. Article 19 returns to feedback and selection bias.

## What the sources show

This section is the author's reading of the sources above, limited to the parts read.

- The three sources agree that the cost of an ML system is mostly incurred after it works, and that much of it sits in interfaces and data, not in the model. They support this with experience and a survey of internal teams, not with measurements of cost, and each comes from a single organisation or product.
- Most of the paper's mechanisms are structural claims that a small system can confirm or bound. In these experiments an unannounced ranking-preserving update to an upstream signal was the largest effect (a loss of about a quarter of the consumer's net value in every run), a label feedback loop was the next, and entanglement and a legacy dependency were small. That ordering belongs to this toy and is no estimate of real systems.
- The failures found were invisible to the ranking metric. AUC was unchanged or higher under the silent update, and the leave-one-out check cleared the redundant pair one feature at a time. Checks that compare scale, such as predicted rate against observed rate, or that treat a group of features together, caught what AUC did not.
- The mitigations the paper proposes (versioned signals, leave-one-out, randomisation) worked in the toy and each had a cost: staleness, blind spots for correlated groups, and a measurable loss of value.

## Limits of this summary

Sculley and colleagues was read in full text apart from the reference list; Breck and colleagues in the parts listed above, without the Figure 4 scores; Cunningham in the c2.com copy only. The experiments use one linear model on invented data with invented costs, 20 seeds and 20,000 evaluation orders. Net values are differences between policies under invented prices. The upstream signal, the checks that always succeed and the round structure were chosen by the author. Correction cascades, undeclared consumers, glue code, configuration debt and hidden feedback loops were not run. The paper's Knight Capital example was not checked. Newer literature on ML technical debt, and any independent evaluation of the rubric, was not read.

## Where this leads

Debt in an ML system is mostly a cost of coupling: to data nobody owns, to consumers nobody listed, to labels the system itself affected. The cheapest time to limit it is before a model is built. Article 4, *Designing an ML System*, takes that question up: when a model is the right tool, and when a rule or a simpler alternative avoids most of this bill.
