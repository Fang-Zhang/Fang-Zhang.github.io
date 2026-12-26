---
title: "Understanding an Industry: The Large Language Model Market (1/28): What Exactly Is the LLM Industry?"
date: 2027-04-26 05:55:01 +1200
categories: [AI, Business]
tags: [llm, ai industry, business models, markets, series]
description: "A map of model developers, model services, cloud platforms and applications, and a boundary for measuring the large language model market."
---

**Where this sits:** Part I of VII - Mapping the Industry. This is article 1 of 28 in *Understanding an Industry: The Large Language Model Market*. It defines the market the series will investigate and separates the businesses around a model from the model service itself.

![Seven parts of the series, with Part I highlighted and article 1 identified as the starting point.]({{ '/assets/pic/llm-industry-market-post-1-stage.png' | relative_url }})
_Part I, article 1 of 28. This is a conceptual series map, not market data._

A developer adds a writing assistant to a document application. A customer pays for the application. The application sends a request to a model service. The service runs the model on computing infrastructure. Somewhere else, a company designed the chips, a cloud provider owns or rents the machines, and a model developer trained the model.

Which of these payments belongs to the large language model industry?

There is no single boundary that answers every question. Counting everything that makes a model possible would include power stations and chipmaking equipment. Counting only the company that trained the model would miss the service selling access to it. Adding every payment along the chain would count some of the same spending more than once. Before estimating a market, the object being measured needs a name.

## From research model to commercial service

Language models did not begin with a single product launch. One useful landmark is the 2017 [Transformer paper](https://arxiv.org/abs/1706.03762), which proposed an attention-based architecture and reported experiments in translation and parsing. It was a research contribution, not a launch announcement for the market described here.

In November 2022, OpenAI [introduced ChatGPT](https://openai.com/index/chatgpt/) as a conversational system, with free use during a research preview and an invitation for user feedback. Its announcement also described limitations. That date is a product milestone, not the invention of conversational software or proof of a particular market size. The next article traces the longer history; this one starts from the commercial arrangements that can be examined today.

A large language model, in the sense relevant here, is a trained system that processes and generates language using learned parameters, often called weights. A model can be adapted for conversation, coding or other tasks. Some related systems also accept or produce images, audio or other forms of data. The series includes those closely related model services where they are relevant, while stating the boundary whenever the scope widens beyond language.

A model is not the same thing as a chatbot. A model can sit behind a chat interface, a programming tool or a service called by another application. The product a customer sees includes decisions around the model: interface, access, integration, billing and safeguards. Those functions can be supplied by the model developer or by other companies.

## One request, several roles

![A conceptual path from a customer through an application and model service to computing infrastructure, with payments potentially moving in the opposite direction and model development shown as a distinct role.]({{ '/assets/pic/llm-industry-market-post-1-flow.png' | relative_url }})
_A conceptual route, not a record of a particular transaction. Contracts and technical routes can differ; one company can occupy several roles._

**The model developer** builds or adapts a model. Development involves choices about data, training, evaluation and distribution. The developer may sell access, release weights under a license, distribute through partners, use the model inside its own products, or combine these approaches. A released set of weights can be valuable without producing a separate fee on each use.

**The model service provider** makes a model available to run. An application programming interface, or API, lets software send a request and receive a response without exposing a chat window to the end user. A service may charge for use, offer capacity under a contract or bundle access into a wider product. The developer and the service provider can be the same company, but need not be.

**The cloud platform** can provide computing infrastructure, a managed model service, or both. Its role is not limited to renting machines. In its [Bedrock documentation](https://aws.amazon.com/bedrock/faqs/), Amazon Web Services describes a managed service offering models from Amazon and other providers. [Anthropic's documentation](https://docs.anthropic.com/en/api/claude-on-amazon-bedrock) describes accessing Claude through Bedrock as well as through Anthropic's own API. These are distribution routes, not evidence that the companies receive equal shares of a customer's payment. Availability and terms can change.

**The application company** organizes a model around a user's task. It may add a document editor, a development environment, permissions, workflow and other software. [GitHub's documentation](https://docs.github.com/en/copilot/reference/ai-models/model-comparison) describes Copilot Chat and inline suggestions supporting multiple models. Choosing a coding assistant is therefore not necessarily the same decision as choosing a model developer: an application can sit between the user and more than one model.

**The customer and the user** can also be different parties. A business may purchase software for employees; a developer may choose a model service on the business's behalf; the person using the resulting tool may never see the service bill. Each can judge the same product differently: the user notices whether it helps, the developer whether it integrates, and the purchaser whether the arrangement is worth its cost and risk.

This map describes roles, not mutually exclusive company categories. A cloud company can develop models and distribute other developers' models. An independent lab can offer its own API and use a cloud distribution channel. An application company can switch models, combine them or run one itself. Moving a company into a single box hides precisely the overlaps that shape competition.

## Weights are a different route to market

Not every model request passes through an API owned by the model's original developer. Some developers distribute weights for others to download and run, subject to the applicable license. The runner must still obtain computing capacity and operate the service, even when there is no per-request model license payment. Downloadable weights are not by themselves proof that training data, code and every permitted use are unrestricted.

The [Qwen2.5 release description](https://qwenlm.github.io/blog/qwen2.5-llm/) illustrates the distinction. It describes downloadable models alongside separately offered Qwen API services through Alibaba Cloud Model Studio. Its model card identifies different licenses within the released family. This is a documented example of more than one distribution route, not a claim that the routes have the same economics or that every model in the family has the same terms.

For market measurement, the distinction matters. A hosted service using released weights can generate revenue for its operator and infrastructure suppliers even if the original model developer receives no fee on that request. Conversely, an enterprise can run weights on its own infrastructure, creating internal computing expenditure without an external model-service invoice for each use. Neither case makes the activity costless; it changes where the spending appears.

## Draw the boundary before counting

This series uses a **core model-service boundary**: external spending on access to running large language models and closely related model services, whether purchased directly from a developer or through an intermediary. For any actual estimate, the series will specify the customers, geography, period, included modalities, billing arrangements and treatment of taxes and bundled products. A boundary is a research choice, not a universally accepted industry definition.

Three neighboring measurements answer different questions:

- **Applications:** spending on products that use models to perform a task. An application subscription can pay for many functions, so its entire price is not automatically model-service spending.
- **Infrastructure:** spending on computing, cloud capacity, chips and related inputs. These enable model development and inference, but may also serve other workloads. Total cloud revenue is not model-service revenue.
- **The broader AI economy:** a wider collection of tools, services and inputs. It can be useful for other questions, but is not interchangeable with the narrower model-service boundary.

Consider the opening example again. If the customer pays an application provider, and that provider pays a model service, those are two transactions between different parties. Adding both gross payments would mix a final purchase with an intermediate input to that purchase. The same issue can recur when a service provider buys cloud capacity. Revenue at each step can be meaningful, but the sum is not automatically end-customer spending or the value created by the chain.

It is also wrong to assume that the full application payment belongs in the model-service market. A bundle rarely discloses a clean allocation. If one company owns the application, model and infrastructure, transfers between its internal divisions may not appear as external sales at all. The absence of a separately disclosed number is a limit on the evidence, not permission to invent one.

The earlier [map of six layers of the AI industry](/posts/six-layers-of-the-ai-industry/) follows the broader chain from power and cooling to applications, with capital as a side column. This series takes a narrower object and asks how the model-related pieces make money, compete and can be measured. The surrounding layers remain important without all becoming part of the same market total.

## What the map does and does not show

The author's reading is that the central commercial question is not simply who has the strongest model. A model can reach a customer through a direct service, a cloud platform, an application or a self-hosted deployment. Each route places different parties between the model and the user, and each can make a different part of the customer relationship visible. A model's capabilities matter, but access, integration, reliability, terms and the surrounding product can matter too. The importance of each is an empirical question for a particular customer and use.

The sources above establish that these routes and examples exist; they do not establish market shares, profitability, universal customer preferences or the eventual winners. The Transformer abstract, the 2022 launch introduction and limitations, the relevant Bedrock and Anthropic documentation, Qwen's introduction and model card, and GitHub's model-comparison introduction were examined. Provider descriptions are evidence of what those providers say they offer, not independent audits of performance or contracts. Live documentation was accessed on 27 December 2026 and can change before this future-dated article appears. The examples are not a complete global census.

## The series

### Part I: Mapping the Industry

1. What Exactly Is the LLM Industry? (this article)
2. How Did We Get Here?
3. Is the Industry Still in Its Early Stage?
4. Who Plays Which Role?

### Part II: How Do LLM Companies Make Money?

5. Who Uses LLMs, and Who Pays?
6. How Do Model Providers Make Money?
7. What Does It Cost to Build a Model?
8. What Does It Cost to Serve a Model?
{: start="5" }

### Part III: How Big Is the Market?

9. What Are We Measuring?
10. Estimating Demand from the Top Down
11. Estimating Demand from the Bottom Up
12. Why Do Market Estimates Differ So Much?
{: start="9" }

### Part IV: Competition and the Distribution of Profits

13. Following the Money Through the AI Stack
14. Where Could Profits Accumulate?
15. The Competition to Build Better Models
16. Open Weights, Closed Models, and Defensibility
{: start="13" }

### Part V: A Changing Industry

17. The Forces Reshaping the Market
18. Growth, Hype, and Industry Cycles
19. Which Indicators Are Worth Watching?
20. How Should an LLM Company Be Valued?
{: start="17" }

### Part VI: Researching the Industry

21. What Can Public Data Tell Us?
22. Reading Filings Without Inventing Numbers
23. Finding the Customer's Perspective
24. Using AI to Research AI
{: start="21" }

### Part VII: From Research to Judgment

25. An LLM Industry Map on One Page
26. Three Business Models, Three Different Bets
27. A Worked Market-Size Estimate
28. What We Know - and What We Still Cannot Know
{: start="25" }

A useful market map follows the contract as well as the technology. The next article goes back to the research and product developments that made these arrangements possible.
