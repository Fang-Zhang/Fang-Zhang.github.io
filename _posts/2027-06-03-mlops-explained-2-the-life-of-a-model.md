---
title: "MLOps, Explained (2/24): The Life of a Model"
date: 2027-06-03 05:55:01 +1200
categories: [Tech, AI/ML]
tags: [mlops, machine-learning, ml-lifecycle, model-validation, model-monitoring, model-retirement, crisp-dm, series]
description: "One model followed from business objective to retirement. Process models (CRISP-DM, Microsoft's nine-stage workflow, Google's MLOps guide, Kreuzberger et al.) cover the path to monitoring, while the NIST AI RMF is the only source read that names deactivation. A synthetic simulation with a release gate, a registry ledger and a value-based retirement trigger shows a model beating a simple rule by 491 against 135.5 units per 1000 orders at release, then falling below it under drift; the first model was retired in all 40 drift runs (20 per scenario) and had a successor in 3 of them. Second of 24 articles."
---

**Where this sits:** Part I of VI - From Model to System. This is article 2 of 24 in *MLOps, Explained*. Article 1, *What Is MLOps?*, set out the problem (a model is one part of a system whose code, data and model change separately), the lifecycle of a predictive system and the difference from DevOps. This article narrows from the system to one model and follows it from the business objective that justifies it to the decision to switch it off. Article 3 then asks what hidden costs accumulate around such a model.

![The six parts of the series as a row of boxes, with Part I, From Model to System, highlighted, above a strip of twenty-four numbered cells with cells 1 to 4 lightly highlighted and cell 2 in darker yellow.]({{ '/assets/pic/mlops-explained-post-2-stage.png' | relative_url }})
_The series in six parts and twenty-four articles. Part I, highlighted, covers articles 1 to 4; this is article 2. The grouping is this series' own._

Most descriptions of a model's life stop at deployment, or at monitoring. A model that is useful is also a model that will stop being useful, because the decision it supports changes, the data it sees changes, or a simpler method turns out to be enough. This article asks five questions. What does a model need before any training starts? What records should each stage leave behind? What should a release decision be compared with? What does operating a model consist of while labels are still missing? And how does a model end? A small synthetic system, run for this article, follows one model through all five, including two different endings.

## The setting and its conditions

- **Scope.** The same as article 1: a predictive system whose behaviour comes from a model fitted to data, such as a score or a class. A single model is followed here; systems that chain several models are out of scope.
- **Sources read.** [Wirth and Hipp, "CRISP-DM: Towards a Standard Process Model for Data Mining"](https://www.cs.unibo.it/~montesi/CBD/Beatriz/10.1.1.198.5133.pdf): the abstract, the introduction, section 3.2 with the six phases, and the start of section 4; the rest of the response-modelling case was not read. [Amershi et al., "Software Engineering for Machine Learning: A Case Study" (ICSE 2019)](https://www.microsoft.com/en-us/research/publication/software-engineering-for-machine-learning-a-case-study/): the section describing the nine-stage workflow and its figure caption, in a text copy of the paper; the survey and interview results were not read in detail. [Google Cloud, "MLOps: Continuous delivery and automation pipelines in machine learning"](https://cloud.google.com/architecture/mlops-continuous-delivery-and-automation-pipelines-in-machine-learning): the opening, the eight-step process, the level 0 section, the parts of level 1 on data and model validation and pipeline triggers, and the six-stage list of the level 2 section; the page footer shows it as last reviewed on 2026-12-09. [Kreuzberger, Kuhl and Hirschl, "Machine Learning Operations (MLOps): Overview, Definition, and Architecture"](https://arxiv.org/abs/2205.02302): the abstract and the end-to-end workflow description, project initiation steps (A) to the start of feature engineering (B). [NIST, "Artificial Intelligence Risk Management Framework (AI RMF 1.0)", January 2023](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf): the Manage function's subcategory table only (MANAGE 1 to 4); the rest of the 48-page document was not read.
- **Kinds of source.** CRISP-DM is a process model proposed by a consortium and reported with one response-modelling project. The Microsoft paper reports observations of teams at one company. The Google page is a vendor's recommendation for its platform's users. The Kreuzberger paper is a synthesis from literature, tool review and interviews. The NIST framework is voluntary guidance on risk management. None of them measures whether following its lifecycle improves outcomes.
- **Own calculations.** The break-even arithmetic, the simulation, the release gate and the retirement trigger below were written and run for this article. Data, costs and thresholds are synthetic and invented. They illustrate mechanisms and carry no evidence about real return rates, real costs or how often real models are retired.

## Before training: a decision, a value and a baseline

CRISP-DM puts the business first. Its Business Understanding phase "focuses on understanding the project objectives and requirements from a business perspective, and then converting this knowledge into a data mining problem definition, and a preliminary project plan". Google's eight-step list begins one step later: "after you define the business use case and establish the success criteria, the process of delivering an ML model to production involves the following steps". Kreuzberger and colleagues list the same beginning as roles: a business stakeholder "analyzes the business and identifies a potential business problem that can be solved using ML", and a data scientist then derives the ML problem, regression or classification, from it. In the Microsoft workflow the first stage is model requirements, where designers decide which features are feasible to implement with machine learning and which models are appropriate.

The four sources agree on the order, and none of them gives the content of a good objective. The following is this article's reading of what must exist at this stage, because later stages cannot be judged without it:

- **The decision the prediction changes.** A score that nobody acts on has no value however accurate it is.
- **What each outcome is worth.** Without costs and benefits a metric such as AUC ranks cases but does not say whether acting on the ranking pays.
- **A baseline.** The best non-ML alternative, including doing nothing. NIST's Manage subcategory 2.1 asks that resources for managing AI risks account for "viable non-AI alternative systems, approaches, or methods"; Google's model validation step tests whether predictive performance is "better than a certain baseline". A model is only a good idea relative to something.

**The example objective (synthetic).** For each synthetic order, the system may flag the order for an extra quality check before shipping. A check costs 3 units. If the order would have been returned, the check prevents the return and saves 10 units. If it would not, the 3 units are wasted. The net value of flagging an order is `10 * returned - 3`, and not flagging is worth 0. Flagging pays when the probability of a return exceeds 3/10, so a calibrated model should flag orders whose predicted probability is above 0.3. Two baselines are measured on the same orders: check nobody (value 0) and a simple rule, check every new customer. The data come from the generator of article 1 (same code, SHA-256 61329bda4fc0d319...), with a return rate near 0.27; a model is a scikit-learn standardisation plus logistic regression pipeline on four features.

The simulation makes one simplification that real systems cannot. It treats `returned` as what an unchecked order would have done and observes it for every order, including the ones the model flagged. In a real deployment a check changes the outcome, so the label that would show whether the check was needed is never seen; article 19 on feedback loops covers that.

## Data and labels: what is known, and when

CRISP-DM's Data Understanding phase starts with initial data collection and proceeds to "identify data quality problems", and the same sentence in the paper links the phase back to business understanding: the formulation of the problem and the plan "require at least some understanding of the available data". Amershi and colleagues split the data work into collection, cleaning and labeling, and note that most supervised techniques need labels. Kreuzberger and colleagues state the requirement as a step: the data engineer and data scientist ensure that incoming data is labeled, "meaning that a target attribute is known, as this is a mandatory requirement for supervised ML".

What the sources do not stress is when the label becomes known. In the example a return can only be observed after the return window closes, set here to two weeks. That one number shapes the rest of the life: a candidate can only be trained and judged on weeks whose labels have arrived, and every alarm that depends on labels is late by at least that delay. Articles 5 to 7 and 19 treat data pipelines, validation, lineage and delayed labels at length.

## Training, then a gate

Training uses 6,000 synthetic orders generated for week 0. The gate then uses a separate hold-out of 2,000 orders from the same week-0 rule. The release rule in this article is the author's, patterned on the Google guide's model validation step, which compares a newly trained model with "the current model, for example, production model, baseline model, or other business-requirement models" before promotion, and on CRISP-DM's Evaluation phase, which exists "to be certain it properly achieves the business objectives":

```python
def gate(model, holdout):
    """Release gate: on a labelled hold-out the model must beat the best fallback
    (flag nobody, or the new-customer rule) by MARGIN per order and rank better than chance."""
    v = policies(model, holdout)
    best_fallback = max(v["none"], v["rule"])
    a = s.auc(model, holdout)
    passed = bool(v["model"] - best_fallback >= 1000.0 * MARGIN and a > 0.5)
    return passed, {"model": v["model"], "best_fallback": best_fallback, "auc": a}
```

A model passes only if it beats the best fallback by at least 0.10 per order (100 units per 1000 orders) and ranks better than chance. The margin of 0.10 was fixed before any run and was not tuned. The first model, `v1`, scored 491.0 units per 1000 orders on the hold-out against 135.5 for the new-customer rule, with an AUC of 0.725, and passed. The hold-out label rate was 0.263.

Training itself is covered in articles 9 to 12; the point here is only that the release decision is a comparison with a named alternative, on data the model was not fitted to, using the metric that came from the objective.

## Release: one version in production and a ledger of moves

Google's level 2 pipeline description has its automated triggering stage output a trained model that is "pushed to the model registry", and the level 0 description describes the handoff of a trained model to an engineering team as an artifact. Articles 13 and 16 cover registries and safe releases. This article uses a minimal ledger of its own: each version is a `candidate`, then `validated` or `rejected` by the gate, then `production`, then `retired`. Only listed moves are allowed, at most one version is in production, and every move is recorded with its week and reason.

```python
class Registry:
    ...

    def move(self, version, new_stage, week, note=""):
        cur = self.stage[version]
        if new_stage not in self.ALLOWED[cur]:
            raise ValueError(f"{version}: {cur} -> {new_stage} not allowed")
        if new_stage == "production":
            for v, st in self.stage.items():
                if st == "production":
                    self.stage[v] = "retired"
                    self.history.append((week, v, "retired", f"replaced by {version}"))
        self.stage[version] = new_stage
        self.history.append((week, version, new_stage, note))
```

![Seven boxes in a row: objective, data, training, gate, release, operation, retirement, each with a green box below naming the record that stage leaves. A red return arc runs from operation back to data and a purple dashed arc from retirement back to objective. Below, four state boxes: candidate, validated, production, retired, with a rejected box branching from candidate.]({{ '/assets/pic/mlops-explained-post-2-model-life.png' | relative_url }})
_One model's life as grouped by this series. The green boxes are the records each stage should leave behind. The bottom row shows the registry states used in the simulation. Stage names and records are the author's grouping of the sources' lists._

## Operation: monitoring without the labels

Amershi and colleagues describe the inference code as "deployed on the targeted device(s) and continuously monitored for possible errors during real-world execution", and the figure caption of their workflow says that "model evaluation and monitoring may loop back to any of the previous stages". Google's eighth step has monitoring "to potentially invoke a new iteration in the ML process", and its level 0 description lists as a failure the lack of active performance monitoring: the process "doesn't track or log the model predictions and actions, which are required in order to detect model performance degradation". The same page lists pipeline triggers including one "on model performance degradation", whose wording is that the model is retrained "when there is noticeable performance degradation".

Operation in the simulation is a loop over weekly batches of 2,000 synthetic orders:

- Each week the production model scores the orders and the value of its policy is realised only once labels arrive, two weeks later.
- On any day, the labelled weeks available are those up to two weeks old. The monitor takes the latest three labelled weeks, all scored by the current production version (a newly released version is not judged on weeks it did not score), and computes the model's value and the best fallback's value over them, per 1000 orders.
- If the model's value falls below the best fallback's value, the monitor raises a trigger. That is the retirement condition for the model's role, in business terms: it no longer beats the alternative that costs nothing to operate.
- On a trigger, a candidate is trained on the three labelled weeks before the newest one and gated on the newest labelled week. If it passes, it replaces the production model. If it fails, the production model is retired and the ledger records that no candidate passed.

```python
        last = w - LABEL_DELAY
        if prod is not None and last - TRAIL + 1 >= release_week:
            win = pd.concat([batches[x] for x in range(last - TRAIL + 1, last + 1)])
            v = policies(models[prod], win)
            fb = max(v["none"], v["rule"])
            row["trail_model"], row["trail_fallback"] = v["model"], fb
            if v["model"] < fb:
                # trigger: investigate -> train a candidate on labelled weeks, hold out the newest
                train_df = pd.concat([batches[x] for x in range(last - TRAIN_WEEKS, last)])
                hold = batches[last]
                n_versions += 1
                ver = f"v{n_versions}"
                cand = s.train(train_df, seed)
                models[ver] = cand
                reg.add(ver, w, f"trigger: trailing model {v['model']:.0f} < fallback {fb:.0f} per 1000")
                ok, info = gate(cand, hold)
                row["candidate"] = ver
                row["train_weeks"] = (last - TRAIN_WEEKS, last - 1)
                row["holdout_week"] = last
                row["gate_passed"] = ok
                row["gate_model"], row["gate_fallback"] = info["model"], info["best_fallback"]
                if ok:
                    reg.move(ver, "validated", w, f"gate {info}")
                    reg.move(ver, "production", w, "released, previous version retired")
                    release_week = w + 1
                else:
                    reg.move(ver, "rejected", w, f"gate {info}")
                    reg.move(prod, "retired", w, "no candidate passed the gate; fall back to the best simple policy")
```

Three scenarios run for 20 weeks. In `control` nothing changes. In `reversal`, from week 7 the effect of days since the last order drifts linearly from +0.04 to -0.04 by week 14, with an intercept offset that keeps the return rate near 0.27, so the ranking changes and the base rate does not. In `fade`, from week 7 every feature effect shrinks linearly to zero by week 14, centred so the return rate again stays near 0.27; by the end the features carry no information. Each batch is generated from a distinct seed, and `seed 0` is the run shown in detail; seeds 1 to 20 are repeated runs of the whole procedure. Environment: Python 3.14.7, scikit-learn 1.9.1, NumPy 2.5.4, pandas 3.1.1, SciPy 1.18.1.

**Tests.** The ledger, gate, value function and monitoring window carry sixteen unit tests. They check the net value arithmetic by hand, the 0.3 break-even, the allowed registry moves (no promotion without validation, promotion retires the previous version, retired and rejected versions are final), that the gate passes a matching model and rejects a model trained on reversed data, that a candidate only ever uses weeks whose labels had arrived, that the control run never triggers, that a replacement path exists and that triggers are at least three weeks apart, and that runs are deterministic:

```text
test_batches_deterministic (__main__.DataTests.test_batches_deterministic) ... ok
test_fade_removes_signal_and_reversal_inverts_it (__main__.DataTests.test_fade_removes_signal_and_reversal_inverts_it) ... ok
test_return_rate_kept_near_base_in_drift_scenarios (__main__.DataTests.test_return_rate_kept_near_base_in_drift_scenarios) ... ok
test_gate_passes_matching_model_and_rejects_reversed_one (__main__.GateTests.test_gate_passes_matching_model_and_rejects_reversed_one) ... ok
test_gate_requires_margin (__main__.GateTests.test_gate_requires_margin) ... ok
test_cannot_skip_validation (__main__.RegistryTests.test_cannot_skip_validation) ... ok
test_promotion_retires_previous (__main__.RegistryTests.test_promotion_retires_previous) ... ok
test_retired_and_rejected_are_final (__main__.RegistryTests.test_retired_and_rejected_are_final) ... ok
test_candidates_use_only_labelled_weeks (__main__.RunTests.test_candidates_use_only_labelled_weeks) ... ok
test_control_never_triggers (__main__.RunTests.test_control_never_triggers) ... ok
test_fade_ends_without_production_model (__main__.RunTests.test_fade_ends_without_production_model) ... ok
test_replacement_path_exists_and_respects_window (__main__.RunTests.test_replacement_path_exists_and_respects_window) ... ok
test_run_is_deterministic (__main__.RunTests.test_run_is_deterministic) ... ok
test_break_even_probability (__main__.ValueTests.test_break_even_probability) ... ok
test_net_value_by_hand (__main__.ValueTests.test_net_value_by_hand) ... ok
test_per_1000_scales (__main__.ValueTests.test_per_1000_scales) ... ok

----------------------------------------------------------------------
Ran 16 tests in 1.567s

OK
```

### Scenario reversal, seed 0

```text
scenario reversal, seed 0: net value per 1000 orders (synthetic units)
week production  model   rule  trail_model trail_fallback
   1 v1          557.5  123.0
   2 v1          519.0  160.5
   3 v1          485.0   89.0
   4 v1          585.0  127.5
   5 v1          571.5  131.5       520.5          124.2
   6 v1          512.0   95.0       529.7          125.7
   7 v1          448.5  112.5       547.2          116.0
   8 v1          300.0  220.0       556.2          118.0
   9 v1           91.5  114.0       510.7          113.0
  10 v1          130.5  140.5       420.2          142.5
  11 v1          -50.5  124.0       280.0          148.8
  12 v1         -122.5  133.0       174.0          158.2
  13 v1         -308.0  190.5        57.2          126.2
  14 None          n/a  139.0
  15 None          n/a  207.0
  16 None          n/a  182.0
  17 None          n/a  200.5
  18 None          n/a  149.0
  19 None          n/a  244.0
  20 None          n/a  157.5
```

```text
ledger, scenario reversal, seed 0
week  0  v1  candidate  initial training, synthetic week-0 data
week  0  v1  validated  gate: model 491.0 vs best fallback 135.5 per 1000, AUC 0.725
week  0  v1  production released
week 13  v2  candidate  trigger: trailing model 57 < fallback 126 per 1000
week 13  v2  rejected   gate: model 200.0 vs best fallback 124.0 per 1000, AUC 0.619
week 13  v1  retired    no candidate passed the gate; fall back to the best simple policy
```

### Scenario fade, seed 0

```text
ledger, scenario fade, seed 0
week  0  v1  candidate  initial training, synthetic week-0 data
week  0  v1  validated  gate: model 491.0 vs best fallback 135.5 per 1000, AUC 0.725
week  0  v1  production released
week 15  v2  candidate  trigger: trailing model -79 < fallback 0 per 1000
week 15  v2  rejected   gate: model -88.0 vs best fallback 0.0 per 1000, AUC 0.501
week 15  v1  retired    no candidate passed the gate; fall back to the best simple policy
```

![Two stacked line charts over twenty weeks of net value per 1000 orders. In the top chart the model starts near 550, falls below zero by week 11, and the rule stays near 100 to 250; a dotted line at week 13 is labelled trigger and gate failed. In the bottom chart the model falls from about 550 to below zero by week 12 and the rule falls below zero by week 11; a dotted line at week 15 is labelled trigger and gate failed.]({{ '/assets/pic/mlops-explained-post-2-operation.png' | relative_url }})
_Synthetic simulation, seed 0, not production data. Weekly net value per 1000 orders of the model while in production (line ends at retirement), of the rule that checks every new customer, and of checking nobody (zero). Labels arrive two weeks after each week. The shaded weeks are when the data-generating rule drifts. Values are in invented units._

## Retirement: three ways a model ends

The process models read here describe the road to production in detail and say little about the end of the road. CRISP-DM says "Data mining is not finished once a solution is deployed", because lessons from a deployed solution "can trigger new, often more focused business questions", which describes the circle as a repeat, not a retirement. Google's lifecycle ends at monitoring and its trigger list leads back to retraining. Neither Amershi and colleagues' nine stages nor Kreuzberger and colleagues' workflow, in the parts read, has a stage after monitoring.

The NIST framework is the only source read that names the end. Its Manage subcategory 2.4 calls for mechanisms, with assigned responsibilities, "to supersede, disengage, or deactivate AI systems that demonstrate performance or outcomes inconsistent with intended use", and subcategory 4.1 lists "decommissioning" among the elements of post-deployment monitoring plans. These are statements of what a risk-management programme should have in place. They do not say when to retire, how to detect that the time has come, or whether any organisation that follows them does so successfully.

In the simulation, three endings are possible, and all three are decisions about value, not about code:

- **Replaced.** A candidate passes the gate against the best fallback and becomes the production model; the old version is retired in the same ledger move.
- **Switched off.** No candidate passes. The model is retired and the best simple policy applies, here either the rule or nobody checked.
- **Not retired.** The trigger never fires and the model stays in production.

### What the runs show

- **Release.** `v1` beat the rule by a wide margin on the hold-out: 491.0 against 135.5 units per 1000 orders. In the control run its weekly value over 20 weeks ranged from 463.5 to 697.5 for the model and 22.0 to 230.0 for the rule, so single weeks are noisy at 2,000 orders.
- **Reversal, seed 0.** The model was ahead of the rule through week 8 and behind it from week 9 (91.5 against 114.0). The monitor, which can only use labelled weeks 9 to 11 at week 13, fired at week 13 (trailing 57.2 against 126.2). By then the model had been below the best fallback for five scheduled weeks, 9 to 13, with a summed shortfall of 961 units per 1000 orders a week. Candidate `v2`, trained on weeks 8 to 10, scored 200.0 against 124.0 on week 11, a gain of 76 per 1000 against the 100 required, with an AUC of 0.619, and was rejected. `v1` was retired and no model replaced it.
- **Fade, seed 0.** The trigger fired at week 15 (trailing -78.7 against 0.0), three weeks after the model first fell below the best fallback in week 12; the shortfall through week 15 was 564.5. Candidate `v2` scored -88.0 against 0.0 on week 13 with an AUC of 0.501. With no signal left, a rejected candidate and a retired model were the expected result, and here nobody checked is the best policy.
- **Twenty more seeds.** In `control` no run triggered, so no model was retired without cause in these 20 runs. In `reversal`, 19 runs triggered at week 13 and one at week 14; a candidate was rejected in 17 and replaced the model in 3 (two of those, `v3`, replaced a `v2` that had itself been released and later fell below the rule). In `fade`, 10 runs triggered at week 15 and 10 at week 16, and every run ended with the candidate rejected and the model retired.

```text
seeds 1-20 per scenario
control   first trigger week {None: 20}  production at week 20 {'v1': 20}  runs with a rejected candidate 0
reversal  first trigger week {13: 19, 14: 1}  production at week 20 {'None': 17, 'v2': 1, 'v3': 2}  runs with a rejected candidate 17
fade      first trigger week {15: 10, 16: 10}  production at week 20 {'None': 20}  runs with a rejected candidate 20
```

**What this shows, and what it does not.** In `reversal` a retrained model could have beaten the rule: the gate result of seed 0, 200.0 against 124.0, was ahead but short of the preset margin, and 3 of 20 other runs released a replacement. Rejecting it can be the right call, since a candidate trained on only three weeks that mix old and new behaviour is a weak basis for replacing anything. It can also be too strict. A team would typically continue to retrain after the drift has finished and more post-drift weeks are labelled; this simulation tries once per trigger and the retired model is not replaced afterwards, so it understates what a retraining loop could recover. The margin, window length, delay and thresholds were fixed by the author and not tuned or compared with alternatives, so none of the counts above says how many drifting models are retired or replaced in practice.

**Limits of the simulation.** The data are drawn from a logistic rule chosen for this article, in two stylised drift shapes. Costs are invented. A single model family, 20 weeks, 2,000 orders a week and 20 seeds were used. Outcomes are fully observed after two weeks, which real systems often lack. Retirement here has no cost: no migration, no downstream consumers and no approval step. Article 17 on monitoring, article 18 on drift, article 19 on delayed labels and feedback and article 20 on retraining take up what this simulation leaves out.

## What the sources show

This section is the author's reading of the sources above, limited to the parts read.

- Four process descriptions with different origins (a consortium, a company case study, a vendor guide, an interview synthesis) place the business problem and success criteria before data and training, and place evaluation or validation before deployment. None of them was read as a controlled comparison of teams that follow the order against teams that do not.
- The sources treat the lifecycle as non-linear. CRISP-DM says the sequence "is not strict"; the Microsoft figure draws feedback from evaluation and monitoring to any earlier stage; the Google guide's monitoring output leads back into the pipeline.
- Only the NIST framework, among the parts read, names deactivation and decommissioning, and does so at the level of governance, not method. Which signal should end a model, and how, is left open in all of them.
- The simulation adds one observation of its own to these descriptions: the retirement condition is a comparison with an alternative in value terms, and the evidence for it arrives late and noisy, after the label delay and over a window of several weeks.

## Limits of this summary

The CRISP-DM paper was read in its phase description and the start of the case; the Amershi paper in its workflow description but not its survey results; the Google page in the sections listed above; the Kreuzberger paper only to the start of the feature-engineering description; and the NIST framework in its Manage subcategories only. The claim that the process models say little about retirement applies to those parts. Other sources may treat the end of a model's life in more detail, including model risk management guidance in regulated industries, which was not read for this article. The Microsoft page returned a 403 error to an automated link check, while its PDF text was read through a text extractor, so the link is kept. The simulation stands for nothing beyond its stated generator, costs, thresholds and seeds.

## Where this leads

A model's life is a sequence of decisions, each of which needs a record and a comparison with an alternative: whether to build it, whether to release it, whether to keep it, and whether to replace it. The end is as much part of the design as the start. Article 3, *Hidden Technical Debt*, turns to the costs that accumulate around a model during its operating life: data dependencies, feedback loops and fragile interfaces that make every one of these decisions harder.
