---
title: "Understanding an Industry: The Large Language Model Market (16/28): Open Weights, Closed Models, and Defensibility"
date: 2027-05-01 05:55:01 +1200
categories: [AI, Business]
tags: [llm, ai industry, business models, markets, series]
description: "Compare open-weight and closed-model strategies, their business models, ecosystem effects, and the switching costs that remain."
---

**Where this sits:** Article 16 of 28, in Part IV: Competition and the Distribution of Profits. The previous article examined competition across capabilities and service attributes. This one asks how access to model weights changes competition, and where a company can still defend its position.

![Series map highlighting Part IV, Competition and the Distribution of Profits](/assets/pic/llm-industry-market-post-16-stage.png)

*The current stage of the series. Illustration by the author.*

A model provider can sell access to a model it operates, release model weights for others to run, or combine both approaches across its portfolio. These choices do not merely determine who can download a file. They change who can host a model, customize it, distribute it, and build a business around it.

The consequential question is not whether openness defeats proprietary business models. It is which parts of the stack become replaceable, which remain difficult to substitute, and who can capture value around them. Releasing weights can widen distribution without ensuring that the original developer earns revenue from each use. Keeping weights private can support a differentiated service without making customers permanently captive.

The examples and documentation below were examined on December 27, 2026. Model terms, product capabilities and availability can change; the examples do not describe every model in a provider's portfolio.

## What is actually open?

A model's weights are learned parameters used with its architecture to produce outputs. When weights are available under terms that permit local use, a customer may be able to run the model outside the developer's hosted service. Depending on the license, the customer may also be able to modify or redistribute it. Those possibilities are different from having the data, code and information needed to reconstruct the training process.

The [Open Source Initiative's Open Source AI Definition 1.0](https://opensource.org/ai/open-source-ai-definition) requires, among other things, model parameters, training and inference code, and sufficiently detailed information about training data to enable a skilled person to build a substantially equivalent system. It also specifies licensing conditions. The definition does not simply require the release of every training dataset. It is one organization's definition, not a universal legal test. A release described as open-weight does not, by that description alone, establish that it meets these criteria.

Terms differ even when weights are downloadable. The [Qwen3 repository](https://github.com/QwenLM/Qwen3) says its open-weight models use Apache 2.0. The [Apache license](https://www.apache.org/licenses/LICENSE-2.0), in section 4, permits redistribution and modification subject to conditions including providing the license and preserving applicable notices. The repository directs users to the license files for individual models; check the actual artifacts and terms before deployment.

Contrast that with Meta's [Llama 2 Community License](https://ai.meta.com/llama/license/), dated July 18, 2023. It includes a separate permission requirement for an entity whose products or services, including those of affiliates, exceeded 700 million monthly active users in the month before that version's release date. It also limits use of the materials or outputs to improve other large language models, with an exception for Llama 2 and its derivatives. This is a specific historical license, not a description of all Llama versions. The practical lesson is to read the applicable model license, rather than infer rights from a label or from a code repository's license.

## One set of weights, several businesses

The Qwen team makes Qwen3 weights available and documents several inference frameworks for running them. Its repository also lists Alibaba Cloud Model Studio among providers offering Qwen3. The same model family can therefore reach customers through self-managed deployments and hosted services. This establishes distribution options, not how much revenue or profit any of them generates.

The customer that downloads a model still needs somewhere to run it. An infrastructure provider can sell compute; a managed host can sell an operational service; an integrator can configure a model for a particular workflow; an application company can package the result with data, interfaces and support. The model developer can participate in some of these activities, but it does not automatically collect a fee whenever another party runs eligible weights.

The United States offers another example of a company releasing weights: [OpenAI's gpt-oss repository](https://github.com/openai/gpt-oss) describes fine-tunable models under Apache 2.0 and provides examples for running them with available tooling. This is evidence of a particular release, not evidence that all of the company's models are open-weight or that the release is profitable. An organization need not choose one access policy for its entire portfolio.

A managed option also need not come from the model's original developer. [Amazon Bedrock Custom Model Import](https://aws.amazon.com/bedrock/custom-model-import/) says it accepts supported models customized outside Bedrock and makes them available through a serverless API alongside existing models. AWS describes infrastructure management as part of the service. This does not imply that every model can be imported, that migration is automatic, or that a customer has actually moved a workload.

![Conceptual comparison of service-only and open-weight models, portable components, and remaining switching costs](/assets/pic/llm-industry-market-post-16-defensibility.png)

*Conceptual illustration by the author. Possible sources of leverage are not measured market outcomes.*

## What a closed service can defend

For this comparison, a closed model means that customers use a provider-operated service without receiving rights or access to run its weights themselves. It does not mean that every part of the surrounding software is closed.

A service provider may defend its position through model capabilities, but the service is more than the model. Customers may value predictable operations, support, security commitments, integrations, specialized tooling, or the convenience of an interface used across a large organization. Some buyers will prefer these even when an eligible open-weight alternative exists. Others will place more value on control over deployment or customization. The relevant comparison is the whole workload, not the price of obtaining weights alone.

Keeping weights private can also limit a customer's ability to move the identical model to another host. That limitation can help preserve a service relationship, but it is not proof of durable pricing power: customers might switch to a different model, build around several providers, or find that the service does not justify its price. A model's capabilities must remain valuable enough to compensate for whatever control the customer gives up.

## What open weights change - and what they do not

When rights and technical compatibility permit, access to weights gives a customer another option: run a particular model on its own infrastructure or select a provider willing to host it. A customer can also explore adaptations rather than depend entirely on the original developer's release schedule. This can reduce dependence on a single model-serving company, while creating competition among hosts and tools around the same model.

But possession is not operation. Hardware, capacity planning, upgrades, security, monitoring and incident response remain someone else's job only if the customer pays someone else to do them. A hosted open-weight model can still create dependency on its host's billing, security controls, managed services or operational expertise. Moving the weights is not the same as moving the entire production system.

API compatibility can make part of that system easier to replace. The [vLLM developer-preview documentation](https://docs.vllm.ai/en/latest/serving/online_serving/openai_compatible_server/) describes a server implementing selected API interfaces and lists model and parameter limitations. A compatible endpoint can reduce some client-side integration work; it does not promise identical model behavior, outputs, latency, safety measures or supported features. A replacement still needs to pass the customer's own tests.

The costs that remain can sit in different places:

- **Application behavior:** prompts, output formats, tool calls and evaluation suites may need adjustment for a different model, even if the request format looks familiar.
- **Data and governance:** moving a workflow may require new access controls, contractual review and validation of where data is processed.
- **Operations:** serving the same weights on another system can require different hardware, scaling and monitoring arrangements.
- **Organizational knowledge:** staff, processes and support arrangements accumulate around a deployed service. A technically portable component is not necessarily a frictionless organizational migration.

These are mechanisms to investigate, not measured switching costs. They vary by deployment and can be reduced through deliberate design, shared standards, contractual choices and testing. Open weights expand the available choices; they do not guarantee that each choice is inexpensive or equivalent.

## The author's reading: defensibility moves, rather than disappears

The attractive feature of a widely used open-weight model is also the challenge for its developer: adoption can spread beyond its own sales channel. A cloud or hardware provider may welcome the increased demand for complementary services. An application company may use the weights to create a specialized product. The developer may benefit through its own services, distribution or ecosystem, but those benefits are hypotheses until supported by evidence about its actual economics.

A closed-service provider makes the opposite trade: it retains control over the hosted model but must persuade customers to purchase access rather than choose alternatives. Its strongest defense may be a package of model quality, workflow and operations, not secrecy alone. An open-weight provider can likewise have defensible advantages in training, brand, distribution or managed operations; making one artifact available does not make every supporting capability easy to copy.

The industry-level consequence is a shift in bargaining possibilities, not a predetermined winner. More choice at the model layer can increase pressure on some providers while creating opportunities for businesses selling the complements. Whether any particular company captures those opportunities depends on costs, contracts, competition and customer behavior that the cited documents do not disclose.

## Limits and the next question

This article examined the cited license sections, model repositories and product documentation, not private contracts, provider margins, customer retention data or a controlled migration experiment. Vendor documentation describes offered features, not independent proof of adoption, savings or reliability. Nothing here establishes a market share or ranks business models by profitability.

Access to weights changes the set of feasible choices; defensibility depends on what customers need and what remains hard to replace. The next article turns from the competitive position of individual providers to the forces reshaping the market as a whole.
