---
title: "MLOps, Explained (1/24): What Is MLOps?"
date: 2027-04-10 05:55:01 +1200
categories: [Tech, AI/ML]
tags: [mlops, machine-learning, devops, ml-lifecycle, continuous-training, technical-debt, model-monitoring, series]
description: "What MLOps is and what problem it answers. A trained model is a small part of a predictive system; the sources read here define MLOps as engineering practice around data, model and code, from training to monitoring. A synthetic simulation with one frozen model and no code change shows an input-drift alarm that did not coincide with lower AUC (0.727-0.746 versus 0.715-0.756 before) and a silent rule change that dropped AUC to 0.467-0.512. First of 24 articles."
---

**Where this sits:** Part I of VI - From Model to System. This is article 1 of 24 in *MLOps, Explained*. Nothing comes before it, so this article supplies the starting position: what problem the word MLOps names, what the lifecycle of a predictive system contains, and how the practice differs from DevOps. Article 2 then follows one model through that lifecycle, from business objective to retirement.

![The six parts of the series as a row of boxes, with Part I, From Model to System, highlighted, above a strip of twenty-four numbered cells with cell 1 highlighted.]({{ '/assets/pic/mlops-explained-post-1-stage.png' | relative_url }})
_The series in six parts and twenty-four articles. Part I, highlighted, covers articles 1 to 4; this is article 1. The grouping is this series' own._

A model that scores well on a held-out file is a result. A model that keeps producing useful predictions after the data, the code around it and the people who built it have all changed is a system, and building that system is a different job. MLOps is the name for that job. This article asks four questions. What problem does the name point at? What does the lifecycle of a predictive system contain? Where does the practice differ from ordinary DevOps, and where is it the same thing? And what do the sources offer as evidence that it helps, as opposed to a description of what it contains? A small synthetic system, run for this article, makes the central difficulty concrete: a deployed model can get worse while no code changes and every software test passes.

## A map of the series

Titles are the planned ones. Only this article is public so far, so the others are plain text; links are added in later articles once each target exists.

### Part I - From Model to System

1. What Is MLOps? (this article)
2. The Life of a Model
3. Hidden Technical Debt
4. Designing an ML System

### Part II - Data and Features

5. Data Pipelines
6. Data Quality and Validation
7. Data Versioning and Lineage
8. Feature Stores and Training-Serving Skew
{: start="5" }

### Part III - Experiments, Training and Evaluation

9. Reproducible Experiments
10. Experiment Tracking
11. Training Pipelines and Orchestration
12. Evaluation Before Deployment
{: start="9" }

### Part IV - Model Release and Serving

13. Model Registry and Versioning
14. Batch, Online and Edge Inference
15. Serving and Performance
16. Safe Releases and Rollbacks
{: start="13" }

### Part V - After Deployment

17. Monitoring an ML System
18. Drift and Performance Decay
19. Delayed Labels and Feedback Loops
20. Retraining Without Making Things Worse
{: start="17" }

### Part VI - Real-World Tradeoffs

21. CI/CD/CT for Machine Learning
22. Security, Privacy and Governance
23. MLOps at Different Scales
24. Putting It All Together
{: start="21" }

## The setting and its conditions

- **Scope.** "Predictive system" here means a system whose behaviour comes from a model fitted to data and used to make a prediction about new cases, such as a score, a class or a forecast. Systems built around large language models have their own operational questions, which the final article of the series contrasts with this one.
- **Sources read.** [Kreuzberger, Kuhl and Hirschl, "Machine Learning Operations (MLOps): Overview, Definition, and Architecture"](https://arxiv.org/abs/2205.02302): the extracted text of the paper from the abstract through the definition and conclusion, including the nine principles, the role list and the methodology. [Google Cloud's architecture guide, "MLOps: Continuous delivery and automation pipelines in machine learning"](https://cloud.google.com/architecture/mlops-continuous-delivery-and-automation-pipelines-in-machine-learning): the whole page, whose footer shows it as last reviewed on 2026-12-09. [Paleyes, Urma and Lawrence, "Challenges in Deploying Machine Learning: a Survey of Case Studies"](https://arxiv.org/abs/2011.09926): the introduction and the workflow section, and the opening of each stage section; the case-study sections were not read in full, so no individual case is reported. [Amershi et al., "Software Engineering for Machine Learning: A Case Study" (ICSE 2019)](https://www.microsoft.com/en-us/research/publication/software-engineering-for-machine-learning-a-case-study/): the abstract only. [Sculley et al., "Hidden Technical Debt in Machine Learning Systems" (NeurIPS 2015)](https://papers.nips.cc/paper_files/paper/2015/hash/86df7dcfd896fcaf2674f757a2463eba-Abstract.html): the abstract only; article 3 reads the paper itself.
- **Kinds of source.** The Kreuzberger paper is a literature, tool and interview synthesis. The Google page is a vendor's recommendation for how to build such a system, written for its own platform's users. The Amershi paper reports observations of teams at one company. None of these measures whether adopting an MLOps practice improves outcomes in a controlled comparison.
- **Own calculations.** The simulation and tests in the section "One frozen model, three kinds of change" were written and run for this article. The data are synthetic and come from a stated rule; they are not evidence about how often or how severely real systems degrade.

## The problem the word points at

Kreuzberger and colleagues open with a claim about the state of industrial practice: "A large number of ML projects fail" and many "ML proofs of concept never progressing as far as production". They attribute this to the research community's focus on building models rather than on "building production-ready ML products" and coordinating the system's components, infrastructure and roles; they also note that data scientists in many industrial applications still manage ML workflows manually to a great extent. That is their framing of the problem, supported in the paper by cited surveys and interviews, not a measured failure rate that this article checked.

The Google architecture guide puts the same point in one sentence: "the real challenge isn't building an ML model, the challenge is building an integrated ML system and to continuously operate it in production." It adds a figure, adapted from the Sculley paper, in which the ML code is only a small fraction of a real system and the surrounding elements are "vast and complex".

Sculley and colleagues, in the abstract, give the economic version. Using the framework of technical debt, they find it "common to incur massive ongoing maintenance costs in real-world ML systems", and list risk factors: boundary erosion, entanglement, hidden feedback loops, undeclared consumers, data dependencies, configuration issues and changes in the external world. Article 3 takes these one by one.

The Microsoft study adds an observation from inside a software company. In the abstract, Amershi and colleagues describe a nine-stage workflow, observed in teams that had merged it into existing Agile-like engineering processes, and name three ways the AI domain differs from earlier software work: discovering, managing and versioning the data "is much more complex and difficult than other types of software engineering"; model customization and reuse need skills software teams do not usually have; and AI components are harder to handle as separate modules because, in their words, models may be entangled in complex ways and "experience non-monotonic error behavior".

The four sources come from different settings (an academic synthesis, a cloud vendor, a company case study, a debt framework) and each points past the model to data, deployment or maintenance. They do not share a single list of remedies, which is why the next sections separate the lifecycle from the practices.

## The lifecycle a predictive system lives in

The Paleyes survey uses a four-stage workflow it takes from Ashmore and colleagues: data management, model learning, model verification and model deployment, where deployment also covers maintenance and updates. It warns that the sequence is "not necessarily the norm in a real-life scenario": stages "run in parallel to a certain degree and inform each other via feedback loops", so the breakdown is an abstraction and not a timeline.

The Google guide, for the same ground, lists data extraction, data analysis, data preparation, model training, model evaluation, model validation, model serving and model monitoring, and says the steps can be manual or automated. It also places a loop after serving: its monitoring step outputs "a trigger to execute the pipeline or to execute a new experiment cycle".

The figure below is this series' own grouping of those two descriptions, with the business objective added at the start because every later question, from what to predict to when to stop, depends on it.

![Seven boxes in a row: business objective, data extraction and validation, training and experiments, evaluation and model validation, release, serving predictions, monitoring and labels. Two return arrows run from monitoring back to data and to training. Below, three separate boxes: code changes, data changes and model changes.]({{ '/assets/pic/mlops-explained-post-1-lifecycle.png' | relative_url }})
_The lifecycle of a predictive system as grouped by this series. The forward arrows are the order of first construction; the return arrows are the loops the Paleyes and Google descriptions emphasise. The three boxes at the bottom name what can change a running system. Stage names are the author's grouping of the sources' lists._

The return arrows are the substantive difference from a build-and-ship picture. A model's inputs come from the world, and the world keeps moving after release; the labels that would reveal a problem often arrive later; and a retrained model is a new release with its own risk. Articles 2, 17 to 20 and 24 take these up.

## How MLOps differs from DevOps, and where it does not

The Google guide describes DevOps as the practice that gives shorter development cycles, higher deployment frequency and dependable releases, resting on continuous integration (CI) and continuous delivery (CD), and says plainly that "an ML system is a software system, so similar practices apply". It then lists where ML systems differ. This is vendor documentation, so the list is a recommendation grounded in the vendor's experience, not an independent finding.

- **Team skills.** The team usually includes data scientists and researchers who may not be experienced builders of production services.
- **Development.** ML is experimental by nature: many features, algorithms and settings are tried, and the difficulty is "tracking what worked and what didn't" while keeping results reproducible.
- **Testing.** In addition to unit and integration tests, the guide calls for data validation, trained-model quality evaluation and model validation.
- **Deployment.** What is deployed may be a multi-step pipeline that retrains and releases models, not only a trained model behind an API.
- **Production.** Models "can decay in more ways than conventional software systems", so summary statistics of the data and the online performance need tracking.

From these the guide states three changed meanings. CI becomes testing and validating "data, data schemas, and models" as well as code. CD becomes "a system (an ML training pipeline) that should automatically deploy another service (model prediction service)". And continuous training (CT), "unique to ML systems", is the automatic retraining and serving of models.

Kreuzberger and colleagues reach a compatible but broader position from their synthesis. They define MLOps as "a paradigm, including aspects like best practices, sets of concepts, as well as a development culture" for the "end-to-end conceptualization, implementation, monitoring, deployment, and scalability of machine learning products", an engineering practice that "leverages three contributing disciplines: machine learning, software engineering (especially DevOps), and data engineering". They list nine principles: CI/CD automation, workflow orchestration, reproducibility, versioning of data, model and code, collaboration, continuous ML training and evaluation, ML metadata tracking and logging, continuous monitoring, and feedback loops. They also say "MLOps is still a vague term" in the abstract, which is an honest limit: definitions differ between sources, and this series uses the narrower working one below.

**Working definition used in this series (the author's).** MLOps is the set of engineering practices that keep a predictive system's three changing parts - code, data and model - tested, versioned, observable and replaceable after release. Code changes are the part DevOps already handles. Data changes and model changes are where the extra work is.

Two competing views deserve space. One holds that MLOps is just DevOps applied to a new artifact, so no new discipline is needed. The Google guide's own opening sentence supports the continuity, and its list of differences supports the claim that the artifact and its failure modes are not the same. The other view treats heavy MLOps machinery as premature for small settings. The Google guide describes a manual, script-driven "level 0" process as common in businesses starting with ML and says it "might be sufficient when models are rarely changed or trained", while also stating that "in practice, models often break when they are deployed in the real world". Article 23 returns to how much of the practice a team of a given size needs.

## One frozen model, three kinds of change

The claim that a model "can decay in more ways than conventional software" is easy to read and easy to forget. This section makes it concrete with a small synthetic system. Everything below is simulated, with a rule invented for this article.

**The system.** The task is to predict, for a synthetic order, whether it will be returned. Each order has four features: `basket_value`, `days_since_last_order`, `n_items` and `is_new_customer`. The label comes from a fixed logistic rule, `logit(p) = -3.2 + 0.012*basket_value + 0.04*days_since_last_order + 0.15*n_items + 0.6*is_new_customer`. A scikit-learn pipeline (standardisation then logistic regression) is trained on 6,000 generated orders and evaluated on a separate 2,000. Versions: scikit-learn 1.9.1, NumPy 2.5.4, pandas 3.1.1, SciPy 1.18.1. The model's holdout AUC is 0.718; the training label rate is 0.272.

**Pipeline code with tests.** Three parts of the code carry the operational ideas. A schema check rejects a batch with missing columns, nulls, negative values or a non-binary flag. A metadata record stores the training-data hash, library versions and a hash of the fitted coefficients beside the model. A label-free drift check compares each feature's distribution with the training data using a two-sample Kolmogorov-Smirnov test at p < 0.01.

```python
def validate_schema(df):
    """Reject a batch whose columns, nulls or ranges violate the contract."""
    missing = [c for c in FEATURES if c not in df.columns]
    if missing:
        raise ValueError(f"missing columns: {missing}")
    if df[FEATURES].isna().any().any():
        raise ValueError("null values in features")
    if (df["basket_value"] < 0).any() or (df["days_since_last_order"] < 0).any():
        raise ValueError("negative basket_value or days_since_last_order")
    if not set(df["is_new_customer"].unique()) <= {0, 1}:
        raise ValueError("is_new_customer must be 0 or 1")


def artifact_metadata(model, train_df, seed):
    """Minimal lineage record stored beside the model."""
    data_hash = hashlib.sha256(
        pd.util.hash_pandas_object(train_df, index=True).values.tobytes()).hexdigest()
    coefs = model.named_steps["clf"].coef_.round(10).tolist()
    return {"features": FEATURES, "n_train": int(len(train_df)), "seed": seed,
            "train_data_sha256": data_hash, "sklearn": sklearn.__version__,
            "numpy": np.__version__, "pandas": pd.__version__,
            "coef_sha256": hashlib.sha256(json.dumps(coefs).encode()).hexdigest()}


def input_drift_flags(reference, batch, alpha=0.01):
    """Label-free check: two-sample KS test per feature against the training data.

    Returns {feature: p_value < alpha}. Needs no labels, sees only inputs.
    """
    return {f: bool(ks_2samp(reference[f], batch[f]).pvalue < alpha) for f in FEATURES}
```

Eight unit tests cover these parts: the generator is deterministic; training twice with the same seed gives identical metadata; the schema check rejects each bad case; predictions do not depend on column order; the model beats chance on same-distribution data; the drift check flags a shifted feature and stays quiet on an identically generated batch; and, deliberately, that a change in the rule itself is invisible to the input check. Output of the run:

```text
test_concept_shift_invisible_to_input_check (__main__.SystemTests.test_concept_shift_invisible_to_input_check) ... ok
test_drift_check_flags_shift_and_not_identical_distribution (__main__.SystemTests.test_drift_check_flags_shift_and_not_identical_distribution) ... ok
test_generator_is_deterministic (__main__.SystemTests.test_generator_is_deterministic) ... ok
test_label_rate_reasonable (__main__.SystemTests.test_label_rate_reasonable) ... ok
test_model_beats_chance_on_same_distribution (__main__.SystemTests.test_model_beats_chance_on_same_distribution) ... ok
test_prediction_independent_of_column_order (__main__.SystemTests.test_prediction_independent_of_column_order) ... ok
test_schema_rejects_missing_null_negative_nonbinary (__main__.SystemTests.test_schema_rejects_missing_null_negative_nonbinary) ... ok
test_training_is_reproducible (__main__.SystemTests.test_training_is_reproducible) ... ok

----------------------------------------------------------------------
Ran 8 tests in 0.080s

OK
```

**The twelve weeks.** The trained model is frozen: no retraining, no code edit. Twelve weekly batches of 1,500 generated orders then arrive in three regimes. Weeks 1 to 4 come from the training rule. In weeks 5 to 8, `basket_value` is multiplied by 1.5 while the rule stays the same (a shift in the inputs only). In weeks 9 to 12 the inputs have the training distribution but the effect of days since the last order reverses sign, from +0.04 to -0.04 (the rule changes). The model's coefficient hash is identical before and after the twelve weeks (coefficient SHA-256 e3cbb0243abfd256...), and `system.py` has SHA-256 61329bda4fc0d319..., so no code or model change explains what follows.

```text
week phase auc label_rate mean_pred ks_flags
 1 A: same as training    0.756 0.286 0.274 []
 2 A: same as training    0.715 0.285 0.270 []
 3 A: same as training    0.733 0.259 0.273 []
 4 A: same as training    0.715 0.275 0.277 []
 5 B: covariate shift     0.744 0.340 0.343 ['basket_value']
 6 B: covariate shift     0.746 0.302 0.328 ['basket_value']
 7 B: covariate shift     0.727 0.310 0.323 ['basket_value']
 8 B: covariate shift     0.732 0.313 0.321 ['basket_value']
 9 C: concept shift       0.501 0.086 0.270 []
10 C: concept shift       0.488 0.077 0.280 []
11 C: concept shift       0.467 0.082 0.272 []
12 C: concept shift       0.512 0.086 0.272 []
```

![Two stacked line charts over twelve weeks. The top chart shows the frozen model's AUC near 0.72 to 0.76 for weeks 1 to 8 and 0.47 to 0.51 for weeks 9 to 12, with red triangles marking weeks 5 to 8 where the input check flags a feature. The bottom chart shows observed return rate and mean predicted probability, which agree until week 8 and then diverge, with the observed rate near 0.08 and the prediction near 0.27.]({{ '/assets/pic/mlops-explained-post-1-weekly-decay.png' | relative_url }})
_Synthetic simulation, not production data. One frozen model, 1,500 generated orders per week. Top: AUC, with a red triangle in weeks where the label-free input check flagged a feature. Bottom: observed return rate against the model's mean predicted probability. Phases: A = same as training, B = basket value x1.5 (inputs shift), C = the recency effect reverses (the rule changes)._

**What the run shows.**

- **Inputs moved, quality did not visibly change.** In weeks 5 to 8 the input check flagged `basket_value` every week. The AUC was 0.727 to 0.746, against 0.715 to 0.756 in weeks 1 to 4, so the alarm did not coincide with a loss of ranking quality. The observed return rate (0.302 to 0.340) rose with the predicted probability (0.321 to 0.343): the model's rule still held, and the inputs simply moved into a region with more returns. The alarm reported a real change in the data; it did not report harm. Whether it deserved a response depended on a label-based measurement, not on the alarm.
- **The rule changed, nothing alarmed.** In weeks 9 to 12 the input check flagged no feature, while the AUC fell to 0.467 to 0.512, around chance, and the observed return rate fell to 0.077 to 0.086 against a predicted 0.270 to 0.280. A check that looks only at inputs could not see this, as the eighth unit test states. Only the labels showed it, and in a real system labels can arrive weeks or months late.
- **Every software test still passed.** The eight tests above verify the code, which did not change. That is the difference the Google guide's testing item points to: code tests and model tests answer different questions.
- **Retraining helped, with its own caveat.** A model retrained on the labelled weeks 9 and 10 reached AUC 0.668 on weeks 11 and 12, against 0.490 for the frozen model on the same data. The retrained value is not comparable with the original 0.72, because the rule that generates the labels is different. Articles 17 to 20 cover when to retrain and how to check the retrained model before it replaces the old one.
- **False alarms are a cost too.** On 500 further batches with no shift, the input check flagged at least one feature in 5 (1.0%). That count is for this generator, this sample size (1,500 against a 6,000-row reference) and this threshold; it says nothing general about drift checks.

**Limits of the simulation.** Weekly AUC from 1,500 rows is noisy: in the four unshifted weeks it ranged from 0.715 to 0.756. The three regimes were chosen by the author to separate input change from rule change, which real drift rarely does so cleanly. There is one model class, one seed for the training run and one set of batches. The result is an illustration of mechanisms, not a measurement of how often real models decay, how fast, or how well any monitoring approach works.

## What the sources show

This section is the author's reading of the sources above, limited to the parts actually read.

- All four describe an ML system as more than a model, and name data, deployment and maintenance work as the larger share of the effort. Only Sculley and colleagues attach an explicit cost framing (technical debt) in the abstract read here.
- The sources differ in what they define as MLOps. Kreuzberger and colleagues give a broad definition with nine principles; Google defines it as practice unifying development and operations with CI, CD and CT as its main additions; the Microsoft and Paleyes papers describe workflows and difficulties without defining the term in the parts read.
- The claim that practising MLOps improves outcomes is in these sources a recommendation or a design rationale. No source read here compares matched teams with and without the practice. The simulation above shows what a monitoring or retraining step can catch; it does not show that organisations adopting the vocabulary do better.
- The vendor guide is prescriptive for its own platform, and its product recommendations were not evaluated here.

## Limits of this summary

The Amershi and Sculley papers were read at the abstract level only. The Paleyes survey was read in its introduction, workflow description and stage openings, not through its individual case studies; the claims about it are limited to those parts. The Kreuzberger paper was read in extracted text, so figures and tables may have lost detail. No source was read on LLM-based systems, regulated settings or large-platform architecture; those arrive in articles 22 to 24. The synthetic simulation stands for nothing beyond its stated rule, sizes and seeds.

## Where this leads

A model is one artifact in a system whose code, data and model can each change on its own schedule, and the practice of operating it consists of making each of those changes visible and reversible. Article 2, *The Life of a Model*, follows a single model through the stages in the lifecycle figure, from the business objective that justifies it to the point where it is retired, and shows where in that path each of the later parts of the series sits.
