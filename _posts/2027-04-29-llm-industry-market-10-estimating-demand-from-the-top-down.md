---
title: "Understanding an Industry: The Large Language Model Market (10/28): Estimating Demand from the Top Down"
date: 2027-04-29 05:55:01 +1200
categories: [AI, Business]
tags: [llm, ai industry, business models, markets, series]
description: "How to narrow a broad population into an LLM-services demand scenario without mistaking adoption for revenue."
---

**Where this sits:** Part III, How Big Is the Market? Article 10 of 28. The previous article separated model services from applications and infrastructure. This one starts with a broad customer population and works down toward a clearly defined slice of model-service revenue.

![Seven stages of the series, with Part III, market size, highlighted](/assets/pic/llm-industry-market-post-10-stage.png)
*The series map is a conceptual illustration; this article examines top-down demand.*

A large number can be a useful starting point and a misleading answer. Suppose a report finds that many companies use artificial intelligence. Multiplying that share by the number of businesses and a subscription price produces a market figure quickly. It also quietly assumes that every company in the count uses a language model, pays for it, buys at that price and sends all of its spending to a model provider.

Those are separate questions. A top-down estimate makes the steps visible: start with a defined population or budget, narrow it to the relevant customers, estimate their spending, and attribute that spending to the layer being measured. The result is only as informative as the bridges between those steps.

## Start with the market, not the largest number

Define the target before collecting numbers. Here the target is annual revenue from language-model services, including model access sold through an application provider, in a specified customer segment. It is not the value of all AI-enabled software, the revenue of cloud platforms, or the economic value created by using a model.

Two common starting points are a count of potential customers and a pool of software spending. Both require filters.

With a customer count, the filters might ask: how many organizations are in scope; how many have a relevant use; how many pay; how much do they spend; and what part of that spending reaches a model-service provider? With a software budget, the filters ask which spending can realistically move to relevant applications, how much is incremental rather than replacing existing software, and what share belongs to model services rather than application features, integration or other costs.

Neither route supplies those shares by itself. A budget can constrain a scenario, but only if its definition covers the intended purchases. A company's existing software budget, for example, is not automatically a hard ceiling on a new category of spending. Conversely, including every dollar of software expenditure as potential LLM revenue would treat unrelated purchases as if they were model demand.

## What an adoption rate actually counts

A useful real-world anchor comes from [Eurostat's 11 December 2025 release](https://ec.europa.eu/eurostat/web/products-eurostat-news/w/ddn-20251211-2). Its 2025 survey reported that 20.0% of EU enterprises in scope used at least one of the listed AI technologies, while 8.8% used AI to generate written or spoken language. The technology definition also includes generating programming code and speech synthesis. The population covers enterprises with at least 10 employees or self-employed persons in specified economic activities; it does not cover every business in Europe.

The 8.8% figure is closer to this article's subject than the broad 20.0%, but it is still not an LLM revenue figure. The category is not confined to language-model services. The survey measures use by enterprises, not how much each enterprise paid, whether access was free, or which supplier received the money. Enterprises can use more than one technology, so category percentages cannot simply be added to count distinct customers.

The denominator matters as much as the percentage. An enterprise-level adoption share gives each counted enterprise a place in the denominator; it is not the percentage of employees using a tool, the percentage of software budgets allocated to it, or a revenue-weighted adoption rate. A large organization and a small one can both count as users even if their spending differs substantially.

This distinction is not limited to Europe. The abstract of a [World Bank working paper published in August 2026](https://thedocs.worldbank.org/en/doc/ec0b4de6941eb645d2ef5d99a6e43799-0050062026/) describes nationally representative surveys of 4,205 firms across India, Jordan, Kenya, Mexico, Nigeria, Thailand and the United States. The authors report that AI adoption rose between 2024 and 2025 while sophisticated uses remained more concentrated. The abstract speaks about adoption and use, not model-provider revenue. It does not justify applying one spending figure to every firm across those economies.

Survey design can also prevent apparently direct international comparisons. [Japan's 2025 information and communications white paper](https://www.soumu.go.jp/johotsusintokei/whitepaper/eng/WP2025/pdf/11-chap1_sec2.pdf), in its section on company use, reports 55.2% for generative AI use in business in Japan. Its footnote says the estimate is based on respondents who knew their company's AI-use policy and reported some business use. That is not the same denominator or question as Eurostat's enterprise measure. Neither percentage should be inserted into a single global revenue calculation without resolving those differences.

## A worked top-down funnel

The following is a deliberately invented scenario, not an estimate of the EU market or a forecast. Imagine 10,000 enterprises in a hypothetical segment resembling the population covered by the Eurostat survey. Use the reported 8.8% language-generation figure only as a numerical proxy; the other inputs are invented assumptions for one year:

| Step | Input | Result |
| --- | --- | --- |
| In-scope enterprises | 10,000 | 10,000 |
| Use language-generation AI | 8.8% of enterprises | 880 users |
| Pay for a relevant application | 50% of those users, assumed | 440 paying enterprises |
| Annual application spending | $12,000 per payer, assumed | $5.28 million |
| Model-service share | 35% of application spending, assumed | $1.848 million |

![An illustrative five-step funnel from 10,000 enterprises to 1.848 million dollars in model-service revenue](/assets/pic/llm-industry-market-post-10-funnel.png)
*Conceptual scenario, not observed revenue: only the 8.8% is a reported survey figure; the population and financial inputs are invented.*

The arithmetic is 10,000 times 0.088 times 0.50 times $12,000 times 0.35, or $1.848 million. The 35% is an assumed allocation of application spending to model-service revenue, not a measured model-provider margin. It would have to be supported by actual contracts or other evidence before the result could be presented as a market estimate.

Notice the boundary: the $5.28 million is assumed end-customer application spending. The $1.848 million is the portion assumed to become model-service revenue. Adding them would count the same transaction chain twice. If a cloud intermediary also resells that model access, its gross invoice cannot automatically be added again as new end-customer demand.

The funnel also excludes consumers, smaller firms outside the specified starting population, government and organizations that pay a model provider directly rather than through the hypothetical application. It treats all payers as having the same annual spend. It is therefore not a complete market estimate, an upper bound or a lower bound. It is a demonstration of how a result depends on assumptions.

## Where overestimation enters

The most obvious shortcut is to use the 20.0% broad AI figure as if every user bought an LLM application. In the hypothetical population that would imply 2,000 enterprises. At the assumed $12,000 each, the calculation produces $24 million in application spending before any model-service attribution. It is not comparable to the $1.848 million model-service figure: the technology category, assumed payer count and revenue layer all differ.

Other inflation can be less visible:

- **Treating a trial as a paid account.** Use is evidence of activity, not evidence that an organization buys a subscription or an API contract.
- **Turning every employee into a seat.** An enterprise reporting use does not reveal the number of employees with paid access, much less the number actively using it.
- **Counting a bundle at full value.** An AI feature can be included in a broader product. Allocating the whole invoice to the model service would credit it with unrelated software value.
- **Applying the same rate everywhere.** The relevant customer base, affordability and use cases can vary across countries, industries and firm sizes. A single percentage conceals those differences.
- **Stacking optimistic shares.** A high adoption rate, a high payer conversion, a high annual spend and a high attribution share compound. A precise-looking result can be driven entirely by guesses.

Overestimation is not the only danger. Excluding direct API customers, overlooking embedded purchases or applying a survey of larger firms to an incomplete universe can understate demand. The point of the funnel is not to guarantee a conservative number; it is to expose the mechanisms behind the number.

## Sensitivity is more useful than false precision

Hold the illustrative population, 8.8% use proxy, $12,000 annual application spending and 35% model-service allocation constant. If the assumed share of users who pay is 25%, the result is $924,000. At 50%, it is $1.848 million; at 75%, it is $2.772 million. These are arithmetic outcomes of three invented assumptions for payer conversion, not observed low, central and high market forecasts.

Changing one input at a time reveals what drives this simple model, but it does not capture relationships among inputs. Larger customers might have both higher adoption and higher spending. Pricing and usage can change together. A credible estimate would segment customers, document why each assumption applies, and test combinations rather than present a single unqualified total.

The evidence inspected here consists of the relevant Eurostat release and methodology notes, the World Bank paper's abstract, and the company-use section and footnote in Japan's white paper. None supplies the hypothetical payment, spending or attribution assumptions. The figures are historical observations or illustrations, not current prices or a forecast for the article's publication date.

Top-down research is valuable because it disciplines the question before it produces an answer. The next article approaches demand from the other direction: customers, usage and prices, built up from explicit assumptions rather than narrowed down from a broad population.
