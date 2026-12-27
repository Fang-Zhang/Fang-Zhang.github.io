---
title: "Understanding an Industry: The Large Language Model Market (8/28): What Does It Cost to Serve a Model?"
date: 2027-04-28 05:55:02 +1200
categories: [AI, Business]
tags: [llm, ai industry, business models, markets, series]
description: "How inference, request mix, latency and utilization shape the cost of serving language models."
---

**Where this sits:** Part II, How Do LLM Companies Make Money? Article 8 of 28. The previous article examined the resources needed to build a model. This one follows the recurring work of answering requests and asks why its cost depends on the service offered, not just the model's size.

![The series moves from model development to serving costs and then market measurement, with serving highlighted.](/assets/pic/llm-industry-market-post-8-stage.png)

*The current stage of the series. This is a conceptual map, not a financial breakdown.*

A model can finish training and still have a bill to pay every hour. Someone has to keep hardware available, move data, process prompts, generate responses and operate a service that can handle users arriving at the same time. The resulting cost is usually called inference cost, although the full cost of a service extends beyond the calculation performed by the model.

There is no single cost per question that applies across an industry. A short classification request and an interactive coding session can use the same model while demanding very different amounts of work. Even the same request can be more expensive to serve when it must begin immediately than when it can wait for spare capacity.

## What happens when a request arrives?

For a typical autoregressive language model, serving has two broad stages. In **prefill**, the system processes the input and prepares intermediate attention state. In **decoding**, it generates output tokens sequentially, using the retained state as the response grows. Real services also have queues, network transfers, safety systems and other supporting work.

![A conceptual request moves from prefill through decoding to delivery, supported by shared computing capacity.](/assets/pic/llm-industry-market-post-8-inference.png)

*The stages are a simplified illustration. An actual deployment can distribute work differently and repeat stages across multiple model calls.*

These stages do not impose identical demands. A long document can make the input stage substantial; a long answer adds decoding work and keeps request state in memory for longer. Some systems can reuse attention state for an identical prefix, but cache entries occupy resources too. A workflow with several calls also pays for the repeated inputs and intermediate work, not just the final answer shown to a user.

The distinction matters for latency. The [DistServe paper's abstract](https://arxiv.org/abs/2401.09670) separates time to first token from time per output token: a service can start quickly yet produce the rest slowly, or make users wait before streaming a fast response. Its authors propose separating prefill and decoding across GPUs to reduce interference and choose resources for each stage. Their abstract also notes the communication introduced by separating them. It is an engineering design, not evidence that every provider uses it or that it always saves money.

## The bill comes from capacity, not just tokens

An operator may rent accelerators by time, purchase hardware and account for its use over time, or combine the two. The bill also includes some combination of memory, servers, networking, electricity, cooling, storage, software and operations. Which items belong in a reported cost depends on the accounting boundary: a narrow compute-only number is not the same as the fully allocated cost of a reliable service.

Consider a deliberately invented example, not a provider disclosure or market estimate:

- A serving pool has eight accelerators, each assigned an illustrative cost of $3 per hour.
- Other included serving costs are assumed to be $12 per hour, giving a total of $36 per hour.
- Every completed request in the example has the same input and 1,000 output tokens. Assume the pool meets the same latency and quality requirements in both cases.
- At 100 completed requests per hour, the allocated cost is $0.36 per request. At 400 per hour, it is $0.09 per request.

The arithmetic is simply hourly cost divided by completed requests. The example holds hourly cost and request mix fixed; it does not claim that a real pool can always increase throughput fourfold without additional resources or worse latency. It also excludes any costs not included in the assumed $12. Changing the mix, quality requirement, service level or accounting boundary changes the answer.

The important distinction is between **capacity paid for** and **useful work delivered**. An accelerator kept available overnight can incur costs when demand is low. A provider with spare capacity for traffic spikes can have a higher allocated cost per completed request than one operating the same equipment steadily. That does not make spare capacity waste by definition: it can be the price of responsiveness and resilience.

## Batching, waiting and the cost of speed

A serving system can process work from several requests together. Batching may improve throughput because hardware can do more useful work during an operation. But waiting to collect work can delay a request, and a very full system has less room to absorb bursts. The relevant target is not the largest possible number of tokens per second at any latency; it is the useful work completed within the service's latency and quality requirements.

That trade-off gives different products different economics. An interactive assistant needs a responsive first token and a tolerable stream thereafter. An offline document-processing job may accept a longer wait in exchange for scheduling flexibility. Neither workload has an intrinsically fixed cost per token independent of how and when it is served.

Memory management also affects how many requests can run together. In the abstract of their [PagedAttention paper](https://arxiv.org/abs/2309.06180), the vLLM researchers explain that the key-value cache grows and shrinks with requests and that fragmentation and duplication can waste memory. They report higher throughput at the same latency than particular comparison systems in their evaluation. That is a result for the tested systems, not a universal saving or a disclosed commercial margin.

A different trade-off appears in the [FlexGen abstract](https://arxiv.org/abs/2303.06865): the researchers target high-throughput, latency-insensitive work with limited GPU memory, using GPU, CPU and disk resources and compressing weights and attention cache. Moving work and data across these resources expands the available design choices; it does not remove the need to check response quality and latency for the intended application.

## A serving system is also a scheduling decision

The researchers behind [Mooncake](https://arxiv.org/html/2407.00079) describe it as a serving platform for Moonshot AI's Kimi service. Their paper separates prefill and decoding clusters and uses otherwise underutilized CPU, memory and storage resources for a shared attention-state cache. Scheduling must balance cache reuse against the need to meet latency targets.

In one reported evaluation, a configuration with three prefill instances and one decoding instance achieved 20% and 40% higher throughput than the paper's four-instance mixed vLLM comparison on the ArXiv Summarization and L-Eval datasets, respectively, under the stated service-level objectives. Another split had an imbalance that hurt time to first token. These are authors' results for specific configurations and workloads; they are not Moonshot's internal dollar costs, and they do not establish that separation is best for every request mix.

The example makes the broader point: even with a fixed model, a serving operator makes economic choices about memory, scheduling, network transfers and reserve capacity. Better utilization is valuable only if the resulting service still does the job customers need.

## Why a published price is not the cost

A model API's published input or output price is a price charged under stated terms. It is not a direct observation of the provider's cost to process those tokens. Prices can also reflect commitments, discounts, competitive strategy, bundled features or a decision to accept losses. Conversely, an enterprise contract or subscription may include services that a simple token rate leaves out.

A customer making an application budget faces a different calculation from the model provider. The customer's cost can include retrieval, repeated prompts, retries, tool calls, monitoring, data handling and its own application infrastructure as well as model charges. If a cheaper model requires more retries or more human review, a lower listed token price need not mean a lower cost per acceptable result. This is a comparison to measure, not a claim that cheaper models necessarily perform worse.

For either side, the denominator deserves scrutiny. Cost per input token, per output token, per request and per successful task answer different questions. A long answer changes the relationship between request count and token count. A successful-task measure adds a quality threshold, and the result depends on how that threshold is defined and checked. Without the workload, latency target, quality standard, utilization and cost boundary, a standalone unit-cost figure is easy to misread.

## What can be known from the outside?

**The author's reading:** serving economics is a relationship between a workload and a system, not a permanent property of a model. A smaller or more compressed model, a larger batch, more cache reuse or more spare capacity can each change the trade-off, but none proves a lower cost for every service. The useful comparison holds the task and service requirements sufficiently constant and states what costs are included.

The cited PagedAttention, DistServe and FlexGen sources were examined at the abstract level. The Mooncake abstract and relevant scheduling and evaluation passages were examined in the full paper. These sources describe research systems and reported experiments; they do not reveal the current fully allocated inference costs of commercial providers. The numerical cost example above is constructed solely to explain allocation.

Building a model and serving it are distinct cost questions, but neither establishes the size of the market. The next article turns to the boundary around that market: model services, applications and infrastructure are related, but counting all of them as the same revenue would count the value chain more than once.
