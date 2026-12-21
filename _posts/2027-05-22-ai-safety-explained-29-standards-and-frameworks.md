---
title: "AI Safety, Explained (29/32): Standards and Frameworks"
date: 2027-05-22 05:55:00 +1200
categories: [Tech, AI/ML]
tags: [artificial-intelligence, ai-safety, standards, nist-ai-rmf, iso-42001, eu-ai-act, governance, series]
description: "What the NIST AI Risk Management Framework, ISO/IEC 42001, the EU AI Act and the EU code of practice for general-purpose AI each require, who checks, and what independent evaluations say, with a script that compares the 2023 NIST framework with its December 2026 draft."
---

**Where this sits:** Part VII of VII - Society, decisions and limits. This is article 29 of 32 in *AI Safety, Explained*. Article 28 widened the frame from one system to many systems that share models and users. This article looks at the documents institutions use to manage those risks: frameworks, standards, codes and laws, which look alike on a reading list and differ sharply in what happens to someone who ignores them.

![Part VII of the series as a row of five boxes, articles 28 to 32, with article 29, Standards and frameworks, highlighted.]({{ '/assets/pic/ai-safety-post-29-stage.png' | relative_url }})
_Where this article sits. It is the second article of Part VII; articles 30 to 32 follow._

A statement such as "the system follows the NIST framework", "the company is ISO 42001 certified" or "the provider signed the EU code" sounds like one kind of assurance. It is four. The first describes voluntary guidance that nobody checks by default. The second describes an audit of an organization's management process. The third describes a voluntary route to showing compliance with a law. The fourth describes a legal obligation. Which one is meant decides how much the statement says about the safety of a particular model.

The sources below are uneven on purpose. Most are official or standards-body documents: the [NIST AI RMF 1.0](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf), its [Generative AI Profile](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf), the [December 2026 draft of version 2.0](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.2400-101.ipd.pdf) with its [press release](https://www.nist.gov/news-events/news/2026/12/nist-drafts-updated-super-intelligence-risk-management-framework-seeks), the catalogue pages for [ISO/IEC 42001](https://www.iso.org/standard/42001) and [ISO/IEC 23894](https://www.iso.org/standard/77304.html), the European Commission's pages on the [AI Act](https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai) and its [timeline](https://ai-act-service-desk.ec.europa.eu/en/ai-act/eu-ai-act-implementation-timeline), and the [general-purpose AI code of practice](https://digital-strategy.ec.europa.eu/en/policies/contents-code-gpai) with its [Safety and Security chapter](https://ec.europa.eu/newsroom/dae/redirection/document/118119). Four are independent of the bodies that wrote the documents: a [peer-reviewed analysis of ISO 42001 audits](https://doi.org/10.60097/ACIG/226764), an [evaluation of company safety frameworks](https://arxiv.org/abs/2512.01166), a [civil-society review of the same frameworks under the EU code](https://cdt.org/insights/general-purpose-ai-code-of-practice-implementation-a-rights-blindspot/), and a [Berkeley report on catastrophic-risk guidance for the NIST framework](https://arxiv.org/abs/2206.08966). One script, written for this article, compares two public NIST texts. None of the sources measures whether following a framework reduces harm. That gap is stated again at the end.

Status is as read on 21 December 2026. The draft of NIST version 2.0 is open for comment, and the EU timeline was changed in 2026, so some dates below may move again.

## Four kinds of document

![Four columns: voluntary guidance, certifiable management standard, industry code linked to law, and law with harmonised standards, each showing examples, who is bound, what is checked and what a claim of use means.]({{ '/assets/pic/ai-safety-post-29-mechanism.png' | relative_url }})
_Four kinds of document with different force. The grouping is this article's, not an official classification._

Voluntary guidance tells an organization what to do and leaves the decision to them. The NIST AI RMF 1.0 says it is "voluntary, rights-preserving, non-sector-specific, and use-case agnostic". A certifiable management-system standard, in the ISO sense, specifies a process an organization can build and an independent body can audit. An industry code is written by outside experts and signed by companies, and can be recognized by a regulator as one way to meet a legal duty. A law binds everyone in its scope and is enforced by authorities. The EU AI Act also relies on harmonised standards, which are European standards developed on a Commission request to support specific legal requirements and which the Commission says give businesses a "clear pathway to compliance".

These layers interact. The NIST draft cites ISO/IEC 42001 in its text. The EU code is written to serve a legal article. Harmonised standards are written to serve requirements in a law. A reader meeting any one of them needs to know which layer it belongs to before drawing a conclusion about safety.

## NIST AI RMF: structure without a pass mark

The NIST AI Risk Management Framework 1.0 was published in January 2023. Its Core has four functions: GOVERN, MAP, MEASURE and MANAGE. They contain 19 categories and 72 subcategories; the counts are checked by the script later in this article. A subcategory is an outcome, such as MEASURE 2.6 on evaluating safety or MANAGE 4.3 on incidents and errors, not a test.

Three statements in the text set expectations. The Core's actions "do not constitute a checklist". The framework "does not prescribe risk tolerance": organizations decide how much risk they will bear, and legal or regulatory requirements can influence it. And where a system presents unacceptable risk, including where "catastrophic risks are present", the framework says "development and deployment should cease in a safe manner until risks can be sufficiently managed". So the document names a stopping condition but leaves the threshold to the adopter. That is a design choice, and it explains why "uses the NIST framework" says little by itself: two organizations can follow it faithfully and accept very different risk levels.

The [Generative AI Profile](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf) (NIST AI 600-1, July 2024) applies the framework to generative systems. It lists twelve risks it describes as unique to or exacerbated by generative AI, from CBRN information or capabilities and confabulation to information security, intellectual property and value-chain integration, and maps them to suggested actions. Like the framework, it is voluntary.

The Berkeley report by Barrett and co-authors, written in 2022 while 1.0 was in development, is the independent counterpart to the official text. It argues that the framework needed more concrete guidance for events with very high or catastrophic consequences, covering misuse, scope of impact assessments, human rights and reporting, and it proposes a profile for general-purpose systems. The Generative AI Profile above is a separate NIST document with its own scope, and whether the report's recommendations were adopted into either text was not checked.

## The 2026 revision, and what the comparison shows

On 9 December 2026 NIST released an initial public draft of version 2.0, open for comments until 8 February 2027. The draft's own title uses the term "Super Intelligence": the White House's [Executive Order 14434](https://www.whitehouse.gov/presidential-actions/2026/09/inaugurating-the-era-of-super-intelligence/) of 29 September 2026 directs executive agencies to use "Super Intelligence" and "SI" in place of "Artificial Intelligence" and "AI" in official documents, and NIST's press release says it has updated its communications accordingly. This article keeps "AI RMF" for the 2023 document, "SI RMF 2.0" for the draft, and the ordinary term elsewhere. The press release says the draft responds to the 2025 White House AI Action Plan, is "designed to be easier to use than the 2023 version", incorporates feedback and a new focus on "agentic and generative" systems, and that "no changes have been made to the overall structure of the framework". It also says the draft is "backward-compatible with Version 1.0, so that those already using the RMF will not need to make significant changes to their activities".

That is a claim about continuity. A script written for this article tests the part of it that can be tested from the two documents: the structure and the wording of the 72 subcategories.

### What the script does

`rmf_diff.py` reads text extracted from the two PDFs, finds each subcategory ID (for example "MEASURE 2.6") in the Core tables, and compares the sentences. It joins hyphenated line breaks, removes page headers, rewrites the draft's "SI" as "AI", and strips the short descriptive title that the draft adds after each ID. Similarity is the word-level ratio from Python's `difflib`, where 1.0 means identical words. No language model is involved.

![Left: a dot plot of word-level similarity for each of 72 subcategories by function. Right: a bar chart showing 1 identical, 4 between 0.80 and 0.99, 20 between 0.50 and 0.79, and 47 below 0.50.]({{ '/assets/pic/ai-safety-post-29-demo.png' | relative_url }})
_Comparison of the 72 subcategories in the 2023 framework and the December 2026 draft. Script run on the two NIST PDFs._

The script was run on both documents. It found 72 subcategory IDs in each, with no ID present in only one. By function, GOVERN has 19, MAP 18, MEASURE 22 and MANAGE 13. The structural claim holds: the four functions and 72 subcategories carry over.

The wording does not carry over unchanged. Only one subcategory, MANAGE 4.1, has identical words after normalization. Four more score between 0.80 and 0.99, twenty between 0.50 and 0.79, and forty-seven fall below 0.50. The median similarity is 0.26 for GOVERN, 0.32 for MAP, 0.34 for MEASURE and 0.46 for MANAGE. Word overlap is a crude measure: a sentence rewritten to say the same thing in different words scores low, and some of the changes are clarifications. The numbers show that "backward-compatible" describes the structure and intent, not the text.

Reading the pairs shows the kind of change. In 1.0, MEASURE 2.6 says the system "is evaluated regularly for safety risks" and "is demonstrated to be safe"; the draft says the SI system "is evaluated for safety (see Section 3.2), and its residual risk does not exceed the organizational risk tolerance". The 1.0 text for MANAGE 4.3 says incidents are communicated "to relevant AI actors, including affected communities" and that processes "are followed and documented"; the draft says "to impacted stakeholders and other relevant SI actors" and that processes "are followed". GOVERN 6.1 is the least similar pair, 0.04: version 1.0 covers third-party risks "including risks of infringement of a third-party’s intellectual property or other rights", while the draft describes protocols to "bridge transparency gaps in third-party components, perform TEVV on external products, and safeguard proprietary data". The section on trustworthiness characteristics also changes: 1.0 lists "Fair – with Harmful Bias Managed", and the draft lists "Fair" and adds a new "Accurate, with Systematic Error Managed" that treats systematic error as another name for bias.

Whether these edits make the framework easier to use, as NIST says, or remove commitments that users relied on, cannot be settled by a similarity score. Both are reasonable readings of the examples above. The comment period exists to settle it.

## ISO/IEC 42001: a certifiable process

[ISO/IEC 42001:2023](https://www.iso.org/standard/42001), published in December 2023, specifies requirements for establishing, implementing, maintaining and continually improving an artificial intelligence management system within an organization. [ISO/IEC 23894:2023](https://www.iso.org/standard/77304.html) is companion guidance on AI risk management. The standards are sold, and this article relied on the catalogue pages, the ISO explainer and secondary analysis, not the full texts.

Unlike NIST's framework, an organization can be audited against 42001 and certified by an independent body. Parlov, Mudrić and Mateša examine what that certification establishes. Their analysis finds that audits assess organizational governance through "scope-bound, sampled, and time-bound evidence", and that auditor competence requirements under ISO/IEC 42006 may strengthen the credibility of judgements but do not turn management-system certification into "technical cybersecurity validation, product certification, or a binding compliance determination". It is a doctrinal and standards-interpretive paper, not an empirical study of audits, and it was read in part. The practical reading is that a certificate says an organization has a defined process for managing AI risk within a stated scope. It does not say a particular model is safe, and it does not by itself establish compliance with a law.

## The EU AI Act: law, and what standards do for it

[Regulation (EU) 2024/1689](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A32024R1689), the AI Act, is binding. According to the Commission's timeline, which takes account of the 2026 amendments known as the Digital Omnibus on AI, the main milestones are these: prohibitions and AI literacy apply from February 2025; rules for general-purpose AI models apply from August 2025; transparency rules and enforcement start in August 2026, including enforcement concerning general-purpose AI models; a new prohibition on systems generating non-consensual sexual deepfakes and child sexual abuse material applies from 2 December 2026; rules for the high-risk systems listed in Annex III apply from 2 December 2027; and rules for high-risk AI embedded in regulated products apply from 2 August 2028. The Commission's page lists high-risk obligations including risk assessment and mitigation, logging, documentation, human oversight, and robustness, cybersecurity and accuracy.

The dates for high-risk systems moved because standards were not ready. A CEN-CENELEC newsletter item written by the European Trade Union Confederation, reporting on an October meeting of the joint technical committee for AI, says that after the Omnibus amendments adopted in June 2026 the start of high-risk obligations "was postponed due essentially to the unavailability of the harmonized standards necessary for their implementation", and that the Commission's standardization request now sets a deadline of February 2027. The Commission's [standardisation page](https://digital-strategy.ec.europa.eu/en/policies/ai-act-standardisation) says harmonised standards offer "legal certainty and reduced compliance costs" and "a clear pathway to compliance". This is a secondary account from one stakeholder, but it fits the Commission's timeline and shows a general point: a legal duty to manage risk needs a technical standard that says how, and law can wait for it.

## The code of practice for general-purpose models

The most directly safety-relevant document in this set is the Safety and Security chapter of the general-purpose AI [code of practice](https://digital-strategy.ec.europa.eu/en/policies/contents-code-gpai), published on 10 July 2025. The Commission describes the code as "a voluntary tool", prepared by independent experts, and says the Commission and the AI Board have confirmed it is "an adequate voluntary tool" for showing compliance. The chapter applies only to providers of the most advanced models, those subject to the AI Act's systemic-risk duties under Article 55. The Center for Democracy and Technology describes the threshold as training compute above 10^25 floating-point operations.

The chapter is concrete. Reading it against the rest of this series, its ten commitments include:

- a Safety and Security Framework that sets out how the provider will identify, analyze and accept risk (Commitment 1);
- systemic risk identification that must treat four risks as specified: chemical, biological, radiological and nuclear; loss of control; cyber offence; and harmful manipulation (Commitment 2 and Appendix 1.4);
- acceptance criteria defined as measurable risk tiers, with "at least one systemic risk tier that has not been reached by the model", applied with a safety margin that accounts for uncertainty such as under-elicited evaluations (Measure 4.1);
- a decision whether to proceed with development, release or use of the model based on that determination (Measure 4.2);
- independent external model evaluation by qualified evaluators, unless the model is similarly safe or safer than a reference model, or the provider cannot appoint evaluators despite early search efforts, in which case the added uncertainty must be considered (Appendix 3.5);
- serious incident reporting to the AI Office with deadlines counted from awareness of the model's involvement: two days for serious and irreversible disruption of critical infrastructure, five for a serious cybersecurity breach including exfiltration of model weights, ten for a death, and fifteen for serious harm to health, fundamental-rights infringements, or serious harm to property or the environment, then updates at least every four weeks and a final report within 60 days after resolution (Measure 9.3).

These connect to other articles in this series: risk tiers and release gates (article 30 returns to them), external evaluation (the earlier articles on testing), and incident handling (article 27). On the decision to proceed, the code is more procedural than the NIST framework. It is voluntary only in the sense that a provider may choose another route to comply with the law.

## What independent evaluations say

Three independent sources test these documents against practice, and they point in a consistent direction.

Stelling and co-authors assessed the published safety frameworks of twelve AI companies against 65 weighted criteria drawn from risk management in other high-risk industries, such as aviation and nuclear power. Overall scores ranged from 34% (Anthropic) to 8% (Cohere) with a median of 18%. The authors say that "many aspects are missing or under-specified", that such low scores may be natural given how young AI risk management is, and that the frameworks are "limited as accountability functions" because the commitments are vague enough that it is hard to tell whether they were kept. A company adopting every leading practice already used by peers would score 54%. This is a preprint that scores documents, not behavior. Its criteria are the authors' own adaptation from other industries, so another team could weigh them differently.

The Center for Democracy and Technology reviewed the frameworks of four providers that tie their documents to the code (Anthropic, OpenAI, Microsoft and xAI), with a cutoff of 29 July 2026. Its finding is that "none of them consider any risks to fundamental rights or public health as part of their frontier risk identification process": the risks assessed are the four mandatory ones, plus automated AI research and development at two companies. It reads xAI's explicit tie to the mandatory list as treating the code as "a ceiling and not as a foundation of compliance", and notes that serious incidents go only to the AI Office with no public disclosure. CDT is an advocacy organization with a rights focus, and this was a desk review of public summaries; the full frameworks are available to the AI Office and may contain more.

Parlov and colleagues, above, supply the third check from the standards side: a certificate's evidentiary weight is bounded by its scope, sampling and time.

None of these three measures how a framework changes outcomes. They measure what documents say and what an audit can establish.

## What the sources support

![Evidence table for the ten source groups: kind of evidence, what each reports, and the read depth and limit that applies.]({{ '/assets/pic/ai-safety-post-29-evidence.png' | relative_url }})
_Each source group, the kind of evidence it provides and how deeply it was read._

Four claims, each limited to what was read.

The documents differ in force, and the difference is large. The NIST framework is voluntary and leaves risk tolerance to the user. ISO/IEC 42001 is voluntary but auditable, with the audit limited to process. The EU code is voluntary but tied to a legal route. The AI Act is binding and enforced. Statements about "compliance" should be read with that ladder in mind.

Frameworks are changing faster than the habits built on them. NIST's 2.0 draft keeps the structure and rewrites most of the text, the EU moved its high-risk dates, and the code has existed only since July 2025. A claim of conformity without a version and a date is incomplete.

The documents ask for process, evidence and disclosure more than for outcomes. The code's commitments are the strongest example, and they are also the clearest case where independent reviewers find that published summaries do not show how risk identification was done.

Whether any of this reduces harm is not established by these sources. An organization can follow a framework and still ship an unsafe system, and an unsafe system can exist without any framework being violated. That is the same limit that applies to benchmarks earlier in the series: a pass mark on a process or a test is not a safety guarantee.

For a practitioner, the useful questions about any such claim are specific. Which document and which version? Which obligation within it? Who verified, with what evidence, over what scope, and when? Is any of it public? What happens if the claim is false: nothing, loss of a certificate, or a regulatory action?

## Open questions

Whether voluntary frameworks reduce incidents is untested in the sources read here; measuring it would need comparisons across organizations that adopt and do not adopt them, with outcome data that is rarely public. Whether harmonised standards for AI will be ready by the February 2027 deadline and how they will treat general-purpose models is open. Whether the code's incident and evaluation commitments are being met cannot be seen from outside while reports go only to the regulator. And whether the NIST revision strengthens or loosens what users commit to will be settled in the comments and the final text.

## Scope of the claims

The NIST AI RMF 1.0, the Generative AI Profile, the SI RMF 2.0 draft and the code's Safety and Security chapter were extracted as full text and read for the sections discussed, not line by line throughout. ISO/IEC 42001 and 23894 were read only through catalogue pages, the ISO explainer and one secondary paper, because the standards are paywalled. The AI Act itself was not read; dates and obligations come from Commission pages that describe the Act as amended by the Digital Omnibus on AI, and the Official Journal text should be checked for binding wording. The Stelling preprint was read at abstract level; the Berkeley report at abstract level; Parlov and colleagues in part; the CDT review in full; the CEN-CENELEC item is a stakeholder's account. This article covers NIST, ISO/IEC, the EU AI Act and the EU code; it does not cover US state laws, other national regimes, sector-specific rules, or other standards bodies. The script's similarity numbers describe two PDF texts and depend on its normalization rules. No claim here is about whether any framework has made AI systems safer.

Article 30 turns from the documents to the decision they feed: how a developer assembles claims, evidence, counterarguments and release gates into a safety case for deploying a system.
