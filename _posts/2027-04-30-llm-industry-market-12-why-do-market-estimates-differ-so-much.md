---
title: "Understanding an Industry: The Large Language Model Market (12/28): Why Do Market Estimates Differ So Much?"
date: 2027-04-30 05:55:00 +1200
categories: [AI, Business]
tags: [llm, ai industry, business models, markets, series]
description: "Compare AI market forecasts by boundary, vintage, horizon and revenue attribution, and trace the risk of double counting."
---

**Where this sits:** Article 12 of 28, Part III: How Big Is the Market? The previous article built demand from customer and usage assumptions. This one explains why published estimates can disagree even before their forecasts are tested.

![Seven-part series map highlighting Part III, market size.](/assets/pic/llm-industry-market-post-12-stage.png)
*The series map is a conceptual illustration; this article completes the market-sizing part.*

A forecast can be meticulously calculated and still answer the wrong question. An estimate of spending on AI-capable smartphones, servers, software and services is not an estimate of revenue earned by large language model providers. Nor is the economic value created by a customer necessarily the amount that customer pays for a model.

The difficulty is not just that forecasters disagree about the future. Their totals may cover different buyers, products, years and transactions. Before asking which estimate is most credible, ask what would have to be true for two estimates to measure the same thing.

## Start with the label, then inspect the contents

Consider two releases from Gartner, a technology research firm. In March 2025, Gartner forecast [worldwide generative AI spending of $643.860 billion in 2025](https://www.gartner.com/en/newsroom/press-releases/2025-03-31-gartner-forecasts-worldwide-genai-spending-to-reach-644-billion-in-2025/). Its published table included $398.323 billion for devices and $180.620 billion for servers, alongside software and services. The release discusses AI-capable smartphones and PCs as well as servers. Adding its two hardware rows gives about 89.9% of the table's total; the accompanying prose says 80%, so the table calculation and the prose should not be treated as identical.

In September 2025, a separate Gartner release forecast [worldwide spending of $14.2 billion on generative AI models and $1,478.634 billion on AI overall in 2025](https://www.gartner.com/en/newsroom/press-releases/2025-09-17-gartner-says-worldwide-ai-spending-will-total-1-point-5-trillion-in-2025). Those figures come from the same table but describe very different categories. The broad total includes applications, services, infrastructure and devices. The public release does not provide enough detail to turn the model category into a precise estimate of LLM-only API revenue.

The broad total is roughly 104 times the model row. That ratio is not evidence that model companies capture exactly one part in 104 of AI spending. It compares a defined row with the firm's much broader published total, which the release does not fully explain in terms of transaction-level overlap. Both figures were forecasts, not observed 2025 outcomes. They also came from the September release, not from the March forecast, whose scope and vintage differ.

The lesson is not that the larger forecast is wrong. It answers a broader question. A reader interested in model services needs the definition and methodology of that narrower category, not a division of a headline about the whole technology stack.

## The year of the forecast is not the year being forecast

Forecasts also change as their authors revise assumptions. In [October 2023, IDC projected $143 billion in worldwide enterprise spending on generative AI solutions in 2027](https://www.idc.com/resource-center/press-releases/idc-forecasts-spending-on-genai-solutions-will-reach-143-billion-in-2027-with-a-five-year-compound-annual-growth-rate-of-73-3/). In [December 2023, IDC updated its projection for that same target year to $151.1 billion](https://www.idc.com/resource-center/press-releases/idc-forecasts-spending-on-genai-solutions-will-double-in-2024-and-grow-to-151-1-billion-in-2027/). The difference is $8.1 billion, or approximately 5.7% of the October figure.

Both releases describe a broad enterprise implementation category that includes software, related infrastructure and IT and business services; neither number should be presented as model-provider revenue. The public releases do not fully explain the revision, so attributing it to a particular change in adoption, prices or methodology would be speculation. The two releases make a narrower point: even with a common target year and an apparently similar broad category, a later vintage can produce a different estimate.

Comparing IDC's 2027 projection with Gartner's March 2025 projection is less straightforward still. The organizations, release dates, target years and stated coverage differ. Their numerical gap cannot be assigned to any one of those factors from the public releases alone. A later target year does not automatically make a forecast larger, and a larger headline does not prove a faster-growing market.

A compact comparison starts with five fields:

1. **Object:** model services, applications, infrastructure, all AI spending, or economic value created?
2. **Population:** which countries, buyers and types of use are included?
3. **Period:** a single year's spending, a cumulative multi-year total, or a run rate at one point in time?
4. **Vintage:** when was the estimate made, and was it subsequently revised?
5. **Accounting:** are sales gross or net of resellers and intermediate purchases? Are bundled products counted in full or only in part?

If a report does not disclose an answer, mark the field unknown. A precise-looking number does not fill a missing definition.

## One dollar can appear at several layers

A model service is often an input into another product. The following example is invented to show the accounting, not to estimate actual industry margins or spending.

![Illustrative flow from a customer paying an application firm, which pays a model provider, which pays a cloud provider; receipts total $155 while the final customer pays $100.](/assets/pic/llm-industry-market-post-12-double-counting.png)
*Conceptual example with invented annual amounts. The figures describe three transactions in one simplified chain, not three independent final customers.*

A customer pays an application firm $100. The firm pays a model provider $40, and the model provider pays a cloud provider $15. The firms' receipts sum to $155, but the final customer's payment is $100. Adding every receipt and calling the result final-customer spending counts parts of the same chain more than once.

That does not make the $40 model sale or the $15 cloud sale imaginary. Each is a genuine transaction in its own market. Gross receipts across the layers can be useful for studying supplier activity, provided the resulting $155 is labeled as a sum of transactions rather than as the size of the final-customer market.

With no other purchased inputs in this simplified example, the application firm's value added is $60, the model provider's is $25, and the cloud provider's is $15: together they sum to $100. Value added is not profit; wages and other production costs still have to be considered. Actual accounting also has to deal with other inputs, taxes, imports, inventories and timing. The [U.S. Bureau of Economic Analysis explains](https://www.bea.gov/resources/learning-center/what-to-know-industries) why gross output can count inputs at multiple production stages, while value added subtracts intermediate inputs. The example applies that distinction to a hypothetical chain; it is not an official national-accounts estimate.

Reselling adds another complication. A cloud marketplace might bill a customer for a third-party model, while the model developer receives part of that payment. The bill does not by itself reveal whether a particular market study attributes the whole transaction to the cloud platform, to the developer, or splits it between them. The answer depends on the measurement question and the contracts and accounting available to the researcher. Gross billings, recognized revenue and developer proceeds are not interchangeable labels.

## Different ways to use a model create different records

An API transaction produces a visible vendor payment if the data can be obtained. A model embedded in an application may appear only as part of the application price. A model run on an organization's own infrastructure can create spending on compute and staff without a separate per-request model-provider payment.

These are not merely theoretical routes. In its [April 2025 Qwen3 announcement](https://www.alibabagroup.com/en-US/document-1853940226976645120), Alibaba said its models were freely available to download and that API access through its Model Studio platform would follow. That company announcement establishes distribution options at the time, not the revenue, deployment costs or current adoption of those options. A download is not a paid API transaction, and free weights do not make compute, integration or operation free.

Geography adds another measurement choice. A study may classify a sale by the buyer's location, the seller's location, the billing entity or the place infrastructure operates. Each can answer a different question; mixing them can misplace revenue or count an international transaction twice. Global comparisons also need consistent currency conversion and a clear statement of which regions and distribution channels are covered. Without the underlying methodology, a regional total is not a complete map of where model value is created.

## Why a good estimate has a range

Even after definitions match, uncertainty remains. An application can substitute a smaller model, batch requests, cache repeated inputs or negotiate a different contract. More usage need not produce proportionally more revenue if the effective price changes. Conversely, a model provider can sell subscriptions, reserved capacity or enterprise contracts that do not appear in a simple token-count calculation. Bundling can obscure the portion attributable to the model itself.

A useful comparison therefore separates three kinds of disagreement:

- **Boundary disagreement:** the estimates count different products or buyers. Reconcile categories before comparing growth.
- **Measurement disagreement:** the estimates intend to count the same thing but use different samples, reporting conventions or assumptions about undisclosed sales. Document what each can actually observe.
- **Forecast disagreement:** after aligning the first two, the estimates make different assumptions about adoption, usage, pricing or the future mix of products. Compare scenarios rather than treating one point estimate as a measurement.

These categories can coexist. A public press release rarely supplies enough detail to produce a complete bridge between competing forecasts. In that case the honest bridge includes an unresolved remainder, not a fabricated adjustment.

## What the public evidence supports

The Gartner releases show how much a broad AI spending total can differ from a model category in a named forecast; IDC's releases show that an estimate for the same target year can change between forecast vintages. Neither comparison identifies the true size of the LLM market. The sources examined here were the linked public releases and the BEA explainer, not the firms' underlying paid datasets or full forecasting models. Figures are attributed to their original publication dates and were accessed on 27 December 2026; product and market definitions can change.

A market estimate is a measurement contract: it specifies the transaction, population and period before supplying a number. The next article follows payments through the AI stack to examine how those transactions connect, without mistaking total spending for the profits kept at each layer.
