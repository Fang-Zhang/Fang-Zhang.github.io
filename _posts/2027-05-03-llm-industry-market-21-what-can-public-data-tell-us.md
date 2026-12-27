---
title: "Understanding an Industry: The Large Language Model Market (21/28): What Can Public Data Tell Us?"
date: 2027-05-03 05:55:00 +1200
categories: [AI, Business]
tags: [llm, ai industry, business models, markets, series]
description: "How model reports, official statistics, surveys, and research databases illuminate different parts of the LLM market without revealing the whole."
---

**Where this sits:** Part VI, Researching the Industry, begins with article 21 of 28. The previous article examined valuation; this one asks what public evidence can actually establish before it is turned into a market estimate or a company judgment.

![Seven stages of the series, with Part VI, Researching the Industry, highlighted.](/assets/pic/llm-industry-market-post-21-stage.png)

*The series moves from mapping and economics to research methods. This is a conceptual stage map, not a measure of industry development.*

A model report announces strong results. A survey says developers are using AI tools. A database lists hundreds of models. None of those statements, by itself, says how much customers pay for language-model services. The problem is not that public data is useless. It is that each source observes a different object.

An industry investigation becomes more reliable when it starts with a question and then asks what the available record can actually observe. A model's benchmark result, a developer's survey response, and a company's reported revenue are not interchangeable pieces of the same statistic. Even when all three concern AI, they differ in population, measurement, timing, and incentives.

![A conceptual evidence map compares model reports, official statistics, developer surveys, research databases, and company disclosures with what each can and cannot establish.](/assets/pic/llm-industry-market-post-21-evidence-map.png)

*An original conceptual map of evidence types. Each row describes a common use and a limit; actual coverage depends on the individual source.*

## Start with the object being measured

Consider four questions that sound related:

- What can a particular model do on a specified evaluation?
- How many surveyed developers report using an AI tool?
- How many businesses purchase a model service?
- How much revenue does a particular provider earn from that service?

The first concerns a system and a test. The second concerns respondents and their answers. The third concerns purchasing organizations. The fourth concerns a seller's accounting. A single organization may have many users, use several models through one application, or access a model without a direct contract with its developer. Conversely, a developer may use an AI tool without being the person who pays for it.

Those differences make simple conversions dangerous. A survey of individual users is not an invoice register. A model catalogue is not a customer list. A company's broad cloud revenue is not automatically revenue from its language-model service. A useful research note records the unit of observation before it records the number.

## Model reports describe systems, not their markets

A technical report is often the best place to begin understanding what a developer says it built and how the developer evaluated it. The abstract of the [GPT-4 Technical Report](https://arxiv.org/abs/2303.08774), last revised in 2024, describes a model accepting text and image inputs and producing text outputs. It also reports performance on several evaluations. These are claims from the model's developer; a benchmark should be read with its task, test conditions, and limitations, not as a universal ranking of every use.

The abstract of the [Qwen Technical Report](https://arxiv.org/abs/2309.16609), submitted in 2023, describes a family of base and chat models of different sizes, as well as specialized coding and mathematics models. It is a useful reminder that one provider can publish a family rather than a single interchangeable product. The abstract also makes performance claims; those claims are not an independent audit of customer outcomes.

The evidence inspected here is the abstract of each report, not a complete examination of either full report. Neither abstract is a record of paid customers, realized prices, inference costs, or model-specific profit. Nor does a technical report necessarily disclose everything needed to reproduce training or compare deployment economics. An omitted number is unknown, not zero.

For market research, model reports help define the products and capabilities under discussion. They should then be paired with different evidence for the commercial questions. A claimed capability can make a product relevant to a customer; it does not prove that the customer bought it, deployed it successfully, or stayed.

## Official statistics provide context, with boundaries

Government and international statistical sources can help establish the size and composition of a potential customer population: businesses, workers, sectors, or economies. That context is valuable for bounding a question, but a general economic series is not necessarily a direct count of LLM customers.

The [World Bank's World Development Indicators sources and methods](https://datatopics.worldbank.org/world-development-indicators/sources-and-methods.html) explains that underlying statistics come from primary collectors including national statistical agencies, central banks, and customs services. Its discussion of data availability and comparability warns that methods, definitions, and coverage differ across economies and over time. Its section on aggregates notes that missing data make group figures approximations of unknown totals or averages.

These caveats matter for an LLM researcher even when the statistics themselves concern a broader economy. A count of firms is not a count of buyers. A worker count is not a count of paid seats. A national average can conceal sectoral differences, and an international aggregate can combine data collected in different years. The World Development Indicators database is not presented here as a database of LLM revenue; it illustrates both the usefulness of official context and the work required to interpret it.

Before using an official figure as a denominator, check the population definition, geography, reference period, collection method, missing observations, and any revisions. Then make the extra assumptions explicit: which firms could use the service, which actually do, who pays, and how much. The assumptions are not government observations merely because the starting denominator is official.

## Surveys capture answers from respondents

An industry survey can bring the user into view. It can ask about adoption, intended use, satisfaction, or obstacles that do not appear in a model card. But its percentages describe answers to particular questions from a particular group, not a complete ledger of market transactions.

Take the [2024 Stack Overflow Developer Survey](https://survey.stackoverflow.co/2024/). Its landing page reports that 76% of respondents were using **or planning to use** AI tools in their development process, while 62% were currently using them. Those are different statements: intent is not current use. The survey concerns AI tools in development, a category broader than paid access to language-model APIs. It does not establish that the same percentages of all developers, companies, or paying customers used a particular provider.

The [survey methodology](https://survey.stackoverflow.co/2024/methodology) says it was fielded from May 19 to June 20, 2024, and used 65,437 responses from 185 countries after qualification checks; roughly 20,000 submissions were not used. Participants were recruited primarily through Stack Overflow's own channels, and its methodology notes that highly engaged users were more likely to see the invitations. The survey page also promotes the company's own generative AI products. Neither the sample size nor the number of countries turns that recruitment method into a representative census of the global developer population.

The survey is still useful. It provides a dated view of what its respondents reported, and its questions can suggest hypotheses for more targeted research. The proper conclusion is narrower than a market-share claim: among this survey's respondents, many reported current or planned use of AI development tools. It says nothing directly about their monthly invoices, the supplier's margin, or whether every reported tool was used frequently.

When comparing surveys, read the question wording, field dates, recruitment, exclusions, response base, and sponsor. A survey of organizations asking whether anyone has tried AI is not directly comparable to a survey of individuals asking whether they use it in a development workflow. If the denominator changes between questions, a percentage can change even when behavior has not.

## Databases organize evidence; they do not erase gaps

Research databases and indexes make a scattered literature easier to navigate. They can provide model records, publications, evaluation results, investment observations, or links to underlying datasets. Their value is partly organizational: a consistent set of labels makes some comparisons possible that would be difficult to assemble from individual announcements.

The landing page for [Stanford HAI's 2026 AI Index](https://hai.stanford.edu/ai-index/2026-ai-index-report) describes a synthesis that collects and visualizes data on AI and links to chapters and public data. It covers AI broadly, not just language-model services. The landing page can point a researcher toward evidence; it does not by itself establish the methodology, coverage, or primary source behind every headline in the report. An adoption headline without its underlying question and sample is a lead to investigate, not a finished estimate.

The same discipline applies to any model catalogue. Ask how a record enters the database: public announcement, curator judgment, provider submission, or some other process? What counts as a model, a release, or a notable system? Are private deployments and unannounced internal models visible? Does a missing field mean no value exists, or simply that the value was not disclosed? A catalogue can accurately describe its recorded entries while remaining incomplete as a picture of the entire market.

Changes in coverage can also look like changes in the world. If a database begins tracking a new region or a wider class of models, an increase in listed entries may reflect both real activity and a broader collection rule. Check the dataset's version and definitions before treating its count as a time series.

## Put sources together without blending their claims

A practical research record can use one row per claim:

1. **Question and unit:** the model, individual, organization, transaction, or company being studied.
2. **Source and date:** the original document, release or field period, and access date.
3. **Coverage and method:** who or what is included, how the record was collected, and important exclusions.
4. **What is observed:** the exact reported measure, including its denominator and units.
5. **What remains inferred:** assumptions, missing fields, potential incentives, and alternative interpretations.

For example, the Qwen abstract can establish what its authors describe developing; the Stack Overflow survey can establish what its respondents reported about AI tools in development; and official statistics can give context for the size of an economy or sector. None supplies the missing bridge from a capability announcement to a provider's paid revenue. That bridge requires additional, appropriately scoped evidence or clearly labeled assumptions.

A second source is most useful when it measures a different part of the question independently. Repeated articles that copy the same survey are not independent confirmations of adoption. A database that reproduces a developer's benchmark result is not automatically an independent evaluation. Trace a claim back to the organization that measured or reported it, and keep the original qualification with the number.

## The shape of what remains unknown

Public evidence can show that a model was described, a survey population reported using tools, or a company disclosed a segment result. It can also reveal where definitions disagree and where a claim rests on assumptions. It cannot force private contracts, internal costs, customer retention, or model-specific margins into view when they have not been disclosed.

This article examined the linked model-report abstracts, the World Bank's sources-and-methods discussion, the survey's landing and methodology pages, and the AI Index landing page. These sources were accessed on December 27, 2026; the survey results describe 2024, and the model reports describe their own dated releases. They are examples of evidence types, not a complete inventory of available data or a current adoption estimate.

The next article turns to company filings: how to read what firms actually disclose without turning a broad segment into an invented language-model business.
