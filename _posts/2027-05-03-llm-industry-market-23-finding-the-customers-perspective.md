---
title: "Understanding an Industry: The Large Language Model Market (23/28): Finding the Customer's Perspective"
date: 2027-05-03 05:55:02 +1200
categories: [AI, Business]
tags: [llm, ai industry, business models, markets, series]
description: "How to study enterprise AI adoption, use and abandonment without confusing survey responses, usage and renewals."
---

**Where this sits:** Article 23 of 28, in Part VI: Researching the Industry. Company filings reveal what a business reports; customer evidence asks whether the service enters real work, survives scrutiny and remains worth paying for.

![The seven parts of the LLM industry series, highlighting Part VI: Research](/assets/pic/llm-industry-market-post-23-stage.png)

*The current position in the series. The stages are an organizing device, not a forecast of the market.*

An enterprise announces that it is rolling out an AI assistant. A few months later, employees report saving time. Another survey finds that many AI projects never reach production. All three observations can be true, yet none alone answers the question a model provider cares about: will customers continue to use and pay for its service?

The difficulty is not simply finding a customer story. It is identifying which customer, which decision and which outcome the story actually describes. A procurement officer, a software developer and the manager responsible for a workflow can all describe the same purchase accurately while giving very different answers about its value.

## Follow the decision, not just the announcement

An organization can grant access without employees using it. Employees can use a tool without changing the quality or cost of a workflow. A workflow can improve without the organization renewing the same model provider: the application may switch models while the customer keeps the application.

![A conceptual map connecting access, use, work outcomes and continuation decisions, with different units at each stage](/assets/pic/llm-industry-market-post-23-evidence-map.png)

*Conceptual map by the author. The arrows identify questions to investigate, not a measured funnel or a guarantee that each stage leads to the next.*

Each step calls for a different denominator:

- **Access:** organizations offered a service, contracts signed, or seats assigned. These are not interchangeable. An assigned seat may never be used.
- **Use:** people, tasks or requests active during a specified period. A single login, weekly use and repeated use in the same workflow describe different behavior.
- **Outcome:** the work completed, including checking, corrections, handoffs and failures. A fast first draft is not necessarily a faster finished job.
- **Decision:** a project stopped, a contract renewed, seats reduced, a provider replaced or spending expanded. Each is a different event.

A customer account can contain multiple teams and projects. One team can stop using an assistant while another expands it; a contract may renew with fewer seats. Consequently, a project-level failure rate is not a customer churn rate, and aggregate usage cannot establish how many organizations renewed.

## A trial is more informative than a launch

The UK Government Digital Service published an evaluation of its [AI coding assistant trial](https://www.gov.uk/government/publications/ai-coding-assistant-trial/ai-coding-assistant-trial-uk-public-sector-findings-report) in September 2025. The trial ran from November 2024 to February 2025. Its main analysis used 424 survey responses from users in 31 government departments; 73% of respondents reported at least five years of coding experience. The report combined user surveys with available tool telemetry, primarily for GitHub Copilot.

Participants reported saving an average of 56 minutes per working day when using the assistants. That is a self-reported time estimate from the trial, not a measured causal effect for all developers. The report also says 58% of survey respondents did not want to return to working without an assistant. That is a useful preference signal from people who responded, not a renewal rate.

The telemetry offers a different lens. The report gives an average acceptance rate of 15.8% for suggested code lines for GitHub Copilot, while noting that telemetry was missing for the second month. Accepted suggestions are neither all useful code nor a complete measure of what the assistant contributed. The acceptance rate also cannot reveal whether an organization will renew its contract. It answers a narrower question about interactions with suggestions.

These details matter more than a polished success story. Experienced public-sector respondents, a survey of users, a tool-specific telemetry measure and missing data define the evidence. They also define where it cannot safely be generalized.

## Access is not continued use

A separate [HM Revenue and Customs evaluation](https://www.gov.uk/government/publications/evaluation-report-phase-3-trial-of-microsoft-copilot/evaluating-the-impact-of-microsoft-copilot-in-hmrc), published in July 2026, describes a Microsoft 365 Copilot trial from September to December 2024. The department randomly allocated 3,000 licences to eligible staff, proportionate to business group distributions. The report says 83% of staff allocated a licence used it during the trial.

That figure does not say how many used the tool every week, whether usage persisted after the trial, or how many licences were later renewed. It establishes use at some point in a bounded period, not long-term retention. The distinction is especially important when the organization, rather than the individual employee, controls the licence.

The main survey was completed by 1,364 users, reported as 45% of staff randomly allocated a licence. Participants self-reported saving roughly 60 minutes per week for a full-time equivalent working pattern. Random licence allocation is a strength of the trial design, but a self-reported average among survey respondents is not automatically a causal estimate for everyone allocated a licence. Nonresponse and differences between users and nonusers remain relevant.

It would also be misleading to compare that weekly figure directly with the daily coding-assistant figure as a ranking of the two products. The trials involved different tasks, populations, time units and measurement questions. Both departments have an interest in understanding their own deployments; the suppliers have commercial interests in adoption. Those interests do not invalidate the reports, but make the underlying method and independent checks important.

## What abandonment actually measures

Stopping a pilot can mean the model failed, the data were unsuitable, the workflow could not be integrated, or the expected benefit did not justify the total cost. A pilot can also be stopped because it answered its question and the organization chose another approach. A stalled project is not necessarily abandoned, and an abandoned project is not necessarily a cancelled model subscription.

A [2025 S&P Global Market Intelligence report](https://www.amd.com/content/dam/amd/en/documents/solutions/data-center/insights/generative-ai-rapid-adoption-mixed-outcomes-vanguard-report.pdf), reprinted under licence to chip supplier AMD, reports a survey of 1,006 midlevel and senior IT and business professionals in North America and Europe. It says 42% of companies abandoned a majority of their AI initiatives before production. It separately reports that organizations on average scrapped 46% of projects between proof of concept and broad adoption.

Those numbers have different denominators: one concerns companies reporting that most initiatives were abandoned; the other is a reported average share of projects. More importantly, the report describes **AI initiatives**, not a measured abandonment rate for LLM products. The reprint does not provide the recruitment method or question wording needed to judge how representative the respondents are. AMD sells computing hardware, and the research is a licensed market report. Neither the figures nor the sponsorship establish why any particular project stopped.

A different lens comes from [Informatica's CDO Insights 2025 report](https://www.informatica.com/campaigns/cdo-insights-2025/assets/resources/cdo_insights_2025_PDF.pdf). The data-management vendor commissioned Wakefield Research to survey 600 chief data and analytics leaders at companies with at least $500 million in revenue. The email-invited online survey ran from October 23 to November 6, 2024, with quotas across the United States, selected UK and European countries, and selected Asia-Pacific countries. This is not a sample of all businesses.

The report says 67% of those surveyed had not successfully moved even half of their generative-AI pilots into production. That is a respondent-level, point-in-time finding: it is not the percentage of pilots abandoned. Some pilots could still be underway. Informatica sells data-management products, so it has a commercial interest in how readers interpret data-related obstacles. The report's scope is nevertheless useful: it directs attention to a concrete gap between experimentation and production without proving a universal failure rate.

Read together, the reports show why the question must specify **what stopped, for whom and when**. Broad AI project attrition, generative-AI pilot conversion and LLM supplier churn are related but distinct quantities.

## How to investigate a customer claim

A practical research record can be built around a small set of questions. These are proposed questions, not evidence that an interview was conducted for this article.

1. **What was the job before the tool?** Identify a specific recurring task, the person responsible, the previous process and its constraints. A model's benchmark score does not supply that baseline.
2. **Who chose and who used it?** Separate the budget owner, technical integrator, risk or compliance reviewer, manager and end user. Ask whose decision actually determines continuation.
3. **What counts as use?** Request the cohort, time window and unit: assigned seats, weekly active users, workflows, requests or completed tasks. Ask whether occasional and repeat use are separated.
4. **What changed after review?** Compare completed work with a credible baseline, including human checking, corrections, integration, training and failures. A prompt answered quickly is not the same as a task completed well.
5. **What happened after the pilot?** Distinguish production deployment, delayed decision, deliberate stop, replacement by another provider, reduced seats and contract renewal. Ask for the relevant date and denominator.
6. **What would change the decision?** A buyer may value reliability or data handling differently from a user who values convenience. A useful answer identifies a constraint that could lead to expansion or exit, not just a favorite feature.

If access to customers is possible, these questions can be asked of users and buyers separately, with permission to document their answers. A small convenience sample can reveal mechanisms and contradictions; it cannot establish a market-wide adoption rate. Seek failed and inactive cases as well as showcase customers, and record who declined to participate. When the evidence is only a vendor-selected case study, describe the selection and distinguish its claims from independently measured outcomes.

For a stronger continuation measure, define a cohort before looking at the result: for example, organizations that began a paid pilot during a stated period, followed until a stated decision date. Record whether each pilot is active, completed, stopped or unresolved; do not silently count unresolved pilots as either successes or failures. Then track the separate contract decision and any switch of underlying model. The same discipline applies to employees: define what counts as active use and follow the same eligible people over time, including those who stop.

## What the public record leaves open

This article examines the cited trial reports, the relevant findings and methods of the two survey reports, and their stated limitations. It does not claim to have interviewed customers or observed confidential contracts. The sources describe particular samples and periods, not a current global retention rate. They do not disclose the economics of each organization's deployment or establish which model provider captured the final revenue.

The customer's perspective is not a single sentiment score. It is a chain of decisions under constraints, observed through imperfect records. Good industry research keeps the chain intact: access is not use, use is not verified value, and a stopped project is not automatically a lost customer.

The next article examines how AI can help organize that research, and why its answers still need to be checked against the underlying evidence.
