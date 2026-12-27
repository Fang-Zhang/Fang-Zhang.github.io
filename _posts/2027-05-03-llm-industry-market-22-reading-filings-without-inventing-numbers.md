---
title: "Understanding an Industry: The Large Language Model Market (22/28): Reading Filings Without Inventing Numbers"
date: 2027-05-03 05:55:01 +1200
categories: [AI, Business]
tags: [llm, ai industry, business models, markets, series]
description: "How to read company financial disclosures without turning cloud revenue or corporate investment into invented model-business numbers."
---

**Where this sits:** Article 22 of 28, in Part VI: Researching the Industry. The previous article mapped public data sources. This one follows company disclosures from the reported line item to the narrower question an LLM researcher wants to answer.

![The four articles in Part VI, with reading filings highlighted as article 22](/assets/pic/llm-industry-market-post-22-stage.png)

*The current stage in the series: moving from finding sources to interpreting company disclosures.*

A large technology company announces that cloud revenue is growing quickly and that it is investing heavily in AI infrastructure. Both statements can be true. Neither tells us how much money its language models made, what those models cost to serve, or whether the model business is profitable.

The problem is not that filings are useless. It is that the company reports according to boundaries that usually differ from the researcher's question. The work begins by keeping those boundaries visible.

![Three disclosure boundaries: company, cloud metric or segment, and model service, each with a different scope](/assets/pic/llm-industry-market-post-22-disclosure-boundaries.png)

*Conceptual map, not a financial statement: the reporting boundaries and metrics vary by company. A model service may appear in several products, not neatly inside one reported line.*

## Start with the question, not the largest number

Suppose the question is: how much revenue did a provider earn by selling access to language models? A useful answer needs at least a company, a period, a product boundary and a revenue definition. An API sale, a consumer subscription with bundled features, and a cloud customer's infrastructure bill are not automatically the same thing.

A public company may disclose consolidated revenue, a broad operating segment, a cross-product cloud metric and a few product-specific growth rates. These are valuable evidence, but they answer different questions. Before using a number, write down:

- **Entity:** the consolidated company, a segment, a product group or a specific service?
- **Period:** a quarter, a fiscal year or a trailing period, ending on what date?
- **Measure:** revenue, gross profit, operating income, cash flow, investment or a growth rate?
- **Composition:** which products are included, and does the company define the metric consistently over time?
- **Missing piece:** is the desired model-specific number actually disclosed, or only included in something larger?

A company's labels are starting points, not universally standardized industry categories. The notes defining them matter as much as the headline number.

## Microsoft: a cloud metric crosses product lines

In the [management discussion and segment note of Microsoft's fiscal 2026 annual report](https://www.microsoft.com/investor/reports/ar26/), the company reports Microsoft Cloud revenue of $214.4 billion for the year ended June 30, 2026, up 27% from the preceding year. It also reports 41% growth for Azure and other cloud services. These are company-reported historical figures, not a forecast.

The definition is decisive. Microsoft Cloud includes Microsoft 365 Commercial cloud, Azure and other cloud services, the commercial portion of LinkedIn, and Dynamics 365. It is a cross-product metric, not a separate statement of LLM sales. Microsoft reports three broad operating segments; Microsoft Cloud spans product categories rather than matching a standalone model segment.

The Azure and other cloud services growth measure is narrower than Microsoft Cloud, but it still combines cloud and AI consumption-based services with other services. A growth rate for that bundle is not a disclosed growth rate for model API revenue. Even if management says demand for AI contributed to a result, that does not allocate the reported dollars among individual models, products or workloads.

The distinction also matters for profitability. Microsoft reports a 66% gross margin for Microsoft Cloud in fiscal 2026 and attributes the decline partly to AI infrastructure investment and growing AI product usage, offset in part by efficiencies. That is a company explanation of a broad metric. It is not the gross margin of an individual model. Gross margin is also not operating margin: the measures have different expense boundaries.

The correct conclusion is informative but bounded: Microsoft disclosed growth across a defined cloud business and described AI-related pressures on that business's gross margin. The report does not turn the 66% figure into an LLM model margin.

## Alphabet: a segment and an earnings-call claim

Alphabet's [third-quarter 2025 earnings call](https://abc.xyz/investor/events/event-details/2025/2025-Q3-Earnings-Call-2025-4OI4Bac_Q9/) gives another example. The chief financial officer reported Google Cloud revenue of $15.2 billion, operating income of $3.6 billion and an operating margin of 23.7% for that quarter. The remarks discussed Google Cloud Platform as well as Workspace and described enterprise AI infrastructure and solutions as contributors to growth.

Management also said its enterprise AI products were generating billions of dollars in quarterly revenue. That is a company claim about a broader collection of offerings, not a precise reported revenue figure for one language model or one API. The cloud segment's operating margin is not a model margin either.

This source is an earnings-call transcript, not the filing itself. It helps explain management's presentation of the quarter; it should be read alongside the corresponding financial statements and segment definitions when those are needed. Its three-month period is not directly comparable to Microsoft's full fiscal-year revenue, and Google Cloud and Microsoft Cloud are not identically defined. A table with both numbers may look tidy while comparing different things.

## Capital spending is not a model's training bill

The cash flow statement answers a different question from the income statement. In the cash flow statement of the same fiscal 2026 annual report, Microsoft lists additions to property and equipment of $115.948 billion for the year ended June 30, 2026. Management discusses investment in facilities, datacenters and computer systems, among other uses.

That cash outflow is a corporate-wide line. It is not a bill for training one model, a measure of model-serving cost, or proof of the revenue generated by those assets. Spending on physical capacity can support multiple products and periods. Some capacity may also involve leases; a single cash-purchase line does not describe every commitment. Capital spending and depreciation answer different timing questions, so subtracting that year's capital purchases from that year's cloud revenue does not produce cloud operating profit.

Alphabet's earnings-call remarks put third-quarter 2025 capital expenditure at $24 billion for the company and said the vast majority went into technical infrastructure. That statement makes infrastructure investment visible, but it does not allocate the sum to a particular model or customer. The company's quarterly spending figure and Microsoft's annual cash-flow line also differ in period and reporting context.

## A narrower company still has more than one business

A foundation-model developer can make the boundaries easier to inspect without making them disappear. In its [full-year 2025 results announcement](https://www.minimax.io/news/minimax-global-announces-full-year-2025-financial-results), MiniMax reported $79.0 million in total revenue for the year ended December 31, 2025. It described $53.1 million from AI-native products and $26.0 million from Open Platform and other AI-based enterprise services. The rounded categories do not add exactly to the rounded total.

That split is more specific than a diversified company's cloud total, but the platform category still includes other enterprise services and the company operates across AI products and modalities. It is not a disclosed language-model API revenue figure. MiniMax also reported a $250.9 million adjusted net loss for the year. Its announcement defines the adjustment by adding back share-based payment expenses, fair value loss on financial liabilities and listing expenses. The adjusted figure is not the same measure as unadjusted net loss or cash burned.

The [first-half 2026 announcement](https://www.minimax.io/news/minimax-announces-first-half-2026-financial-results-1787744160) reported unaudited revenue of $116.6 million for the six months ended June 30, 2026, including $73.9 million from Open Platform and other AI-based enterprise services and $42.6 million from AI-native products. The rounded components sum to $116.5 million. A half-year figure and a full-year figure should not be treated as like-for-like periods; the source itself gives the corresponding prior half-year for year-over-year comparison.

These MiniMax sources are company results announcements. They are useful for tracing disclosed business categories, but this article does not claim to have examined the underlying statutory filing or independently audited the figures.

## Why a big total cannot reveal a small component

Consider an invented cloud business with $100 million in revenue. One possible breakdown is $5 million from model services and $95 million from everything else. Another is $30 million from model services and $70 million from everything else. Both add to the same reported total.

The example is illustrative, not an estimate of any company. Its point is identification: the aggregate alone cannot distinguish the two cases. A model-related growth narrative does not supply the missing split. Even a precise overall growth rate leaves multiple combinations of product growth, prices and mix consistent with the total.

Additional disclosure can narrow the range: a separately defined product line, a quantity and price with compatible scope, or a defensible estimate with explicitly stated assumptions. But each introduces its own checks. A list price is not necessarily the price realized after discounts, and a usage count must cover the same customers, products and period as the revenue being estimated. When the evidence does not support a split, the honest entry is **not disclosed**, not a number reverse-engineered from enthusiasm.

## A practical reading sequence

For an LLM-market question, the following sequence keeps the evidence and the inference apart:

1. Locate the consolidated statements and record the company, currency, period and exact line name.
2. Read the segment note and the definition of any management metric before copying its value. Note whether it is a segment, a product category or a cross-segment measure.
3. Read management's discussion of drivers and risks, identifying company explanations as explanations rather than measured allocations.
4. Check whether revenue, gross margin, operating income, cash flow and capital additions refer to the same scope and period. Do not mix them into an invented model income statement.
5. Record what is not disclosed. If an estimate is necessary, show its assumptions and sensitivity separately from reported facts.

The evidence examined here consists of the specified sections of Microsoft's annual report, Alphabet's earnings-call remarks and MiniMax's company results announcements, accessed on December 27, 2026. These are historical examples; product definitions, reported measures and results can change. They do not establish current model-market shares, unit economics or comparative company profitability.

A filing is most useful when it prevents a confident but unsupported answer. The next article turns from what companies report to what customers reveal about adoption, use and abandonment.
