---
title: "Understanding an Industry: The Large Language Model Market (4/28): Who Plays Which Role?"
date: 2027-04-27 05:55:01 +1200
categories: [AI, Business]
tags: [llm, ai industry, business models, markets, series]
description: "A map of model developers, cloud platforms and applications, and why one company can occupy several roles."
---

**Where this sits:** Part I of VII - Mapping the Industry. This is article 4 of 28 in *Understanding an Industry: The Large Language Model Market*. The previous article examined uneven signs of maturity; this one maps the organizations and functions that make a model available to users.

![Seven parts of the series, with Part I highlighted and article 4 identified as mapping participants and overlapping roles.]({{ '/assets/pic/llm-industry-market-post-4-stage.png' | relative_url }})
_Part I, article 4 of 28. This is a conceptual series map, not market data._

A developer asks a coding assistant to explain an unfamiliar function. The answer appears inside an editor. Behind that small interaction are several distinct jobs: building a model, operating it, incorporating its output into an application, and providing the computing resources on which it runs. The person using the assistant may never see which organizations performed those jobs.

There is no rule that each job belongs to a different company. A model developer can sell direct access, distribute through a cloud platform and offer its own application. A cloud company can offer its own models alongside those made by other firms. An application can let a user choose among models from several providers. The important unit of the map is therefore the **role in a particular arrangement**, not a permanent label attached to a company.

![A conceptual map connects a user to an application, model service and infrastructure, with a model developer supplying the model service.]({{ '/assets/pic/llm-industry-market-post-4-roles.png' | relative_url }})
_The author's conceptual map of one possible arrangement. Arrows indicate service relationships, not ownership or the direction of payment. Other arrangements can combine, replace or bypass boxes._

## Start with the job, not the corporate name

The model developer creates or adapts a model: it organizes the training process, produces the resulting parameters, and may test and refine the model for particular uses. That does not automatically tell us who provides the servers, who sells access to the finished model or who builds the application a user sees.

The model-service operator makes a model available for requests. For a hosted API, it is responsible for a running service rather than simply handing over a file. Depending on the arrangement, the operator might be the model developer, a cloud provider or another hosting company. A customer that deploys weights itself takes on some operating work, although it can still rent infrastructure or use managed tools.

The infrastructure provider supplies computing and related services. The relevant resources can include accelerators, networking, storage and data-center capacity. An infrastructure provider is not necessarily the model's creator. Equally, a model developer that relies on rented infrastructure is not therefore merely an application company.

The application provider connects model capabilities to a task. An application may add an interface, retrieve relevant information, connect tools, manage permissions or present outputs for review. These choices matter because the user experiences the whole workflow, not an isolated model response. An application can use one model or several; it can also perform substantial work without calling a model at every step.

These roles are analytical categories, not a census of companies. The rest of the map is easier to read through specific, dated examples.

## A model lab can sell through more than one door

A model lab focused on developing models can offer an API directly and also make models available through a platform run by another company. The two routes need not have identical interfaces, terms, locations or operating arrangements. Access through a platform does not mean the platform created the underlying model.

Amazon's [September 2023 Bedrock launch announcement](https://aws.amazon.com/blogs/aws/amazon-bedrock-is-now-generally-available-build-and-scale-generative-ai-applications-with-foundation-models/) described a managed service offering models from several organizations, including Anthropic and Amazon. Its examples included Anthropic's Claude in the chat playground and Amazon's Titan Embeddings. In that documented arrangement, Anthropic was a model provider and AWS supplied the Bedrock access environment; Amazon also had its own model offering. The announcement does not disclose the economics of a particular customer request or establish which party earned a particular margin.

This matters to a buyer. The question is not only "Which model?" but also "Through which service, under whose terms, and with which operating controls?" The same model family can be encountered through different channels. Availability and contractual details change, so a historical announcement should not be treated as a current catalog or contract.

An independent lab is a useful contrast with a company spanning cloud, model and application businesses. It is not a synonym for self-sufficiency: partnerships, investors and infrastructure dependencies can still matter. Nor does using a cloud platform mean that a model lab has ceased to be a model developer.

## An integrated provider can also distribute rivals

Integration means that one corporate group performs several functions; it does not mean all of its products must use only its own models. A platform can develop models, host outside models and supply the computing environment for applications. The Bedrock example shows this overlap at the level of a particular offering, not the complete business of Amazon or Anthropic.

There are reasons a platform and a model developer might cooperate while also competing. The platform can offer customers a choice of models within a familiar environment. The model developer can reach customers through another distribution channel. At the same time, a platform's own model may be an alternative to a partner's model for some tasks. These are possible incentives, not evidence that either side has a particular undisclosed contract, bargaining advantage or profit.

The customer's relationship is also more than a model name. An organization may choose a route because of procurement, existing systems, data-handling requirements, geography, technical features or support. The relative importance of those factors depends on the customer and the terms actually offered. A map that places every cloud company in an infrastructure-only box misses these choices; a map that labels every cloud customer a direct customer of the model developer misses the distribution relationship.

## Open weights change who can operate a model

Some developers make model weights available under a license. The weights are the learned numerical parameters needed to run a model; access to them can let another party deploy or adapt that model rather than calling only the original developer's hosted endpoint. It does not eliminate the need for computing, serving software, evaluation, monitoring or a review of the applicable terms.

The Qwen team's [September 2024 Qwen2.5 announcement](https://qwenlm.github.io/blog/qwen2.5/) described several open-weight models and separately offered APIs for Qwen-Plus and Qwen-Turbo through Model Studio. The announcement specified different license treatment for some variants. It illustrates two distribution routes within one model family, not a promise that every Qwen model has the same license or that the historical catalog remains unchanged. It is one Chinese provider's account, not a description of every provider in China.

The label "open weights" is narrower than a claim that everything needed to reproduce a model has been released. It also says little by itself about permission to use, modify or redistribute a specific model. Meta's [Llama 3.1 model card and community license](https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct), for example, grant specified rights subject to conditions, including redistribution requirements and a separate license requirement for parties exceeding its stated user threshold at the version's release date. Those are terms for that version, not a definition of every open-weight license.

The [July 2024 Mistral Large 2 announcement](https://mistral.ai/news/mistral-large-2407/) provides another contrast: Mistral described downloadable weights for the instruct model, hosted access through its own platform, and a research license under which commercial self-deployment required a separate commercial license. The page now marks that model deprecated. Downloadable weights are therefore not evidence of unrestricted commercial use, and an older release announcement is not a current purchasing guide.

For an application builder, the choice is not simply "open versus closed." It is a choice among particular models, licenses and operating routes. A hosted service transfers some operational work to its provider. Running permitted weights gives the operator different choices and responsibilities. Either route can involve other suppliers; neither establishes a universal cost or quality advantage.

## The application is a role, not just a wrapper

An application provider decides how a model's output enters a user's work. It may control what context is supplied, what actions are available, what the user sees and how results are checked. Those design choices can affect usefulness and risk even when the underlying model is unchanged.

GitHub's [February 2025 description of Copilot Edits](https://github.blog/news-insights/product-news/github-copilot-the-agent-awakens/) described an editor interface for making changes across files and a choice of foundation models from OpenAI, Anthropic and Google for initial edit suggestions. GitHub also described a separate endpoint for applying proposed edits. That is a company description of a specific product at a specific time, not evidence that every Copilot request follows the same path or that the listed choices remain available today.

The example makes the distinction concrete: a model developer contributes a model; the application organizes an editing workflow around model output. A developer can accept, reject, test or revise proposed changes. The model supplier and application provider can be different, and a single application can expose more than one supplier's model. Neither the number of models in a menu nor a polished interface proves that the underlying service is reliable for a particular task.

## Follow one arrangement at a time

Consider a hypothetical business using a coding application. Its employee sees the application and reviews an output. The application provider selects or offers a model service. The service runs a model created by a developer, using computing capacity supplied by an infrastructure provider. Some of those roles may belong to the same group; some may be purchased from separate firms. This is an illustration, not a claim about a particular customer's configuration.

Now change one feature: the business deploys licensed weights on its own infrastructure. The model developer is still present, but the business takes on more of the model-service role. It may still use outside infrastructure, support or deployment software. The set of logos can look similar while the allocation of responsibility changes substantially.

A useful investigation asks:

- **Who created or adapted the model?** Identify the specific version, not just the name on the interface.
- **Who operates the endpoint?** Distinguish a developer's direct service from a platform-operated or customer-operated deployment.
- **Who owns the customer-facing workflow?** Identify the application, its integrations and the controls available to the user.
- **What can be changed or moved?** Check model availability, access terms, license conditions, technical dependencies and the work required to switch.
- **What is actually observable?** A product page can establish an offered route; it rarely reveals customer-specific contract terms, internal costs or profits.

## The author's reading

The industry is better understood as a network of overlapping functions than as a row of mutually exclusive company types. Integration can bring several functions under one organization, while partnerships connect separate organizations across the same functions. Both can occur within the same company at the same time.

That distinction prevents two errors. First, the company visible to a user is not necessarily the company that developed the model. Second, the company that developed the model does not necessarily control every route through which it reaches a user. Distribution and operation are separate questions from creation.

The examples do not establish which arrangement will dominate or where profits will accumulate. They show why those questions require evidence about actual customers, contracts, alternatives and costs rather than a diagram alone.

## Limits of this map

The passages cited above were examined in the AWS launch announcement, Qwen release announcement, Meta model card and license, Mistral release announcement, and GitHub product description. The sources were accessed on 27 December 2026. They are provider accounts, not independent audits of deployed customer systems. Several describe historical releases; product availability, pricing, licenses and terms can change. They do not measure market share, profitability, a complete supply chain or the prevalence of each arrangement.

A role map shows how a service can reach a user; it does not yet show who decides to buy it or who ultimately pays. The next article begins Part II by separating end users, business purchasers, developers and decision-makers.
