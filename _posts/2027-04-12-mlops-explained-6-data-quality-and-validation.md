---
title: "MLOps, Explained (6/24): Data Quality and Validation"
date: 2027-04-12 05:55:00 +1200
categories: [Tech, AI/ML]
tags: [mlops, machine-learning, data-validation, data-quality, schema, drift, anomaly-detection, false-alarms, series]
description: "How a team finds out that the data that arrived is wrong, and what each kind of check misses and falsely flags. The data validation paper from Google's TFX, the Deequ paper, the TensorFlow Data Validation documentation, the Failing Loudly paper and the ML Test Score abstract are read for schemas, distribution distances, significance tests and unit tests for data; three synthetic experiments then measure the trade: significance tests flagged 96 percent of clean days at 5,000 orders per day, a schema check passed a valid-looking sentinel value that cost 35 percent of net value, and a shuffled column that cost 49 percent passed every check. Sixth of 24 articles; second of Part II."
---

**Where this sits:** Part II of VI - Data and Features. This is article 6 of 24 in *MLOps, Explained*, and the second of Part II. Article 5 followed the data from source to training set and to prediction. This article asks how a team learns that what arrived is wrong. Article 7, *Data Versioning and Lineage*, asks how to trace which data a model was built from.

![The six parts of the series as a row of boxes, with Part II, Data and Features, highlighted, above a strip of twenty-four numbered cells with cells 5 to 8 lightly highlighted and cell 6 in darker yellow.]({{ '/assets/pic/mlops-explained-post-6-stage.png' | relative_url }})
_The series in six parts and twenty-four articles. Part II, highlighted, covers articles 5 to 8; this is article 6. The grouping is this series' own._

A model does not know what its inputs mean. It receives numbers, and a number that is wrong looks like a number that is right. A fault in the code that produces a feature rarely stops the pipeline: the model keeps predicting, a little worse, for the slice of data the fault touches. Data validation is the set of checks that tries to turn such silent faults into alerts. This article reads what the main sources say about those checks, then measures three families of them on a synthetic shop, so that every claim about what a check catches is paired with a count from code that can be rerun.

## The setting and its conditions

- **Scope.** The same predictive system as articles 1 to 5: orders are scored for return risk and flagged for an extra check. This article looks at the inputs to scoring and training, and at checks on batches of those inputs. Versioning and lineage, feature stores and skew by design are articles 7 and 8. Monitoring of live model quality is Part V and appears here only where it explains a limit.
- **Sources read.** [Breck et al., "Data Validation for Machine Learning" (SysML 2019)](https://mlsys.org/Conferences/2019/doc/2019/167.pdf), read in full text from the PDF except the appendices: the abstract, the introduction with its worked example, the sections on the schema, on skew and drift detection and on model unit testing, the deployment section with its case studies, and the related work. [Schelter et al., "Automating Large-Scale Data Quality Verification" (PVLDB 2018)](https://www.vldb.org/pvldb/vol11/p1781-schelter.pdf): the abstract, the section on "unit tests" for data, the anomaly detection passage and the Reddit example; the experimental scaling results were not read. [TensorFlow Data Validation, TFX guide](https://www.tensorflow.org/tfx/guide/tfdv): the overview and the sections on schema-based validation, skew detection and drift detection. [Rabanser, Günnemann and Lipton, "Failing Loudly" (NeurIPS 2019)](https://arxiv.org/pdf/1810.11953) (arXiv version 4): the abstract, the description of the univariate and multivariate tests and of the Bonferroni correction, the section on shift malignancy and the discussion; the image experiments (MNIST and CIFAR-10 with injected shifts) were not reproduced or examined in detail. [Breck et al., "The ML Test Score" (IEEE Big Data 2017)](https://research.google/pubs/the-ml-test-score-a-rubric-for-ml-production-readiness-and-technical-debt-reduction/): the abstract on the Google Research page only; the 28 tests themselves were not read. All were accessed on 22 December 2026.
- **Kinds of source.** The Breck paper describes a system its authors built and run at Google; its figures about deployment are the authors' own reports from their platform, not independent measurements, and the sections read give no rate of missed faults or of false alarms. The Deequ paper describes a library by its authors, with a worked example on public data and no comparison with other tools. The TFDV page is product documentation: it states what the software does and does not evaluate it. Failing Loudly is an academic comparison of shift detectors on image benchmarks with injected shifts, so it is evidence about those datasets and not about tabular production data. The ML Test Score is a rubric drawn from the authors' experience; only its abstract was read here.
- **Own calculations.** The experiments were written and run for this article. Orders, features, faults and prices are synthetic and invented. The checks are small re-implementations of ideas the sources describe (a schema, a distance per feature with a threshold, significance tests). They are not TFDV, Deequ or Google's system, and their numbers say how large an effect can be in one invented setting, not how large it is in any real pipeline.

## What the sources say

**The failure that motivates the field.** Breck and colleagues open with an example. An engineer refactors the serving code, and the change "pins the value of a specific int feature to -1 for some slice of the serving data", for instance because a call to a backend fails and returns an error value. The model, "being robust to data changes, continues to generate predictions, albeit at a lower level of accuracy for this slice of data". Because serving data is logged and joined with labels to become the next day's training data, the next model is trained on the faulty values too. The paper's point about detectability is exact: "the data looks perfectly fine for the training code, since -1 is an acceptable value for the int feature", and the pipeline receives raw values "that strips out any semantic information that can help identify errors". It follows that the checks have to look at the data against what it used to look like, not only against type rules, and that a code bug produces errors with "structure" (every row in a slice gets the same value) rather than random noise. The authors add what the checks have to be like for the person who receives them: "on-calls tend to ignore alerts that are either spammy or not actionable, which can cause important errors to go unnoticed". That sentence sets the standard used in the rest of this article: a check is judged by the alerts it raises on healthy data as well as by the faults it finds.

**Three kinds of check.** Read together, the sources describe the same three layers, drawn below as the author's schematic and not as a figure from any of them. The first is a schema: a description of what a valid batch looks like, with types, allowed categorical values, ranges and the share of missing values. The TFDV page says it "identifies any anomalies in the input data by comparing data statistics against a schema" that "codifies properties which the input data is expected to satisfy, such as data types or categorical values". Breck et al. note a difference from a database schema: in their setting the schema "is reverse-engineered and has to co-evolve with the data", which is to say it is first inferred from existing data and then edited by people. Deequ expresses the same idea as 'unit tests' for data, "constraints on the data which can be combined with user-defined functions", and reports violations as errors or warnings. The second layer compares distributions: a new batch against the training data (skew) or against the previous batch (drift). The third, in Breck et al., is a unit test of the training code: generating data that satisfies the schema and checking that the code's assumptions hold for it, which found, in their fleet-wide statistics, failures in 6 percent of test executions that "indicat[ed] that either the training code had incorrect assumptions about the data or the schema itself was under specified".

![A diagram of a new batch of data flowing into single-batch schema checks and between-batch distribution checks, with a third box for checks of the training code; the first two lead to an alert to a person, who can fix the code that makes the data, change the schema or threshold, or ignore the alert.]({{ '/assets/pic/mlops-explained-post-6-layers.png' | relative_url }})
_Three kinds of check, and what a person can do with an alert. The diagram is the author's schematic of what the sources describe._

**Distributions: why a significance test is the wrong default.** Comparing a new batch with a reference raises the question of how different is different. Breck et al. observe that distributions always differ a little: "we expect these distributions to be different (and hence their distance to be positive), since the distribution of examples on each day is in fact different than the last. So the key question is whether the distance is high enough to warrant an alert." They considered a goodness-of-fit test and rejected it, with a reason that is arithmetic: "the variance of test statistics typically has an inverse square relationship to the total number of examples, which makes these tests sensitive to even minute differences in the two distributions". They illustrate it with a control sample of 100 million points from N(0,1), in which 10 thousand points (0.01 percent) are replaced by draws from N(0,2). A chi-square test at the 1 percent level "would needlessly fire an alert 7 out of 10 times". Their alternative is a distance with a meaning a person can set a threshold on: for categorical features, the largest change in probability of any single value (the L-infinity distance), which comes with a culprit, the value that moved most. The TFDV page states the choices the product makes: drift between consecutive spans is expressed "in terms of L-infinity distance for categorical features and approximate Jensen-Shannon divergence for numeric features", with the caution that "[s]etting the correct distance is typically an iterative process requiring domain knowledge and experimentation".

**Several features, several tests.** A pipeline checks many features at once, so some test will fire by chance. Failing Loudly describes the standard remedy for a set of univariate tests: the Bonferroni correction, which "rejects the null hypothesis if the minimum p-value among all tests is less than α/K", and which the authors call "a conservative aggregation method". In their comparison on image benchmarks with injected shifts they "were surprised to find that, despite the heavy correction, multiple univariate testing seem to offer comparable performance to multivariate testing". The same paper raises the issue that matters most for operations: "in practice distributions shift constantly, and often these changes are benign", so a detector has to be judged on whether the shift it finds is "malignant", meaning damaging to predictive performance, and not on whether it finds a shift. Its own heuristic for malignancy needs labelled examples from the new data, which a validation check run before the model scores a batch does not have.

**Time series of data statistics.** Deequ takes a different route for monitoring: it computes metrics on each version of a growing dataset (such as the share of missing values) and applies an anomaly detector to the history of the metric. Its example detector, `OnlineNormal`, "computes a running mean and variance estimate and compares the series values to a user-defined bound on the number of standard deviations they are allowed to be different from the mean"; in the Reddit example the bound is three standard deviations. The authors note that metrics subject to "seasonality or trends" may not suit fixed thresholds, and allow users to plug in other algorithms. The example's evidence is qualitative: spikes the detector marked in two discussion boards were, on manual inspection, "strongly correlated to the number of deleted users", which the authors read as trolling. No false-alarm rate is reported in the passage read.

**What the deployment reports can and cannot say.** Breck et al. report that the system is used by "hundreds of product teams" over "several petabytes of production data per day", that the most common anomalies are new columns, unexpected string values and missing columns, that teams fix most detected anomalies and that some stay unfixed partly because "we are dealing with a human operator in the loop who might miss or ignore the alert depending on their cognitive load". Their case studies include features that "were always missing from the logs, but always present in training", where removing the skew "improved the app install rate on the main landing page of the app store by 2%". These are the authors' accounts of their own system. They show that such faults occur and that a validation system found some; they do not show how many faults it missed, because a missed fault leaves no alert to count, or how many alerts were false.

## A small system to run the comparison on

The experiments reuse the pricing of articles 1 to 5: flagging an order for an extra check costs 3 units and prevents a return worth 10, so an order is flagged when its predicted return probability exceeds 0.3, and a policy is judged by net value per 1000 orders. The data are new. An invented shop receives 5,000 orders a day for 60 days. Each order has four numeric features (`basket_value`, `n_items`, `days_since_last`, `tenure_days`) and three categorical ones (`channel`, `region`, `ua_version`). `days_since_last` is -1 for a customer's first order, which is a valid value and about 10 percent of orders. The return probability is logistic in the basket value, the number of items, tenure, first order and channel; `region` and `ua_version` have no effect. Two features of the data make days differ from each other, as the Breck paper says real days do: the channel mix changes at weekends, and the average basket value has a slow upward trend and a random daily wobble. These are invented and their size is a choice: they set how much clean days differ, and so how many false alarms any check will raise.

A logistic regression (scikit-learn) is trained on the first 30 days, which are clean, and each of the 30 following days is a test day. All checks take their reference from the training days. Faults are injected into the serving features of test days only; the labels stay true, so the damage a fault does to the model's decisions is measured directly, as net value lost per 1000 orders against the same batch served clean. The return rate in training was about 19 percent (18.7 to 19.3 percent across seeds). The intercept was set from a one-seed pilot to give a return rate near 20 percent. The thresholds and the margin below were fixed in the code before the 20-seed runs and not tuned to a result. A first version of the duplicate-rows fault copied features without their labels, which makes the copied orders wrong in a way real duplicates are not; this was found in a one-seed pilot and corrected before the 20-seed runs. Seeds 1 to 20 repeat the whole procedure, each with a new world.

Three families of check run on every batch:

- **Schema.** Inferred from the training days: for each numeric feature a range equal to the training minimum and maximum, widened by 10 percent of the span, and a ceiling on the share of missing values (the training share plus 0.1 percentage points); for each categorical feature the set of values seen and the same ceiling; and unique `order_id`. Any violation is an alert.
- **Significance tests.** A two-sample Kolmogorov-Smirnov test per numeric feature and a chi-square test of homogeneity per categorical feature against the training data, alerting when any p-value is below 0.01 (the level Breck et al. use in their illustration). A second version applies the Bonferroni correction over the seven features.
- **Calibrated distance.** One distance per feature against the training data: Jensen-Shannon divergence in bits on 20 quantile bins for numeric features and the L-infinity distance for categorical ones, the two choices TFDV documents. This is the author's own computation, not TFDV's approximation. The threshold for each feature is 1.5 times the largest distance seen over 30 clean calibration days of the same batch size. That rule is an invention of this article; the sources say only that thresholds are set by the team, iteratively.

Environment: Python 3.14.7, scikit-learn 1.9.1, NumPy 2.5.4, SciPy 1.18.1. `validation.py` SHA-256 8a53b59765c064e8..., `test_validation.py` SHA-256 8e8234eba8242328....

**Tests.** The code carries sixteen unit tests. They check the L-infinity distance and the Jensen-Shannon divergence on examples worked by hand, the divergence against SciPy's, the histogram binning on a hand-made case, that a clean batch passes the schema and that each of five injected violations (missing values, out-of-range value, new category, duplicated order id, missing categorical values) is reported, that a -1 in `days_since_last` passes the schema and still moves its distance, that the p-values equal SciPy's own for the same inputs, that each fault changes only the columns it claims to (and by the amount it claims), that a fault at its neutral level changes nothing, that about the intended share of rows carries the sentinel, the value arithmetic by hand, determinism of the generated data, that labels follow the generating probability, that every calibration day sits below its own threshold, that the fitted model does not beat the true-probability ceiling beyond noise, that an unseen category and missing numbers do not crash the model, and that the alerts are repeatable:

```text
test_alerts_repeatable (__main__.DataAndValueTests.test_alerts_repeatable) ... ok
test_calibration_days_sit_below_their_thresholds_and_model_below_ceiling (__main__.DataAndValueTests.test_calibration_days_sit_below_their_thresholds_and_model_below_ceiling) ... ok
test_deterministic_and_streams_differ (__main__.DataAndValueTests.test_deterministic_and_streams_differ) ... ok
test_labels_follow_the_generating_probability (__main__.DataAndValueTests.test_labels_follow_the_generating_probability) ... ok
test_unseen_category_and_nulls_do_not_crash_the_model (__main__.DataAndValueTests.test_unseen_category_and_nulls_do_not_crash_the_model) ... ok
test_value_by_hand (__main__.DataAndValueTests.test_value_by_hand) ... ok
test_js_by_hand (__main__.DistanceTests.test_js_by_hand) ... ok
test_js_matches_scipy (__main__.DistanceTests.test_js_matches_scipy) ... ok
test_linf_by_hand (__main__.DistanceTests.test_linf_by_hand) ... ok
test_num_counts_by_hand (__main__.DistanceTests.test_num_counts_by_hand) ... ok
test_faults_change_only_what_they_claim (__main__.FaultTests.test_faults_change_only_what_they_claim) ... ok
test_sentinel_share (__main__.FaultTests.test_sentinel_share) ... ok
test_zero_level_faults_are_identity (__main__.FaultTests.test_zero_level_faults_are_identity) ... ok
test_clean_batch_passes_and_each_violation_is_found (__main__.SchemaTests.test_clean_batch_passes_and_each_violation_is_found) ... ok
test_pvalues_match_scipy (__main__.SchemaTests.test_pvalues_match_scipy) ... ok
test_sentinel_minus_one_is_inside_the_schema (__main__.SchemaTests.test_sentinel_minus_one_is_inside_the_schema) ... ok

----------------------------------------------------------------------
Ran 16 tests in 0.262s

OK
```

## Experiment 0: the same small contamination at larger samples

The first experiment re-creates, at sizes that run in minutes, the idea of the Breck illustration. A control sample of N(0,1) is compared with a second sample in which 2 percent of the points are replaced by draws from N(0,2), a fixed and small change. A chi-square test of homogeneity on 20 bins (edges from the control quantiles) and a KS test are run at the 1 percent level, 20 trials per size, together with the Jensen-Shannon divergence between the two samples. The 2 percent share is larger than the paper's 0.01 percent because the paper's 100 million points per sample were not run; this is an own simulation and does not replicate their figure.

```text
0. Sample size and a fixed small contamination: 2% of a N(0,1) sample replaced by N(0,2); 20 trials per size, own simulation
 sample size   chi-square rejects (p<0.01)   KS rejects (p<0.01)   mean JS divergence (bits)
       1,000                            0%                    0%                    0.006248
      10,000                            5%                    5%                    0.000803
     100,000                           85%                    0%                    0.000160
   1,000,000                          100%                  100%                    0.000086
```

The true divergence between the two distributions on these bins, computed from the normal densities, is 0.00008 bits and does not change with the sample size. The mean divergence between samples falls toward it, from 0.0062 at 1,000 points to 0.00009 at a million, because small samples differ by chance. The tests behave in the opposite direction: at 1,000 points neither rejects in 20 trials, at 10,000 each rejects once, and at a million both reject every time. The chi-square test rejects in 85 percent of trials at 100,000 points, where the KS test rejects in none; the two tests have different power against this particular change, which is a reminder that "a significance test" is a family and not one tool. The mechanism is the one Breck et al. describe. A rejection says the two samples are unlikely to come from the same distribution, and with enough data that is nearly always true. It does not say that the difference is large enough to matter.

## Experiment 1: false alarms on clean days

The second experiment asks the plain question about each family: on days with no fault at all, how often does it raise an alert? It uses 30 clean test days per seed and 20 seeds, at three batch sizes (500, 5,000 and 50,000 orders a day, with the calibration repeated at each size). The last column counts the features, out of seven, on which the significance tests fired.

```text
1. Clean days only: share of days with at least one alert, 20 seeds x 30 days = 600 days per batch size
 orders per day    schema   naive tests   Bonferroni   calibrated distance   features flagged by naive tests (mean of 7)
            500      0.8%         31.2%        16.2%                  2.2%                                          0.34
          5,000      5.3%         96.2%        88.7%                  4.3%                                          1.54
         50,000     31.8%        100.0%       100.0%                  6.3%                                          2.39
```

```text
Which schema rules fire on clean days at 50,000 orders: basket_value: out of range 75 days; n_items: out of range 57 days; tenure_days: out of range 50 days; days_since_last: out of range 47 days
Which calibrated distances fire on clean days at 50,000 orders: basket_value 30 days; n_items 27 days; region 1 days; days_since_last 1 days; tenure_days 1 days
```

At the base size of 5,000 orders the significance tests alert on 96 percent of clean days, about one and a half features out of seven each day, and the Bonferroni version on 89 percent. The arithmetic of seven independent 1 percent tests on identical distributions would give an alert on about 7 percent of days (1 - 0.99^7); the rest comes from the invented day-to-day variation, which is real in the data-generating process (weekend channel mix, trend, wobble) and which the tests treat as evidence against "same distribution". At 50,000 orders every day alerts. A smaller batch hides the variation: at 500 orders the tests alert on 31 percent of days. The number of orders a day thus sets the false alarm rate of a significance test, in line with the Breck argument, and the Bonferroni correction does not help, as it controls the chance of an alert among identical distributions and these are not identical.

The calibrated distance alerts on 2.2, 4.3 and 6.3 percent of clean days at the three sizes. The threshold was calibrated on the earlier days of the same world, so it already allows for the weekend mix and the wobble, and what is left is the upward trend plus chance. Over a 30-day month, 4.3 percent is about one false alert.

The schema is the surprise. It alerts on 0.8, 5.3 and 31.8 percent of clean days. The cause, in the second block, is the range rule: at 50,000 orders the largest value of a heavy-tailed feature on a given day often exceeds the training extreme by more than the 10 percent margin, and the upward trend in the basket value probably adds to that for that feature. A schema inferred from one set of data is a hypothesis about all future data, and a bound that is tight when learned from 150,000 rows is exceeded routinely by a later batch of a different size. Breck et al. say the schema "has to co-evolve with the data"; this is one way in which it has to.

## Experiment 2: what each family sees

The third experiment injects ten faults, each into the serving features of 600 batches (20 seeds, 30 test days, 5,000 orders each), and records which families alert and how much net value the model loses against the same batch served clean. The model never saw these faults in training; they are serving-side only. For comparison the clean-day net value is 194.9 per 1000 orders, the same as the ceiling for a policy that knows the true probabilities (194.9).

```text
2. Injected faults, 5,000 orders per day, 20 seeds x 30 days = 600 batches per row. Share of batches flagged by each family; harm = net value lost per 1000 orders against the same batch served clean (mean, and share of batches losing at least 10)
          fault   schema   naive   Bonf.   distance   schema or distance   mean harm   harm >= 10
    null_basket     100%     96%     88%         4%                 100%         1.2           1%
 sentinel_first       5%    100%    100%       100%                 100%        68.7         100%
     unit_cents     100%    100%    100%        66%                 100%        38.1         100%
    new_channel     100%    100%    100%         4%                 100%         0.4           0%
   region_lower     100%    100%    100%       100%                 100%         0.0           0%
  shuffle_items       5%     96%     89%         4%                  10%        95.1         100%
 duplicate_rows     100%     96%     90%         5%                 100%        -0.3          20%
     scale_1.05       6%    100%    100%        61%                  64%         0.7           2%
     scale_1.30      14%    100%    100%       100%                 100%         8.5          45%
        null_ua     100%     96%     89%         5%                 100%         0.0           0%
```

![A table drawn as a grid with ten faults in rows and three families of check in columns, cells shaded by the share of batches flagged, and a bar per fault showing the value lost.]({{ '/assets/pic/mlops-explained-post-6-matrix.png' | relative_url }})
_Share of faulty batches flagged by each family, with the value lost, for ten invented faults. The first row shows the false alarm rate on clean days. Synthetic data._

Four things stand out.

The alerts that always fire are about faults that do little harm here. A missing basket value on 5 percent of orders (imputed with the training median by the model's preprocessing) costs 1.2 units, 0.6 percent of the value; a new channel on 2 percent of orders costs 0.4; lower-cased region codes on 20 percent of orders and missing `ua_version` on 30 percent cost nothing, because the model does not use those features. All four are caught by the schema every time, as the type and value rules intend. Whether they deserve an alert depends on whether the feature matters, which the schema does not know. A team that pages on all of them spends attention on faults that did no damage in this world.

The fault the Breck paper opens with is the one the schema cannot see. A -1 in `days_since_last` on a random 20 percent of orders passes the schema in 95 percent of batches (the 5 percent is its false alarm rate) because -1 is a valid value, and it cost 68.7 units, 35 percent of the net value. The calibrated distance flagged it every time, because the share of -1 is a large change in a histogram. This is the paper's point reproduced in a toy: the type rules pass it and a distribution check catches it.

The largest harm was invisible to every check. Shuffling `n_items` across the orders of a batch leaves its distribution exactly as it was and breaks its link to the basket value. No check on a single feature can see that; the alert rate on the schema and the distance (5 and 4 percent, the clean-day rates) is the false alarm rate. The model lost 95.1 units, 49 percent of its value. The significance tests alerted on 96 percent of these batches, as they do on 96 percent of clean ones, so their alert carried no information. A check on pairs of features, or a check on the model's output, would see it; neither was run here.

Scale changes fall between. A units fault (basket values in cents for 3 percent of orders) is caught by the schema every time and cost 38.1; the distance flagged 66 percent, since a few extreme values barely move a histogram of 20 quantile bins. A tax-style change that multiplies every basket value by 1.05 was flagged by the distance in 61 percent of batches, the schema in 6 percent, and cost 0.7 units. A 30 percent change was flagged every time and cost 8.5. Duplicated rows were found by the schema every time (the order identifiers repeat); they cost nothing on average (-0.3) because a copy carries its own label, and the 20 percent of batches that lost at least 10 units in the table are sampling noise, since replacing 10 percent of the rows makes the batch a different set of orders.

## Experiment 3: detection and damage do not move together

The last experiment varies the size of two faults to see how the alert rate of the calibrated distance follows the damage, at 5,000 orders and with the same 600 batches per row.

```text
3. Size sweeps at 5,000 orders per day (same 600 batches per row). Harm as in table 2
            fault and size   schema   naive   distance   mean harm
         basket_value x1.0       5%     96%         4%         0.0
        basket_value x1.02       6%     99%        13%         0.1
        basket_value x1.05       6%    100%        61%         0.7
         basket_value x1.1       7%    100%       100%         1.1
         basket_value x1.2      10%    100%       100%         3.9
         basket_value x1.3      14%    100%       100%         8.5
         basket_value x1.5      27%    100%       100%        24.0
 sentinel -1 on 0% of rows       5%     96%         4%         0.0
 sentinel -1 on 2% of rows       5%     97%        14%         6.9
 sentinel -1 on 5% of rows       5%    100%       100%        17.0
sentinel -1 on 10% of rows       5%    100%       100%        34.5
sentinel -1 on 20% of rows       5%    100%       100%        70.4
sentinel -1 on 40% of rows       5%    100%       100%       138.7
Mean calibrated thresholds at 5,000 orders per day (JS divergence in bits for numeric features, L-infinity for categorical): basket_value 0.0038, n_items 0.0009, days_since_last 0.0018, tenure_days 0.0020, channel 0.1273, region 0.0244, ua_version 0.0238
```

![Three panels: the share of clean days with an alert against batch size for four families of check; rejections by a significance test and the divergence between samples against sample size; and, for a scale change of the basket value, the share of batches flagged by two families beside the value lost.]({{ '/assets/pic/mlops-explained-post-6-experiments.png' | relative_url }})
_Left, experiment 1: false alarms on clean days. Middle, experiment 0: a fixed small change and a growing sample. Right, experiment 3: a scale change, detection and damage. Synthetic data._

For a scale change, detection rises faster than damage: a factor of 1.10 is flagged in every batch and costs 1.1 units (0.6 percent of the value); the loss reaches 24 units only at 1.5. A distance alert here means the data moved, which it did, and says little about whether the model's decisions changed. For the sentinel the relation runs the other way: -1 on 2 percent of orders costs 6.9 units, 3.5 percent of the value, and the distance flags 14 percent of batches; at 5 percent of orders the loss is 17.0 and every batch is flagged. Where the threshold sits, between a 2 percent sentinel and a 5 percent one, is a choice of the team: a lower threshold catches the small sentinel and raises the false alarm rate above 4 percent, and the calibration margin of 1.5 is where this article put it. The thresholds that result are small, between 0.0009 and 0.0038 bits for the numeric features and 0.02 to 0.13 for the categorical ones. The 0.13 for `channel` follows from the weekend mix: weekend days sit about 0.07 from the training channel mix (arithmetic from the invented shares), so any threshold below that would alert every weekend.

## What the sources and the experiments show

This section is the author's reading, limited to what was read and run.

- The sources agree that type and range checks are necessary and not sufficient. In the toy the schema caught every fault that broke a rule (nulls, new values, duplicated identifiers, a 100-fold unit error) and none of the faults that stayed within the rules (a sentinel inside the valid range, a shuffled column), which are the faults that cost the most.
- The sources argue against significance tests on batches, and the toy sizes the effect for one invented world: with realistic day-to-day variation and 5,000 orders a day the tests alerted on 96 percent of clean days, so an alert carried almost no information, and a Bonferroni correction changed that to 89 percent. The same fixed contamination was rejected in 0, 5, 85 and 100 percent of trials as the sample grew from 1,000 to a million points.
- A distance with a threshold calibrated on past clean days did better on false alarms (4.3 percent at 5,000 orders) and caught the sentinel, but the threshold is a judgment: the sources say so (TFDV: "an iterative process requiring domain knowledge and experimentation") and the experiment shows what the choice trades. A lower threshold finds a 2 percent sentinel and alerts more on clean days.
- Alert rate and harm are different quantities. A distance alert measures how far the data moved; the loss depends on which features the model uses and how. The toy has faults with a certain alert and no harm (unused features, small scale changes) and a fault with the largest harm and no alert (a shuffled column). This is the distinction Failing Loudly draws between shifts and malignant shifts, and the toy gives no way to separate them without a measure of the model's performance.
- The alert is a cost on a person. Breck et al. report that on-calls ignore spammy or unactionable alerts; in the toy the families that alert on every clean day or on faults that do no damage are the ones that would teach a team to do so. How fast that happens is not measured here.

## Limits of this summary

The Breck paper was read without its appendices, and the Dirichlet estimation method for the distance was not examined; the deployment figures are the authors' own. Deequ was read for its unit-test and anomaly passages and its example, not for its scaling experiments. The TFDV page was read, not run, and the "approximate" Jensen-Shannon divergence it uses was not compared with the exact one computed here. Failing Loudly was read for its tests, the Bonferroni description and the malignancy discussion; its image and text results were not examined. The ML Test Score was read as an abstract only. The experiments use one invented shop, one logistic model, seven features, ten faults that each hit rows at random or all rows, serving-side faults only, and 20 seeds. The feedback loop of the Breck example, in which faulty serving data becomes the next training data, is not simulated, nor are schema evolution, multivariate or model-output checks, a tree model that might treat the sentinel differently, or the time it takes a person to triage an alert. The size of the day-to-day variation, the calibration margin of 1.5 and the 10 percent range margin are the author's choices, and the false alarm rates move with each. The prices are the series' invented ones. Nothing here is evidence about how often real pipelines have each of these faults or how well real validation systems find them.

## Where this leads

Validation answers one question about a batch: does it look like the data the model was built from? The checks differ in what they can see: a schema sees rule breaks, a distance sees distributions that move, a significance test sees any difference that a large enough sample can reveal, and none of them sees a fault that leaves every single-feature distribution alone. Each also has a price in alerts that can be measured on a team's own history, which is where the thresholds should come from. The next article takes up a question these checks assume away: which data, exactly, a given model was built from. Article 7, *Data Versioning and Lineage*, looks at tracing datasets, transformations and artifacts, and at the limits of reproducibility.
