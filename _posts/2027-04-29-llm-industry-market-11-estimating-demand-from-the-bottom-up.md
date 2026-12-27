---
title: "Understanding an Industry: The Large Language Model Market (11/28): Estimating Demand from the Bottom Up"
date: 2027-04-29 05:55:02 +1200
categories: [AI, Business]
tags: [llm, ai industry, business models, markets, series]
description: "Build a transparent LLM API demand scenario from customer cohorts, usage and pricing, and examine what it cannot reveal."
---

**Where this sits:** Part III, How Big Is the Market? Article 11 of 28. The previous article started with broad customer populations and budgets. This one starts with individual customer behaviour and builds upward to spending, while keeping assumptions visible.

![A four-stage map of Part III, highlighting article 11, building from usage.](/assets/pic/llm-industry-market-post-11-stage.png)
*Conceptual map of this part of the series.*

A company makes 100,000 model requests in a month. Another makes 2,000. Even if both count as one customer, their contribution to API spending can be very different. A bottom-up estimate starts by asking what each kind of customer buys, how frequently, and at what effective price. It then adds the pieces without pretending that one average customer represents everyone.

The method can produce a market estimate, but the arithmetic alone does not turn invented customers into a measured market. The example below is deliberately narrower: a hypothetical cohort buying text-model API usage. It shows how to build and challenge an estimate, not the size of the LLM industry.

## Start with a transaction boundary

The unit in this example is spending on model API calls, in US dollars per month. A customer is an organization directly paying for those calls, not every employee using an application built on top of them. The geographic coverage is deliberately unspecified because the cohort is invented. The calculation does not include consumer subscriptions, enterprise seat contracts, cloud infrastructure sold separately, self-hosted models or application fees.

That choice matters. If an application company pays a model provider and then charges its own customer, the same activity appears in two transactions. The application's sale is not automatically additional model-provider revenue. Depending on the question, either transaction can be relevant, but summing both as end-user market spending counts part of the chain twice.

For a fixed-price consumer subscription, the useful building blocks are paying subscribers, the time they remain subscribed and their actual payments. For a usage-based API, they are paying accounts, requests, billable units per request and realized prices. An enterprise contract with a minimum commitment needs its own treatment: count payments under the contract, including any consumption beyond the commitment, without adding the commitment and the usage covered by it as separate revenue.

## Translate activity into billable units

Requests are an intermediate measure, not necessarily the billing unit. Text-model APIs often distinguish input tokens from output tokens, and their prices can differ. Cohere's [pricing explanation](https://docs.cohere.com/docs/how-does-cohere-pricing-work), accessed 27 December 2026, describes per-token charges for its generative models and distinguishes reported token counts from billed tokens. Its trial usage is described as free but limited. A model call therefore does not, by itself, prove that a paid transaction occurred.

Nor is the visible text necessarily the whole meter. [OpenAI's token-counting guide](https://developers.openai.com/api/docs/guides/token-counting), accessed on the same date, says that structured inputs, tools and formatting affect input counts and that reported output usage can include tokens not visible in the response. The precise billing treatment depends on the provider and product. For an estimate, use the actual billable fields and contract terms when available rather than converting visible characters into dollars by habit.

A simple account-level equation is:

> Monthly API spending = (billable input tokens / 1 million x input price) + (billable output tokens / 1 million x output price).

Apply the equation separately for each model, price tier, cache category and billing arrangement where the rates differ. Add other documented charges if they fall within the chosen boundary. This produces spending at the selected point in the value chain, not the provider's cost or profit.

## A worked cohort, not a market forecast

The following three customer groups and their behaviour are invented for illustration. Each row describes direct API-paying organizations, and the token figures are assumed billable tokens per request. There are no credits, discounts, minimum commitments, extra charges or taxes in this scenario. Every request is assumed to use the same model at the same rates.

For a real price anchor, Cohere's [Command R model page](https://docs.cohere.com/docs/command-r), accessed 27 December 2026, lists `command-r-08-2024` at $0.15 per million input tokens and $0.60 per million output tokens. These are the page's listed rates at access, not an observed realized price or a promise that the rates will apply when this article becomes eligible for publication. The example uses that particular direct-API price schedule; other providers, cloud channels, contracts and models can price differently.

| Invented cohort | Paying organizations | Requests per organization per month | Input tokens per request | Output tokens per request | Implied monthly API spending |
|:--|--:|--:|--:|--:|--:|
| Light users | 100 | 2,000 | 3,000 | 300 | $126 |
| Regular users | 500 | 4,000 | 3,000 | 300 | $1,260 |
| Heavy users | 40 | 100,000 | 10,000 | 1,000 | $8,400 |
| **Total** | **640** | | | | **$9,786** |

For the regular group, 500 organizations times 4,000 requests gives 2 million requests. At 3,000 input and 300 output tokens each, that is 6 billion input tokens and 600 million output tokens. Applying the stated rates gives $900 for input and $360 for output, or $1,260 for the month.

Across all three groups, the invented cohort makes 6.2 million requests, consuming 46.6 billion billable input tokens and 4.66 billion billable output tokens. At the stated list prices, the result is $6,990 for input plus $2,796 for output: $9,786 per month. Repeating exactly that month twelve times gives $117,432 per year. That annualized figure assumes the cohort, usage and prices remain unchanged; it is not a forecast of twelve actual months.

![Flow from an invented cohort of 640 customers through 6.2 million calls and assumed token usage to 9,786 dollars of monthly API spending.](/assets/pic/llm-industry-market-post-11-bottom-up.png)
*Illustrative scenario, not measured industry demand. Customer and usage assumptions are invented; the price anchor is Cohere's model page as accessed on 27 December 2026.*

The heavy group contains only 40 of the 640 organizations but contributes $8,400 of the $9,786 scenario total. The point is not that real LLM demand has this distribution. It is that, when usage varies, knowing the customer count without knowing who uses how much leaves the estimate exposed to the assumed mix.

## Change one assumption at a time

The estimate is a product of assumptions, not a single discovered fact. Holding everything else fixed:

- If every organization makes half as many requests, monthly spending falls to $4,893.
- If output tokens per request double, monthly spending rises to $12,582. Input spending stays at $6,990; output spending rises from $2,796 to $5,592.
- If both input and output prices fall by half while billed volumes remain unchanged, monthly spending falls to $4,893.

These are separate mathematical sensitivities, not predictions. In practice, usage and price may change together: lower prices might induce more use, a larger context might change the task completed, or a customer might switch models. A serious forecast must state those relationships rather than quietly assuming both fixed volume and a behavioural response at the same time.

The same discipline applies to customer growth. Counting 1,000 potential buyers is different from counting 1,000 active payers. For a full-year estimate, model new payers, departures and changes in usage over time. Do not multiply a year-end customer count by twelve months of spending unless those customers were actually paying throughout the year.

## Where the inputs come from

A bottom-up model becomes evidence-based only when its inputs are tied to observations with a known scope:

1. **Customer coverage.** Define the population, geography, purchase channel and period. Distinguish paying accounts from active users, trial accounts and prospects. A sample of application vendors is not automatically a representative sample of all API buyers.
2. **Usage.** Obtain request counts and billed input and output units by model and account where possible. Retain the distribution or meaningful cohorts, not just an overall average. Define whether retries and multi-step workflows are included.
3. **Prices and payments.** Match usage to the rates and contract terms that apply when it occurs. Adjust for credits, discounts, prepaid commitments and other relevant charges. A public list rate is an assumption when realized rates are unavailable.
4. **Coverage gaps.** Identify missing customers, channels, models and products. Avoid treating usage observed on one platform as the entire market. Record what is unknown rather than filling it with zero by default.
5. **Reconciliation.** Compare an aggregate estimate with independent evidence measured on the same boundary and period. A discrepancy can reveal missing channels, double counting or bad assumptions; it does not automatically prove which number is correct.

The mechanics of measurement also deserve scrutiny. [Stripe's explanation of usage-based billing](https://docs.stripe.com/billing/subscriptions/usage-based/how-it-works), accessed 27 December 2026, describes meter events with customer identifiers and numerical usage values, and summaries that aggregate usage over a defined period. That is a general billing example, not evidence of LLM customers' actual usage. A meter still needs a definition that matches the transaction being estimated.

For another operational example, [Amazon Bedrock's invocation-logging documentation](https://docs.aws.amazon.com/bedrock/latest/userguide/model-invocation-logging.html), accessed 27 December 2026, describes optional logs with input and output token counts. It says logging is disabled by default and covers supported calls through the `bedrock-runtime` endpoint, not calls through `bedrock-mantle`. Such records can help describe a particular account's workload, but their endpoint and account coverage matter, and token counts are not themselves an invoice. Because the documented logging can include request and response data, privacy and retention choices matter as well.

## The boundary is still the hard part

Bottom-up arithmetic is transparent, but it does not automatically solve missing data. A large customer can have several accounts; one application can serve many end users; a provider can sell through more than one channel. De-duplication requires a definition of the paying entity and a view of the relevant transactions. A self-hosted model may generate substantial use without an external per-token model API payment. Conversely, an annual enterprise agreement can generate a payment that a request-only model misses.

This article examined the pricing and billing sections of Cohere's documentation, OpenAI's token-counting guide, Stripe's metering explanation and the relevant Amazon Bedrock logging sections. These describe products and mechanisms; none supplies the invented cohort's customer counts or a global market total. The author's calculation is a conditional scenario, not an estimate of actual Cohere revenue, a representative customer sample or an investment recommendation.

A bottom-up estimate earns confidence from the chain between observed customers, billable activity and actual payments, including the parts the analyst cannot see. The next article examines why estimates built with different boundaries, assumptions and dates can disagree even when their arithmetic is correct.
