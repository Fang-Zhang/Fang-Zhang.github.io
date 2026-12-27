---
title: "Understanding an Industry: The Large Language Model Market (19/28): Which Indicators Are Worth Watching?"
date: 2027-05-02 05:55:01 +1200
categories: [AI, Business]
tags: [llm, ai industry, business models, markets, series]
description: "A practical dashboard for interpreting adoption, retention, spending, API prices, and investment without mistaking any one signal for a forecast."
---

**Where this sits:** Article 19 of 28, in Part V: A Changing Industry. The previous article separated growth from expectations and industry cycles. This one turns that distinction into a dashboard: what to measure, what each measure misses, and what it means when the signals move in different directions.

![Seven parts of the series, with Part V highlighted](/assets/pic/llm-industry-market-post-19-stage.png)

*Series map. The highlighted stage is Part V, A Changing Industry.*

An industry can look stronger or weaker depending on the number chosen. A million people trying an assistant says something about reach. A customer renewing a contract says something about a purchasing decision. A new data center says something about an investment in future capacity. None is a substitute for the others.

The useful question is not which indicator wins. It is which question each indicator can answer, and whether several measures tell a coherent story when their definitions are held steady.

![Five complementary indicators: adoption, retention, spending, API prices, and investment](/assets/pic/llm-industry-market-post-19-dashboard.png)

*Conceptual dashboard, not observed data. Each box represents a different kind of evidence.*

## Adoption: who is using what?

Adoption begins with a denominator. Are the units people, firms, paid seats, API customers, applications, or requests? Did a person try a tool once, use it last month, or incorporate it into a recurring workflow? A firm can buy licenses for many employees while only a fraction use them; an individual can use an employer-provided tool without being the buyer.

The distinction matters in real surveys. In a [GitHub-commissioned survey](https://github.blog/news-insights/research/survey-ai-wave-grows/) conducted online between February and March 2024, more than 97% of respondents reported having used AI coding tools at work at some point. The sample consisted of 2,000 non-manager software-development professionals at enterprises with at least 1,000 employees, divided equally among the United States, Brazil, India, and Germany. GitHub explicitly says the survey did not ask how often they used the tools. The result is evidence of reported trial in a selected professional population; it is not the share of all workers using AI regularly, a retention rate, or an industry revenue figure.

A useful adoption series keeps the question, population, geography, time window, and sampling method stable. If the definition changes from "ever tried" to "used in the past month," a movement in the number may reflect the measurement change rather than a change in behavior. Regional differences also require care: a sample of enterprise developers in four countries does not represent every company or every local market.

## Retention: who comes back?

Trial is a beginning; repeat use and renewal are different tests. For an application, a cohort might consist of users who first became active in January. A clearly defined retention measure asks what fraction of that same cohort is active in a later, specified window. The activity could be a completed coding session or another meaningful action, rather than a login alone. For an enterprise contract, renewal can be measured by customers, seats, or spending. These measures may move in different directions.

Consider an illustrative cohort of 100 customers, each spending $100 in the first period. In the next period, 70 remain and each spends $130; the other 30 spend nothing. Customer retention is 70%. Revenue from the original cohort is $9,100 compared with $10,000 before, so net revenue retention is 91%. New customers are excluded. Both numbers are correct for their definitions: expansion among continuing customers partly offsets departures, but it does not make the departed customers return. Taxes, timing, refunds, and contract changes would complicate a real calculation.

Even an engagement definition is not automatically a retention measure. In its [May 2026 Copilot metrics announcement](https://github.blog/changelog/2026-05-29-copilot-usage-metrics-api-adds-cohorts-for-ai-adoption/), GitHub described usage-based phases using qualifying product surfaces on at least two days in a rolling 28-day window. That is a useful operational definition of activity, but it is not, by itself, the fraction of a starting cohort that returned in a later period or renewed a contract. Product coverage and the definition may change.

Retention is also not a direct measure of value. A customer may continue because switching is difficult, a contract has not expired, or the tool delivers genuine benefits. Distinguishing those explanations requires evidence about outcomes, alternatives, and renewal decisions.

## Spending: follow the payer, then define the boundary

Actual customer expenditure is closer to a market transaction than a count of people who have tried a tool. Yet "AI spending" can combine model access, application subscriptions, hardware, employee training, and support. Adding the revenue of every supplier in that chain would count some of the same end-customer spending more than once.

A [Federal Reserve Bank of Atlanta analysis](https://www.atlantafed.org/research-and-data/publications/policy-hub-macroblog/2026/05/06/how-much-firms-spending-on-ai-and-what-will-happen-to-headcounts) illustrates both the value and the limits of expenditure surveys. In March 2026, researchers asked executives about firm spending in 2025 and planned spending in 2026, explicitly including software, subscriptions, hardware, training, and IT support. They reported an employment-weighted, winsorized average of $1,358 per employee for 2025 and $2,068 expected for 2026. More than half of respondents expected to spend no more than $200 per employee in 2026, showing why the distribution matters as well as an average.

The 2025 amount is survey-reported spending, while the 2026 amount is an expectation made in March, not a realized year-end result. Neither is revenue for LLM providers: both have a broader AI-related boundary. A reader tracking model services should look for a more specific breakdown before treating either number as a market-size input. Paid invoices, renewals, recognized revenue, and total customer budget are useful but different measures; their accounting periods and positions in the supply chain must remain visible.

## API prices: measure a workload, not just a headline

A token price is a rate, not a bill. The bill depends on the number of input and output tokens, caching, model, service tier, and contract terms. A cheaper token does not necessarily mean a cheaper completed task if the workflow requires more tokens, retries, or human correction. Nor does an API list price reveal the provider's cost or margin.

For a concrete snapshot, [OpenAI's API pricing page](https://developers.openai.com/api/docs/pricing), accessed December 27, 2026, listed standard short-context rates for `gpt-6.1-terra` of $1 per million input tokens and $5 per million output tokens. On that page, short-context pricing applies to requests with up to 272,000 input tokens; longer requests have different rates. At those uncached list rates, an illustrative aggregate of short requests using one million input tokens and 200,000 output tokens costs $2 in token charges: $1 for input and $1 for output. It excludes other charges and discounts.

Different regions and providers need their own observations. In a [November 23, 2026 Alibaba Cloud article](https://www.alibabacloud.com/blog/qwen4-max-one-flagship-for-complex-work-at-a-price-that-scales_603806), the company listed Model Studio International prices for Qwen4-Max of $1.50 per million input tokens and $4.50 per million output tokens, with a separate implicit cache-hit rate. This is a dated company-published snapshot, not a claim that those rates remain available at publication. The two examples concern different models and offerings; their rates do not establish which delivers better results or a lower cost per successful task.

A meaningful price series fixes a workload and records the model, region or endpoint, date, service tier, input/output mix, caching assumptions, and relevant quality requirements. If a model is replaced, the change should be visible rather than silently treated as a like-for-like price cut.

## Investment: capacity is not demand already earned

Spending on chips, buildings, networks, and training can signal what companies expect to serve in the future. It cannot establish that the expected demand, revenue, or profit has already arrived. Commitments, cash payments, leased assets, and realized capacity can also be reported differently.

[Microsoft's 2025 annual report](https://www.microsoft.com/investor/reports/ar25/) reports cash additions to property and equipment of $64.551 billion for the fiscal year ended June 30, 2025, compared with $44.477 billion in fiscal 2024. The company discusses investment in cloud offerings, AI infrastructure and training alongside facilities and other computer systems. The cash-flow line is company-wide: it is not the amount spent on LLMs, a model-training bill, or evidence of returns on a particular model. Nor is that cash line a complete account of all leased capacity.

Investment and customer spending therefore occupy different places in the dashboard. Rising capacity alongside rising paid demand may be consistent with expansion. Rising capacity alongside weak customer retention raises a different question: whether future demand will support the assets being built. Neither pattern alone proves a shortage or an oversupply; capacity can serve multiple workloads and arrives on a different schedule from customer contracts.

## Read the signals together

Usage mix can help explain where activity is concentrated without telling us what the entire market earns. In its [September 2025 Economic Index overview](https://www.anthropic.com/research/economic-index-geography), Anthropic reported that 44% of sampled first-party API traffic mapped to computer and mathematical tasks, versus 36% of tasks on Claude.ai. The API analysis drew one million transcripts from August 2025, sampled from a customer pool representing about half of Anthropic's first-party API usage. It is the company's classified traffic sample, not a count of unique customers, a retention measure, or a market-wide share.

This kind of evidence can be paired with the other indicators rather than promoted into a verdict:

- Adoption rises but cohort retention falls: investigate whether trial users find recurring uses, and whether the cohort or activity definition changed.
- Token prices fall but customer bills rise: investigate changes in volume, model selection, output length, retries, and discounts before calling it cheaper or more expensive demand.
- Spending rises but a vendor's share of traffic changes: distinguish growth in the whole activity pool from changes in the mix of tasks, customers, and providers.
- Investment rises faster than disclosed customer spending: examine the scope and timing of both figures before drawing conclusions about utilization or returns.

These are diagnostic questions, not predictions. Data may be delayed, selectively disclosed, or impossible to compare. Private providers need not publish cohort retention or model-level economics, and a single vendor's telemetry cannot stand in for global demand.

The strongest dashboard keeps the boundary next to each number and treats disagreement between indicators as a reason to investigate. The next article moves from observing the market to the harder question of how an LLM company might be valued when many of the important inputs are unavailable.

*Sources and scope: The examples above use the GitHub survey and metrics announcement, the Atlanta Fed's published survey analysis, provider pricing disclosures, Microsoft's annual-report cash-flow statement and investment commentary, and Anthropic's overview and API sample footnote. These are selected primary or company sources, not a comprehensive global dataset. Prices and product definitions can change; figures are dated to the source or access date stated above. The cohort calculation and dashboard are illustrative analysis, not observed customer data.*
