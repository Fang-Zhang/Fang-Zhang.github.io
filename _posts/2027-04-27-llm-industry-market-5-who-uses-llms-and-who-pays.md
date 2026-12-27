---
title: "Understanding an Industry: The Large Language Model Market (5/28): Who Uses LLMs, and Who Pays?"
date: 2027-04-27 05:55:02 +1200
categories: [AI, Business]
tags: [llm, ai industry, business models, markets, series]
description: "Why the person using an AI service, the company buying it, and the developer choosing its model are often different customers."
---

**Where this sits:** Article 5 of 28, Part II: How Do LLM Companies Make Money? The previous article mapped the companies supplying models and applications. This article follows demand in the other direction: from the people using a service to the organizations and developers deciding how it is bought and built.

![Seven parts of the series, with Part II highlighted.](/assets/pic/llm-industry-market-post-5-stage.png)

*Series map. The highlighted part begins by separating use, purchasing, and decision-making.*

A developer asks an assistant to explain an unfamiliar function. A company assigns the developer a software license. The assistant's publisher arranges access to a model. Three organizations or people can be involved before the question reaches the model, and the developer's employer may never buy a model API directly.

Now consider a customer calling a retailer. The customer uses an automated assistant, the retailer decides how that assistant handles requests, and a software supplier may operate it. The caller experiences the result but may not choose the product or see the bill.

These are not exceptions to a simple market. They expose the market's basic structure: **the user, the buyer, the implementer, and the decision-maker can be different parties.** A model provider needs to understand all of them, but their interests do not automatically align.

## Five roles, not five types of company

The roles are easiest to see by asking five separate questions:

1. **End user:** Who interacts with the product or receives its output?
2. **Economic buyer:** Whose budget ultimately funds the purchase?
3. **Application provider:** Who packages model capabilities into a product or workflow?
4. **Technical implementer:** Who chooses or integrates the model, monitors it, and controls access?
5. **Approver:** Who can authorize, restrict, or stop the purchase or deployment?

One person can occupy several roles. A self-employed user might select a chatbot, pay for it, and use it personally. In a large organization, a developer may evaluate a model, a security team may set conditions, a business leader may approve funding, and employees or customers may use the finished product. The exact allocation depends on the organization and contract.

![Conceptual diagram showing a user, business customer, developer or administrator, application provider, and model provider with illustrative use, authorization, configuration, and payment arrows.](/assets/pic/llm-industry-market-post-5-roles.png)

*Conceptual example, not a record of a particular contract. Other arrangements can route payment directly from the business customer to the model provider.*

The distinction matters because evidence about one role is not automatically evidence about another. A worker who has tried an assistant is not necessarily a paying subscriber. A company that purchases licenses has not necessarily integrated an API. A developer who sends requests may be using a budget controlled by someone else.

## Individuals: attention is not the same as a purchase

A general-purpose chatbot can serve learning, work, information seeking, entertainment, and other purposes. Those uses can overlap in one person. In a [Pew Research Center survey](https://www.pewresearch.org/internet/2026/06/17/americans-and-ai-2026-chatbots-smart-devices-and-views-on-impact/) of 5,119 U.S. adults conducted in February 2026, roughly half reported ever using AI chatbots, while roughly one in four reported using them daily. Among employed adults, 38% reported ever using chatbots for work tasks. The report's information-search figure uses the broader adult population, so the two denominators should not be treated as interchangeable.

This is self-reported U.S. survey evidence about chatbot use, not a global count of LLM customers or a payment survey. It includes different chatbot products and does not establish whether an employer, an individual, or nobody paid for any given interaction. It does show why a single label such as "consumer" can be misleading: a person may use the same kind of interface for both private and work tasks.

For the individual user, convenience, response quality, available features, and trust can matter immediately. Payment is a separate choice. A free interaction can create value for the user without generating a subscription payment from that user; a paid subscription can be purchased for reasons that usage counts alone do not reveal.

## When the organization buys but the employee uses

Enterprise software makes the separation explicit. [GitHub's documentation](https://docs.github.com/en/copilot/how-tos/administer-copilot/manage-for-organization/manage-access/grant-access), accessed December 27, 2026, says an organization owner can grant members access under a Copilot Business plan. Seat billing starts when access is granted, irrespective of when the member first uses it. Enterprise owners can also assign seats directly. The user of a coding assistant and the administrator assigning access are therefore distinguishable, and a paid seat is not proof of active use.

This arrangement creates several tests at once. A developer may want useful suggestions that fit an existing workflow. A manager may care whether the team's work improves enough to justify the expense. Security and legal reviewers may consider data handling and contractual terms. Procurement may need spending controls. These are analytical distinctions, not claims about how every company actually makes its decisions.

The [2024 GitHub-commissioned developer survey](https://github.blog/news-insights/research/survey-ai-wave-grows/) illustrates the difference between a user study and a purchasing study. Wakefield Research surveyed 2,000 non-manager members of software development teams at companies with at least 1,000 employees: 500 each in the United States, Brazil, Germany, and India. It asked whether respondents had ever used AI coding tools at or outside work, not how frequently they used them. It cannot establish how many employers purchased a particular model, how much those employers spent, or whether the reported benefits caused measurable productivity gains. GitHub sells an AI coding product, which is relevant when reading its commissioned research.

European firm statistics ask a different question again. In the [2024 EU survey reported by Eurostat](https://ec.europa.eu/eurostat/web/products-eurostat-news/w/ddn-20250123-3), 13.5% of enterprises in its covered sectors with at least 10 employees and self-employed persons used at least one of the defined AI technologies in their business. This is a firm-level measure of several kinds of AI, not an LLM customer count. It excludes smaller firms and does not identify the number of people using a tool inside each firm. Employee adoption and enterprise adoption answer different questions; neither can simply be substituted for the other.

## Developers buy capabilities to build someone else's product

A developer calling a model through an API can be the immediate technical customer without being the final beneficiary. The application might serve a legal team, a customer-service department, or external callers. The developer evaluates whether an output can be integrated, tested, and operated; the eventual user experiences the application, not necessarily the model interface itself.

[Anthropic's 2025 Economic Index analysis](https://www.anthropic.com/research/economic-index-geography) provides a useful but bounded view. In its sample from a subset of Anthropic's first-party API customers, the company mapped 44% of API traffic to computer or mathematical tasks, compared with 36% of tasks on Claude.ai. These are classified interactions in one provider's samples, not the share of all developers, all companies, or all LLM spending. The provider's automated classification is a measure of task patterns, not proof that the tasks were completed successfully. Still, the comparison shows why looking at the chat interface alone can miss a substantial type of demand: software sending model requests as part of other work.

For an API buyer, the practical question is broader than whether a demonstration looks impressive. Can the application work with the response? Are latency, reliability, access controls, and operating expense acceptable for the task? Does a failure create an inconvenience, or does it require a human to correct a consequential decision? The answers depend on the application and the buyer's own constraints.

## A customer-service chain

[Google Cloud's Telexpress case study](https://cloud.google.com/customers/telexpress), accessed December 27, 2026, describes an example involving a Taiwan-based customer-service software provider. Google says Telexpress integrated the Gemini Live API into its customer-service platform in April 2026, and that enterprise customers can define workflow rules, including when a request should be transferred to a human agent.

The case gives the roles concrete form. A caller speaks to the service. An enterprise chooses service rules for its customers. Telexpress builds a customer-service application. Google supplies model-related technology. A human agent may receive a transferred interaction.

Each participant has a different view of a successful exchange. The caller needs an answer or a workable route to a person. The enterprise needs a service that fits its policies and customers. The application supplier needs to make the workflow operate. The model supplier provides a component within that workflow. None of these needs can be inferred entirely from another.

The source is a vendor case study, not an independently audited outcome evaluation. It does not disclose the relevant contract payments or prove that every caller receives a satisfactory answer. In particular, the diagram above is an illustrative commercial arrangement, not a claim about Telexpress's invoices.

## The payment path can change

A common hypothetical arrangement is that an enterprise pays an application provider, and the application provider pays a model provider. Another arrangement sends the model bill directly to the enterprise. The same end-user experience could sit on top of either structure.

A documented example of the latter option appears in [Anthropic's platform release notes](https://platform.claude.com/docs/en/release-notes/overview). In a November 17, 2026 entry, Anthropic describes a beta linked-billing feature that lets an application's customer pay for Claude usage through its own Claude organization, subject to the feature's conditions. The developer can choose a billing policy per request, and the customer can set a spend cap or unlink the app. This is a particular beta feature, not a rule for all API products.

The contract can change incentives. If an application provider pays for model use, higher usage affects that provider's costs. If a business customer pays the model provider directly, the customer may gain more visibility into that bill while still paying for the application separately. Neither arrangement by itself says which party earns a profit or bears every other operating cost.

Model access also need not take just one form. [Alibaba Cloud's account of ZKH](https://www.alibabacloud.com/en/customers/zkh?_p_lc=1), a China-founded industrial procurement company, says that in 2024 ZKH began adapting a Qwen model using its own e-commerce data on cloud GPU instances, while also accessing the commercial Qwen-Max model through Model Studio. The account is a supplier's case study and does not disclose ZKH's bills. It illustrates a customer combining an adapted model with a managed model service; it does not establish that the model weights themselves were purchased. Compute, integration, and operation can matter even when the commercial arrangement for weights differs from that of a hosted API.

## What the roles reveal

The following is this article's reading of the evidence, not a measurement of market shares.

- **Demand is layered.** A caller or employee can create demand for an application; an application provider or enterprise can create demand for model access. The same task appears at several points in the chain.
- **Usage is not revenue.** Surveyed users, assigned seats, API interactions, paying organizations, and dollars spent have different denominators. A rise in one does not reveal the size or direction of the others.
- **Decision power is distributed.** A strong model can help a product, but a purchase can also depend on integration, permissions, support, budget, and the acceptability of mistakes.
- **The model brand can be visible or hidden.** A person may choose a chatbot directly, or interact with a service that selects and changes its underlying model without the person making that choice.
- **Expenditure can pass through several firms.** Adding an enterprise's application bill to the application provider's model bill as if both were separate final customer spending would count part of the same chain twice. The payments are real at each layer, but they answer different market-size questions.

These examples do not establish which customer segment is largest, how often companies switch providers, or whether an individual deployment is profitable. The sources examined were Pew's survey overview and use tables, GitHub's survey and access documentation, Eurostat's enterprise survey summary, Anthropic's usage analysis and release notes, and the two vendor case studies. They cover different populations and periods; they are not a single comparable dataset. Access dates for the cited material are December 27, 2026, and product terms can change before this article becomes eligible for publication.

The person asking the question is often not the person paying for the answer. To understand an LLM company's revenue, the next article turns from these roles to the ways providers charge: subscriptions, usage-based access, enterprise agreements, and distribution through cloud platforms.
