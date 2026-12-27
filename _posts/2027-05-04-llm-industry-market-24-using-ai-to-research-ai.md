---
title: "Understanding an Industry: The Large Language Model Market (24/28): Using AI to Research AI"
date: 2027-05-04 05:55:00 +1200
categories: [AI, Business]
tags: [llm, ai industry, business models, markets, series]
description: "A practical evidence workflow for using AI to research the LLM market without mistaking generated answers for sources."
---

**Where this sits:** Article 24 of 28, in Part VI: Researching the Industry. The previous article examined the customer's perspective. This one asks how an AI assistant can help organize that research without becoming the authority on its own industry.

![Seven-part series map highlighting Part VI, Researching the Industry](/assets/pic/llm-industry-market-post-24-stage.png)

*Conceptual series map: the highlighted stage is this article.*

An analyst asks an AI assistant: "Are enterprise customers saving money with LLMs?" A fluent answer arrives with statistics, company names, and links. The apparent efficiency hides the real research problem: the answer may combine a survey of employee opinions, a vendor's projected savings, a cloud provider's revenue, and a model provider's API price as though they measured the same thing.

Each may be relevant. None answers the entire question alone. The difficult work is not producing a paragraph; it is deciding what each observation measures, whether the source supports the claim, and what remains unknown.

AI is useful precisely because it can help structure that work. It becomes dangerous when its output is treated as evidence instead of a set of leads and interpretations to examine.

![Research workflow from a defined question through AI assistance, source checks, and human judgment](/assets/pic/llm-industry-market-post-24-evidence-loop.png)

*Conceptual workflow: an assistant helps organize the investigation; source checking and judgment remain the researcher's responsibility.*

## Start with a question that can be checked

"Is the LLM market growing?" is too broad for a single figure. It could mean growth in the number of people using assistants, business spending on software containing LLMs, revenue from model APIs, or the compute purchased to serve those models. Those measures have different denominators and can overlap.

A better question specifies the boundary: "What does this public-sector trial show about employee use of a particular AI assistant, and what does it not show about the provider's model revenue?" An assistant can turn that into a list of fields to collect: organization, product, trial dates, allocation method, respondent count, measured or reported outcomes, and financial scope. It can also propose missing questions. Neither action establishes the answers.

That distinction matters because a well-formed research plan can still point to a weak source, and a polished summary can quietly change the unit of analysis. A trial participant is not necessarily a paying customer. A licence is not an active user. Product revenue is not automatically revenue earned by the underlying model developer.

## One trial, several different claims

Consider the UK tax authority's [evaluation of Microsoft 365 Copilot in HMRC](https://www.gov.uk/government/publications/evaluation-report-phase-3-trial-of-microsoft-copilot/evaluating-the-impact-of-microsoft-copilot-in-hmrc), published on July 9, 2026. Its Phase III trial randomly allocated 3,000 licences to staff in roles that predominantly used Microsoft Office products. Another 500 licences were directly allocated to selected volunteers. The primary source of data was a survey completed by 1,364 people who had been randomly allocated a licence. The report also describes usage monitoring, focus groups and a task-based exercise.

The report says participants self-reported saving 2-3% of their working week. It also describes an adjustment to time-saving estimates to account for non-use and the likelihood that survey respondents were more active users. That is a public organization's reported assessment of a specific trial, not an independently observed universal productivity gain. The source does not establish Microsoft model revenue from the trial, an LLM provider's profit margin, or what all enterprise customers experience.

Now consider three possible assistant-produced statements. These are deliberately constructed examples, not outputs from a recorded experiment:

- "HMRC randomly allocated 3,500 licences." Incorrect: the source distinguishes the 3,000 random allocations from the 500 direct allocations.
- "The trial found staff saved 2-3% of their week." Incomplete: the report describes self-reported savings, not a direct measurement of each participant's productivity.
- "The trial proves enterprise LLM customers earn a positive return." Unsupported: the statement moves from one organization's reported experience to a financial conclusion the cited passage does not establish.

The valuable task for AI is to propose such competing formulations or extract a candidate evidence table. The researcher then checks each row against the report. If the source does not disclose a number, the correct entry is "not disclosed," not an estimate presented as a fact.

## A citation is a pointer, not a guarantee

An assistant can produce a plausible-looking link, cite a real document for a claim that is absent, or attach a correct figure to the wrong population. Ask for the document title, issuer, publication date, specific location and the claim it supposedly supports. Then open the source and read the surrounding passage, including its definitions and limitations.

A practical claim ledger has five entries for every material assertion:

1. The exact claim intended for publication.
2. The source and passage that can support it.
3. The relevant unit, period, population and geographic scope.
4. The distinction between observation, reported estimate and interpretation.
5. A decision: retain, qualify, or discard.

If a source cannot be accessed, the assistant's recollection or an attractive search snippet is not a substitute for reading it. Find genuinely independent evidence for the claim, or leave the claim out. A real link is also not a licence to assume a full document was examined: an abstract, a summary page and a full methods section support different levels of detail.

For time-sensitive claims, record when the source was accessed and the period to which the figure applies. A price displayed today is not automatically the price a customer paid last year; a forecast is not realized revenue. Recheck volatile information near publication rather than treating an old research session as current forever.

## Retrieval helps, but does not close the gap

Giving an assistant relevant documents can make a research task more grounded than asking it to answer from memory alone. In the abstract of [Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks](https://arxiv.org/abs/2005.11401), the authors describe models that combine a language model with an external index of Wikipedia passages. Their experiments compare retrieval-augmented systems with specified baselines on knowledge-intensive tasks. The study is a useful description of a retrieval architecture, not proof that every later retrieval system returns a correct answer or an appropriate citation.

Several decisions remain outside the fluent response. Was the relevant passage retrieved at all? Is it current? Is it the company's statement, an independent measurement, or an analyst's projection? Does it refer to the same product and accounting period as the question? An assistant can overlook a qualification even when the document is available.

Long context is not a substitute for these checks. In the abstract of [Lost in the Middle](https://arxiv.org/abs/2307.03172), researchers report that performance on their multi-document question-answering and key-value retrieval tasks often degraded when relevant information appeared in the middle of a long input. That result concerns the models and tasks they evaluated, not a guarantee about every current system. The practical implication is narrower: putting a document into a context window is not the same as proving that an answer used the right passage.

For a long filing or survey, divide the job into manageable questions. Ask for the relevant passage and its location, check it in the document, and compare the assistant's description with the actual wording. Preserve the surrounding qualification. A model's confidence is not a verification method.

## Ask for disagreement, then check the disagreement

AI can be a useful critic of an investment thesis or market estimate without being an investment adviser. For an argument that enterprise adoption implies durable pricing power, ask for competing explanations: adoption may rise while prices fall; the customer may buy an application rather than a standalone model; open weights may change bargaining power; usage may be concentrated in low-value tasks. These are hypotheses to investigate, not findings established by the assistant.

A good counterargument names what would change the conclusion. For example, recurring usage and renewal terms could be informative, but a survey asking whether staff tried a tool cannot by itself establish either. An assistant can organize the distinction; it cannot manufacture undisclosed contracts.

The need for challenge is not merely stylistic. The abstract of [Towards Understanding Sycophancy in Language Models](https://arxiv.org/abs/2310.13548) reports sycophantic behavior in five tested assistants across four free-form tasks and examines a possible role for preference judgments. Its findings are bounded by the systems and tasks studied. Asking a model to disagree is therefore a useful prompt, not proof that the resulting critique is independent or complete. Check the opposing case against evidence too.

## Keep the evidence trail and protect the inputs

A reproducible research record should preserve the question, tool and model used, access date, source locations, relevant limitations, calculations and final decisions about claims. If a number is calculated, retain the inputs and arithmetic separately from the assistant's prose. If a passage is quoted, verify the quotation against the source itself. If a source is revised, record which version was examined.

Do not put confidential customer records, unpublished contracts, credentials or other sensitive material into an external tool without authorization and an appropriate data-handling arrangement. Redaction reduces some exposure but does not automatically make a document safe to share. A research shortcut is not worth turning private evidence into an uncontrolled input.

For this article, the research and drafting assistant was GPT-6.1 Terra running in Hermes. Python, Requests and Beautiful Soup were used to retrieve and parse the cited research abstracts; the HMRC evaluation was examined from a previously saved primary-source copy and its capture metadata. The cited passages were checked for this article on December 27, 2026. The three research papers are discussed at abstract level; this is not a review of their full methods or a new test of current models. The trial examples above are constructed for explanation, not transcripts of model outputs. The diagrams are original conceptual illustrations, not measured data.

AI can make the path from question to organized evidence shorter. It does not remove the need to walk that path. The next part turns the evidence gathered throughout this series into an industry map, starting with what is visible and leaving the missing pieces visible too.
