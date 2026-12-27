---
title: "Understanding an Industry: The Large Language Model Market (14/28): Where Could Profits Accumulate?"
date: 2027-04-30 05:55:02 +1200
categories: [AI, Business]
tags: [llm, ai industry, business models, markets, series]
description: "Examine bargaining power across the AI stack and distinguish evidence of leverage from evidence of durable profit."
---

**Where this sits:** Article 14 of 28 in Part IV, Competition and the Distribution of Profits. The previous article followed payments through the AI stack. This one asks which participants might keep a durable share of the value created, and what the available evidence can actually show.

![Series stage showing profit capture as article 14 in Part IV](/assets/pic/llm-industry-market-post-14-stage.png)

*Series position; the diagram is not a measure of market performance.*

A popular AI application can generate sales for its developer, a model provider, a cloud platform and a chip supplier. That does not mean each participant earns an attractive return. Nor does it mean the participant nearest the customer keeps most of the benefit. The direction of a payment tells us who was paid; it does not tell us who had the strongest alternative when the price was negotiated.

The useful question is not simply which layer is growing fastest. It is which supplier can offer something the next buyer cannot readily replace, at a price that remains above the full economic cost of supplying it. The answer can differ by customer, task, geography and time. A bottleneck can be profitable for a while and then disappear; a widely used service can remain valuable while competition pushes its price down.

## Value creation is not the same as capture

Imagine a company selling an AI-assisted research tool. Its users save time, but the application must pay for model calls, hosting, support, security and its own development. A model provider in turn pays for compute, people, data and other resources. The cloud operator buys and operates infrastructure. Each transaction has its own price and its own alternatives.

If many model providers can perform the application's task, the application may be able to negotiate or switch. If only one model meets its quality and reliability requirements, that supplier may have more leverage. But even a superior model does not automatically command a large profit: serving costs, expensive development, bargaining by large customers and the need to keep improving can absorb the premium.

Likewise, an application that saves customers substantial time may face competitors offering similar features. The customer captures some of the benefit if competition limits what the application can charge. A product can create real value without its developer capturing most of it.

![Conceptual map of potential bargaining advantages and counterpressures at four layers](/assets/pic/llm-industry-market-post-14-bargaining.png)

*Conceptual illustration: these are possible mechanisms, not measured margins or a ranking of firms.*

## Inputs: a strong position is not a permanent entitlement

A supplier of a scarce input can have bargaining power when customers need it urgently and substitutes are difficult to deploy. In AI, the relevant input could be a particular computing system, networking capability, engineering skill or access to capacity at the right time. What matters is not just the existence of an alternative on a specification sheet, but the time, performance and expense involved in using it.

There is financial evidence that at least one major supplier has earned substantial company-wide returns. In its [February 2026 fiscal-year results](https://investor.nvidia.com/news/press-release-details/2026/NVIDIA-Announces-Financial-Results-for-Fourth-Quarter-and-Fiscal-2026/), NVIDIA reported revenue of $215.9 billion and a GAAP gross margin of 71.1% for the year ended January 25, 2026. Its reported operating income was $130.387 billion. These are company-wide figures covering more than LLM-related activity. Gross margin is revenue less cost of revenue, divided by revenue; it is not net profit and does not deduct all operating expenses. The numbers do not isolate margins on chips used for LLMs, establish the profitability of every product, or prove what fraction of the result arose from market power.

A strong observed result is still worth investigating. The next questions are whether customers can qualify other hardware, whether alternative systems perform adequately for their workloads, how supply and demand change, and whether the supplier must spend heavily to maintain its position. High current margins alone do not answer them.

## Cloud: convenience can strengthen both sides of a relationship

Cloud platforms can assemble hardware, software, deployment services and existing customer relationships into a convenient package. A model developer gains access to capacity and distribution; the platform gains workloads and a product to offer its customers. Both sides can benefit, but the party with fewer credible alternatives may also accept less favorable terms.

The distinction between the cloud market and the model market matters. In its [July 2025 final-decision summary](https://assets.publishing.service.gov.uk/media/688b20e6ff8c05468cb7b120/summary_of_final_decision.pdf), the UK Competition and Markets Authority examined public cloud infrastructure services in the UK, not model-provider profits worldwide. It found commercial and technical barriers to switching or using multiple clouds, including data-transfer fees and differences between services and interfaces. It reported that fewer than 1% of customers switched cloud provider each year, while larger customers were more likely to use multiple providers. The authority also found that committed-spend agreements, in their form and application at the time, did not harm competition in those cloud markets.

That last finding is important: a commitment can limit flexibility without necessarily demonstrating a competition problem. Conversely, a customer's ability to use more than one provider does not mean it can move every workload cheaply. A business may need to rewrite software, train staff, duplicate security controls or accept different latency. These costs can give an incumbent room to negotiate, but their magnitude has to be established for the particular customer and service.

The same summary said that revenue from providing access to AI models was rising for Microsoft, AWS and Google but remained a relatively small part of their businesses at the time. This is a historical observation, not a current estimate or a breakdown of their model margins. Broad cloud results cannot simply be relabeled as LLM profits.

## Models: capability helps, but alternatives set the boundary

A model provider can gain bargaining power by doing something important that alternatives cannot do sufficiently well: handling a difficult workflow, meeting a reliability requirement, supporting a particular language, or satisfying an enterprise's security and governance needs. Some customers will pay for the model that clears their own quality threshold rather than the one with the lowest advertised price.

That advantage depends on the task. Two models need not be identical for one to constrain the other's price. A customer that can tolerate slightly different outputs, use a smaller model for routine requests, or divide work among providers may have a meaningful alternative. Other customers may face substantial costs in testing outputs, changing integrations and rebuilding confidence. Even when the API call is easy to replace, the surrounding workflow may not be.

Open weights can change those alternatives. The [Qwen3 project repository](https://raw.githubusercontent.com/QwenLM/Qwen3/main/README.md), maintained by the Qwen team, records the series' release in April 2025 and states that its open-weight models use the Apache 2.0 license. This is a developer disclosure, not evidence that every customer can replace a hosted model at the same quality or cost. Running a model still requires infrastructure, technical work, monitoring and compliance; a license also needs to be examined for the particular model and use. Public weights can nevertheless provide a useful outside option: a buyer may run a suitable model itself or buy hosting from someone other than the original developer.

The effect on profit can run in more than one direction. Open weights can place pressure on hosted model prices while creating demand for infrastructure, customization or managed deployment. That is a possible business mechanism, not a claim about Qwen's undisclosed profitability. The availability of weights does not establish that training data or the complete training process is open, and an open-weight model should not automatically be called fully open source.

## Applications and distribution: owning a workflow can matter more than owning a model

An application can capture value if it is embedded where work happens. Customer relationships, workflow integration, accumulated configuration, useful proprietary data and effective support can make an application harder to replace than the underlying model. The same application might change its model supplier without changing the user interface.

But workflow ownership is not a guarantee of lasting profit. A cloud or software platform can offer competing functionality through an existing distribution channel. Customers may find that the application's distinctive feature is easy to reproduce, or that its promised savings do not justify the price. Integration can create genuine value for a customer while also raising the cost of leaving; these are not mutually exclusive explanations.

The [CMA's April 2024 foundation-model update](https://assets.publishing.service.gov.uk/media/661941a6c1d297c6ad1dfeed/Update_Paper__1_.pdf) raised a forward-looking concern that firms with positions in critical inputs and routes to market could shape competition in model-related markets. This was a statement of risk, not proof that any named model or application provider had earned excess profits. Its value here is the question it poses: can a business use an existing relationship at one layer to improve its negotiating position at another?

## What would turn a plausible story into evidence?

The analysis above is a framework, not a ranking. To test a claim that profits are accumulating at a particular layer, look for several kinds of evidence together:

- **A defined market and period.** Specify the product, customer, geography and dates. A cloud infrastructure finding does not automatically establish power in every model API.
- **Economics at the relevant boundary.** Compare revenue with the costs attributable to that business, including development and capital, rather than treating corporate revenue or gross margin as model profit.
- **Real alternatives.** Examine actual switching, multi-sourcing, technical qualification and the time and expense of moving a workload. A listed competitor is not necessarily a practical substitute for every buyer.
- **The terms of trade.** Contract duration, volume commitments, discounts, service guarantees and the ability to renegotiate can matter as much as published prices. Private terms may not be observable.
- **Persistence and response.** Track margins and pricing over time, including entry, customer bargaining, capacity changes and reinvestment. A temporary scarcity premium is different from a durable return above the cost of capital.

The sources used here are the cited company results, the Qwen repository's release and license sections, and the specified CMA summaries; all were accessed on December 27, 2026. They support examples and a way to ask the question, not a complete global measurement. Private contracts, model-specific costs and internal transfers are often unavailable, so the division of profits cannot be inferred reliably from public revenue alone.

The principle is straightforward: profit follows bargaining power only after costs are paid, and bargaining power depends on the alternatives available to both sides. The next article examines the competition to build better models, where quality, price, speed, reliability and distribution all matter.
