---
title: "AI Safety, Explained (1/32): What AI Safety Actually Means"
date: 2027-03-24 05:55:00 +1300
categories: [Tech, AI/ML]
tags: [artificial-intelligence, ai-safety, risk-management, general-purpose-ai, series]
description: "A map of what AI safety covers: accidents, misuse, attacks on AI systems and systemic effects, how risk differs from hazard, and why documented harms, experimental demonstrations and modelled scenarios need to be kept apart. First of 32 articles."
---

**Where this sits:** Part I of VII - Problems and objectives. This is article 1 of 32 in *AI Safety, Explained*. Nothing comes before it, so this article supplies the vocabulary the rest of the series relies on: what the word "safety" covers, how a risk differs from a hazard, and how strong the evidence is for different kinds of harm. Articles 2 to 4 then take up concrete failures, mis-specified objectives and changes in the world that break a trained system.

![The seven parts of the series as a row of boxes, with Part I, Problems and objectives, highlighted as the current part covering articles 1 to 4.]({{ '/assets/pic/ai-safety-post-1-stage.png' | relative_url }})

*The seven parts of the series. Part I, highlighted, covers articles 1 through 4. Part and article groupings are this series' own.*

"AI safety" is used for several different problems. A chatbot that gives a customer a wrong refund rule, a criminal who uses a model to write scam messages, an attacker who hides instructions in a web page that a model will read, and a labour market changed by automation are all discussed under that label. They have different causes, different people who can fix them, and very different amounts of evidence behind them.

This article separates them. It uses the [International AI Safety Report 2026](https://internationalaisafetyreport.org/publication/international-ai-safety-report-2026) and NIST's [generative AI profile](https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence) as the main maps, three older papers for the accident, misuse and catastrophic-risk framings, and two legal decisions as concrete cases. The rest of the series is about the methods people use to make AI systems safer, how those methods work, and where the evidence for them is thin.

## A map of the series

### Part I - Problems and objectives

1. What AI Safety Actually Means (this article)
2. When an AI System Harms People
3. The Objective Is Not the Goal
4. When the World Changes

### Part II - Training for safer behavior

5. Safety Starts with Examples
6. Reinforcement Learning from Human Feedback
7. When Reward Models Become the Target
8. Direct Preference Optimization
9. Constitutional AI and AI Feedback
10. Teaching Models to Reason About Safety
11. Adversarial Training and Robustness
{: start="5" }

### Part III - Supervision beyond simple labels

12. The Scalable Oversight Problem
13. Outcome Supervision vs Process Supervision
14. AI Debate and Decomposition
15. Weak-to-Strong Generalization
{: start="12" }

### Part IV - Inside models and training data

16. Mechanistic Interpretability
17. Circuits, Interventions and Steering
18. Can Models Unlearn?
19. Privacy-Preserving Training
{: start="16" }

### Part V - What safety evidence shows

20. How Do We Measure Safety?
21. Red Teaming and Its Blind Spots
22. Evaluating Capabilities and Autonomy
23. Can We Monitor a Model's Reasoning?
{: start="20" }

### Part VI - Building safer systems

24. Safety Classifiers and Guardrails
25. Safety for Agents and Tools
26. Defense in Depth and Common Failures
27. Monitoring, Incidents and Recovery
{: start="24" }

### Part VII - Society, decisions and limits

28. From Individual Failures to Systemic Risk
29. Standards and Frameworks
30. The Safety Case for Deployment
31. How Research Labs Approach AI Safety
32. What AI Safety Has and Has Not Solved
{: start="28" }

Articles are plain text until they are published. Each article states which kind of source it draws on: a research paper, a vendor report, a confirmed deployment or an independent evaluation. Those are different levels of evidence, and a method described in a paper is not thereby known to be in production anywhere.

## Risk, hazard and harm

NIST's AI Risk Management Framework defines risk in the AI context as a composite measure of an event's probability of occurring and the magnitude or degree of its consequences ([AI RMF 1.0](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf), citing ISO 31000 and OMB Circular A-130). Consequences can be positive or negative, and negative impacts can fall on individuals, groups, communities, organizations, society, the environment and the planet.

That definition has two ingredients, how likely and how bad. This article breaks them into three working terms. They are the article's own vocabulary, not NIST's.

1. **Hazard:** a property or behaviour of a system that could lead to harm, such as producing confident false statements, following instructions found in untrusted text, or giving operational details for a dangerous process.
2. **Exposure:** who or what meets the hazard, how often, and with how much ability to notice or correct it. A hazard that appears only in a laboratory test has little exposure; the same hazard in a product used by many people has a lot.
3. **Consequence:** the size and distribution of the resulting harm, which depends on the setting. The same wrong sentence is trivial in a casual conversation and serious in a legal filing or a medical decision.

Reducing a risk can therefore work on any of the three. A developer can reduce the hazard (a model that fabricates less), reduce exposure (restrict the system to settings where errors are caught) or reduce consequences (limit what a wrong output can trigger). Much of the series is about which of these a given method actually changes, and which it only appears to change.

NIST's profile adds a point about harm itself: its footnote on the term says that harm presumes a baseline, and the profile highlights examples where someone's situation is worse than it would have been without any AI system. A system that is imperfect but better than the alternative is a different case from one that makes things worse, and the profile treats the second as the unambiguous harm.

## Four lenses on what can go wrong

No single taxonomy is standard. The International AI Safety Report 2026 sorts risks from general-purpose AI into three categories: malicious use, malfunctions and systemic risks. NIST's generative AI profile (NIST AI 600-1, 26 July 2024) lists twelve risks "unique to or exacerbated by" generative AI, from confabulation to intellectual property and environmental impacts, and in a footnote suggests grouping them in a similar three-way scheme derived in part from the UK's earlier international scientific report on advanced AI safety. Hendrycks, Mazeika and Woodside's [An Overview of Catastrophic AI Risks](https://arxiv.org/abs/2306.12001) uses four categories of its own: malicious use, AI race, organizational risks and rogue AIs.

For this series, four lenses are enough. The fourth, attacks on AI systems, is treated by the Report and by NIST mostly under misuse and information security, but it differs enough in mechanism to be worth separating.

![A table of four lenses on AI harm, accident or malfunction, misuse, attack on the system and systemic effect, each with where the harm starts, an example from the sources and the evidence level the sources report.]({{ '/assets/pic/ai-safety-post-1-lenses.png' | relative_url }})

*Four lenses and the evidence each one rests on. The grouping and the evidence column are this article's summary of the sources read; the figure presents no new measurements and does not rank the lenses by importance.*

### Accidents and malfunctions

Here a system fails while someone is using it for its intended purpose. [Concrete Problems in AI Safety](https://arxiv.org/abs/1606.06565) (Amodei, Olah, Steinhardt, Christiano, Schulman and Mane, 2016) defined accidents in machine learning as unintended and harmful behaviour that may emerge from poor design of real-world AI systems. It organized five research problems by where the fault originates: a wrong objective function (side effects and reward hacking), an objective too expensive to evaluate frequently (scalable supervision), or undesirable behaviour during learning (safe exploration and distributional shift). That paper predates large language models, and the series returns to several of its categories in articles 3, 4 and 12.

Two documented cases show the lens in a language-model setting. In *Moffatt v. Air Canada* (2024 BCCRT 149, decided 14 February 2024), a customer asked an airline's website chatbot about bereavement fares. The chatbot's answer, as quoted in the [tribunal's reasons](https://decisions.civilresolutionbc.ca/crt/crtd/en/525448/1/document.do), said a reduced fare could be requested after travel within 90 days, while a linked airline page said the policy did not apply to requests made after travel. The tribunal found that the airline had not taken reasonable care to ensure the chatbot was accurate, rejected the airline's suggestion that the chatbot was a separate legal entity, and ordered it to pay a total of $812.02, of which $650.88 was damages. The decision describes a small-claims dispute about one fare, and it says Air Canada provided no information about the nature of its chatbot, so it is evidence about liability for a wrong answer, not about how that system worked.

In *Mata v. Avianca*, a federal court in New York issued an [opinion and order on sanctions](https://www.courtlistener.com/docket/63107798/54/mata-v-avianca-inc/) on 22 June 2023. The court found that the lawyers had submitted non-existent judicial opinions with fake quotes and citations created by ChatGPT, and had continued to stand by them after the court questioned them. It imposed a $5,000 penalty jointly on the respondents and required them to send letters to the client and to each judge falsely named as an author. The harm here ran through a person: a model produced plausible false citations, and a professional filed them. Whether a different checking step would have caught them is a question about the workflow around the model, and article 12 and Part VI return to it.

Neither case is an experiment, and neither measures how often such failures happen. The International AI Safety Report summarizes the broader picture as follows: current systems sometimes fabricate information, produce flawed code and give misleading advice, and current techniques can reduce failure rates but not to the level required in many high-stakes settings.

### Misuse

Here the system works, and a person uses it to cause harm. The Report lists AI-generated content for scams, fraud, blackmail and non-consensual intimate imagery, manipulation, cyberattacks, and biological and chemical weapons information. Its evidence statements differ by item. For scams and similar content, it says the occurrence of the harms is well documented while systematic data on prevalence and severity is limited. For influence and manipulation, AI-generated content in experiments can be as effective as human-written content at changing beliefs, and real-world use is documented but not yet widespread. For cyber operations, it reports that criminal groups and state-associated attackers are actively using general-purpose AI, and that whether attackers or defenders benefit more remains uncertain. For biological and chemical risks, it says that in 2025 multiple developers released new models with additional safeguards because they could not exclude the possibility that the models could assist novices, and that how far material barriers still constrain such actors is hard to assess.

An older reference point is [The Malicious Use of Artificial Intelligence](https://arxiv.org/abs/1802.07228) (Brundage and co-authors, 2018, revised 2024), a forecasting report that analyzed how AI may change the threat landscape in digital, physical and political domains. Its role is historical: it shows that misuse was being analyzed before current systems existed, and its forecasts are not evidence about today's incidents.

### Attacks on AI systems

Here the AI system is the target. NIST's [Adversarial Machine Learning taxonomy](https://csrc.nist.gov/pubs/ai/100/2/e2025/final) (AI 100-2 E2025, final 24 March 2025) organizes attacks by machine learning method, life-cycle stage and the attacker's goals, capabilities and knowledge. For language-model applications, [Greshake and co-authors](https://arxiv.org/abs/2302.12173) argued in 2023 that applications which retrieve outside content blur the line between data and instructions, and demonstrated indirect prompt injection against Bing's GPT-4 powered chat, code-completion engines and synthetic applications built on GPT-4. That is an experimental demonstration by the researchers, described in their abstract as showing practical viability. It does not say how often such attacks happen in the wild, and the abstract states that effective mitigations were lacking at the time of writing.

Safety and security overlap here. A model that is safe against casual requests can fail against a patient adversary, and a model with strong security controls can still give wrong answers to its legitimate users. This series returns to attacks where they bear on evaluation, guardrails and deployment.

### Systemic effects

Here no single output is the problem. The harm comes from many deployments changing how institutions and people behave. The Report's systemic category covers labour-market impacts and risks to human autonomy. On labour markets, it says economists disagree on the magnitude of future impacts, and that early evidence shows no effect on overall employment but some signs of declining demand for early-career workers in some AI-exposed occupations such as writing. On autonomy, it says early evidence suggests that reliance on AI tools can weaken critical-thinking skills and encourage automation bias, the tendency to trust system outputs without sufficient scrutiny. These are evidence summaries with stated uncertainty. Article 28 returns to them.

The Report places loss of control under malfunctions, not systemic risk. It states that current systems lack the capabilities to pose such risks, and that models have become more likely to distinguish test settings from real deployment and to find loopholes in evaluations. Loss of control is the clearest example of a risk where the severity is high and the present evidence is indirect, and it is why the next section matters.

## How strong is the evidence?

The Report names a problem it calls the evidence dilemma: AI capabilities improve quickly while evidence about their risks is slow to arrive and hard to assess, so acting early can entrench ineffective measures and waiting for conclusive data can leave society exposed. It also says the evidence base is uneven. Some risks, such as harms from AI-generated media or cybersecurity vulnerabilities, now have robust empirical evidence, while evidence for risks that may arise from future capabilities relies on modelling exercises, laboratory studies under controlled conditions and theoretical analysis.

A working scale for the series follows from that. It is this article's own, and each step is a different kind of statement.

1. **Documented incident:** something happened to a real person or organization and an independent record exists, such as a court order or a tribunal decision. The Air Canada and Avianca cases are at this level, with the caveat that each is a single case.
2. **Experimental demonstration:** researchers showed that a behaviour can occur under stated conditions. Greshake and co-authors' attacks are at this level. It shows that something is possible against a given system version, not how common it is.
3. **Vendor or agency report:** an organization describes its own system, tests or measures. Such reports are useful and often the only source for non-public systems, but the organization chooses what to report.
4. **Independent evaluation or replication:** a party without a stake in the result tests a claim. It is the strongest of these, but it is rare for non-public systems and may use different versions or settings from the original claim.
5. **Modelled or speculative scenario:** an argument about what could happen under assumptions. It can be important, and it is not an observation.

A benchmark result or a guardrail does not move a claim to a higher level on its own. A test measures a bounded set of cases, and the Report's own phrase for the gap is the evaluation gap: performance on pre-deployment tests does not reliably predict real-world utility or risk. Part V takes up what a test can and cannot establish. Safety in this series also never means a guarantee. The Report says systems can be made more robust by layering multiple safeguards, an approach called defense in depth, and also that technical safeguards still show significant limitations. A layered system can still fail, and its layers can fail together.

## What the sources support

This section is this article's reading.

1. **Safety is several problems.** Accidents, misuse, attacks and systemic effects have different causes and different remedies. A method designed for one does little for another: refusing a harmful request does not make a model more accurate, and a more accurate model does not resist injected instructions.
2. **Harm depends on exposure and consequence as well as on the model.** The Air Canada and Avianca cases involved an output that was wrong and a person or institution that acted on it. Both are about a model output moving into a decision, which is why article 2 follows the path from output to harm.
3. **The evidence differs by lens.** For accidents and misuse, documented incidents exist, with limited data on how often they occur. For attacks, experimental demonstrations are the main evidence read here. For systemic effects and loss of control, the sources describe early or indirect evidence and stated uncertainty.
4. **The two concerns are not rivals.** Present harms and future risks are listed side by side in the Report, which separates what is already materializing from what remains uncertain. The series follows that separation and does not use present failures as proof of future scenarios, or future scenarios as proof that present failures are minor.

## Scope

This article read the International AI Safety Report 2026 contributors page, executive summary, introduction and the opening of chapter 1 from the website text; chapters 2 and 3, which hold the detailed evidence for each risk, were not read in full, so the evidence statements above come from the executive summary. It read the NIST AI RMF 1.0 definition of risk and the AI 600-1 introduction, list of risks and categorization footnote. It read the abstracts of Concrete Problems in AI Safety, The Malicious Use of Artificial Intelligence, An Overview of Catastrophic AI Risks, Greshake and co-authors' paper and NIST's adversarial machine learning taxonomy, not the full papers. It read the full text of the Air Canada tribunal decision and the Mata v. Avianca sanctions opinion, which are two cases and not a sample. All figures are as reported by their sources and none was rerun. The wider literature on risk taxonomies, including Weidinger and co-authors' 2021 paper [Ethical and social risks of harm from Language Models](https://arxiv.org/abs/2112.04359), which identifies 21 risks in six areas, was not surveyed beyond its abstract.

The next article follows one of the four lenses in detail, using documented cases to trace how an unreliable or biased output turns into a decision and then into harm, and noting where the evidence concerns systems other than language models.
