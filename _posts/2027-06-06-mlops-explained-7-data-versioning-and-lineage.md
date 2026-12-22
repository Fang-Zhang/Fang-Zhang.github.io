---
title: "MLOps, Explained (7/24): Data Versioning and Lineage"
date: 2027-06-06 05:55:00 +1200
categories: [Tech, AI/ML]
tags: [mlops, machine-learning, data-versioning, lineage, provenance, reproducibility, content-addressing, series]
description: "How a team says which data a model was built from, and what a version identifier and a lineage graph can and cannot answer. The Delta Lake paper, the DVC and OpenLineage documentation, the W3C PROV model, a survey of data lifecycle challenges and a provenance paper are read for time travel, content hashes, jobs and datasets; four synthetic experiments then count what an identifier detects (byte-level changes that move no decision, a one-row edit that moves two of 50,000), when a recorded run reproduces (only with every input recorded), what a lineage query returns (13 of 47 models), and what storage costs (3.3 percent of full copies, or 100 percent after a re-export that reorders rows). Seventh of 24 articles; third of Part II."
---

**Where this sits:** Part II of VI - Data and Features. This is article 7 of 24 in *MLOps, Explained*, and the third of Part II. Article 5 followed the data from source to training set and to prediction, and article 6 asked how a team learns that what arrived is wrong. This article asks the question that comes after a fault is found, or after a model misbehaves: which data, exactly, was this model built from, and what else did that data touch? Article 8, *Feature Stores and Training-Serving Skew*, takes up the features that sit between the data and the model.

![The six parts of the series as a row of boxes, with Part II, Data and Features, highlighted, above a strip of twenty-four numbered cells with cells 5 to 8 lightly highlighted and cell 7 in darker yellow.]({{ '/assets/pic/mlops-explained-post-7-stage.png' | relative_url }})
_The series in six parts and twenty-four articles. Part II, highlighted, covers articles 5 to 8; this is article 7. The grouping is this series' own._

A trained model is a function of its data, its code and its parameters, and of a few things nobody wrote down. Two questions follow, and they look alike. The first is backward: given this model, what produced it? The second is forward: given this piece of data, which models and predictions depend on it? Versioning is the answer to the first and lineage the answer to the second, and both depend on what was recorded at the time, because the record cannot be rebuilt afterwards from the current state of the files. This article reads what the main sources say about identifying data and tracing it, then builds the smallest version of both ideas on a synthetic shop, so that every claim about what an identifier or a graph can answer is paired with a count from code that can be rerun.

## The setting and its conditions

- **Scope.** The same predictive system as articles 1 to 6: orders are scored for return risk and flagged for an extra check. This article looks at the identity of datasets and models, and at the record of which job read what. Validation is article 6; features and their consistency between training and serving are article 8; experiment tracking and model registries are Part III and Part IV, and appear here only as places where the identifiers of this article are used. Retention rules and legal deletion are discussed from the sources and not simulated.
- **Sources read.** [Armbrust et al., "Delta Lake: High-Performance ACID Table Storage over Cloud Object Stores" (PVLDB 2020)](https://www.vldb.org/pvldb/vol13/p3411-armbrust.pdf), read in full text from the PDF for the log and checkpoint format, the section on time travel and rollbacks (4.1), audit logging (4.6) and compliance and reproducibility (5.3); the performance experiments were not read. [DVC documentation, ".dvc Files"](https://doc.dvc.org/user-guide/project-structure/dvc-files) and the ["Get Started" page on data versioning](https://doc.dvc.org/start), as served on 22 December 2026. [OpenLineage, object model](https://openlineage.io/docs/spec/object-model) (the page as served on the same date): the sections on jobs, runs, datasets and facets. [W3C, "PROV-Overview" (abstract)](https://www.w3.org/TR/prov-overview/) and [the PROV-DM Recommendation of 30 April 2013](https://www.w3.org/TR/2013/REC-prov-dm-20130430/): the overview and the definitions of entity, activity, generation and usage; the remaining components were not read. [Polyzotis, Roy, Whang and Zinkevich, "Data Lifecycle Challenges in Production Machine Learning: A Survey" (SIGMOD Record, June 2018)](https://sigmodrecord.org/publications/sigmodRecord/1806/pdfs/04_Surveys_Polyzotis.pdf): the passage on tracking data through the lifecycle. [Buneman et al., "Why and Where: A Characterization of Data Provenance" (ICDT 2001)](https://link.springer.com/chapter/10.1007/3-540-44503-X_20): the abstract only, since the chapter is paywalled.
- **Kinds of source.** The Delta Lake paper describes a system its authors built at Databricks, with deployment accounts that are the authors' own. The DVC pages and the OpenLineage page are project documentation: they say what the software records and how, and do not evaluate it. PROV-DM is a W3C Recommendation, a vocabulary with definitions and no measurements. The Polyzotis survey is a review by Google authors of challenges and tools, with no experiments of its own in the passage read. The Buneman paper is theory about provenance for database queries, and only its abstract was read. None of the sources reports how often a recorded version fails to reproduce a result, or how often a lineage graph is incomplete.
- **Own calculations.** The experiments were written and run for this article. Orders, features, faults and prices are synthetic and invented. The store, the manifests and the lineage graph are a few dozen lines that implement the ideas the sources describe. They are not DVC, Delta Lake, lakeFS or OpenLineage, and their numbers say how large an effect can be in one invented setting, not how large it is in any real system.

## What the sources say

**Why versions are needed at all.** The Delta Lake paper names the two reasons in one passage. In a traditional data lake "it is hard to undo updates that added objects into a table", and "some workloads, such as machine learning training, require faithfully reproducing an old version of the data (e.g., to compare a new and old training algorithm on the same data)". The mechanism is the one that makes the rest of this article possible: "Because Delta Lake's data objects and log are immutable, Delta Lake makes it straightforward to query a past snapshot of the data, as in typical MVCC implementations. A client simply needs to read the table state based on an older log record ID." A version, in this design, is a position in a log of changes over files that are never modified. The paper adds two practical details. Time travel needs a "per-table data retention interval", and removed objects are physically deleted lazily, "after a user-specified retention time threshold". It also describes how the version enters the record of a model: "we use this API in the MLflow open source project [51] to automatically record the table versions read during an ML training workload".

**Two ways to name a version.** The Delta log names a version by a position, a commit number. DVC names it by content. A `.dvc` file is a "data placeholder that can be versioned with Git", and its `outs` entry holds a hash (the example in the documentation is an `md5` entry) and a path; the field description says that only md5 is currently supported as the hash algorithm. The Get Started page describes the other half: `dvc add` "moved the data to the project's cache and linked it back to the workspace", and "the hash value of the data.xml file we just added (22a1a29...) determines the cache path". The two schemes answer different questions. A position says when, in a sequence somebody keeps in order. A content hash says what, and needs no sequence: two files with the same hash are the same bytes wherever they came from. The cost of the second scheme is that "the same bytes" is a statement about bytes. Experiment 1 measures how much that matters.

**The record of a run.** The OpenLineage page describes the record in terms of three objects. A job is "a process that consumes or produces Datasets", a run is "an instance of a Job that represents one of its occurrences in time", and a dataset is "an abstract representation of data". The page says that "OpenLineage cares how Datasets come into being, not just that relationships exist between them", and that "a lineage graph can be created by weaving together observations of many Jobs across multiple platforms". Detail is added through facets: a dataset can carry a `version` facet that "captures the dataset version when versioning is defined by the data store (e.g. Iceberg snapshot ID)", and a job can carry `sourceCodeLocation`, "the source code location and version (e.g., the git SHA) of the job". PROV-DM generalises the same structure under other names: an entity is "a physical, digital, conceptual, or other kind of thing with some fixed aspects", an activity "occurs over a period of time and acts upon or with entities", generation is "the completion of production of a new entity by an activity", and usage is "the beginning of utilizing an entity by an activity". The abstract of the PROV overview says what the structure is for: provenance is information about the entities, activities and people involved in producing a piece of data, which "can be used to form assessments about its quality, reliability or trustworthiness". Read together, these sources agree on a shape (things, processes that use and make them, and edges between them) and leave open what a team must put on each edge.

![A diagram of partition files, a reference table and code with parameters, each with an arrow into a run record; the partition files pass first through a manifest that is the version identifier; the run record has an arrow to a model artifact. The arrow from the reference table is dashed.]({{ '/assets/pic/mlops-explained-post-7-record.png' | relative_url }})
_What a version identifier and a run record hold, and which edge is easy to leave out. The diagram is the author's schematic of the structure the sources describe; the dashed edge is the one that experiment 2 removes._

**Coarse and fine.** The Polyzotis survey sorts the tools for tracking data through the lifecycle into "coarse-grained and fine-grained tracking". The advantage of the coarse kind "is that it is general and not tied to a particular system": Google's Goods "gathers metadata from tens of billions of datasets (including provenance)", collected after the fact so that owners need not register anything. The price is stated in the same passage: "while Goods can track which dataset was generated from which process, it cannot extend the tracking to individual features". Fine-grained tracking "can analyze individual features, but tends to be tightly coupled with the underlying system". The survey names the use: identifying "sources of data errors", such as "a subset of the training data may have been dropped because a data source was unavailable". The Buneman abstract draws a distinction that applies to the same choice at a finer scale: "why" provenance "refers to the source data that had some influence on the existence of the data", and "where" provenance "refers to the location(s) in the source databases from which the data was extracted". The graph built below is coarse and answers a why question at the level of a daily partition. It cannot say which rows of the partition mattered.

**What the sources leave unsaid.** None of them gives a rate. The Delta paper says that time travel supports reproducible machine learning and that MLflow records the version, and gives no count of reproductions that succeeded. The paper also reports that regulation such as the GDPR requires "an efficient way to delete or correct data about individual users", and that time travel is "also useful for reproducible data science and machine learning"; it does not discuss the tension between a past snapshot that must stay readable and a record that must be deleted. That tension is the author's reading, and the retention interval is where the paper locates the answer.

## A small system to run the comparison on

The experiments reuse the pricing of articles 1 to 6: flagging an order for an extra check costs 3 units and prevents a return worth 10, so an order is flagged when its predicted return probability exceeds 0.3, and a policy is judged by net value per 1000 orders. The data are new. An invented shop receives 5,000 orders a day for 60 days, stored as one partition per day. Each order has four numeric features (`basket_value`, `n_items`, `days_since_last`, `tenure_days`) and three categorical ones (`channel`, `region`, `ua_version`), and a return label drawn from a known probability. A logistic regression (scikit-learn) is the model. Five pieces of code make up the system:

- **A content-addressed store.** An object is stored under the SHA-256 hash of its bytes. Putting the same bytes twice stores them once, and reading an object checks its hash against its name.
- **A manifest.** A mapping from partition path to object hash. The version identifier of a dataset is the hash of the manifest, sorted by path, so that insertion order does not matter and any changed partition changes the identifier.
- **A content hash.** A second identity for a table that ignores how it was written down: rows sorted by `order_id`, columns sorted by name, numeric values rounded to six decimals. It is a choice of this article, made to show what a byte hash cannot see; the rounding is arbitrary.
- **A training job.** It reads partitions through a manifest (by hash) or by current path, optionally drops the orders on a blocklist table, samples 80 percent of the rows with a seed and fits the model. It returns the model and a record of what it read.
- **A lineage graph.** Nodes are artifacts (`raw/12` is the raw partition of day 12, `feat/12` its feature partition, `model/13` a model, `pred/14` a batch of predictions) and edges say "this was read to make that". It answers downstream and upstream queries and rejects cycles.

Environment: Python 3.14.7, scikit-learn 1.9.1, NumPy 2.5.4. `versioning.py` SHA-256 f4e077105c5cedb6..., `test_versioning.py` SHA-256 a9219f05e6bf6031....

**Tests.** The code carries twenty-one unit tests. They check the SHA-256 against a known value and the CSV round trip by hand; that a changed row order changes the byte hash and not the content hash, and that column order and line endings do not change the content hash; that every real edit changes the content hash and that an edit smaller than the rounding does not; that putting an object twice stores it once, that reading verifies the hash and that a tampered object is detected; that the manifest identifier ignores insertion order and sees each change; downstream and upstream queries on a graph worked by hand, that a cycle is rejected and that a missing edge hides an impact; the node and edge counts of the pipeline graph by hand; that omitting edges with probability zero keeps everything; that the generator is deterministic and that its basket values have at most nine decimals; the value arithmetic by hand; that training is bitwise repeatable and independent of row order only approximately; that a job reading by hash ignores an overwrite and a job reading by path does not; that a blocklist and a seed each change the model; and that an unseen category does not crash the decisions:

```text
test_byte_hash_changes_with_row_order_but_canonical_does_not (__main__.HashAndSerialisationTests.test_byte_hash_changes_with_row_order_but_canonical_does_not) ... ok
test_canonical_hash_ignores_column_order_and_line_endings (__main__.HashAndSerialisationTests.test_canonical_hash_ignores_column_order_and_line_endings) ... ok
test_canonical_hash_rounding_hides_changes_below_the_rounding (__main__.HashAndSerialisationTests.test_canonical_hash_rounding_hides_changes_below_the_rounding) ... ok
test_canonical_hash_sees_every_real_edit (__main__.HashAndSerialisationTests.test_canonical_hash_sees_every_real_edit) ... ok
test_csv_roundtrip_by_hand (__main__.HashAndSerialisationTests.test_csv_roundtrip_by_hand) ... ok
test_sha256_known_value (__main__.HashAndSerialisationTests.test_sha256_known_value) ... ok
test_cycle_is_rejected (__main__.LineageTests.test_cycle_is_rejected) ... ok
test_downstream_and_upstream_by_hand (__main__.LineageTests.test_downstream_and_upstream_by_hand) ... ok
test_edge_drop_zero_keeps_everything (__main__.LineageTests.test_edge_drop_zero_keeps_everything) ... ok
test_missing_edge_hides_impact (__main__.LineageTests.test_missing_edge_hides_impact) ... ok
test_pipeline_graph_counts_by_hand (__main__.LineageTests.test_pipeline_graph_counts_by_hand) ... ok
test_basket_values_have_at_most_nine_decimals (__main__.PipelineTests.test_basket_values_have_at_most_nine_decimals) ... ok
test_blocklist_and_seed_change_the_model (__main__.PipelineTests.test_blocklist_and_seed_change_the_model) ... ok
test_decisions_do_not_crash_on_unseen_category (__main__.PipelineTests.test_decisions_do_not_crash_on_unseen_category) ... ok
test_generator_deterministic_and_days_differ (__main__.PipelineTests.test_generator_deterministic_and_days_differ) ... ok
test_train_job_by_hash_ignores_an_overwrite_and_by_path_does_not (__main__.PipelineTests.test_train_job_by_hash_ignores_an_overwrite_and_by_path_does_not) ... ok
test_training_is_bitwise_repeatable_and_row_order_independent_only_approximately (__main__.PipelineTests.test_training_is_bitwise_repeatable_and_row_order_independent_only_approximately) ... ok
test_value_arithmetic_by_hand (__main__.PipelineTests.test_value_arithmetic_by_hand) ... ok
test_manifest_id_ignores_insertion_order_and_sees_each_change (__main__.StoreAndManifestTests.test_manifest_id_ignores_insertion_order_and_sees_each_change) ... ok
test_put_is_idempotent_and_get_verifies (__main__.StoreAndManifestTests.test_put_is_idempotent_and_get_verifies) ... ok
test_tampered_object_is_detected (__main__.StoreAndManifestTests.test_tampered_object_is_detected) ... ok

----------------------------------------------------------------------
Ran 21 tests in 0.128s

OK
```

## Experiment 1: what changes a dataset's identity

A 30-day training file (150,000 rows, seed 1) is written once and then changed in eight ways. For each variant the table says whether the byte hash and the content hash changed, how far the fitted coefficients moved (the largest absolute difference) and how many of 50,000 test decisions flipped against the model of the original file. The first four variants change nothing about the orders; the fifth changes only how many decimals are written; the last three change the data.

```text
1. What changes a dataset's identity? One 30-day training file (150,000 rows), seed 1. Base file: rows in order_id order, basket_value with 6 decimals
variant                                        bytes hash content hash   coef gap  test decisions flipped
identical re-export                                  same         same    0.0e+00             0 of 50,000
rows in a different order                         changed         same    7.8e-15             0 of 50,000
columns in a different order                      changed         same    0.0e+00             0 of 50,000
Windows line endings                              changed         same    0.0e+00             0 of 50,000
basket_value written with 9 decimals, not 6       changed      changed    9.0e-11             0 of 50,000
one label flipped (1 row of 150,000)              changed      changed    1.4e-04             2 of 50,000
one basket_value raised by 0.01                   changed      changed    2.8e-09             0 of 50,000
1 percent of labels flipped (1,500 rows)          changed      changed    5.8e-02           258 of 50,000
Rows whose basket_value differs after rounding to 6 decimals, 9-decimal file against 6-decimal file: 67 of 150,000
Of the 150,000 values, 168 end in 500 at the 7th to 9th decimals; every one of the 67 mismatches is among them: True
```

Three harmless changes (row order, column order, line endings) change the byte hash and leave the content hash alone, and none flips a decision. A byte hash is therefore an exact statement about a file and a weak one about a dataset: re-exporting the same table with rows in another order produces a new version. The content hash fixes that for these cases, by construction. It does not make the model identical: with rows in a different order the weights differ at the fifteenth decimal (7.8e-15), because the solver sums in another order. The same data produced a model that is not bit-identical, and the test suite pins this down with a test that says training is repeatable bit for bit but independent of row order only approximately.

The fifth variant writes `basket_value` with nine decimals instead of six, and the content hash changes. The rounding to six decimals is in the content hash; the cause is in the values that sit near a rounding tie. Of 150,000 values, 168 end in 500 at the seventh to ninth decimals, and the 67 rows whose rounded value differs between the two files are all among them. That is consistent with two rounding routines breaking ties differently (C-style formatting when the six-decimal file was written, NumPy's `round` when the nine-decimal values are rounded); the code does not trace the 67 rows one by one. The effect on the model is 9.0e-11 in the coefficients and no flipped decision. An identifier built on rounded floats has an edge, and the edge is a place where two writers of the same table can disagree about its identity.

The last three variants change the data, and the identifier changes with them whatever the effect. A single flipped label (one row in 150,000) moves the coefficients by 1.4e-4 and flips 2 of 50,000 decisions. Raising one `basket_value` by 0.01 changes the identity and flips none. A flip of 1 percent of the labels (1,500 rows) flips 258. The identifier says whether the data is the same data, and nothing about whether the difference matters. A team that wants the second answer needs a comparison of outputs (article 6 on checks, Part III on evaluation) in addition to the hash.

## Experiment 2: re-running one recorded training run

One training run is recorded (30 days of data, 150,000 rows, an 80 percent sample with a seed, no blocklist) and then re-run six ways, ten seeds each. A re-run is "identical" when the hash of the fitted weights equals the recorded one. The record holds the manifest identifier, the parameters, the seed and the model hash.

```text
2. Re-running one recorded training run (30 days, 150,000 rows, 80 percent sample), 10 seeds. Reference: the original run's model
re-run                                         identical model  coef gap (mean)  decisions flipped (mean of 50,000)  value change /1000
rerun with everything recorded                        10 of 10          0.0e+00                                   0               +0.00
blocklist edited in place, not recorded                0 of 10          4.9e-02                                  75               -0.13
blocklist edited in place, hash recorded               0 of 10          4.9e-02                                  75               -0.13
partition overwritten in place, read by path           0 of 10          1.8e-02                                 112               -0.06
same overwrite, read by recorded hash                 10 of 10          0.0e+00                                   0               +0.00
sample seed differs (not recorded)                     0 of 10          8.5e-03                                 101               -0.21
Net value of the original run's decisions on the 50,000 test orders: mean 188.5 per 1000 orders (range 175.4 to 201.2)
```

When everything the job reads is recorded and still available, the re-run is identical in 10 of 10 seeds. Each of the other four ways of breaking that is an input the record did not hold, and in none of them did the model come out identical in any seed.

- **The blocklist.** The original run used no blocklist. A table of 4,500 orders (3 percent of the training rows, the ones with the largest basket values, an invented fraud filter) was later added in place and read by the job. The recorded manifest identifier still matches, so the record says the data is unchanged while the model differs: 75 of 50,000 decisions flip (0.15 percent). If the table's hash is part of the record, an input check before training detects the change; the model that results is the same as in the unrecorded case. A record cannot say more than it holds, and a check against the record has to know what the job reads.
- **The overwritten partition.** Late returns land in day 12 after the original run, and 321 labels change from 0 to 1 in seed 1. A job that reads by current path trains on the new bytes and flips 112 decisions on average (0.22 percent). A job that reads by recorded hash gets the original bytes, because the overwrite became a new object in the store, and reproduces the model in 10 of 10 seeds. The store keeps old versions only if something does not delete them: the retention question of the sources, which this experiment does not simulate.
- **The seed.** The same data, the same code and a sample seed of 12 in place of 11 flips 101 decisions on average (0.20 percent). A seed is an input like any other.

The effect on value of all three is small. The model of the original run earns a mean of 188.5 per 1000 orders on the test orders (175.4 to 201.2 across seeds), and the re-runs differ from it by between 0.06 and 0.21 units per 1000 orders. For the team, reproducibility here is about being able to say why a decision changed and about being able to rebuild an old model for an audit or an investigation. It is not, in this world, about money. The size of the effect depends on the model and the data: a model with more variance, or a threshold at a steeper part of the score distribution, would be affected more, and this experiment does not measure it.

## Experiment 3: what a lineage query returns

The pipeline is a chain: each day a raw partition is turned into a feature partition, and a model for day `d` (from day 13 on) is trained on the feature partitions of the 14 most recent days, `d-13` to `d`, and scores the features of day `d+1`. The graph has 60 raw partitions, 60 feature partitions, 47 models (days 13 to 59) and 46 prediction batches (days 14 to 59, each scored by the previous day's model). Raw day 12 turns out to be bad: 20 percent of its orders carry `days_since_last = -1`, the sentinel of article 6, a value that passes a schema check, while the labels stay true. Which models are affected, and by how much?

![Four lanes of small squares along 60 days: raw partitions, feature partitions, models from day 13 and next-day predictions from day 14. The raw square of day 12 is red; the feature square of day 12, the models of days 13 to 25 and the predictions of days 14 to 26 are orange; all other squares are grey. Lines run from the feature square of day 12 to the models whose windows contain it.]({{ '/assets/pic/mlops-explained-post-7-lineage.png' | relative_url }})
_The downstream of one bad partition, from the graph object itself. Red is the partition, orange is what the query returns (27 artifacts), grey is everything else._

```text
Blocklist size 4,500 orders of 150,000 (seed 1). Detail strings, seed 1:
  rerun with everything recorded: manifest, params, seed and blocklist as recorded
  blocklist edited in place, not recorded: recorded manifest id still matches: True
  blocklist edited in place, hash recorded: input check before training detects the changed blocklist: True
  partition overwritten in place, read by path: 321 labels of day 12 changed from 0 to 1 after the original run
  same overwrite, read by recorded hash: the original bytes are still in the store; the overwrite became a new object
  sample seed differs (not recorded): same data, same code, seed 12 instead of 11
```

The query from `raw/12` returns 27 artifacts: one feature partition, the 13 models whose windows contain day 12 (days 13 to 25) and 13 prediction batches. The other 34 models are not in the answer. Two shortcuts return more. A rule such as "everything produced after day 12" returns all 47 models. A rule that follows paths but treats the feature partitions as one input returns all 47 as well. The graph returns 13 because each model records the particular partitions it read.

The check against what the models do is direct. Each flagged model was retrained on clean data and compared with the model trained on the faulty partition: the weights differ in 130 of 130 cases (10 seeds times 13 models), and in 0 of 340 for the models the query did not return. The same comparison of the next day's decisions finds 32.1 of 5,000 orders changed on average per flagged model (0.64 percent, in seed 1, 1,012 bad rows out of 70,000 in each window, or 1.4 percent); no flagged model, out of 130, left every decision unchanged. The change in value is a different matter. The mean change in net value on the next day is -0.34 per 1000 orders, and individual models range from -15.8 to +14.4; with 5,000 orders in a day the sign of one day's difference is not informative, and no interval was computed for the mean. In this setting the graph correctly says which models to look at, and it does not say whether the look will find a loss.

![Three panels: next-day decisions changed per model against the model's day, with the 13 flagged models in orange at 25 to 36 and all other models at zero; decisions changed against a recorded run for six ways of re-running it; storage for 63 dataset versions for three strategies.]({{ '/assets/pic/mlops-explained-post-7-experiments.png' | relative_url }})
_Left, experiment 3: models flagged by lineage and not. Middle, experiment 2: decisions that differ from the original run. Right, experiment 4: storage. Synthetic data._

**When the record is incomplete.** The graph is only as good as its edges. The next table removes each recorded edge independently with probability `p`, 300 trials per row, and reports the share of the 13 truly affected models that the query still finds.

```text
3. Impact of one bad partition (raw/12: 20 percent of its orders carry days_since_last = -1; labels true). 14-day training windows, models 13 to 59, 10 seeds
Models: 47. Lineage query from raw/12 returns 13 models (days 13 to 25) and 13 prediction batches; 27 downstream artifacts in all.
A 'produced after day 12' rule would flag 47 models; a path rule that treats feat/* as one input would flag all 47.
Lineage-flagged models whose weights changed: 130 of 130 (10 seeds x 13)
Models NOT flagged whose weights changed (bitwise comparison with the clean-data model): 0 of 340 (10 seeds x 34)
Next-day decisions changed per flagged model (of 5,000 orders): mean 32.1, range of seed means 25.6 to 36.1
Next-day value change per 1000 orders, faulty minus clean: mean -0.34; across all 130 flagged models min -15.8, max +14.4
Flagged models with zero decisions changed on the next day: 0 of 130
Bad rows: 1,012 of 70,000 training rows in each flagged model (1.4 percent)
```

The share found falls roughly as the chance that both edges on a model's path survive, `(1-p)^2`: 0.897 at `p` = 0.05, 0.629 at 0.20, 0.439 at 0.30 (the formula gives 0.902, 0.640 and 0.490). A query that misses a model does not say so, and a model not returned looks the same as a model not affected. The experiment sets the omission at random; a real gap is not random, since it is usually one tool or one team whose jobs do not emit records, and then a whole branch of the graph goes missing together. This is the practical meaning of the OpenLineage remark about weaving "observations of many Jobs across multiple platforms": the graph is the sum of what each platform reports, and a platform that reports nothing leaves a hole that looks like an absence of lineage.

## Experiment 4: what a version costs to keep

Sixty daily versions of the dataset (each adds the new day's partition to the previous version) and three corrections of old partitions make 63 versions and 63 distinct partition files of about 205 kB each. The first strategy copies the whole dataset for every version. The second stores each partition once under the hash of its bytes and lets a manifest point to it. The third repeats the second, but the nightly export writes each partition with its rows in a new order, a stand-in for an export that is not deterministic.

```text
3b. Missing lineage edges: each recorded input edge omitted with probability p; share of the 13 truly affected models still found (300 trials per row)
     p  recall found   (1-p)^2
  0.00         1.000     1.000
  0.05         0.897     0.902
  0.10         0.834     0.810
  0.20         0.629     0.640
  0.30         0.439     0.490
4. Storage for 63 dataset versions (60 daily versions and 3 corrections of old partitions), 63 distinct partition files of about 205 kB
strategy                                                          stored  x full copy
full copy of the dataset for every version                      394.3 MB        1.000
content-addressed partitions (identical bytes stored once)       12.9 MB        0.033
Objects in the content-addressed store: 63 (distinct partition contents: 63)
Nightly re-export with rows shuffled: 1,938 partition files written over the versions, 1,938 distinct byte hashes (stored once each: 100 percent of full copy), 63 distinct content hashes
```

A full copy per version takes 394.3 MB; content-addressed partitions take 12.9 MB, 3.3 percent of that, which is 63 partitions and nothing else. With a reordering export, every one of the 1,938 partition files written over the versions has a new byte hash, so the store keeps all of them and the saving is 0 percent, although only 63 distinct contents exist. The experiment counts only the data: manifests, which are small here, are not counted. The numbers show where the saving comes from. It comes from the partitions that do not change, which is most of a growing dataset, and it needs the writer to be deterministic in the bytes it produces. Delta Lake and DVC make the same point from another side: the first keeps its data objects immutable, and the second hashes the file as it is.

## What the sources and the experiments show

This section is the author's reading, limited to what was read and run.

- The sources agree on the structure of a record: things, processes that use and make them, and edges between. They leave open what has to be on an edge. In the toy the answer is: every input that can change the output, including the blocklist and the seed. A run that omitted them still looked reproducible by its record and gave a different model in 10 of 10 seeds.
- A content address is a statement about bytes, and identity of data is a modelling choice. The byte hash changed for three rewrites that did not change a single order, and the content hash, which ignores them, changed for a nine-decimal export because of 67 values at a rounding tie. Neither identifier says whether a difference matters: a one-row label edit flipped 2 decisions of 50,000, a 0.01 edit to one value flipped none, and a 1 percent label change flipped 258.
- A version identifier is only useful if the thing it names is kept. Reading by recorded hash reproduced the model across an in-place overwrite in 10 of 10 seeds, and reading by path did so in none. What the Delta paper calls the retention interval is the point where this ends, and the paper's reference to deletion for regulation shows that keeping every version is not always allowed.
- Lineage narrows an investigation and does not finish it. The query returned 13 of 47 models, those 13 all changed, and none of the other 34 did; the query says which models to look at and not how large the effect is: 32.1 of 5,000 next-day decisions changed on average, and the value effect was within the noise of one day. Missing edges make the answer shorter without any sign of it: at one edge in five omitted the query found 63 percent of the affected models.
- Savings and identity depend on one property, determinism of the writer. Content addressing cut storage to 3.3 percent of full copies when the bytes were stable, and to 100 percent when each export reordered the rows.

## Limits of this summary

The Delta Lake paper was read for time travel, audit, compliance and the log format, and not for its performance results. The two DVC pages and the OpenLineage page are documentation as served on one date and may change; none of the three tools was run. The PROV-DM Recommendation was read for the definitions of entity, activity, generation and usage and not for its remaining components (derivation, agents, bundles). The Polyzotis survey was read for one passage, and the Buneman paper as an abstract. The experiments use one invented shop, one logistic model, daily partitions of 5,000 orders, a graph at the level of whole partitions that was built by hand from the pipeline's structure and so has no gaps unless an experiment makes them, and a single fault. The content hash is the author's design, with a six-decimal rounding that is arbitrary. The training runs were repeated on one machine with one library version, so the bit-for-bit repeatability that the tests check says nothing about other hardware, thread counts or library versions, which are a known source of differences that no manifest in this article records. Environment capture (the Python version, the packages, the hardware) is not simulated. Row-level lineage, deletion of individual records and the legal side of retention are not simulated, and neither is a feature store, which is the subject of the next article. Storage numbers count partition bytes only, for random continuous values that do not compress well, so a real dataset with more repetition would store differently.

## Where this leads

A version identifier names data, a run record names what was read, and a lineage graph joins the records into a map that can be asked in either direction. Each is a promise about what was written down at the time, and the experiments show where the promise stops: at an input that was not recorded, at a byte-level change that is not a change of content, at a version that was deleted, and at an edge that no tool emitted. The next article takes up the layer between the data and the model. Article 8, *Feature Stores and Training-Serving Skew*, looks at how features are computed once and used twice, what point-in-time consistency requires, and when a store is more than a team needs.
