---
title: "Understanding an Industry: The Large Language Model Market (13/28): Following the Money Through the AI Stack"
date: 2027-04-30 05:55:01 +1200
categories: [AI, Business]
tags: [llm, ai industry, business models, markets, series]
description: "Trace payments between AI applications, model providers, clouds and compute suppliers without mistaking revenue for profit."
---

**Where this sits:** Article 13 of 28, Part IV: Competition and the Distribution of Profits. The previous article explained why market estimates differ. This one follows payments through the organizations that make a model-powered service possible, before asking where profits might accumulate.

![Seven parts of the series, with Part IV highlighted](/assets/pic/llm-industry-market-post-13-stage.png)

*Series map: Part IV shifts from measuring the market to examining competition and the distribution of profits.*

A customer pays for an AI application. The application uses a model. The model runs on computing infrastructure. That infrastructure depends on equipment, power, networks, facilities and people. Every step can involve a different company, or several steps can sit inside the same company.

The customer's bill is therefore not a map of who ultimately earns what. A dollar may appear as revenue for more than one seller as payments move between them. Some payments fund operations today; others buy assets that will be used over years. And the money a business retains after paying one supplier is not automatically profit.

Following the money requires drawing the contracts as well as the technology.

## Start with a transaction, not a sector total

Consider a deliberately invented example. A customer pays an application provider $100. For the work in this example, the application pays a model service $70; that service pays a cloud provider $45; the cloud provider pays a compute supplier $20. The numbers are chosen to make the accounting visible, not to represent typical prices, actual contracts or margins. Assume these are separate firms, no taxes and no other payments in the pictured chain.

![Hypothetical payments of 100, 70, 45 and 20 dollars from customer through application, model, cloud and compute supplier](/assets/pic/llm-industry-market-post-13-flow.png)

*Conceptual illustration, not observed data. The differences shown are residual receipts before other costs, not profits. The simplified chain ignores timing and other transactions.*

The application has $30 left after its model payment; the model service has $25 after the cloud payment; the cloud has $25 after the compute payment; and the compute supplier receives $20. Those amounts add to the customer's $100, but they are not four profit figures. The application still has payroll and other expenses. The model service has development, evaluation and support expenses. The cloud has facilities, electricity, staff and other costs. The supplier has its own production, design and operating costs.

Meanwhile, the sellers' gross receipts are $100 + $70 + $45 + $20 = $235. That is a valid sum of four separate receipts in this example, but it is not $235 of final customer spending. The intermediate payments are recorded again as they travel upstream. Adding revenues can describe activity across business-to-business markets; it cannot by itself measure a single end-customer market.

The model is deliberately incomplete in another way: hardware is often purchased or leased ahead of the workloads it supports, not bought separately for each customer request. A cloud bill for this month's inference and a supplier's equipment sale need not be the same transaction, period or asset. Financing, depreciation, inventories and utilization complicate the real path from customer spending to cash and profit.

## The application is the bill the customer sees

An application can sell a seat, a subscription or usage. Its customer buys an outcome or workflow, not necessarily a raw model call. The application may combine model usage with conventional software, retrieval, human support or other services. An application provider can pay a model company, host available model weights itself, or use models through a cloud platform; one product can use more than one route.

The difference between its customer revenue and its model bill must also fund everything else. If customer usage rises while a subscription price stays fixed, inference spending per customer can rise without a corresponding increase in subscription revenue. Conversely, an application that makes its workflow more efficient may need fewer model calls for the same customer task. Neither possibility tells us any particular provider's actual economics without its usage and cost data.

The visible customer relationship can matter as much as the underlying model: the application decides how the model is presented, which tasks it performs and which other services surround it. That is an analytical possibility, not evidence that applications as a group earn more than their suppliers.

## The model and cloud layers need not be separate bills

A model service may charge an application for inference while paying for infrastructure, or it may distribute access through another platform. The commercial arrangements determine whose invoice the customer sees and which firm records what.

The [Amazon Bedrock FAQ](https://aws.amazon.com/bedrock/faqs/), accessed December 27, 2026, describes one distribution route: certain Bedrock serverless models and Bedrock Marketplace models generate AWS Marketplace bills because third-party providers sell the models as third-party content. For Bedrock Marketplace models, the FAQ says customers accept the provider's stated prices and can deploy the model to a managed SageMaker endpoint. That documents a billing and deployment arrangement; it does not disclose the private division of fees, the cloud's cost, or either party's margin. It also does not establish that every Bedrock model has the same billing arrangement.

In another arrangement, an application might purchase compute directly and deploy a model rather than purchasing a managed model API. The cloud then has a direct customer relationship with the application, and there may be no separate per-request payment to the model developer. That does not mean model development or hosting is free. It means the expense is funded and recorded differently, according to the particular model's terms and the operator's costs.

This distinction matters when comparing model businesses. A fee for hosted inference, a software license and infrastructure usage are not interchangeable measures. To understand the flow, ask who sells the service, who runs it, who sets the price and which costs each contract leaves with the buyer.

## The equipment supplier sells into a broader market

Compute suppliers occupy an upstream position, but their published revenue is not a meter for model-service spending. [NVIDIA's February 25, 2026 fiscal results](https://investor.nvidia.com/news/press-release-details/2026/NVIDIA-Announces-Financial-Results-for-Fourth-Quarter-and-Fiscal-2026/) report $193.7 billion in Data Center revenue for the fiscal year ended January 25, 2026. That is a company-reported figure for a broad data-center business, not revenue from LLMs alone. The same release reports a 71.1% GAAP gross margin for the company as a whole; it is not the Data Center segment's operating margin, a model provider's margin, or profit on any one deployment.

Equipment revenue and model revenue also measure different points in time. A server may support multiple models and customers across its useful life. A provider can buy equipment before it earns the corresponding service revenue. A model developer may rent capacity rather than buy the equipment. Even when a supplier benefits from increased model demand, the public total does not reveal what fraction of a specific model's customer payment reaches that supplier.

## Integration changes the map

The boxes in the illustration are functions, not a claim that every function belongs to a separate company. A cloud provider may also offer an application or develop models. A model developer can sell directly to an application customer and use several infrastructure providers. Internal transfers within an integrated group are not the same as outside sales: consolidated company revenue generally eliminates transactions between entities in the group. That accounting boundary can make a vertically integrated stack look different from a chain of independent sellers even when similar technical work takes place.

Consider two public examples with different scopes. [Microsoft's fiscal 2026 annual report](https://www.microsoft.com/investor/reports/ar26/) reports $214.4 billion in Microsoft Cloud revenue for the year, a category that includes Microsoft 365 Commercial cloud, Azure and other cloud services, commercial LinkedIn, and Dynamics 365. The report says Microsoft Cloud gross margin fell to 66%, citing AI infrastructure investment and growing AI product usage, partly offset by efficiencies. These are broad company-reported measures: neither the revenue nor the gross margin is an LLM-only figure, and the reported margin does not isolate a particular model or transaction.

In China, [Alibaba's March 19, 2026 account of its December 2025 quarter](https://www.alibabagroup.com/en-US/document-1971445322303406080) describes the Qwen model family, a consumer application and a model-as-a-service platform alongside its Cloud Intelligence Group. The company reported RMB 43,284 million, or US $6,190 million, of Cloud Intelligence Group revenue for that quarter. That broad group total is not Qwen model revenue. It shows why the map must allow cloud, models and applications to coexist within an organization; it does not reveal how profits are divided among them.

Integration can reduce the number of external transactions without eliminating underlying costs. It can also make internal allocation harder for an outside reader to observe. Comparing a cloud segment's gross margin with a separate model vendor's operating margin would mix scope and accounting measures, not establish which function captures more value.

## What the public evidence leaves open

The examples above document different positions in the stack and different reporting boundaries. They do not disclose the full economics of a common customer request. In particular, they leave several questions unanswered:

- How much does an application actually pay per completed task, after model selection, retries, discounts and any internal hosting costs?
- What is the effective price and utilization of the model provider's computing capacity, including commitments paid for before demand arrives?
- What share of a cloud provider's equipment, energy and staff costs supports this workload rather than other workloads?
- How do distributor fees, licensing terms and internal transfers allocate revenue and expenses under each contract?
- After research, selling, administration, financing and taxes, which businesses earn a durable return on the capital they employ?

Answering those questions requires compatible data for the same firms, activities and period. A public list price is not the seller's cost. A broad company gross margin is not a model's operating margin. And a large revenue figure is not proof of high economic profit.

## The direction of the arrows

The chain is useful precisely because it separates three questions: what the customer pays, what each seller records, and what remains after all relevant costs. The first can be observed on a bill; the second depends on contracts and accounting boundaries; the third usually requires information outsiders do not have.

Money moves through the stack, but the size of a payment does not reveal the strength of the recipient's position. The next article examines where profits could accumulate, and what evidence would be needed to distinguish bargaining power from a large but costly flow of revenue.
