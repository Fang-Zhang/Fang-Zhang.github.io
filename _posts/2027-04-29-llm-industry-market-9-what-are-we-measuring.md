---
title: "Understanding an Industry: The Large Language Model Market (9/28): What Are We Measuring?"
date: 2027-04-29 05:55:00 +1200
categories: [AI, Business]
tags: [llm, ai industry, business models, markets, series]
description: "A practical boundary for measuring language-model services without confusing them with applications, infrastructure, or the whole AI economy."
---

**Where this sits:** Article 9 of 28 begins Part III: How Big Is the Market? The previous article examined the cost of serving a model. This article defines the market to be measured before attempting to put a number on it.

![The seven parts of the series, with Part III, market size, highlighted](/assets/pic/llm-industry-market-post-9-stage.png)

*The current position in the series. The next step is measurement, not a forecast.*

A company pays for a writing assistant. The assistant's developer pays for model calls. The model service pays for computing capacity. Each payment is real. Adding all three produces a number, but what does that number describe?

It is not automatically the amount customers spend on AI applications. Nor is it automatically the revenue earned by model developers. It is a sum of transactions at different points in a supply chain. Before asking whether the language-model market is large or small, decide which transaction is inside the market and which belongs to a different question.

## Four different markets hiding in one sentence

The phrase "AI market" can refer to products that are purchased for very different purposes. A useful starting map separates four boundaries:

| Boundary | What is being purchased? | Example | Important exclusion |
| --- | --- | --- | --- |
| Model services | Access to a language or closely related multimodal model as a service | A developer pays for model API calls | The full price of an application built on those calls |
| End-user applications | Software or services used to accomplish a task, with a model inside | A company buys an AI-assisted writing application | The application vendor's model bill is not a second final-customer purchase |
| Infrastructure | Computing, storage, networking and related services used to build or run systems | A developer rents computing capacity to serve a model | The entire cloud bill is not model-service revenue |
| Broad AI | A wider collection of AI-related goods and services | A definition might include software, hardware and services | The boundary depends on the publisher's stated definition |

These are analytical categories, not mutually exclusive corporate departments. A cloud company can sell model access, infrastructure and applications; an independent application company can buy services from another provider. A customer can buy both a direct model subscription and an application. The same firm appearing in two categories is not a reason to count the same transaction twice.

Even the product is not always neatly divisible. A multimodal model can accept text and images, and a product bundle can combine a general-purpose assistant with conventional software. The question is not whether these products are "really AI." It is which portion, if any, the selected definition includes and what evidence exists to separate it.

## A working boundary for this series

For the market-sizing exercises that follow, the central measure is **revenue from access to language and closely related multimodal models as services**. Think of API usage, managed model endpoints and subscriptions whose principal product is direct access to a general-purpose model or assistant. A service can be sold directly by its model developer or through a cloud platform; the functional product, rather than the seller's corporate label, determines the category.

This definition includes access sold to developers and businesses as an input as well as direct access sold to end users. It does not claim that these are all final purchases. It excludes the full price of task-specific downstream applications, separately billed general cloud infrastructure, chips and the whole price of a larger software suite merely because it contains an AI feature. Separate estimates of those categories can be useful; they answer different questions.

A model used internally by the organization that built it presents a measurement problem. If no external model-access sale takes place, an internal transfer price or the value of the model's contribution to another product is not an observed external model-service transaction. Usage can be substantial while revenue under this particular boundary is zero. Conversely, an open-weight model can be served commercially by an independent host: the relevant service sale can exist even if no model-access fee is paid to the original developer.

The boundary still needs decisions at the edges. Does a voice assistant built on a multimodal model qualify as direct model access, or is it a specialized application? Is a hosted model endpoint priced together with dedicated machines a single service or two separately identifiable charges? A reproducible estimate records its classification rule, flags ambiguous bundles and reports how their treatment changes the answer. It does not pretend the categories come printed on invoices.

## The same chain, different totals

Consider a deliberately invented annual example. A customer pays a writing-application company $100. The application company pays a model-service provider $40. The model-service provider pays a cloud provider $15 for the computing in this simplified chain. Assume no other transactions, taxes or intermediaries for this illustration.

![Illustrative payments of $100 from customer to application, $40 from application to model provider, and $15 from model provider to cloud](/assets/pic/llm-industry-market-post-9-flow.png)

*Invented amounts, not observed market data. The arrows show separate payments within one simplified annual chain.*

The customer spent $100 on the application. The model-service transaction was $40. The cloud transaction was $15. Adding the three gives $155 of gross transactions across these selected layers, but that is not $155 of final customer spending. The intermediate purchases are part of what it takes to supply the application.

Subtracting only the depicted chain purchases leaves $60 at the application layer, $25 at the model-service layer and $15 at the cloud layer. Those amounts sum to $100, but they are **not profits**: the companies may also pay staff, rent, energy suppliers and others. Nor is this a full national-accounts calculation. The [U.S. Bureau of Economic Analysis](https://www.bea.gov/resources/learning-center/what-to-know-industries) distinguishes gross output from value added, which subtracts intermediate inputs; its explanation of why gross output can count inputs at multiple stages provides the accounting intuition here.

There is nothing inherently wrong with measuring gross revenue at each layer. The mistake is labeling their sum as if it were the final amount paid by customers or as if every dollar represented a different unit of demand. If the cloud company also bills the final customer separately, that is another transaction and should be represented explicitly rather than assumed away.

## A marketplace complicates the invoice

In practice the seller, model developer and infrastructure provider may not be the same entity. [Amazon Bedrock Marketplace](https://aws.amazon.com/bedrock/marketplace/) describes a catalog where developers can subscribe to models, deploy them on managed endpoints and use shared APIs. In its [Marketplace launch explanation](https://aws.amazon.com/blogs/aws/amazon-bedrock-marketplace-access-over-100-foundation-models-in-one-place/), AWS describes a software fee to a third-party model provider, which can be zero, and a hosting fee based on the endpoint instances selected. This is a description of that Marketplace arrangement, not a rule for every model available on Bedrock.

The measurement consequence is immediate. The total bill can contain a model-related fee and a hosting charge. Counting the whole bill as model revenue would overstate the narrow model-service boundary if the hosting charge is separately identifiable. Counting the fee again when discussing the developer's share would also mix a customer transaction with a downstream distribution of that transaction.

Financial reporting adds another distinction: the amount a customer pays, a marketplace's reported revenue, and a model developer's reported revenue need not all be identical. Contracts and applicable accounting determine whether a party reports a gross amount or a net fee. Without those details, a catalog listing or a shared API does not reveal the revenue split. A market estimate based on customer spending should say so; one built from recognized seller revenue must reconcile overlaps and accounting treatment before adding companies together.

[Google Cloud's Model Garden](https://cloud.google.com/model-garden) illustrates a related classification problem: its catalog describes first-party, open and third-party models, including products for modalities beyond language. A count of catalog entries is not a count of paying customers, and a catalog for several modalities is not automatically a language-model revenue figure. These company product descriptions establish how offerings are presented, not their market shares. They were accessed on December 27, 2026; product arrangements can change.

## Why a cloud segment is not the model market

Corporate disclosures often provide a real number at a boundary broader than the one the analyst wants. That number is evidence, but it does not become a narrower number by changing its label.

In its [third-quarter 2025 earnings call](https://abc.xyz/investor/events/event-details/2025/2025-Q3-Earnings-Call-2025-4OI4Bac_Q9/), Alphabet reported $15.2 billion in Google Cloud revenue for the quarter. Its discussion covered AI infrastructure and AI solutions alongside core cloud services and Workspace. That is a company-reported cloud-segment figure for a particular quarter, not disclosed worldwide language-model-service revenue.

Similarly, [Alibaba's May 2025 results announcement](https://www.alibabagroup.com/en-US/document-1859811057615241216) reported RMB30,127 million in Cloud Intelligence Group revenue for the March quarter, alongside discussion of public cloud and AI products. The announcement also discusses the Qwen model family and an AI coding assistant. These businesses show how infrastructure, models and applications can sit within a wider group, but the segment figure does not isolate a language-model-service total.

The periods and currencies in these examples differ, and the companies' segment definitions need not match. Adding the figures would not produce a global model-market estimate. Subtracting an imagined non-AI share would not solve the problem either. The missing allocation is something to investigate or model explicitly, not a fact supplied by the segment total.

## Write the measurement contract first

A market-size figure should come with enough information for another reader to reproduce its boundary. For this series, a proposed measurement contract would specify:

1. **Product:** externally sold access to language and closely related multimodal models as services, with explicit rules for bundles and assistant subscriptions.
2. **Customer and transaction:** a model-service purchase, whether the buyer uses it directly or embeds it in another product; downstream application purchases are a separate measure.
3. **Geography and period:** for example, worldwide sales during a named calendar year. Customer location, seller location and currency conversion must be defined rather than mixed.
4. **Revenue basis:** customer spending or recognized provider revenue; gross versus net treatment, taxes, refunds and currency conventions must be stated.
5. **Attribution:** count a distributed model service once under the chosen transaction basis; distinguish any separately billed infrastructure and avoid adding developer receipts to the same gross marketplace sale.
6. **Coverage and uncertainty:** identify excluded internal use, unpaid usage, bundled features, unavailable private-company revenue and any allocation assumptions.

This is a specification for research, not a claim that the necessary data are already public. The choice between customer spending and recognized revenue matters especially across resellers. Calendar-year figures, a run rate derived from one quarter, funding raised and cumulative contract commitments are different quantities and should not be substituted for one another.

## What the boundary does and does not tell us

The author's reading is that there is no single privileged size for "the AI market." There are useful sizes for particular questions. An application investor might care about end-user software spending; a cloud operator may care about infrastructure demand; a model provider may care about spending on model access. The figures will overlap economically because the products depend on one another, even when their transactions can be separated.

The sources above were examined for the specific product and accounting descriptions cited: the BEA industry overview, the AWS Marketplace overview and launch explanation, the Google Cloud catalog, the Alphabet earnings-call discussion and the Alibaba results announcement. They do not establish global market size, the share captured by any provider, or the private cost of serving a model. The numerical chain is an illustration, not a sample of actual invoices.

Defining the boundary does not produce the answer. It prevents a plausible-looking answer from quietly changing the question. The next article works from the top down, starting with broader customer budgets and asking what must be excluded before they can support a model-service estimate.
