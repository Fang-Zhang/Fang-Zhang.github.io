---
title: "Understanding an Industry: The Large Language Model Market (27/28): A Worked Market-Size Estimate"
date: 2027-05-05 05:55:00 +1200
categories: [AI, Business]
tags: [llm, ai industry, market sizing, scenarios, series]
description: "Build a reproducible model-service revenue scenario and test the assumptions that drive it."
---

**Where this sits:** Article 27 of 28, in Part VII: From Research to Judgment. The previous article compared three business-model bets. This one turns a defined slice of demand into a numerical estimate, then shows what the result cannot establish.

![Seven-part industry research journey, with Part VII and article 27 highlighted](/assets/pic/llm-industry-market-post-27-stage.png)

*The series moves from mapping the industry to testing a judgment. This article is a worked scenario, not a market forecast.*

A market-size estimate can look authoritative because it has a dollar sign and a decimal point. Neither proves that the underlying population, adoption rate, usage or price was observed.

Consider a deliberately narrow question: how much could a hypothetical group of enterprises spend in one year on direct, usage-priced language-model APIs? The answer below is **$1,458,000**, but only under a specific set of invented assumptions. It is not an estimate of today's global LLM market, the European market, or any particular provider's actual revenue.

The useful result is not the number alone. It is the path from a population to a payer, from a payer to billed tokens, and from billed tokens to revenue that can be counted once.

## Define the market before counting it

The unit of analysis is a **model provider's annual revenue from direct, paid, text-generation API usage** by a hypothetical group of 100,000 eligible enterprises. The model-service provider bills each enterprise directly. The scenario covers one representative model and a full 12-month period with no customer turnover. Currency is US dollars, before tax.

The boundary excludes consumer subscriptions, enterprise assistant seats, application subscriptions, embeddings, image generation, custom contracts, cloud-resold APIs and self-hosted open-weight inference. An enterprise that only uses a third-party application is not counted as a direct API buyer. The application's own provider bill would require a separate population of application companies, not an extra charge assigned to its end customers.

This is a slice of a market, not a definition of every legitimate model-service transaction. A broader estimate could include cloud-resold access or enterprise contracts, but it would need separate data and an explicit revenue-recognition boundary. It cannot simply add the revenue of every participant in the chain.

## Start with evidence, not a borrowed adoption rate

[Eurostat's 11 December 2025 release](https://ec.europa.eu/eurostat/web/products-eurostat-news/w/ddn-20251211-2) reported that 20.0% of covered EU enterprises used at least one of the listed AI technologies in 2025. It also reported that 8.8% used technology to generate written or spoken language. The release's methodology covers selected industries and enterprises with at least 10 employees or self-employed persons; its language-generation category also includes programming code and speech synthesis.

Those are shares of the covered enterprise population, not consecutive steps in a buying funnel. They do not reveal how many firms bought a direct LLM API, how many used a subscription, or what anyone paid. The categories describe technology use, not model-provider revenue. Eurostat does not supply the 100,000-enterprise population or the adoption assumptions below.

For this exercise, every population, adoption and usage input is invented. They illustrate a method; they are not derived from Eurostat's percentages, and the hypothetical population is not assigned to a real country or region.

## Construct the buyer funnel

| Assumption | Illustrative base case | Meaning |
|:--|--:|:--|
| Eligible enterprises | 100,000 | Hypothetical enterprises in the selected universe |
| Generative AI users | 15% | Share of eligible enterprises using generative AI |
| Direct API buyers | 30% | Share of those users buying a paid text-generation API directly from a model provider |
| Billed input per buyer | 100 million tokens per month | Average across direct buyers and the year |
| Billed output per buyer | 20 million tokens per month | Average across direct buyers and the year |

Multiplying the first three rows gives:

```text
100,000 eligible enterprises x 15% x 30% = 4,500 direct API buyers
```

The 30% is conditional on being an adopter. It is not 30% of all enterprises, and it is not a market share for a specific provider. An enterprise with several direct provider accounts is counted once in this illustration; its usage is consolidated across those accounts, with a single illustrative rate applied. In a real estimate, the average must cover the entire counted buyer population, including differences between small trials, large deployments and inactive months.

![Hypothetical funnel from 100,000 enterprises through adoption and direct API purchasing to 4,500 buyers and annual revenue](/assets/pic/llm-industry-market-post-27-funnel.png)

*Illustrative base case. The population, conversion rates and token volumes are invented; the price is the historical Cohere example described below. The diagram does not measure a real market.*

## Turn tokens into dollars

The price reference is [Cohere's Command R model page](https://docs.cohere.com/docs/command-r), captured on 27 December 2026. For model ID `command-r-08-2024`, the page listed **$0.15 per million input tokens** and **$0.60 per million output tokens**. These are one model's published rates at that access date, not a weighted average for the industry or a promise of future prices. The scenario applies them uniformly as a simplifying proxy; it does not claim that all providers charge those rates or that their customers pay them in practice.

For one average buyer in one month:

```text
Input:  100 million / 1 million x $0.15 = $15
Output:  20 million / 1 million x $0.60 = $12
Monthly total per buyer                    = $27
```

For all 4,500 buyers over 12 months:

```text
4,500 buyers x $27 per buyer per month x 12 months
= $1,458,000 per year
```

This treats each token volume as **billed** usage, not simply tokens observed in an application log. [Cohere's pricing explanation](https://docs.cohere.com/docs/how-does-cohere-pricing-work), also captured on 27 December 2026, distinguishes billed from overall token counts and describes different input and output prices. It also distinguishes free trial usage. This scenario excludes free usage, discounts, minimum commitments and other contract adjustments. Those omissions make the calculation transparent, not necessarily realistic.

If a buyer's annual usage is seasonal, the monthly quantities should be annualized from the actual months rather than assumed constant. If some tokens are billed at different rates, split the volume by rate. A rate card is a price input; it is not evidence of provider costs, gross margin or realized revenue.

## Change one assumption at a time

The base case makes several uncertain inputs look precise. Holding everything else fixed shows their effect on the annual result:

| Change from base case | Annual revenue | Difference from base |
|:--|--:|--:|
| None | $1,458,000 | -- |
| Adoption falls from 15% to 7.5% | $729,000 | -50% |
| Both input and output usage per buyer fall by half | $729,000 | -50% |
| Both token prices fall by half | $729,000 | -50% |
| Direct API buying falls from 30% to 20% of adopters | $972,000 | -33.3% |

Each row changes one input or one paired group, not all of them at once. The result is linear in buyer count, token volume and price when the other factors are held fixed. This arithmetic does **not** establish that a real price decline leaves usage unchanged. Buyers may respond, the mix of models may change, and adoption, usage and discounts may move together.

A second view changes several inputs at once. All three cases use the same hypothetical 100,000-enterprise population, 12 months and captured price pair. The token figures are monthly billed tokens per direct buyer.

| Illustrative case | Adoption | Direct API share of adopters | Input / output per month | Buyers | Annual revenue |
|:--|--:|--:|:--|--:|--:|
| Low | 5% | 20% | 25M / 5M | 1,000 | $81,000 |
| Base | 15% | 30% | 100M / 20M | 4,500 | $1,458,000 |
| High | 30% | 40% | 300M / 60M | 12,000 | $11,664,000 |

These are constructed combinations, not confidence intervals or probability-weighted forecasts. There is no evidence here that the low and high inputs are plausible bounds, nor that higher adoption necessarily accompanies higher usage. Their purpose is to expose the compounding effect of assumptions.

## Count the transaction at the chosen boundary

Suppose an enterprise pays an application company for a subscription, and that application company pays a model provider for API calls. Both payments may be real, but they describe different markets. For application revenue, count the subscription. For model-service revenue, count the API payment by the application company, if that company is inside the chosen buyer population. Adding both payments and calling the sum end-customer spending on model services would count part of the same chain twice.

The same caution applies to cloud distribution. A cloud customer's gross bill, a provider's contractual share and the cloud's retained amount are not interchangeable. Without the relevant contracts and accounting policies, a public bill alone does not establish how much each party recognizes as revenue. The worked scenario avoids that uncertainty by including only direct provider invoices; it consequently omits genuine model usage sold through other channels.

## What would turn the scenario into an estimate?

The next step is not to add more decimal places. It is to replace assumptions with evidence matching the same boundary:

1. **Population:** count eligible enterprises by region, size and industry, making sure each enterprise appears once.
2. **Adoption and purchasing:** separate any generative AI use from paid direct API purchasing; measure the conditional rate for the same population and period.
3. **Usage:** obtain distributions of billed input and output tokens per paying buyer, including zero-use months, rather than assuming a single representative customer.
4. **Realized prices:** account for model mix, discounts, free tiers, contracts and currency conversion; a list price is a starting point, not an invoice sample.
5. **Coverage:** estimate direct providers, resellers and application-company buyers in mutually exclusive segments, then reconcile transactions at the selected boundary.

Each replacement needs a date, denominator and source. If the evidence covers only large enterprises or one country, the result should say so rather than silently becoming a global number. If customer counts or bills are unavailable, the uncertainty belongs in the conclusion.

The central lesson is straightforward: a market number is a model of who pays for what, not merely a large number multiplied by a price. The final article brings the series together by separating what the available evidence can support from what remains unobservable.
