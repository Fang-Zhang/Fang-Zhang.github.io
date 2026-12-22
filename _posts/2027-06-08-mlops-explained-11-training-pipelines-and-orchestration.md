---
title: "MLOps, Explained (11/24): Training Pipelines and Orchestration"
date: 2027-06-08 05:55:00 +1200
categories: [Tech, AI/ML]
tags: [mlops, machine-learning, pipelines, orchestration, airflow, kubeflow, metaflow, tfx, retries, idempotency, caching, backfill, series]
description: "What it takes to turn a training script into a graph of steps that a system can run, skip, retry and resume. The Airflow, Kubeflow Pipelines and Metaflow documentation, the TFX paper, the Google Cloud MLOps guide and the technical-debt paper are read for how they define steps, reuse, failure and time; then six synthetic experiments on an 18-task pipeline measure what parallelism buys, which tasks a cache skips and how a cache key goes stale, how retries and resume change the odds and the cost of a run, how a retry duplicates rows unless the step is idempotent, what a backfill returns when a step reads the latest data, and how the same pipeline behaves in Metaflow. Eleventh of 24 articles; third of Part III."
---

**Where this sits:** Part III of VI - Experiments, Training and Evaluation. This is article 11 of 24 in *MLOps, Explained*, and the third of Part III. Article 9 asked what it takes to repeat one run and article 10 what a record of many runs holds. This article asks what it takes for a system, not a person at a terminal, to produce those runs: which steps exist, in what order they run, which of them a rerun can skip, and what happens when one fails. Article 12, on evaluation before deployment, follows.

![The six parts of the series as a row of boxes, with Part III, Experiments, Training and Evaluation, highlighted, above a strip of twenty-four numbered cells with cells 9 to 12 lightly highlighted and cell 11 in darker yellow.]({{ '/assets/pic/mlops-explained-post-11-stage.png' | relative_url }})
_The series in six parts and twenty-four articles. Part III, highlighted, covers articles 9 to 12; this is article 11. The grouping is this series' own._

A training script is a sequence: load the data, check it, build features, fit several models, evaluate them, pick one, test it once, write it out. Run by hand, the sequence lives in the head of the person who runs it. Run by a system, it has to be written down as a graph: named steps, the outputs each one produces, and the inputs each one needs. An orchestrator is the program that reads that graph and decides what to start now, what must wait, what to skip because the answer already exists, and what to do when a step fails. Those decisions are where a pipeline earns its keep or loses a day, and each has a mechanism, a failure mode and a price. This article reads how four widely used systems describe them (Apache Airflow, Kubeflow Pipelines, Metaflow and TFX), then builds a small runner and an 18-task pipeline to measure the mechanisms one at a time.

## The setting and its conditions

- **Scope.** The same predictive system as articles 1 to 10: orders are scored for return risk and flagged for an extra check. This article covers the pipeline that trains and tests the models: the dependency graph, task caching, retries, resume, idempotency and backfill. Reproducing a single run is article 9, the record of many runs article 10, the design of the evaluation article 12, and deployment and serving are Part IV; they are mentioned and not covered. Scheduler internals, distributed executors, containers, secrets, access control and the hosted user interfaces are described from the documentation where at all, and not exercised.
- **Sources read.** The [Airflow documentation](https://airflow.apache.org/docs/apache-airflow/stable/) as served on 22 December 2026 (version 3.4.1): the pages on [Dags](https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/dags.html), [Tasks](https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/tasks.html), [Dag Runs](https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/dag-run.html) and [Best Practices](https://airflow.apache.org/docs/apache-airflow/stable/best-practices.html), the last read for the section "Creating a task". The Kubeflow Pipelines page on [caching](https://www.kubeflow.org/docs/components/pipelines/user-guides/core-functions/caching/). The Metaflow pages [Dealing with Failures](https://docs.metaflow.org/scaling/failures) and [Debugging Flows](https://docs.metaflow.org/metaflow/debugging), the latter for the `resume` command. [Baylor et al., "TFX: A TensorFlow-Based Production-Scale Machine Learning Platform" (KDD 2017)](https://www.kdd.org/kdd2017/papers/view/tfx-a-tensorflow-based-production-scale-machine-learning-platform), read in the authors' PDF: the abstract, the platform overview, the section on warm-starting and the case study. [Sculley et al., "Hidden Technical Debt in Machine Learning Systems" (NeurIPS 2015)](https://papers.nips.cc/paper/2015/hash/86df7dcfd896fcaf2674f757a2463eba-Abstract.html): the passage on glue code and pipeline jungles. Google Cloud's guide [MLOps: Continuous delivery and automation pipelines in machine learning](https://cloud.google.com/architecture/mlops-continuous-delivery-and-automation-pipelines-in-machine-learning): the descriptions of levels 0 and 1.
- **Kinds of source.** The Airflow, Kubeflow, Metaflow and Google Cloud pages are vendor or project documentation: they state intended behaviour and recommendations, and none reports a measurement. The TFX paper is the Google team's account of its own platform and of one deployment, with no outside replication. The technical-debt paper is a position paper. A sentence from any of them is reported here as what the source says. A statement of what a tool did is reported only where an experiment below observed it, on one version of the tool. The Kubeflow page was the only Kubeflow page read; how its cache key is built, how long entries live and what its retry settings are were not read and are not described.
- **Own calculations.** Six experiments on synthetic data on one machine (32 cores, no GPU) with local files only: no cluster, no server, no container, no network. A pipeline runner of 186 lines written for this article (called `miniflow` below) runs an 18-task pipeline in a process pool; Metaflow 2.19.41 runs the same computation as a flow. Python 3.14.7, NumPy 2.5.5, scikit-learn 1.10.0. The 13 tests for the runner and its steps pass. Experiment 3A is a Monte Carlo simulation and is labelled as one wherever it appears; every other number is from an executed run. The experiment code, the logs and the stores stay in the author's workspace.
- **Data.** The invented shop of articles 5 to 10: 8 features, a return rate of about 22 percent, a flag costing 3 and a caught return worth 10, so that a flag pays when the predicted risk exceeds 30 percent. Models are fitted on days 30 to 62 (76,789 orders), compared on days 62 to 76 (33,599 orders, the validation set) and scored once on days 90 to 120 (71,528 orders, the test set). The score is the net value per 1000 orders of flagging at that threshold. The data are simulated; no number here says anything about real returns, real models or real teams, and the durations are those of one laptop-class machine.

## What the sources say

**The problem before the tools.** The technical-debt paper names the thing a pipeline replaces. The paper calls "pipeline jungles" "a special case of glue code" that often appears in data preparation: "Without care, the resulting system for preparing data in an ML-friendly format may become a jungle of scrapes, joins, and sampling steps, often with intermediate files output." Managing such pipelines, "detecting errors and recovering from failures are all difficult and costly". The TFX paper opens from the same observation about the orchestration of the whole path from data to serving: it "is often done ad hoc using glue code and custom scripts developed by individual teams for specific use cases, leading to duplicated effort and fragile systems with high technical debt". Google Cloud's guide frames the change as a maturity step. Level 0 is a process that is "entirely manual"; level 1 is defined by its goal, "to perform continuous training of the model by automating the ML pipeline", for which "you need to introduce automated data and model validation steps to the pipeline, as well as pipeline triggers and metadata management". Among the characteristics it lists is that the pipeline used in the experiment environment is used in pre-production and production ("experimental-operational symmetry"). The three agree on a requirement and none measures it: they do not report how many pipelines fail, how often, or what the automation saved.

**Airflow: runs, data intervals, catchup.** In Airflow a pipeline is a Dag, a graph of tasks, and every execution of it is a Dag Run. Each run has a data interval, "which identifies the period of data the tasks should operate on". The Dags page gives the example that motivates the design: a Dag that processes a daily set of experimental data has been rewritten, and the owner wants it applied to the previous three months. "Airflow can *backfill* the Dag and run copies of it for every day in those previous 3 months, all at once", and each run looks only at its own interval. The Dag Runs page separates this from catchup. "By default, missed scheduled run times between start_date and 'now' are not backfilled when a Dag is activated (Airflow config `scheduler.catchup_by_default=False`)"; with `catchup=True` "the scheduler will kick off a Dag Run for any scheduled run time that has not been run since the last run (or has been cleared)". The page adds a condition on the code: "If your Dag is not written to handle its catchup (i.e., not limited to the interval, but instead to Now for instance.), then you will want to turn catchup off". On failure, the Tasks page describes clearing a task as running it again "as a new try, with its retries reset", and its sensor example shows that failures have kinds: a sensor that times out on one poke "can retry up to 2 times as defined by `retries`", while when the sensor's overall timeout is reached, "it will not retry when this error is raised".

**Airflow: tasks as transactions.** The Best Practices page states the rule that makes retries and backfills safe. "You should treat tasks in Airflow equivalent to transactions in a database. This implies that you should never produce incomplete results from your tasks." Because "Airflow can retry a task if it fails", "the tasks should produce the same outcome on every re-run", and the page lists ways to break that: an `INSERT` on re-run "might lead to duplicate rows in your database. Replace it with UPSERT"; reading the latest data ("Never read the latest available data in a task. Someone may update the input data between re-runs") instead of a specific partition; and calling `now()` in a task, which "leads to different outcomes on each run".

**Kubeflow Pipelines: reuse by inputs.** The caching page says that KFP "will reuse the component's outputs if the component is executed again with the same inputs and parameters (and the output is still available)". Caching "is enabled by default for all components" and is turned off per task with `set_caching_options(False)`. The page does not say what else enters the key (the component's code or container image, for instance), so what counts as "the same" is a property to look up and test before relying on it, which Experiment 2 does for the runner built here.

**Metaflow: retry and resume.** The failures page begins "Failures are a natural, expected part of data science workflows" and names three sources: misbehaving code, unanticipated issues with data and platform issues. A step is retried with the `@retry` decorator; "by default, `retry` retries the step three times". Retries have limits: "retries only help with transient errors, like sporadic platform issues. If the input data or your code is broken, retrying will not help anything", and "not all steps can be retried safely". The page's example is a step that posts a withdrawal to a bank: run with `--with retry`, "you may end up withdrawing up to $4000 instead of the intended $1000", so the step is marked `@retry(times=0)`. A step that "only reads and writes Metaflow artifacts and/or performs only read-only operations with external systems (e.g. performs only `SELECT` queries, no `INSERT`s etc.)" is called idempotent. The debugging page describes `resume`: "in contrast to `run` resuming reuses results of every successful step instead of actually running them", and it states the rule that decides reuse: "Resuming uses the flow and step names to decide what results can be reused. This means that the results of previously successful steps will get reused even if you change their step code."

**TFX: pipelines that never stop.** The paper observes: "Most machine learning pipelines are set up as workflows or dependency graphs (e.g. [14, 20]) that execute specific operations or jobs in a defined sequence. If a team needs to train over new data, the same workflow or graph is executed again. However, many real-world use-cases require continuous training." TFX supports continuation strategies built from two options: data visitation (static, or over a rolling range of directories) and warm-starting, which "initializes a subset of model parameters from a previous state". The warm-starting section describes it as a way to keep a model fresh without paying for a full training run when the datasets are of the order of 100 billion data points; that claim is the authors' and is not tested here. The case study reports, as the authors' own result from one deployment, "reduced custom code, faster experiment cycles, and a 2% increase in app installs resulting from improved data and model analysis"; the 2 percent is credited in the body of the paper to an A/B-tested change that removed a training-serving skew in some features, which is a statement about skew (articles 6 and 8) and not about orchestration.

**Side by side, as documented.**

| | Airflow | Kubeflow Pipelines | Metaflow | TFX |
|---|---|---|---|---|
| Unit | task in a Dag; Dag Run per execution | component task in a pipeline | step in a flow; task per execution | component in a pipeline |
| Reuse of earlier work | clearing and re-running tasks | cache by inputs and parameters, on by default | `resume` clones successful steps, matched by flow and step name | continuous training with warm-starting |
| Retry | `retries` per task; kinds of failure differ | not covered on the page read | `@retry`, three retries by default; `times=0` to forbid | not covered in the parts read |
| Time and data | data interval, schedule, catchup, backfill | not covered on the page read | not covered on the pages read | rolling data visitation |
| Stated rule for safe reruns | tasks as transactions; UPSERT; partitions; no `now()` | not covered on the page read | idempotent if only reads or artifact writes | not covered in the parts read |

The table is the documentation's account of each system and ranks none of them. Cells marked as not covered mean that the pages read did not address the topic, which is not the same as the tool lacking it. What the rows share is a small set of questions every pipeline has to answer: what counts as the same inputs, what a failed step costs, and what a second run does to the outside world. The experiments below measure the answers on one system.

## A small system to run the comparison on

The pipeline has 18 tasks in a diamond shape. `load` reads the shop's file, `validate` checks shapes, ranges and the return rate, and `features` standardises with the statistics of the fitting days. Six candidate models then train in parallel (two logistic regressions, two random forests, two small neural networks), each followed by an `eval` task on the validation days. `select` picks the candidate with the best validation net value, `test` scores it once on the test days, and `package` writes the report.

![A directed graph of the 18 tasks. load, validate and features in a row on the left, six parallel train and eval pairs in the middle (lr_C1, lr_C0.01, rf_leaf25, rf_leaf50, mlp_w16, mlp_w32) with the median seconds each took, then select, test and package on the right. The path through rf_leaf25 is drawn in red.]({{ '/assets/pic/mlops-explained-post-11-graph.png' | relative_url }})
_The 18 tasks and the median seconds each took on one machine. The random forest with leaf size 25 takes 5.8 s and puts the critical path at 6.1 s of the 17.3 s of total work. The test task also reads the six trained models; those edges are omitted._

`miniflow` has four parts. A `Task` is a named function with declared dependencies, parameters, a retry count and an optional list of code files. A content-addressed store keeps each task's output under the SHA-256 of its serialised bytes. A cache key for each task is a hash of the task's name, the source of its function, the bytes of any declared code files, its parameters and the digests of its inputs:

```python
def cache_key(task, in_digests):
    spec = dict(name=task.name, src=source_digest(task), params=task.params, inputs=list(in_digests))
    return sha256_bytes(json.dumps(spec, sort_keys=True, default=str).encode())
```

A scheduler loop submits every task whose dependencies are done to a pool of worker processes, skips a task whose key is in the store, resubmits a failed task up to its retry count if the error is of a retryable kind, and marks the descendants of a task that finally failed as `upstream_failed`. Every step is a pure function of its inputs and parameters: none reads a clock, a global or a "latest" file. The 13 tests check the layering of the graph and the detection of cycles and unknown dependencies, that a second run is entirely cached with an identical output, that a changed parameter reruns exactly that task and its descendants, that a declared code file changes the key, that transient failures are retried to success while a permanent error is not retried, that exhausted retries skip only descendants, that a failed run followed by a fixed run reuses the finished work, that the pipeline matches a direct computation and is repeatable, that the validation step rejects bad data, and that the ledger of Experiment 4 duplicates rows on an `INSERT` retry and not on an `UPSERT`.

## Experiment 1: what parallelism buys

The pipeline was run cold (empty store, cache off) with 1, 2, 4 and 8 worker processes, three times each, taking the median wall-clock time.

![Two panels. Left: bars of cold-run wall-clock time for 1, 2, 4 and 8 workers, 15.6, 8.8, 7.2 and 7.5 seconds, with a dashed line at the 6.1 second critical path. Right: horizontal bars of tasks executed in eight consecutive runs against one store, with the wall time of each.]({{ '/assets/pic/mlops-explained-post-11-cache.png' | relative_url }})
_Left, Experiment 1: cold runs against the number of workers (median of 3). Right, Experiment 2: eight runs, with the number of tasks that ran (green; red for the run with a failed task) and the wall time; the last two runs use a fresh store. Synthetic data, 32-core machine._

| Workers | Wall-clock, median of 3 | Speedup |
|---|---|---|
| 1 | 15.6 s | 1.0x |
| 2 | 8.8 s | 1.8x |
| 4 | 7.2 s | 2.2x |
| 8 | 7.5 s | 2.1x |

The tasks total 17.3 s of work, almost all of it in six training tasks, and the longest chain through the graph (`load`, `validate`, `features`, the random forest with leaf size 25, its evaluation, `select`, `test`, `package`) takes 6.1 s. Two workers recover most of what the graph allows, four reach 7.2 s, and eight add nothing: no schedule can finish before the longest chain does, and the longest chain is one 5.8 s training task. The gap between 7.2 s and 6.1 s is process start-up and the reading and writing of intermediate results through the store; it was not separated further. The result is the usual one for a dependency graph and is useful before buying hardware: the width of the graph bounds the benefit of more workers, and the shortest wall time is set by the slowest node on the critical path, so the first place to look for a faster pipeline is that one task.

## Experiment 2: what a cache skips, and when it is wrong

Eight runs with 8 workers, each changing one thing and recording which tasks ran. The first six shared one store; the last two used a second, fresh store, so that the failed run and its repair could be isolated.

| Run | Tasks run / cached | Wall-clock |
|---|---|---|
| Cold start | 18 / 0 | 7.6 s |
| Nothing changed | 0 / 18 | 0.0 s |
| Random-forest leaf size 50 changed to 40 | 4 / 14 | 6.0 s |
| Training seed 0 changed to 1 | 12 / 6 | 7.2 s |
| Source of the `features` step edited | 16 / 2 | 7.3 s |
| Cache switched off | 18 / 0 | 7.4 s |
| `package` made to fail | 17 run, 1 failed / 0 | 7.5 s |
| Rerun after the repair | 1 / 17 | 0.13 s |

Four things are visible. A changed parameter reruns the task, its evaluation and what depends on them (`train`, `eval`, `select`, `test`: four tasks), and the other fourteen are read from the store; the run is still 6.0 s because the retrained forest is on the critical path. Editing the source of `features` reruns 16 of 18 tasks, everything below it, because every downstream key contains the digest of the changed output. The seed change reran 12 of the 15 tasks downstream of the training tasks: the logistic regression ignores the seed, retraining it produced a byte-identical model, so its evaluation found its input digest unchanged and was a cache hit. Keys built from the digests of outputs stop the spread of a change where the output does not change. The `package` task was also a cache hit in the parameter and seed runs, because the `test` task reran and produced the same report. And the failed run cost almost nothing to repair: the late failure left 17 finished results in the store, and the rerun after the fix executed one task in 0.13 s.

A cache is a claim that nothing relevant changed, and it is right only as far as the key covers what the task reads. Experiment 2b tests the limit. The evaluation tasks read the cost of a flag from a constants file (`econ.py`) when they are imported, which the key does not see unless the file is declared as code of those tasks. The cost of a flag was changed from 3 to 4, which moves the 30 percent threshold to 40 percent, in two otherwise identical setups.

| Setup | Tasks run | Selected model, test value per 1000 orders |
|---|---|---|
| Constants file not declared; cost 3, cold | 18 | `lr_C1`, 417.2 |
| Same store, cost changed to 4 | 0 (all cache hits) | `lr_C1`, 417.2 |
| Same cost 4, cache off (ground truth) | 18 | `mlp_w32`, 224.4 |
| Constants file declared; cost changed to 4 | 9 | `mlp_w32`, 224.4 |

![Two panels. Left: bars of the number of rows in a table after one retry: 1400, 1000, 2000 and 1000 for four cases, with a dashed line at 1000. Right: bars of the reported test value per 1000 orders: 417.2 before a cost change, 417.2 with a stale cache, 224.4 recomputed from scratch and 224.4 with the constants file declared.]({{ '/assets/pic/mlops-explained-post-11-sideeffects.png' | relative_url }})
_Left, Experiment 4: rows in the table after one retry of a step that writes 1000 rows. Right, Experiment 2b: the reported test value when the cost of a flag changes from 3 to 4. Synthetic data._

The undeclared run took zero seconds, returned the old winner and the old score as the answer to a question that had changed, and carried no warning, because nothing about the cache lookup was wrong: the inputs, the parameters and the source of every function were identical. Under the new cost the correct answer was a different model with a score 1.9 times lower. The declared setup recomputed nine tasks (the six evaluations that read the constant and the three that depend on them) and matched the from-scratch result. Declaring is a decision a person must make, so a cache is safe in proportion to how much of what a task reads is passed to it as an argument. Three more gaps remain in this runner and were not exercised: the `load` task's key contains the file's path and not its contents, so a data file edited in place would also be served from the cache; the key covers the source of the task's own function and declared files and not the other functions it calls, so a change inside a helper is not seen; and library versions are not in the key.

## Experiment 3: retries, resume and the cost of failure

A pipeline of 18 tasks multiplies small failure rates. If each task attempt fails independently with probability *p*, the chance that all 18 succeed on one invocation is (1 - *p*)^18: 83.5 percent at *p* = 0.01, 69.5 percent at 0.02, 39.7 percent at 0.05 and 5.4 percent at 0.15. With two retries per task the chance that a task finally fails is *p*^3 and the chance that the pipeline succeeds is (1 - *p*^3)^18: 98.2 percent at 0.10 and 94.1 percent at 0.15.

**3A: simulation.** The analytic rates assume nothing about cost. A Monte Carlo simulation of the 18-task graph (a simulation, not a run) with the measured task durations compares three policies, with 20,000 simulated runs for each cell: a monolithic script that restarts from the beginning at the first failure; the pipeline with its cache, restarted until it completes ("resume"); and the same with two retries per task. A failed attempt is charged the task's full duration, which is the case where the failure arrives at the end of the work. The clean cost is 17.3 task-seconds.

| Failure probability per attempt | One script, restart from scratch: invocations, task-seconds | Pipeline, resume: invocations, task-seconds | Pipeline, resume, 2 retries: invocations, task-seconds | First-run success, no retries / 2 retries |
|---|---|---|---|---|
| 0.02 | 1.44, 21.7 | 1.35, 17.6 | 1.00, 17.6 | 69% / 99.98% |
| 0.05 | 2.50, 30.6 | 1.82, 18.2 | 1.00, 18.2 | 40% / 99.7% |
| 0.10 | 6.62, 56.8 | 2.55, 19.1 | 1.02, 19.1 | 15% / 98.3% |
| 0.15 | 18.78, 111.7 | 3.33, 20.3 | 1.06, 20.4 | 5% / 94.4% |

![Two panels. Left: probability that the whole pipeline succeeds in one run against the per-attempt failure probability of a task, with analytic curves for no retries and for two retries, simulated points on both curves, and real-run points with intervals at 0.15. Right: expected task-seconds until completion against the failure probability, on a log axis, for restarting a script, resume, and resume with two retries.]({{ '/assets/pic/mlops-explained-post-11-retries.png' | relative_url }})
_Left: first-run success probability, analytic curves, the simulation and 30 real runs at 0.15 (95 percent intervals). Right: simulated expected compute until the pipeline completes. The resume and resume-plus-retry lines nearly coincide._

The simulated rates match the analytic ones (for example 15.1 against 15.0 percent at 0.10). The compute columns carry the point. Restarting a script from the top costs 111.7 task-seconds at *p* = 0.15, 6.5 times the clean 17.3, and 18.8 invocations on average; a pipeline that keeps finished work costs 20.3, 18 percent over clean. Retries inside the run change the cost little (20.4 against 20.3: the retried work is the same work that a resume would redo) and change the number of times someone or something has to start the pipeline again from 3.3 to 1.06.

**3B and 3C: real runs.** The same failures were injected into real runs of the pipeline: each task attempt fails with probability 0.15 after doing its work, decided by a seeded draw. With no retries, 3 of 30 runs completed (10 percent; the analytic rate is 5.4 percent); with two retries per task, 27 of 30 did (90 percent against 94.1 percent). The differences are inside what 30 runs allow (a 95 percent interval of about plus or minus 11 points on each). The runs with retries made 20.1 task attempts on average for their 18 tasks. In ten loops of "run, and if it fails, run again with the cache kept", the pipeline completed after 2 to 4 invocations (mean 2.6, against 3.3 in the simulation) and 19 to 22 task attempts (mean 20.2). Ten loops is a small sample.

**3D: a retry policy that does not discriminate.** The Metaflow page says that retrying a broken program helps nothing. A deterministic bug was injected into the random-forest training task, raising an error after the task's own work (about 6 s), and the pipeline was run with three retries under two policies.

| Policy | Attempts of the failing task | Seconds of work wasted | Outcome |
|---|---|---|---|
| Retry any exception, 3 retries | 4 | 22.4 | task failed, `package` not run |
| Retry transient errors only, 3 retries | 1 | 6.4 | task failed, `package` not run |

Both policies fail the run, as they must. The blanket policy spent 3.5 times the work learning that. That is cheap here and expensive for a training step that takes eight hours, which is where the distinction between a transient error (a lost worker, a network blip) and a deterministic one (bad data, bad code) matters. It also requires the pipeline to classify its errors, which is a design task and not a setting.

## Experiment 4: a retry runs the step again

The step in this experiment writes the 1000 flagged orders of a run to a table in SQLite, the shape of a step that publishes its result. It was failed once and retried, in four ways. Each row of the table reports the table after the retry succeeded.

| Case | What failed | Rows in the table (1000 expected) |
|---|---|---|
| A. `INSERT`, autocommit | connection lost after 400 rows | 1400 |
| B. `INSERT`, one transaction | connection lost after 400 rows | 1000 |
| C. `INSERT`, one transaction | failure after the commit succeeded | 2000 |
| D. upsert on (run id, order id) | failure after the commit succeeded | 1000 |

In case A the first attempt's 400 rows were already there when the second attempt wrote 1000. A transaction (B) removes that partial state: the failed attempt was rolled back, and the retry wrote once. Case C is the one a transaction does not fix. The work was done and committed, the failure arrived afterwards (a lost acknowledgement, a worker killed after the commit), and the orchestrator, which only knows that the task did not report success, ran it again: 2000 rows. Only case D, a write that is keyed on the identity of the run and the order, gives the same table however many times the step runs. All four cases passed through the same retry mechanism; the step decided the outcome. Airflow's recommendations (transactions, `UPSERT`, no `INSERT` on re-run) and Metaflow's example ($4000 for $1000) describe these cases.

## Experiment 5: a backfill reads what the task is told to read

An Airflow backfill runs the same Dag for many past intervals, each of which is supposed to see only its own interval. The experiment is a toy of that idea. Fourteen consecutive slices of the test split stand in for 14 days, and a task computes the return rate of one day. In one version the task reads the partition it is given as a parameter. In the other it reads the partition that a pointer file names as the newest, which is what "read the latest data" amounts to. Each version was run as a 14-task backfill twice, with the newest partition set to day 13 for the first run and to day 12 for the second.

| Task reads | Distinct values across the 14 tasks | Same 14 values in both runs |
|---|---|---|
| its own partition | 14 (0.2106 to 0.2355) | yes |
| the newest partition | 1 (0.2239 in the first run, 0.2222 in the second) | no |

Fourteen days of backfill with the second version produced one number fourteen times, and a rerun at another moment produced a different number. This is the failure that the Airflow pages name when they say never to read the latest data in a task, to use `data_interval_start` as a partition and to avoid `now()`: a pipeline written that way is correct only for the moment it first runs, and a backfill, a catchup or a rerun on another day gives different answers without any error. It also explains the page's remark that a Dag "not limited to the interval" should have catchup turned off. What this toy does not show is the scheduler's work of creating the runs, which was not exercised.

## Experiment 6: the same pipeline in Metaflow

The same computation was written as a Metaflow flow (`start` loads, validates and builds features; a `foreach` trains and evaluates the six candidates, each in its own task; `join`, `test` and `end` finish) with Metaflow 2.19.41 on the local datastore. It has 10 tasks and not 18, since the training and evaluation of a candidate are one task. The runs below are not a comparison of speed with `miniflow`; the two have different graphs.

| Run | Result |
|---|---|
| Cold run, three times | 11.0 s, 10.0 s, 10.2 s; report `lr_C1`, 417.165 each time |
| Empty ten-step flow, three times | 2.13 s, 2.07 s, 2.06 s (the fixed cost of the local runner) |
| `@retry(times=2)` on `train`, the third candidate (the 25-leaf random forest) made to fail on its first two attempts | completed in 11.2 s, two retries logged, same report |
| Last step made to fail, then `resume` | 9 tasks cloned from the failed run, `end` rerun; 0.6 s; same report |

Retry behaved as documented, and `resume` skipped all nine finished tasks, which took 0.6 s against 10 to 11 s for a full run. The last experiment tests the documented caveat. After the failed run the flow's file was replaced with a copy in which the regularisation of the first logistic regression was changed from 1.0 to 0.0002 (same flow name, same step names), and `resume` was run from the new file.

| Run of the changed code | Winner, test value per 1000 orders |
|---|---|
| `resume` from the failed run of the old code | `lr_C1`, 417.165 (nine tasks cloned) |
| a fresh run | `lr_C0.01`, 417.962 |

`resume` cloned the old results and the flow reported the old model under the old name, although the code on disk says it should be different. This is what the debugging page says about step names deciding reuse, observed once. The edit here was to a constant the `train` step reads, not to the step body, and the page's rule is the same for both. It is the intended behaviour of a command meant for iterating on a failed step, and it is a different promise from a cache keyed on inputs, as in Experiment 2: `resume` answers "what did the run that failed already do", a content-keyed cache answers "has this computation been done before", and the second needs the key to be right.

## What the sources and the experiments show

- Every source describes a pipeline as a graph of named steps with outputs, run by a system that decides order, reuse and recovery; the technical-debt and TFX papers present this as the replacement for glue code and ad hoc scripts, and none of the sources measures the replacement.
- Parallelism is bounded by the critical path. Four workers took the 18-task pipeline from 15.6 s to 7.2 s, and eight made it 7.5 s, because the longest chain (one 5.8 s training task) sets the shortest wall time.
- A content-keyed cache skips exactly what the key says is unchanged. A parameter change reran 4 of 18 tasks, a seed change 12, an edited feature step 16, and an unchanged run 0. Keying on output digests stopped a change where the output did not change. A constants file that was not declared gave a stale answer in zero seconds: 417.2 where recomputation gave 224.4 and a different winner.
- Failures multiply with the number of tasks. At 1 percent per task, 18 tasks fail a run one time in six; at 15 percent, nearly always. In simulation, keeping finished work cut the expected compute at 15 percent from 111.7 to 20.3 task-seconds, and retries inside the run cut the restarts from 3.3 to 1.06 without adding compute. Retrying everything wasted 3.5 times the work on a deterministic bug.
- A retry is safe to the extent that the step is idempotent, and no setting of the orchestrator provides that. One retry of a step that appends rows gave 1400 rows in autocommit and 2000 after a commit; a keyed upsert gave 1000.
- A step that reads the latest data returns one number for 14 days of backfill and a different one on a rerun; a step that reads its partition returns 14 stable values.
- Metaflow's `resume` cloned 9 of 9 finished tasks and, as documented, reused the result of a step whose code had been changed.

## Limits of this summary

The Airflow, Kubeflow Pipelines and Metaflow documentation was read as served on one date, and only the pages named in the list of sources; the Kubeflow cache key, its retry settings, Airflow's scheduler, executors and sensors beyond the quoted example, Metaflow's remote execution and scheduling, and the whole of the TFX orchestration layer were not read or exercised. The TFX paper's own results are the authors' account of one deployment. The experiments use one invented shop, one 18-task graph with six training tasks, one 32-core machine and local files; wall-clock times are medians of three runs and carry no interval. `miniflow` is a teaching runner and not a recommended tool: its key does not cover data contents, helper functions or library versions, and its retry classification is a type check. The simulation of Experiment 3A assumes independent failures with a fixed probability, charges a failed attempt its full duration and ignores scheduling overhead; the real runs of 3B and 3C are 30 and 10 samples of one failure model, and a pipeline in which failures cluster (a service outage, a full disk) behaves differently. The deterministic bug of 3D was injected into one task. The ledger experiment used one local SQLite file and no concurrent writers. The backfill demonstration uses slices of one test split as days and does not run a scheduler, a catchup or a clock. The Metaflow runs used the local datastore, one version and one flow, with the resume caveat observed once and with an edit to a constant. Nothing here ranks Airflow, Kubeflow Pipelines, Metaflow or TFX, or says which a team should choose, and the cost of operating an orchestrator as a service was not measured.

## Where this leads

A pipeline is a record of what has to happen written in a form a machine can execute, and the experiments show that the interesting questions are about what a rerun does: what it skips, what it repeats and what it leaves behind. A cache is as good as its key, a retry as good as the step's idempotency, and a backfill as good as the step's discipline about time; the orchestrator supplies the loop. Article 12 turns to what the pipeline's last steps should be checking before anything ships: how the data are split, what the model is compared against, how large the difference has to be to count, and why an offline number and an online one disagree.
