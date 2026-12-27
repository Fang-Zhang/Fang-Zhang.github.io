---
title: "Understanding an Industry: The Large Language Model Market (25/28): An LLM Industry Map on One Page"
date: 2027-05-04 05:55:01 +1200
categories: [AI, Business]
tags: [llm, ai industry, business models, markets, series]
description: "A one-page map of the participants, money flows, assumptions and unresolved risks in the large language model market."
---

**Where this sits:** Part VII, From Research to Judgment, article 25 of 28 in Understanding an Industry: The Large Language Model Market. After examining how to research the market, this article puts its participants, money flows and open questions on one page.

![Seven parts of the series, with Part VII, From Research to Judgment, highlighted](/assets/pic/llm-industry-market-post-25-stage.png)

*Series stage: this article begins the final part, moving from research methods to judgment.*

A company can sell a popular AI assistant without owning the model behind it. A model developer can distribute weights without charging every person who runs them. A cloud company can earn money serving a model built by someone else. The same firm can also occupy several of these roles at once.

That makes the question "How big is AI?" a poor starting point. Before counting anything, draw the transactions. The map below follows one possible path from infrastructure to a customer; the article then asks which assumptions would have to hold for value to survive at each stop.

![Conceptual map of infrastructure, model builders, serving, applications and customers, with service and payment directions and questions about demand, economics and power](/assets/pic/llm-industry-market-post-25-map.png)

*Conceptual illustration, not observed market shares or transaction values. Arrows show possible service and payment relationships; firms and routes can overlap.*

## Start with the boundary

The focus here is the market for large language models and closely related model services: models supplied through an API or another hosted service, and models distributed as weights for customers or intermediaries to run. Multimodal services belong in the picture when they are part of these model offerings.

That boundary is not the same as the whole AI economy. Chips, electricity and data centers are inputs. Coding assistants and other software built on models are applications. They matter because they shape model costs and demand, but their entire revenue does not automatically belong in a model-service market estimate. A company that combines infrastructure, models and applications cannot be assigned wholly to one box without changing the question.

Open weights require an additional distinction. The weights may be distributed without a per-call model-provider fee, while hosting, customization and applications around them can generate revenue. Downloading a model and buying an inference service are different transactions even if both use the same underlying weights.

## Follow a request through the map

Imagine a business user asking a coding assistant to explain a function. This is a conceptual transaction, not a reconstruction of a disclosed customer's system:

1. The user works in an application. The business might buy the application through a subscription or a broader enterprise agreement.
2. The application sends a request to a model service, or to a model the application provider runs itself.
3. Serving the request consumes computing capacity. The operator may own hardware, rent cloud capacity or purchase a managed inference service.
4. A model builder supplies the model, perhaps as a hosted service or as weights under a license.

A single integrated company might perform several steps. A different arrangement might involve separate application, model and cloud providers. Some customers call a model API directly; others deploy weights themselves. The diagram is a way to ask who performs each function, not a claim that every request passes through five separate firms.

The possible routes are not merely theoretical. In its [Custom Model Import documentation](https://aws.amazon.com/bedrock/custom-model-import/), Amazon says customers can register existing customized models in Bedrock and access them through an on-demand managed service. That describes an AWS offering, not the prevalence or profitability of this route across the market.

The [Qwen3 repository](https://github.com/QwenLM/Qwen3) identifies its open-weight models as Apache 2.0 licensed and gives deployment examples. The [OpenAI gpt-oss repository](https://github.com/openai/gpt-oss) describes two of its models as open-weight and identifies an Apache 2.0 license. These are examples from two providers, not evidence that every model they offer has the same terms. An open-weight release should not be assumed to provide every training input, nor should all open-weight licenses be treated as interchangeable. The repository snapshots and AWS page used here were collected on December 27, 2026; product and license terms can change.

## Money flows in the opposite direction

When a customer pays an application provider, the provider may pay a model service, which may in turn pay for cloud capacity. Each payment is revenue to its recipient. Adding all of those receipts produces a larger number than the customer's original payment, because intermediate spending appears again as supplier revenue.

This does not make intermediate revenue imaginary. It makes the measurement boundary decisive:

- To estimate **end-customer spending**, count what the customer pays within the defined scope, without adding the suppliers' receipts from that same payment.
- To estimate **model-service revenue**, identify payments received for model services, whether the buyer is an application company, an enterprise or another intermediary. Do not automatically count the application's whole subscription as model revenue.
- To study **each layer's economics**, examine its revenue and costs separately. The resulting layer totals are useful, but they are not independent amounts of final demand.

A market estimate also needs a geography, period, customer definition and treatment of integrated companies. If a cloud provider does not separately disclose its model-service sales, a broad cloud figure cannot be relabeled as model revenue. The same applies to company-wide capital expenditure: it is not automatically spending on a particular model.

## Value is not the same as revenue

The map shows where money can enter a business, not what remains there. A model service may receive usage revenue and incur serving, development, distribution and support costs. An application provider may receive subscription revenue while paying for model calls and customer acquisition. A cloud provider's receipts cover a wider bundle of infrastructure and services than model inference alone.

The timing matters. Training and other development spending can precede revenue; inference and support recur as customers use the service. A low price can attract usage while leaving an unknown margin. A high list price is not proof of a high margin, especially when contracts, utilization and costs are not public. Revenue growth, customer value and cash generation are related questions, not substitutes for one another.

There is no disclosed company margin hiding inside the diagram. Without comparable revenue, usage, cost and allocation data for a particular business, a neat-looking layer cannot tell us where its profit actually sits.

## The customer is not one person

The person using a model, the person choosing it and the person paying for it can have different objectives. A developer might prefer a convenient interface; a security team may care about data handling; procurement may focus on contract terms; management may ask whether the workflow saves enough time to justify the bill.

The UK Government Digital Service's [coding-assistant trial report](https://www.gov.uk/government/publications/ai-coding-assistant-trial/ai-coding-assistant-trial-uk-public-sector-findings-report), published September 12, 2025, provides a useful but bounded example. The trial ran from November 2024 to February 2025; its main analysis used 424 survey responses from users in 31 government departments alongside tool-usage data. The report notes that a month of telemetry was missing and that reported task-level time savings could overlap or be affected by optimism bias. The study is evidence about that trial and its respondents, not proof of a causal return on investment for every buyer. The report was accessed December 27, 2026.

For a market map, this distinction changes the questions. Active users are not the same as paying organizations. A trial is not a renewal. Reported time saved is not the same as realized financial savings after review, integration and subscription costs. None of those measures should be discarded; each answers a different question.

## Where could bargaining power sit?

The following are analytical possibilities, not claims that a named company possesses a durable advantage:

- **Infrastructure:** scarce capacity or long-term commitments could give a supplier leverage. More capacity or alternative providers could weaken it.
- **Models:** a model that performs a difficult task reliably might command a premium. A benchmark lead alone does not establish that buyers cannot switch.
- **Serving:** operational reliability, security, latency and integration can matter independently of the underlying weights. They also cost money to provide.
- **Applications:** distribution and a workflow fitted to customers may retain users even if models are replaceable. Dependence on a single model supplier can also leave an application exposed.
- **Customers:** large buyers may negotiate or use more than one provider, but maintaining alternatives has its own integration and evaluation costs.

Open weights change some switching options without eliminating the costs of hosting, evaluation, security or migration. Proprietary access can package those responsibilities into a service without proving that the provider has a permanent moat. The defensibility question is not whether a label says "open" or "closed"; it is what a particular customer would have to replace, at what cost, and with what loss of performance.

## Assumptions under the picture

A map becomes a judgment only when its assumptions are visible. Four deserve particular scrutiny:

1. **Demand:** usage translates into recurring paid demand, rather than only experiments, bundled features or subsidized access.
2. **Unit economics:** revenue per workload eventually exceeds the relevant serving and support costs, with development costs accounted for over an appropriate period.
3. **Differentiation:** capabilities, distribution, integration or reliability remain valuable enough that customers do not switch solely on price.
4. **Supply:** computing capacity, data, talent and financing remain available on terms compatible with the business model.

These are conditions to investigate, not forecasts or facts established for every provider. They can pull in opposite directions: falling inference costs can expand usage, for example, while competition passes some of the savings to customers. The result depends on quantities, contracts and costs that may not be disclosed.

## What the page cannot show

The map contains no market-share estimates, no private-company margins and no prediction of which layer will capture the most profit. It does not show all regional providers, policy differences or transaction routes. A cloud contract can contain many services; a model can be bundled into a broader product; internal transfers within an integrated company may not be visible. Public reporting frequently stops before the information needed to separate these flows.

Treat the boxes as a checklist for evidence, not as evidence themselves. For any proposed number or competitive conclusion, ask which entity, product, customer, geography and period it covers; then ask what the source actually observes. If those answers are missing, the blank space belongs on the map too.

The next article compares three ways of organizing the business: an independent provider, an integrated cloud platform and an open-weight ecosystem. Each makes a different bet about which relationships and costs it should own.
