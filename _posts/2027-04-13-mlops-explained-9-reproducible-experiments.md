---
title: "MLOps, Explained (9/24): Reproducible Experiments"
date: 2027-04-13 05:55:00 +1200
categories: [Tech, AI/ML]
tags: [mlops, machine-learning, reproducibility, random-seeds, experiment-variance, run-manifest, scikit-learn, series]
description: "What it takes to repeat a machine-learning run and what a repeat is worth. The NeurIPS 2019 reproducibility report, a survey of documentation in 400 AI papers, two papers on variance in benchmarks, and the scikit-learn, NumPy and PyTorch documentation are read for seeds, environments and the limits of determinism; five synthetic experiments then show which changes keep a fitted model bit-identical (a second process, three library stacks) and which do not (thread counts, row order, an unset seed), how the test score moves with the seed (a standard deviation of 1 to 3 per 1000 orders) against the test sample (about 10), why one seed can pick either of two models, what picking the best of ten seeds on the test set buys, what dropping one training row does, and what a run manifest catches. Ninth of 24 articles; first of Part III."
---

**Where this sits:** Part III of VI - Experiments, Training and Evaluation. This is article 9 of 24 in *MLOps, Explained*, and the first of Part III. Part II followed data from its source to the features a model reads: article 5 the pipelines, article 6 validation, article 7 versioning and lineage, article 8 feature stores. This article asks what it takes to run an experiment twice and get the same answer, and what the answer is worth when the runs do not agree. Article 10, *Experiment Tracking*, turns to the records that make many runs comparable.

![The six parts of the series as a row of boxes, with Part III, Experiments, Training and Evaluation, highlighted, above a strip of twenty-four numbered cells with cells 9 to 12 lightly highlighted and cell 9 in darker yellow.]({{ '/assets/pic/mlops-explained-post-9-stage.png' | relative_url }})
_The series in six parts and twenty-four articles. Part III, highlighted, covers articles 9 to 12; this is article 9. The grouping is this series' own._

An experiment is a function from ingredients to a number: code, data, a configuration, random seeds and an environment go in, a score comes out. Reproducing it means getting the same score from the same ingredients, and it fails in two different ways. The ingredients may not be the same: the code was edited, the data changed, a library was updated. Or the ingredients are the same and the function is not deterministic: threads add numbers in another order, a seed was never set, the order of the rows differs. A third question comes after both: when two runs differ a little, is the difference a result or noise? This article reads what the literature says about each, builds a small toolkit that records the ingredients and checks them, and measures on a synthetic problem how large each kind of difference is.

## The setting and its conditions

- **Scope.** The same predictive system as articles 1 to 8: orders are scored for return risk and flagged for an extra check. This article covers the repeatability of a training run on one machine and the variability of its score. Tracking many runs is article 10, pipelines and their orchestration article 11, evaluation design (splits, baselines, slices, uncertainty) article 12; they are mentioned and not covered here. Deep learning on accelerators, distributed training and hyperparameter search are discussed from the sources and not run.
- **Sources read.** [Pineau et al., "Improving Reproducibility in Machine Learning Research (A Report from the NeurIPS 2019 Reproducibility Program)"](https://arxiv.org/abs/2003.12206), in the arXiv version: the description of the program, the code-submission results in Table 1 and the checklist results; the community reproducibility challenge was not read in detail. [Gundersen and Kjensmo, "State of the Art: Reproducibility in Artificial Intelligence" (AAAI 2018)](https://ojs.aaai.org/index.php/AAAI/article/view/11503): the abstract and introduction as served by the publisher's page; the method and the tables were not read. [Henderson et al., "Deep Reinforcement Learning That Matters"](https://arxiv.org/abs/1709.06560), the section on random seeds and trials. [Bouthillier et al., "Accounting for Variance in Machine Learning Benchmarks" (MLSys 2021)](https://arxiv.org/abs/2103.03098), in the arXiv version: the abstract, the introduction and the appendix on the recommended comparison method. The documentation of [scikit-learn, "Common pitfalls and recommended practices", section on controlling randomness](https://scikit-learn.org/stable/common_pitfalls.html#randomness), of [NumPy, "Parallel random number generation"](https://numpy.org/doc/stable/reference/random/parallel.html) and of [PyTorch, "Reproducibility"](https://docs.pytorch.org/docs/2.16/notes/randomness.html) (version 2.16, last updated 20 November 2026), each as served on 22 December 2026.
- **Kinds of source.** The NeurIPS report is written by the program's organisers about a program they ran; its figures describe conference submissions and authors' answers, and its associations are not causal. The AAAI survey measures how well papers *document* a set of variables; it did not attempt to reproduce them. The Henderson paper is a set of experiments on deep reinforcement learning, and the Bouthillier paper combines a model of the benchmarking process with simulations and five deep-learning case studies; neither studied the small models used here. The three documentation pages describe what the software does and recommends. None of them is a measurement of how reproducible published machine learning is in general, and none concerns the synthetic shop below.
- **Own calculations.** Everything numerical below comes from invented data and was run for this article. The shop is synthetic: there are no real customers or orders.
- **Metric.** As in the earlier articles, flagging an order costs 3 units and prevents a return worth 10, so an order is flagged when its predicted return probability exceeds 0.3, and a policy is judged by net value per 1000 orders; AUC is reported beside it. Flagging every order is worth -769.1 per 1000 on the test orders used here.

## What the sources say

**How much gets documented.** The AAAI survey of 400 papers from IJCAI and AAAI listed variables that should be documented to enable reproducibility, grouped into the factors Experiment, Data and Method. Its abstract reports that "None of the papers document all of the variables" and that "between 20% and 30% of the variables for each factor are documented", with a statistically significant improvement over time for one of its six metrics. The method the survey measures is documentation and not reproduction. The NeurIPS 2019 program added three things to the process: a code-submission policy, a community reproducibility challenge and the ML Reproducibility Checklist in the submission form. Table 1 of the report gives the share of papers with code: at ICML 2019, 36 percent at submission and 67 percent at camera-ready; at NeurIPS 2019, 40 percent and 74.4 percent. Code was still not required, and the report notes that it "is not expected to be used during the review process to decide on the soundness of the work". Of the papers that authors said came with code, reviewers confirmed it for 71.5 percent. Code availability at submission, as given on the checklist, was positively associated with reviewer score (p < 1e-08), which is an association and not a measured effect of code on quality. Reviewers were asked whether the checklist answers were useful for evaluating the submission, and 34 percent said yes.

**What a seed does not cover.** The scikit-learn page says that some objects "are inherently random", that their randomness is controlled by the `random_state` parameter, and gives the instruction "For reproducible results across executions, remove any use of `random_state=None`." It calls passing integers to cross-validation splitters "usually the safest option", and says that passing an integer versus an instance (or `None`) "leads to subtle but significant differences, especially for CV procedures", which "are important to understand when reporting results". The PyTorch page is stronger about what a seed cannot do: "Completely reproducible results are not guaranteed across PyTorch releases, individual commits, or different platforms. Furthermore, results may not be reproducible between CPU and GPU executions, even when using identical seeds." A fixed seed gives the same random numbers "as long as torch.manual_seed() is set to a constant at the beginning of an application and all other sources of nondeterminism have been eliminated", and "in the same environment". The page lists such other sources (among them CUDA convolution benchmarking and data-loader workers) and a switch, `torch.use_deterministic_algorithms()`, with the warning that "Deterministic operations are often slower than nondeterministic operations". It also points out that libraries that use NumPy's `Generator` objects need to be seeded consistently, apart from the global generator. The NumPy page covers the multi-process case: its `SeedSequence` can `spawn()` child generators that are independent "with very high probability", so that parallel jobs do not share or overlap streams.

**What variance does to a comparison.** Henderson et al. ran ten trials of one algorithm on one environment (TRPO on HalfCheetah) with one hyperparameter configuration, differing only in the random seed, split them into two sets of five and averaged each. Their Figure 5 shows two different learning curves and the text states that "the variance between runs is enough to create statistically different distributions just from varying random seeds" (t = -9.09, p = 0.0016 for the average two-sample test over training). They add that top-N selection from several trials, or averaging fewer than five, was common in reported results and "can be potentially misleading". Bouthillier et al. state in the abstract that "variance due to data sampling, parameter initialization and hyperparameter choice impact markedly the results", and that adding sources of variation to an imperfect estimator approaches the ideal estimator better, "at a 51× reduction in compute cost". Their appendix recommends comparing algorithms by the probability that A beats B across paired trials, with a percentile-bootstrap confidence interval, and gives a sample-size rule from which it concludes that detecting a P(A > B) below 0.6 is impractical, "requiring more that 700 trainings below 0.55 for instance".

**What the sources leave open.** None of them measures how often a model trained with a fixed seed in a recorded environment is reproduced on another machine; the PyTorch page says no more than that it is not guaranteed. The deep-learning results (Henderson, Bouthillier) concern models whose training is far noisier than the ones here, and say little about when a small model needs more than one seed. And none of the sources gives a tolerance under which two runs should be called the same; that is left to the team.

![A diagram with four ingredient boxes (code, data, seed, environment) with arrows into a box labelled fit then predict, an arrow to a box labelled prediction digest, and a second box on the right listing the fields of a run manifest and describing the verification step.]({{ '/assets/pic/mlops-explained-post-9-manifest.png' | relative_url }})
_One run and what a manifest records about it. Experiment 5 changes one ingredient at a time and checks which recorded field the verifier names and whether the rerun digest changes._

## A small system to run the comparison on

The pricing is the one above. The data are the synthetic shop of article 8, regenerated with its own random streams for this article: 20,000 customers over 120 days, 288,039 orders, each with a basket value, an item count and a channel, returned with a probability that depends on these and on a latent propensity of the customer, the return being recorded 1 to 14 days after the order. A single shop (seed 1) is used throughout, with the features that a serving path would read (article 8's join C: only what had arrived at the time of the order). There are eight features: orders before, returns known, return rate, hours since the last order, basket value, item count and two channel indicators. The training set is the 110,388 orders of days 30 to 76 (22.02 percent returned) and the test set the 71,528 orders of days 90 to 120 (22.31 percent). Four kinds of model, all scikit-learn, are compared:

- **LR:** logistic regression on standardised inputs. Deterministic apart from the solver.
- **rf50 and rf25:** random forests of 100 trees, three features tried per split, with at least 50 or 25 orders per leaf.
- **mlp16 and mlp32:** a neural network of one hidden layer with 16 or 32 units (`MLPClassifier`), standardised inputs, at most 30 epochs. With seed 0 training stopped by the default tolerance rule after 19 and 23 epochs, so the cap of 30 was not reached.

Six pieces of code make up the toolkit:

- **A data file.** `make_data.py` builds the features and saves them once in one file; every experiment loads that file, whose SHA-256 is recorded.
- **A fit-and-predict function.** One function builds a model from a name, a seed (an integer or `None`) and an optional number of forest threads, fits it and returns the test probabilities as float64. It is the only place where a model is trained.
- **A prediction digest.** The SHA-256 of the dtype, the shape and the bytes of an array. Equality of digests means the probabilities are identical to the last bit.
- **A run manifest and a verifier.** The manifest is a JSON record of the model, its parameters, the seed, the SHA-256 of the data file and of each of the three arrays (training features, training labels, test features), the SHA-256 of each of the four code files (`repro.py`, `shopdata.py`, `shopfeat.py`, `make_data.py`), the Python version, platform and machine, the versions of NumPy, SciPy, scikit-learn, threadpoolctl and joblib, the thread settings (`OMP_NUM_THREADS`, `OPENBLAS_NUM_THREADS`, `MKL_NUM_THREADS`) and the prediction digest. The verifier recomputes everything the manifest records, names every field that differs, reruns the fit and says whether the digest matches.
- **A graded comparison.** Bitwise equality is too strict for some purposes, so a function classifies a rerun against a reference as `bitwise`, `near-bitwise` (largest absolute probability difference at most 1e-12), `same-decisions` (all flags equal), `within-tolerance` (some flags differ but the AUC is within 0.001 and the net value within 5 per 1000 orders) or `different`. The two tolerances are this article's own choice and are not taken from a source.
- **The experiments.** `det_env.py` and `run_det.py` fit a fixed list of models in one process and compare the saved predictions across processes and environments; `exp_variance.py`, `exp_perturb.py` and `exp_manifest.py` run the other four.

Three environments were used on one machine (Linux under WSL2, x86-64): the main one, Python 3.14.7 with NumPy 2.5.4, SciPy 1.18.1 and scikit-learn 1.9.1; environment B, Python 3.11.15 with NumPy 2.4.6, SciPy 1.17.1 and scikit-learn 1.9.1; and environment A, Python 3.11.15 with NumPy 1.26.4, SciPy 1.17.1 and scikit-learn 1.5.2. Unless a thread count is the thing being tested, all runs set `OMP_NUM_THREADS`, `OPENBLAS_NUM_THREADS` and `MKL_NUM_THREADS` to 1. Experiments 2 to 4 ran their fits in 16 worker processes. SHA-256 of the files (first 16 hex digits): `data/shop_seed1.npz` 28202e18ba72ec4d..., `repro.py` 686d49c517904222..., `shopdata.py` 5c703605ee4385ce..., `shopfeat.py` 7761e798df1f6045..., `make_data.py` 81c8e7ff9d31116f..., `det_env.py` eb7b9133c5e0f133..., `run_det.py` 9a1b7e0f877e7ddd..., `exp_variance.py` e525afd301aadf49..., `exp_perturb.py` f759eaffda1180b6..., `exp_manifest.py` 113e085d554d1c21..., `test_repro.py` 70d4d28c31db74b6....

**Tests.** The code carries twenty-one unit tests. They check that the digest is stable and changes with one bit of one value, with the dtype and with the shape; the net-value arithmetic by hand; that the generator is deterministic and seed-dependent and that the data file has the expected shapes; that seeded models repeat bit for bit and that different seeds differ for the forest and the network, while logistic regression ignores the seed; that unseeded fits differ and that the row order changes a seeded forest; that predicted probabilities are valid; each level of the graded comparison; and the manifest: that it round-trips, records every ingredient, names a changed label, package version, code file, thread setting or parameter, that a large change to a feature column is named and changes the outcome, and that an edited seed changes the outcome without any field being named. One test documents a case that shows the limit of a rerun as a check: a change of 1e-9 to one feature value is named by the data hash and leaves the forest's output unchanged, since the forest's splits ignore a shift that small.

```text
test_levels ... ok
test_dataset_file_shapes_and_order ... ok
test_digest_stable_and_sensitive ... ok
test_generator_deterministic_and_seed_sensitive ... ok
test_value_by_hand ... ok
test_changed_feature_value_changes_outcome ... ok
test_changed_label_detected ... ok
test_changed_seed_changes_outcome_without_a_field_diff ... ok
test_code_edit_detected ... ok
test_manifest_records_the_ingredients ... ok
test_package_version_difference_named ... ok
test_params_difference_named ... ok
test_roundtrip ... ok
test_thread_setting_named ... ok
test_tiny_feature_change_detected_by_hash_not_by_rerun ... ok
test_different_seeds_differ_for_random_models ... ok
test_logistic_regression_ignores_the_seed ... ok
test_probabilities_are_valid ... ok
test_row_order_changes_a_seeded_forest ... ok
test_seeded_models_repeat_bitwise ... ok
test_unseeded_models_differ_between_fits ... ok
Ran 21 tests in 6.703s
OK
```

All twenty-one pass.

## Experiment 1: what repeats and what does not

The fixed list of models is fitted with seed 0 in the main environment and then again after one change at a time: a second fresh process, thread settings of 1 and 8, forest `n_jobs` of 1 and 8, the other two environments, the training rows in a different order, and (for the forest and the 16-unit network) no seed at all. Each row compares the test probabilities of the changed run with those of the reference run. `flips` counts how many of the 71,528 test decisions change; the last two columns are the change in AUC and in net value per 1000 orders.

```text
what changed                                                               model  outcome           max |dp|  flips     dAUC  dValue
second process, same everything                                            lr     bitwise            0.0e+00      0 +0.00000   +0.00
                                                                           rf50   bitwise            0.0e+00      0 +0.00000   +0.00
                                                                           mlp16  bitwise            0.0e+00      0 +0.00000   +0.00
                                                                           mlp32  bitwise            0.0e+00      0 +0.00000   +0.00
threads 1 -> 8 (OMP/OpenBLAS/MKL)                                          lr     near-bitwise       2.6e-15      0 +0.00000   +0.00
                                                                           rf50   bitwise            0.0e+00      0 +0.00000   +0.00
                                                                           mlp16  near-bitwise       1.1e-16      0 +0.00000   +0.00
                                                                           mlp32  near-bitwise       2.8e-17      0 +0.00000   +0.00
n_jobs 1 -> 8 (forest only)                                                rf50   near-bitwise       2.2e-16      0 +0.00000   +0.00
Py 3.14, NumPy 2.5.4, SciPy 1.18.1 -> Py 3.11, NumPy 2.4.6, SciPy 1.17.1   lr     bitwise            0.0e+00      0 +0.00000   +0.00
                                                                           rf50   bitwise            0.0e+00      0 +0.00000   +0.00
                                                                           mlp16  bitwise            0.0e+00      0 +0.00000   +0.00
                                                                           mlp32  bitwise            0.0e+00      0 +0.00000   +0.00
scikit-learn 1.9.1 -> 1.5.2 and NumPy 2.4.6 -> 1.26.4                      lr     near-bitwise       3.3e-16      0 +0.00000   +0.00
                                                                           rf50   bitwise            0.0e+00      0 +0.00000   +0.00
                                                                           mlp16  bitwise            0.0e+00      0 +0.00000   +0.00
                                                                           mlp32  bitwise            0.0e+00      0 +0.00000   +0.00
training rows in another order                                             lr     near-bitwise       2.9e-15      0 +0.00000   +0.00
                                                                           rf50   within-tolerance   7.1e-02   1141 +0.00033   -0.60
                                                                           mlp16  within-tolerance   1.9e-01   1270 +0.00063   -0.50
seed not set, second fit in one process                                    rf50   within-tolerance   8.1e-02   1247 -0.00021   -0.80
                                                                           mlp16  within-tolerance   2.5e-01   1843 +0.00006   -3.01
```

A second process with the same code, data and seed gives the same bytes for all four models. That is the baseline, and it is stronger than it sounds, since the two processes run with their own thread schedules and memory layouts. Changing the stack, as far as these three environments go, changed nothing for the forest and the two networks: their probabilities are bit-identical across Python 3.14 and 3.11, NumPy 2.5.4, 2.4.6 and 1.26.4 and scikit-learn 1.9.1 and 1.5.2. Only logistic regression moved, by 3e-16, between NumPy 2.4.6 with scikit-learn 1.9.1 and NumPy 1.26.4 with scikit-learn 1.5.2, and by nothing between the first two environments. This is an observation about three stacks on one machine. It does not show that versions never matter: the PyTorch page says plainly that they can, and a version that changes a default, an algorithm or a stopping rule would change these numbers by more than a last bit.

Thread counts are the case where bitwise reproducibility fails quietly. With eight threads, logistic regression and both networks differ from the one-thread result by 3e-17 to 3e-15, and the forest differs by 2e-16 when its `n_jobs` changes from 1 to 8. The differences come from the order of floating-point additions, no decision flips, and the AUC and the net value do not move in the tabulated digits. A digest comparison calls every one of these runs different. The graded comparison calls them `near-bitwise`, and that is the case it exists for.

The last two groups are of another order. A model that is given the same rows in a different order is not the same model: logistic regression moves by 3e-15 and nothing else, but the forest flips 1,141 decisions (1.60 percent) and the network 1,270 (1.78 percent). An unseeded fit repeated in the same process flips 1,247 decisions of the forest (1.74 percent) and 1,843 of the network (2.58 percent). The aggregate measures barely register either: the AUC changes by 0.0006 or less and the net value by 3.0 per 1000 orders or less. This is the pattern that matters for the rest of the article. The score of a run can stay almost fixed while individual decisions about individual orders change by 2 or 3 percent, so a metric that agrees is no evidence that predictions do.

![Horizontal bars on a logarithmic axis of the share of 71,528 test decisions that change, for logistic regression, a random forest and a 16-unit network, under six changes: a second process, threads 1 to 8, different library versions, rows reordered, an unset seed and one training row dropped. The first three changes show zero for all models; the last three show about 1 to 2.6 percent for the forest and the network.]({{ '/assets/pic/mlops-explained-post-9-moves.png' | relative_url }})
_Experiment 1 and experiment 4. Zero flips are drawn at the axis edge. Logistic regression has no seed and no entry for the unset-seed case; the 32-unit network is not shown._

## Experiment 2: how much a score moves, and from what

A seed is one draw from a distribution of fits. To see the distribution, each model is fitted 30 times for each of three sources of variation: only the model seed changes (seeds 0 to 29, all data fixed); only the training sample changes (an 80 percent subsample of the training orders drawn without replacement, model seed fixed at 0); and both change independently. For comparison, the test set is resampled 300 times with replacement for one fixed fit (seed 0), which measures how much the score moves with the finite test sample alone. All values are on the same test set of 71,528 orders. The two pairs to compare, forest leaf 50 against leaf 25 and network 16 against 32 units, were fixed before the runs.

```text
model  what varies                    AUC mean  AUC SD value mean value SD     value range
rf50   model seed only                  0.7557  0.0002      412.5     1.29   410.0-415.2
rf50   80% training sample only         0.7555  0.0004      413.2     1.54   409.8-416.6
rf50   seed and sample both             0.7555  0.0004      411.8     2.27   407.5-417.2
rf50   test resamples, one fit          0.7555  0.0021      413.1     9.92   382.6-446.9
rf25   model seed only                  0.7530  0.0002      407.5     2.00   404.5-412.3
rf25   80% training sample only         0.7528  0.0005      406.6     2.56   401.7-411.3
rf25   seed and sample both             0.7529  0.0004      407.2     2.69   402.5-411.4
rf25   test resamples, one fit          0.7532  0.0021      408.3     9.68   380.4-439.2
mlp16  model seed only                  0.7593  0.0005      418.2     2.66   411.9-425.0
mlp16  80% training sample only         0.7592  0.0004      417.1     2.10   410.2-420.4
mlp16  seed and sample both             0.7590  0.0006      417.7     2.61   412.4-422.9
mlp16  test resamples, one fit          0.7593  0.0021      417.4     9.87   392.3-444.9
mlp32  model seed only                  0.7595  0.0004      417.8     2.48   411.2-422.5
mlp32  80% training sample only         0.7594  0.0003      418.1     1.70   414.0-421.2
mlp32  seed and sample both             0.7591  0.0006      417.5     2.24   412.1-421.2
mlp32  test resamples, one fit          0.7597  0.0021      419.3    10.08   391.1-446.8
```

For these models on this problem, the seed is a small source of variance: the standard deviation of the net value across 30 seeds is 1.3 to 2.7 per 1000 orders and of the AUC 0.0002 to 0.0005, and drawing a different 80 percent of the training rows gives the same order of magnitude. Changing both gives 2.2 to 2.7. The finite test sample is larger by a factor of 3.6 to 4.5: its standard deviation is 9.7 to 10.1 in value and 0.0021 in AUC for every model. Two things follow. A statement about the "effect of the seed" cannot be made without saying relative to what, and here the seed is small beside the test sample and large beside any difference of 1 or 2 per 1000 orders that a team might act on. And the test-set resampling measure treats orders as independent, whereas orders of one customer are correlated; the true test-sample spread is likely larger than the table says. These numbers belong to a problem with 110,000 training rows and models of a few hundred parameters. The sources describe much higher variance for deep reinforcement learning, and nothing here says how a model with a few thousand training rows or a few billion parameters would behave.

A comparison is paired by seed: for seed *s*, both models are fitted with seed *s* on the same data. For each pair, B is the second model.

```text
pair (A vs B)        what varies                    metric  mean B-A      SD  B beats A
rf50 vs rf25         model seed only                auc      -0.0027  0.0002       0/30
rf50 vs rf25         model seed only                value    -5.0050  2.3226       1/30
rf50 vs rf25         80% training sample only       auc      -0.0027  0.0003       0/30
rf50 vs rf25         80% training sample only       value    -6.6254  2.6991       0/30
rf50 vs rf25         seed and sample both           auc      -0.0026  0.0002       0/30
rf50 vs rf25         seed and sample both           value    -4.6024  2.7866       2/30
rf50 vs rf25         test resamples, fits fixed     auc      -0.0023  0.0003     0/300
rf50 vs rf25         test resamples, fits fixed     value    -4.7162  2.5878    11/300
mlp16 vs mlp32       model seed only                auc      +0.0002  0.0006      20/30
mlp16 vs mlp32       model seed only                value    -0.4110  3.4935      14/30
mlp16 vs mlp32       80% training sample only       auc      +0.0001  0.0005      17/30
mlp16 vs mlp32       80% training sample only       value    +1.0621  2.2972      19/30
mlp16 vs mlp32       seed and sample both           auc      +0.0001  0.0009      16/30
mlp16 vs mlp32       seed and sample both           value    -0.1822  3.3528      15/30
mlp16 vs mlp32       test resamples, fits fixed     auc      +0.0004  0.0003   258/300
mlp16 vs mlp32       test resamples, fits fixed     value    +1.9904  2.5375   238/300
```

The forest pair is stable. The leaf-25 forest has a lower AUC than the leaf-50 forest in 30 of 30 draws under each source, and a lower net value in 29, 30 and 28 of 30; the test-resampling check agrees (0 of 300 and 11 of 300). Whatever the seed, the conclusion is the same, and a single run would have been enough to rank these two forests.

The network pair is not. The mean difference between 32 and 16 units is +0.0002 in AUC and -0.4 in value, with standard deviations of 0.0006 and 3.5, so the 32-unit network is ahead in 20 of 30 seeds on AUC and in 14 of 30 on value, and the proportions stay near one half when the training sample varies too (16 and 15 of 30 with both varied). A team that fitted each network once would have picked a winner by a coin flip, and a second team with another seed would have picked the other with probability close to a half. The resampling of the test set alone, with seed 0 for both networks, says that the 32-unit network is ahead in 258 of 300 resamples on AUC and 238 of 300 on value. That is the same pair of fits seen through test noise only, and it looks like a reliable win. The pair happened to favour the larger network at seed 0, and resampling the test set cannot reveal that. This is the point of the Henderson result and of the Bouthillier recommendation in a small case: the variation to account for is the variation of the fit, and a count of how often B beats A across paired fits, with an interval, is a more honest summary than one difference.

![Two panels. Left: bars of the standard deviation of net value per 1000 orders for four models under four sources, model seed, 80 percent training sample, both, and test-set resampling; the first three are between 1.3 and 2.7 and the last is about 10. Right: two overlapping histograms of the net value difference between a 32-unit and a 16-unit network, one across 30 seeds and one across 300 test resamples with seeds fixed; the seed histogram straddles zero and the resample histogram sits mostly to the right of zero.]({{ '/assets/pic/mlops-explained-post-9-spread.png' | relative_url }})
_Experiment 2. Left: the spread of a model's test score under each source. Right: the same comparison of two networks, with the fit varied (30 seeds) and with only the test sample varied (300 resamples, scaled to 30)._

## Experiment 3: choosing the seed

The Henderson paper describes reported results where the best few of several trials are selected. Here the same practice is simulated on the 30 seed-only runs of one model: draw *k* of the 30 at random, report the one with the highest test score, and average that over 5,000 draws. The honest figure is the mean of all 30.

```text
model  metric mean over 30 seeds  best of 1  best of 3  best of 10
rf50   auc                0.7557     0.7557     0.7558      0.7559
rf50   value               412.5      412.5      413.6       414.6
mlp16  auc                0.7593     0.7593     0.7596      0.7598
mlp16  value               418.2      418.3      420.5       422.7
```

Picking the best of ten seeds on the test set adds 2.1 per 1000 orders for the forest and 4.5 for the 16-unit network, and 0.0002 and 0.0005 in AUC, with nothing about the model having changed. That is 1.6 and 1.7 times the standard deviation across seeds (1.29 and 2.66). For the network it is about eleven times the 0.4 difference between 16 and 32 units; for the forest it is 40 percent of the gap between leaf 50 and leaf 25 (5.0), so a selected seed can account for a visible part of a difference between settings. A best of three adds 1.1 and 2.3. Selecting on a separate validation set and reporting the test score of the selected fit removes this bias; that was not run, and it is the subject of article 12.

## Experiment 4: one row

A fixed seed makes a fit a deterministic function of the data, and the next question is how smooth that function is. Ten random rows of the 110,388 are dropped, one at a time, and the models refitted with seed 0; each fit is compared with the fit on all rows.

```text
model  fits identical to baseline   decisions flipped (min / mean / max)       AUC change range   value change range
lr                        0 of 10          0 /       1 /     2    -0.00000 to +0.00000     +0.00 to +0.08
rf50                      0 of 10       1081 /    1113 /  1170    -0.00005 to +0.00031     -2.84 to +1.59
mlp16                     0 of 10        742 /    1156 /  1472    -0.00021 to +0.00056     -3.47 to +2.80
```

Logistic regression behaves like a smooth function: no fit is identical to the baseline, but the largest probability change is 1.8e-4 and at most two decisions flip. The forest and the network do not. Dropping a single row, 0.0009 percent of the data, flips 1,081 to 1,170 decisions of the forest (1.5 to 1.6 percent) and 742 to 1,472 of the network (1.0 to 2.1 percent), as many as an unset seed did in experiment 1, and moves the net value by -3.5 to +2.8 per 1000 orders, the same order as the seed standard deviation in experiment 2. The experiment measures the effect and does not trace its mechanism. What it implies for practice is that "the same data" has to mean the same rows, and that a data-versioning record (article 7) is part of the reproducibility record: a rerun on data that differs by one row is a rerun with a different seed, as far as the predictions of these models go.

## Experiment 5: a manifest, and what it catches

The manifest of the 16-unit network with seed 0 is written once. Then one thing at a time is changed and the verifier is run. The table gives the fields it names and whether the rerun digest equals the recorded one.

```text
change made after the manifest was written               fields the verifier names                                rerun digest equal
nothing changed                                          -                                                        True
one training feature value changed (+1.0 hour)           data:Xtr                                                 False
one training label flipped                               data:ytr                                                 False
seed 0 -> 1 (manifest edited)                            -                                                        False
recorded scikit-learn differs from installed             package:scikit-learn                                     True
code edited: max_iter 30 -> 31 in repro.py               code:repro.py, params                                    True
code edited: max_iter 30 -> 10 in repro.py               code:repro.py, params                                    False
threads 1 -> 8 (fresh process)                           threads:OMP_NUM_THREADS, threads:OPENBLAS_NUM_THREADS    False (near-bitwise, max |dp| 1.1e-16)
```

Each change in the data (a feature value shifted by one hour, a label flipped) is named by the field that records the array (`data:Xtr`, `data:ytr`), and the rerun differs. An edited seed is named by nothing: the manifest's own record of the seed now disagrees with its own prediction digest, no ingredient differs from the record, and only the rerun shows that something is wrong. A recorded scikit-learn version that differs from the installed one is named, and the rerun matches anyway, since for this model the version did not matter (as experiment 1 found). The same is true of a harmless edit of the code: raising the epoch cap from 30 to 31 is named twice (`code:repro.py` and `params`), and the digest is unchanged because training stopped after 19 epochs; lowering the cap to 10 is named identically and the digest changes. Running the verification in a fresh process with eight threads names both thread variables, and the digest changes while the graded comparison calls the result `near-bitwise` (largest difference 1.1e-16).

The two signals do different work. The named fields say what changed and cannot say whether it matters; the digest says whether the output matters and cannot say why. A policy that blocks a release on any named field would stop for the harmless package difference and the epoch cap, and a policy that blocks on the digest alone would stop for the thread count and give no cause. Reading them together, with the graded comparison for the final decision, gives the three cases that a team can act on: nothing named and a matching digest, a named field with a matching or `near-bitwise` result, and a mismatch that needs an explanation. What the manifest does not record is also worth stating: the machine's processor, the version of the linear-algebra library bundled inside the NumPy and SciPy wheels, the operating system's libraries and the order of rows beyond what the array hash implies. Experiment 1 never changed these.

## What the sources and the experiments show

This section is the author's reading, limited to what was read and run.

- Repeating a run is two separate problems. Recording the ingredients (code, data, seed, environment) is a documentation problem, and the survey of 400 papers found that between 20 and 30 percent of the variables it listed were documented, with the NeurIPS program raising the share of papers with code at camera-ready to 67 and 74.4 percent at two conferences. Whether the run is deterministic given the ingredients is a software property, and the PyTorch page says that it is not guaranteed across releases, commits, platforms or devices.
- In the toy, a seeded fit on one machine repeated bit for bit across processes and, for the forest and the networks, across three library stacks. It was not bit-identical when the thread count changed (differences of 1e-17 to 3e-15, no decision changed), and it was a different model when the training rows were reordered or the seed was not set, which flipped 1.6 to 2.6 percent of the decisions of the forest and the network and moved the AUC by less than 0.001. Equality of an aggregate score is not equality of predictions.
- The seed is not the largest source of variance in this problem, and it is large enough to matter. The standard deviation of the net value across seeds was 1.3 to 2.7 per 1000 orders, against about 10 for the test sample; and two networks that differ by 0.4 per 1000 orders were ordered by a coin flip. A difference below the spread across seeds needs more than one pair of runs; a difference far above it, like that between the two forests, does not.
- Resampling only the test set made a coin-flip comparison look like a win in 80 to 86 percent of resamples. The variation of the fit has to be in the interval, as the Bouthillier paper recommends for comparing algorithms.
- Selecting the best seed on the test set is a small but real inflation (best of ten: +2.1 and +4.5 per 1000 orders), comparable with real differences between settings of the model, and it can be avoided by selecting on data that the reported score does not use.
- A manifest and a digest are cheap and give two signals that need to be read together. The manifest names what changed and the digest says whether the output did; the graded comparison supplies the decision between them. The tolerances in it are a team's choice.

## Limits of this summary

The NeurIPS report was read for its description of the program, Table 1 and the checklist results, and not for the reproducibility challenge; the AAAI survey was read as a publisher's abstract and introduction only; the Henderson paper for the seed experiment only; the Bouthillier paper for the abstract, the introduction and the recommended method, and its simulations were not examined. The documentation pages were read as served on one date, and PyTorch's at version 2.16; no PyTorch code was run. The experiments use one invented shop of 110,388 training and 71,528 test orders, four scikit-learn models with eight features, one machine, one family of processors and three library stacks that differ in Python, NumPy, SciPy and scikit-learn versions only; the BLAS library bundled in the wheels was not recorded or varied, and no GPU, other operating system or other CPU was involved. Each source of variation uses 30 draws, so each standard deviation has a relative standard error of about 13 percent, and the comparison pairs were two out of many that could have been chosen. The test-set resampling treats orders as independent, which understates the spread. The 80 percent subsamples overlap and are not independent of the training set that defines the model, so the data-sampling spread is a lower-bound illustration rather than an estimate of the spread over fresh data. Experiment 3 simulates selection by random draws of seeds and not a real tuning process. The graded comparison's tolerances and its categories are the author's. Nothing here measures how reproducible real published work or real production training is, or what reproducibility costs.

## Where this leads

A fit is a function of its code, data, seed and environment, and the experiments show which of these a team can pin (the code and the data hash), which it can pin only per machine (the environment, the thread count) and which it should instead measure (the seed). A record of a run, and a repeat that either matches or has a named cause, is the minimum from which experiments can be compared at all. Article 10, *Experiment Tracking*, looks at how experiment-tracking tools store parameters, metrics and lineage for many such runs, and at what their documented designs assume about all of this.
