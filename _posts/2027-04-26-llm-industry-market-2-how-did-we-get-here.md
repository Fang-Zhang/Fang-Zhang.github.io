---
title: "Understanding an Industry: The Large Language Model Market (2/28): How Did We Get Here?"
date: 2027-04-26 05:55:02 +1200
categories: [AI, Business]
tags: [llm, ai industry, business models, markets, series]
description: "How language modeling research, model scaling, hosted APIs, conversational products and downloadable weights contributed to today's LLM market."
---

**Where this sits:** Part I of VII - Mapping the Industry. This is article 2 of 28 in *Understanding an Industry: The Large Language Model Market*. The first article defines the market boundary; this one traces selected research and commercial milestones behind the services and distribution routes within it.

![Seven parts of the series, with Part I highlighted and article 2 identified as the history of research and services.]({{ '/assets/pic/llm-industry-market-post-2-stage.png' | relative_url }})
_Part I, article 2 of 28. This is a conceptual series map, not market data._

A model that completes text is not automatically a business. Someone must train it, make it available, decide who can use it, build an interface and pay for the computers that run it. Today's large language model market grew around changes in all of those activities, not just around a single research discovery.

The history is often told as a succession of ever larger models followed by a chatbot. That story misses two important distinctions. A research result is not the same as a product launch, and a product launch is not evidence that a particular business model is profitable. The path from predicting language to selling model access involved choices about data, computing, interfaces and distribution as well as improvements to models themselves.

![Selected milestones from neural language modeling in 2003 to downloadable model releases in 2023, separated into research, service, product and distribution examples.]({{ '/assets/pic/llm-industry-market-post-2-history.png' | relative_url }})
_Selected milestones, not a complete history or proof that one event caused the next. Dates refer to the cited papers and announcements discussed below; spacing is by event, not elapsed time._

## Before the large model

A language model assigns probabilities to sequences of words or other pieces of text. One practical use is to estimate what might come next, given the text already seen. Such estimates were useful before contemporary conversational assistants existed. They are not, on their own, a guarantee that a generated answer is true or useful.

The 2003 [neural probabilistic language model paper](https://www.jmlr.org/papers/v3/bengio03a.html) contrasted its approach with models based on short sequences of words, often called n-grams. A difficulty for those earlier approaches is that many possible word sequences will not appear in the training data. The paper proposed learning representations of words alongside the probability function, so that patterns involving similar words could inform predictions about sequences not seen exactly as written.

This was not the invention of statistical language modeling or the first use of neural networks for language. It is a useful landmark because it states the problem clearly: language has far more possible combinations than a dataset can enumerate, and a model needs some way to generalize beyond exact repeats. The paper reported experiments on two text corpora; those results should not be confused with a measurement of a modern assistant's abilities.

## An architecture, then different ways to pretrain

The 2017 [Transformer paper](https://arxiv.org/abs/1706.03762) proposed a sequence-processing architecture built around attention rather than the recurrent layers common in earlier sequence models. Attention lets a representation at one position incorporate information from other positions. In the paper's translation experiments, the authors reported competitive results and advantages in parallelization and training time. That result concerned the tasks and comparisons in the paper, not every possible language task.

The Transformer was a research architecture, not a customer-facing model service. It also did not prescribe one way to train or use every later model. In 2018, [BERT](https://arxiv.org/abs/1810.04805) used Transformer-based representations pretrained on unlabeled text with both left and right context. The researchers described adapting the pretrained model to tasks such as question answering through further task-specific training. This was an important example of reusing a general representation, but BERT's bidirectional encoding is not the same procedure as generating a long answer one token at a time.

The distinction matters commercially. A reusable model can serve as an input to many products, but the way it is adapted, hosted and packaged determines what a customer actually buys. A model built for a narrow prediction task, a general text-completion endpoint and a chat application are different offerings even if they share techniques.

## Bigger models, broader experiments

In 2020, the authors of [Scaling Laws for Neural Language Models](https://arxiv.org/abs/2001.08361) reported empirical relationships between language-model prediction loss and model size, dataset size and training computation under their experimental conditions. Lower prediction loss is a measure of how well the model predicts held-out text; it is not the same thing as customer satisfaction, factual reliability or profit.

The same year, the [GPT-3 paper](https://arxiv.org/abs/2005.14165) described a 175-billion-parameter model evaluated on tasks specified through text, including examples in the prompt rather than task-specific weight updates. The authors reported strong results on several datasets, with few-shot performance sometimes competitive with earlier fine-tuned approaches. This did not mean the model worked equally well for all tasks, or that a few examples in a prompt constituted training the model's weights.

Why did this matter for a market? A developer could experiment with several tasks through a common interface rather than necessarily obtaining a separate model for each one. That is a possible product advantage, not proof that one model is best for every application. A common interface can lower some integration work while leaving difficult questions about errors, latency, privacy and cost.

Scale is not a single dial. In 2022, the [Chinchilla study](https://arxiv.org/abs/2203.15556) examined how to allocate a fixed training-compute budget between model size and training tokens. Within the researchers' setup, their results suggested increasing both together; their Chinchilla model used the same training-compute budget as a larger comparison model and performed better on the reported range of evaluations. That result challenges the idea that parameter count alone determines quality. It is a finding about the tested training allocation, not a universal rule for the total lifetime cost of serving a model to customers.

## From a model to an API

In June 2020, [OpenAI announced an API](https://openai.com/index/openai-api/) for access to its models. The announcement described a text-input, text-output interface, GPT-3-family models and an initial private beta rather than general availability. It identified the API as a potential revenue source and said controlled access could help the company respond to misuse. Those are OpenAI's stated reasons, not independent proof that either its safety measures or its commercial strategy succeeded.

An application programming interface changes the division of work. The provider operates a model service; a developer sends requests from an application and receives results. The developer does not necessarily need to possess the model weights or build the full serving system. The provider, in turn, gains a distribution relationship with developers and can set access conditions. Hosted access does not eliminate infrastructure costs; it places responsibility for a substantial part of operation with the service provider.

The interface also makes a model an intermediate input. A user may buy an application without buying directly from the model provider. A hosted API can therefore generate a transaction between businesses behind a separate customer-facing product. Adding the full value of both transactions would not automatically produce a valid measure of final spending, because one may be an input to the other.

This launch was an example, not the beginning of all commercial language technology. Nor does an API announcement disclose the margins, customer retention or allocation of value among the companies involved. Those questions require separate evidence.

## From completing text to following a conversation

A text predictor does not automatically know which responses people want. The 2022 [InstructGPT paper](https://arxiv.org/abs/2203.02155) described adapting GPT-3 using demonstrations written by labelers and rankings of model outputs, followed by reinforcement learning from human feedback. The authors reported that human evaluators preferred outputs from a smaller InstructGPT model to those of a much larger GPT-3 model on their prompt distribution. They also noted that the models still made mistakes.

That result concerns a particular evaluation and preference signal. It does not show that the smaller model was universally more capable or that human feedback made answers consistently truthful. It does show why a product can depend on more than a pretrained model's size: what people demonstrate, how outputs are evaluated and how the model is adapted can change the behavior presented to users.

In November 2022, OpenAI [introduced ChatGPT](https://openai.com/index/chatgpt/) as a conversational system and made it free during a research preview to gather feedback. Its announcement described follow-up questions and also acknowledged limitations. A chat interface gives people a direct way to interact with a model without writing software against an API. It does not, by itself, reveal who will continue using the product, what they will pay or which provider will earn a profit.

The two routes are related but commercially distinct. An API serves developers integrating a model into software. A chat application gives an end user an interface and associated product experience. A company can offer both, while another application company can build on a model service without owning the underlying model.

## Weights travel differently from requests

Hosted APIs were not the only way the industry developed. In July 2023, [Meta announced Llama 2](https://ai.meta.com/blog/llama-2/), including model weights and starting code, with availability through several distribution channels. Its [license](https://ai.meta.com/llama/license/) permitted uses subject to conditions and required an additional license for entities meeting a specified large-user threshold. The existence of downloadable weights should therefore not be treated as permission for every use or as proof that all training materials were released.

In China, Alibaba states that its first [Qwen and Qwen Chat open-weight models](https://www.alibabagroup.com/en-US/ai-governance/our-approach) were published in August 2023, with code, weights and documentation available through model-sharing platforms. Its later [Qwen2.5 release](https://qwenlm.github.io/blog/qwen2.5-llm/) describes both downloadable models and API services. The licenses and access conditions of individual releases matter; a family name is not a substitute for reading them.

These examples illustrate different choices, not a ranking of countries or proof that every participant follows one regional strategy. Distributing weights lets another organization adapt or run a model under the applicable terms. Selling hosted access instead makes the provider's running service part of the offering. A company can combine the two. The operator of a model using downloaded weights may earn service revenue, while the original developer may not receive a fee for each request. The economic arrangements cannot be inferred solely from the model release.

## What the sources show

The author's reading is that four developments came together: techniques for generalizing over language, reusable pretrained models, ways to make models more responsive to instructions, and distribution mechanisms that put models into applications or users' hands. They did not arrive as a single package. Research opened possibilities; companies and users still had to discover which products, contracts and workflows were useful.

This is not a straight line from one laboratory to one business model. BERT and GPT-3 illustrate different uses of pretraining. The OpenAI API and ChatGPT illustrate different interfaces and customer relationships. Llama 2 and Qwen illustrate that model weights can be distributed as well as used behind hosted services. None of these examples establishes a market share, a profitable price or a durable competitive advantage.

The historical evidence is selective. The cited paper abstracts were examined for Bengio's neural language model, the Transformer, BERT, the scaling-laws study, GPT-3, Chinchilla and InstructGPT. The relevant launch descriptions, the Llama 2 license's commercial terms and Alibaba's release descriptions were also examined. Company announcements document what the companies said they released or intended; they are not independent audits. The sources were accessed on 27 December 2026. This account omits many research groups, languages, products and earlier commercial systems; its milestones are not claims of exclusive priority.

The history explains why the industry has several overlapping forms, but not how mature each one is. The next article asks whether an industry with rapid research, established infrastructure and changing products can meaningfully be described as early-stage.
