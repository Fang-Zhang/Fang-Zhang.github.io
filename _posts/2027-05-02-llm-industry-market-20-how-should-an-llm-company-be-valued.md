---
title: "Understanding an Industry: The Large Language Model Market (20/28): How Should an LLM Company Be Valued?"
date: 2027-05-02 05:55:02 +1200
categories: [AI, Business]
tags: [llm, ai industry, business models, markets, series]
description: "Private financing prices, comparable multiples, and discounted cash flows answer different questions about the value of an LLM business."
---

**Where this sits:** Article 20 of 28, in Part V: A Changing Industry. The previous article examined indicators of adoption and investment. This one asks what those indicators can, and cannot, tell us about the value of an LLM company.

![Seven-part series map highlighting Part V and article 20](/assets/pic/llm-industry-market-post-20-stage.png)

*Conceptual map of the series. The highlighted stage is this article.*

A company can raise billions, increase revenue rapidly, and still leave a basic question unanswered: what future cash can its owners expect to receive?

A financing valuation is one answer to a narrower question. A revenue multiple is a comparison. A discounted cash-flow model is a set of forecasts and assumptions translated into a present value. They are related, but they are not interchangeable. In an industry that combines foundation models, applications, cloud distribution, and expensive research, confusing them can make a precise number look more informative than it is.

The company disclosures below are historical observations, not current prices. Sources were accessed on December 27, 2026. The worked valuations and ownership examples are invented to explain the mechanics; they do not estimate the value of any real company and are not investment recommendations.

## A financing price is not the whole balance sheet

On February 27, 2026, [SoftBank announced](https://group.softbank/en/news/press/20260227) an agreement to invest $30 billion in OpenAI Group PBC in three tranches. Its announcement specified a $730 billion pre-money valuation and preferred shares that would automatically convert into common shares on an IPO or related listing transaction. The agreement was subject to closing conditions. On October 1, [SoftBank reported](https://group.softbank/en/news/press/20261001) that it had completed the $30 billion investment; it reported cumulative investment of $64.6 billion and an approximately 13% ownership interest at that date.

Those figures describe a transaction and an investor's reported position. They are not annual revenue, model-serving profit, or a continuously traded market price. Nor does dividing cumulative historical investment by the later ownership percentage recover a valid single-round valuation: the investment spans transactions at different times and terms. SoftBank's announcement identifies OpenAI Group PBC as the investment target; it does not isolate a value for language-model API operations.

For a different private company, [Cohere announced](https://cohere.com/blog/august-2025-funding-round) in August 2025 that it raised $500 million at a $6.8 billion valuation. That announcement does not specify in the passage examined whether the stated valuation is pre-money or post-money. The amount raised cannot simply be divided by the headline to establish the investors' ownership. The figure is also a historical financing valuation, not proof of what any share would sell for today.

The basic distinction is straightforward in a simple financing: pre-money value is the agreed equity value before new primary cash enters the company; post-money value is pre-money plus the new primary investment. But actual deals can include multiple closings, existing share sales, convertible instruments, option pools, and special rights. Without the full capitalization table and terms, the simple equation is not a complete reconstruction of a deal.

A private financing also gives a price to a particular security on a particular date. It does not automatically give every earlier security the same economic payoff per share. The U.S. SEC's [investor bulletin on Regulation D private placements](https://www.investor.gov/introduction-investing/general-resources/news-alerts/alerts-bulletins/investor-bulletins/private-placements-under-regulation-d-updated-investor-bulletin), updated September 21, 2026, notes that these offerings can involve restricted securities, difficulty finding a buyer, and less disclosure than a registered offering. That bulletin concerns a particular U.S. offering framework, not every private transaction or jurisdiction.

### The terms change the payoff

Consider a deliberately simplified example. An investor contributes $200 million for preferred shares convertible into 20% of a company. The shares carry a 1x nonparticipating liquidation preference: at an exit, the investor chooses between receiving the $200 million preference or converting and taking 20% of the proceeds. Assume no debt, other senior claims, unpaid dividends, transaction costs, or later dilution.

- If the entire company sells for $100 million, the preferred investor receives $100 million and common shareholders receive zero.
- If it sells for $2 billion, conversion pays $400 million to the investor and leaves $1.6 billion for common shareholders.

The ownership percentage alone did not describe the downside allocation. Different terms produce different outcomes, and an actual waterfall can be substantially more complicated. As a real example of why the distinction matters, [SoftBank's April 2025 announcement](https://group.softbank/en/news/press/20250401) described a different OpenAI transaction in which the stated convertible rights were to become preferred shares with a 1x liquidation preference once specified conditions were met. That historical term should not be assumed to apply to the 2026 securities or to every other investor.

## Multiples compress a lot of assumptions

When earnings are negative, an analyst may compare company value with revenue. A multiple can help organize a comparison, but the numerator and denominator must describe compatible things. The public introduction and summary of the [CFA Institute's 2026 reading on valuation multiples](https://www.cfainstitute.org/insights/professional-learning/refresher-readings/2026/market-based-valuation-price-enterprise-value-multiples) distinguish equity price multiples from enterprise-value multiples. Enterprise value broadly combines the value of equity and debt-like claims and subtracts cash and investments; definitions and adjustments matter.

Suppose a fictional company has $10 billion of equity value, $2 billion of debt, $1 billion of excess cash, and $1 billion of annual revenue. Ignoring other claims and adjustments, its equity-value-to-revenue ratio is 10x. Its enterprise value is $11 billion, giving an enterprise-value-to-revenue ratio of 11x. Neither multiple is a profit margin, a rate of return, or proof that the company is cheap or expensive.

For a comparison to mean anything, check at least four things:

1. **The numerator.** Is it common-equity value, fully diluted equity value, a preferred-share financing headline, or enterprise value? Is cash from a newly completed round already included?
2. **The denominator.** Is revenue recognized over the last twelve months, a forecast for the next year, or an annualized recent month? Is it gross customer spending or the company's recognized revenue?
3. **The business boundary.** Does revenue come from model APIs, consumer applications, enterprise services, or a cloud platform that also sells many other things? A public company's total revenue is not automatically a model-business denominator.
4. **The economics behind the ratio.** Growth, gross margin, retention, capital needs, research spending, dilution, and risk can differ even when two companies report the same revenue.

A fast-growing model provider and a mature software company may both have recurring customers, but a multiple copied from one to the other silently imports assumptions about their future margins and investment needs. A multiple based on an annualized month also assumes nothing about whether that month's pace will persist; the annualization is arithmetic, not a forecast validation.

### A real operating statement is not a model-only multiple

[MiniMax's first-half 2026 results](https://www.minimax.io/news/minimax-announces-first-half-2026-financial-results-1787744160), published August 26, 2026, illustrate the problem. For the six months ended June 30, the company reported unaudited revenue of $116.6 million, including $73.9 million from its Open Platform and other AI-based enterprise services and $42.6 million from AI-native products. It reported $20.8 million in gross profit and a 17.9% gross margin. The company develops multimodal models as well as products; neither total revenue nor the enterprise-services category is a disclosed pure LLM API figure.

In the same period, MiniMax reported $296.9 million in research and development expense and a $293.0 million adjusted net loss. Its adjusted loss is a company-defined non-IFRS measure that adds back share-based payments, fair-value losses on financial liabilities, and listing expenses. Revenue, gross profit, research expense, adjusted net loss, and cash burn are different measures. None alone is a valuation.

The figures also show why period selection matters. MiniMax reported a 12.1% gross margin for the first half of 2025 and 17.9% for the first half of 2026. Its separate [full-year 2025 announcement](https://www.minimax.io/news/minimax-global-announces-full-year-2025-financial-results) reported a 25.4% margin for that entire year. Comparing like periods supports the first-half year-over-year increase; it does not justify describing the margin as rising in every successive period. A current share price, full capitalization, and debt and cash adjustments would still be needed to compute a dated public-market multiple, and this article does not calculate one.

## Cash flow asks what the business must eventually deliver

The alternative to choosing a comparable multiple is to model the business directly. The basic discounted cash-flow approach estimates future free cash flow to the firm, discounts it at a rate reflecting the risk of those cash flows, and adds a terminal value for the period beyond the explicit forecast. Firm value can then be bridged to equity value by adding appropriate non-operating assets and subtracting debt and other senior claims. Allocating that equity value among securities requires their actual rights.

![Conceptual bridge from operating forecasts to firm value, equity value, and an investor's claim](/assets/pic/llm-industry-market-post-20-value-bridge.png)

*Conceptual illustration, not company financial data. The bridge omits deal-specific adjustments.*

For an LLM business, a credible forecast must connect several moving parts:

- **Revenue:** paying customers, usage, contract terms, product mix, prices, and retention. A jump in token volume can coexist with a fall in revenue per token.
- **Operating economics:** inference and support costs, data and evaluation, employee costs, sales, administration, and continuing model research. Gross profit is not what remains after every one of these expenses.
- **Reinvestment:** capital expenditure and changes in working capital, with leased or purchased infrastructure treated consistently. Stock-based compensation and resulting dilution also require an explicit treatment rather than being ignored because they are non-cash in one period.
- **Financing and claims:** available cash, debt, future funding, preferred rights, and dilution. A profitable eventual business can still require additional capital before reaching that point.

Forecasting only token demand is not enough. For example, lower serving costs may improve unit economics, but competitors may also reduce prices. Better models may attract customers, while retraining, research, and distribution continue to consume resources. The relationship between these forces is an assumption to examine, not a disclosed industry law.

### An invented five-year calculation

The following example uses fictional annual free cash flows to the firm, in millions of dollars, after operating costs, taxes, reinvestment, and changes in working capital. It is not MiniMax, OpenAI, Cohere, or a forecast for the industry.

| Forecast year | 1 | 2 | 3 | 4 | 5 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Free cash flow to the firm | -500 | -300 | 0 | 500 | 1,000 |

Assume a 15% annual discount rate and, after year 5, perpetual cash-flow growth of 3%. The terminal value at the end of year 5 is year 5 cash flow multiplied by 1.03, divided by 0.15 minus 0.03: approximately $8,583 million. Discounting that terminal value and the five annual flows back to today gives:

| Component | Present value, $ millions |
| --- | ---: |
| Five explicit annual cash flows | 121 |
| Terminal value | 4,267 |
| Enterprise value | 4,389 |

Values are rounded independently. The terminal value accounts for approximately 97.2% of this example's enterprise value. That does not mean the terminal value is a measured asset. It means most of the modeled result depends on assumptions about cash flows after the explicit forecast.

Keeping the same five cash flows and 3% perpetual growth, changing only the discount rate produces the following illustrative enterprise values:

| Discount rate | Enterprise value, $ millions |
| --- | ---: |
| 12% | 6,693 |
| 15% | 4,389 |
| 18% | 3,057 |

This is sensitivity analysis, not a probability distribution or a valuation range for a real company. It does not tell us which discount rate, future cash flows, or growth rate is correct. A constant-growth terminal model requires the discount rate to exceed the perpetual growth rate; it also assumes a sustainable mature business. Different assumptions about competitive pressure, margins, reinvestment, or timing would change the result before the discount rate is changed at all.

Nor should risk be counted twice without thought. A forecast that already weights adverse outcomes must be paired with a discount rate consistent with that forecast, not an arbitrary additional penalty for the same risk. Scenario analysis can make the choices visible: for each scenario, specify operating assumptions, funding needs, probability if one is assigned, and the resulting claim on cash. Probabilities are judgments unless supported by evidence.

## What the sources show

The author's reading is that three apparently conflicting statements can all be true:

- A financing round is evidence that investors agreed to buy a security on stated terms. It is not a public market clearing price for every share.
- A high revenue multiple can reflect expectations of growth and future economics. It does not demonstrate that those expectations will be achieved.
- A detailed cash-flow model can expose the assumptions needed to support a value. Its numerical precision does not make undisclosed inputs observable.

An integrated company presents an additional boundary problem. A model may create value by improving an existing search product, cloud service, or enterprise suite without appearing as separately reported model revenue. Its contribution cannot be isolated merely by applying a pure-play revenue multiple to the whole company. Conversely, an independent model company may sell both applications and APIs, making even its own total revenue broader than the model-service market.

## What remains unobserved

The company announcements and the relevant financial-review passages were examined directly; the CFA source was read only in its publicly available introduction and summary. The private financing examples do not disclose the full investor capitalization tables, forecasts, or every contractual right. MiniMax's interim figures are company-reported and unaudited. No private customer retention, model-specific serving cost, future financing terms, or valuation of a real company was independently established here.

The useful question is therefore not which single number settles the value of an LLM company. It is which cash flows, ownership rights, and assumptions that number requires. The next part turns from judging the industry to researching it, beginning with what public data can actually reveal.
