---
title: "Understanding an Industry: The Large Language Model Market (7/28): What Does It Cost to Build a Model?"
date: 2027-04-28 05:55:01 +1200
categories: [AI, Business]
tags: [llm, ai industry, business models, markets, series]
description: "Why the cost of a training run is not the same as the cost of developing a language model."
---

**Where this sits:** Article 7 of 28 in Part II, How Do LLM Companies Make Money? The previous article examined revenue. This one examines the resources required to create a model; the next turns to the separate cost of serving it.

![Series stage showing revenue, model building, and model serving, with model building highlighted.](/assets/pic/llm-industry-market-post-7-stage.png)

*The current article is highlighted. The sequence is a conceptual map, not a financial statement.*

A model's reported training bill can sound like the price of building the model. Usually it is an answer to a narrower question: what did a particular stretch of computation cost, under a particular way of pricing it?

A development project also needs data, people, experiments, evaluation, and infrastructure. Some of that work happens before the final run; some follows it. A useful estimate must say which pieces it counts, who provided the inputs, and whether the number is a measured expenditure or a valuation based on assumptions.

## Start with the boundary

![Conceptual cost boundaries for a training run, development project, and shared organization or infrastructure.](/assets/pic/llm-industry-market-post-7-cost-boundaries.png)

*The categories are an analytical guide, not separate bills that can automatically be added. Shared expenses need an allocation rule, and alternative valuations of the same compute must not be counted twice.*

Consider three questions:

1. What resources did the final training run consume?
2. What did the development project consume, including work that made that run possible?
3. What share of the organization's shared infrastructure and overhead should be assigned to that project?

The first can be a useful engineering measure. The second is closer to the cost of creating a model. The third is an accounting choice: a data platform, research team, or cluster may support several models. Assigning all of its cost to each one would overcount; assigning none would make each project look artificially cheap.

There is no universally correct boundary for every question. There is a wrong comparison: treating two figures as equivalent before checking what they include.

## A disclosed run is not a complete project budget

DeepSeek's [December 2024 DeepSeek-V3 technical report](https://arxiv.org/html/2412.19437v1) provides a useful example. In its training-cost table and accompanying text, the company reports:

| Stage | H800 GPU-hours | Cost at the report's assumed $2 per GPU-hour |
| --- | ---: | ---: |
| Pretraining | 2,664,000 | $5,328,000 |
| Context-length extension | 119,000 | $238,000 |
| Post-training | 5,000 | $10,000 |
| Total | 2,788,000 | $5,576,000 |

A GPU-hour is one GPU allocated for one hour. The dollar column is the report's valuation at an assumed rental rate, not a disclosed invoice for the whole company. The arithmetic is reproducible: 2,788,000 GPU-hours times $2 equals $5,576,000. Pretraining accounts for about 95.6% of the GPU-hours in this specific table; that is not a rule for every model or every development budget.

The important sentence is the qualification. The report says its figure covers the official training of DeepSeek-V3 and excludes prior research and ablation experiments on architectures, algorithms, and data. An ablation is an experiment that changes or removes a component to investigate its effect. The table does not supply a complete accounting of everything needed to develop the model.

The number is therefore informative without being a complete answer. It tells us what the authors report for selected training stages under a stated rate. It does not establish DeepSeek's total project spending, profit margin, hardware acquisition bill, or the cost another organization would incur to reproduce the project.

## The work before and around the run

A model begins with choices, not a single training command. Teams select objectives and architectures, prepare data, test smaller configurations, build training software, and decide whether results justify a larger run. They also need mechanisms to detect failures and recover from them. These activities use engineering time and compute even when their outputs never become a released model.

Data has several costs. Collecting accessible material, checking its provenance and permissions, filtering it, removing unwanted duplication, transforming it into model inputs, and storing and moving it require work and systems. Publicly available text is not the same thing as a costless, ready-to-train dataset. The legal and commercial conditions of data also differ; this article does not assume that every source can be used under the same terms.

The [OLMo 2 technical report](https://arxiv.org/html/2501.00656) shows why the mix matters. Its base-model data section describes a pretraining mixture drawn from web pages, code, academic papers, mathematical material, and encyclopedic sources. Its training-recipe section describes a later stage that changes the mixture, emphasizing selected sources and synthetic mathematical data. These are documented choices in one research project, not a claim that every provider uses the same recipe or pays the same data costs.

People are another input: researchers, data specialists, software and infrastructure engineers, evaluators, and managers can all contribute. Their compensation may include salary, benefits, and equity; external services can have separate invoices. Shared employees require an allocation based on the time or other resources assigned to the project, rather than counting their entire annual compensation for every model they touch.

For an explicitly invented example, suppose a project uses the equivalent of 16 full-time people for two years at an average fully loaded cost of $200,000 per person-year. The resulting personnel cost is $6.4 million. This is an illustration, not a staffing estimate for any named lab. It excludes compute, data purchases, and other expenses, and it should not be added to a figure that already includes those same people.

## Training is more than one stage

Pretraining exposes a model to large quantities of data to learn general patterns. A base model can then be adapted through additional training. Depending on the project, that can involve supervised examples, preference information, reinforcement learning, or other methods. Each choice changes the data, compute, and evaluation work required.

The OLMo 2 report describes post-training that combines supervised fine-tuning, preference tuning, and reinforcement learning with verifiable rewards. A separate [Tulu 3 post-training report](https://arxiv.org/html/2411.15124v3), whose data-creation and evaluation sections were examined here, describes generating candidate responses and using a model to help annotate preferences. It also describes collecting human judgments for part of its evaluation setup.

Synthetic data and model-based judgments are not free: generating and checking them takes resources. Human judgments also require recruitment, instruction, quality control, and compensation. The balance between human and machine work varies by project; neither report is evidence of another provider's undisclosed process.

Evaluation is not just a final score. A team must select tests, run them, investigate failures, and decide what changes are necessary. The Tulu report discusses removing overlaps between some training data and evaluation examples. That work matters because a test contaminated by training data may not measure the intended generalization. A benchmark score is still evidence about a defined test, not a guarantee of performance or safety in every deployment.

## Renting, owning, and estimating

Compute can be priced in more than one way. A rental estimate multiplies a quantity of hardware time by a rental rate. If the developer owns the equipment, an analyst can instead estimate the portion of hardware and energy cost attributable to the project over the equipment's useful life. These methods answer related but different questions. A public rental rate is not necessarily the price a customer negotiated, and an allocated hardware cost is not the cash paid to acquire a cluster.

An independent [2024 cost study by Epoch AI researchers](https://arxiv.org/html/2405.21015) uses both approaches and separately estimates development costs for four selected models. For those development estimates, the authors model experimental compute as well as research staff compensation; the staff assumptions are uncertain. Their limitations section also says their method omits potentially significant items, including some data-center infrastructure and training-data acquisition.

That distinction changes how a headline should be read. An outside estimate is not a provider's audited project ledger. Even when an analysis adds staff and experiments, it may still leave out other costs. Conversely, adding a rental valuation to an amortized estimate for the same hardware usage would count that compute twice. The useful question is not simply which number is larger, but which costs, assumptions, and time period each number represents.

## What the public evidence can and cannot tell us

The DeepSeek report gives a company-reported quantity of GPU-hours and an assumed rate for specified stages. The OLMo and Tulu reports reveal concrete data, training, and evaluation choices. The Epoch study constructs estimates from an explicit methodology. They do not provide a common, audited, all-inclusive cost per model that can be used to rank providers.

The sources above were accessed on December 27, 2026. This article uses the DeepSeek training-cost table and its qualifications; OLMo 2's training-recipe, data, and post-training sections; Tulu 3's preference-data and evaluation sections; and the Epoch study's methodology and limitations. The personnel example and the cost-boundary diagram are the author's illustrations, not observations. Costs and technical practices change, and the sources do not disclose the full economics of every provider.

Building a model is a sequence of resource commitments, not one GPU-hour calculation. The next article examines a different question: once the model exists, what does it cost to answer requests?
