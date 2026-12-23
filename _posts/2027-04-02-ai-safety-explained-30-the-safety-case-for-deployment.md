---
title: "AI Safety, Explained (30/32): The Safety Case for Deployment"
date: 2027-04-02 05:55:02 +1300
categories: [Tech, AI/ML]
tags: [artificial-intelligence, ai-safety, safety-case, deployment, risk-assessment, evaluations, governance, series]
description: "How a developer argues that a frontier model is acceptably safe to release: claims, evidence, defeaters, release gates and residual risk, what published templates and vendor reports show, and a script that tests the arithmetic of confidence in a safety case."
---

**Where this sits:** Part VII of VII - Society, decisions and limits. This is article 30 of 32 in *AI Safety, Explained*. Article 29 covered the frameworks, standards and laws that ask organizations for risk management. This article looks at the document those frameworks keep asking for in one form or another: the argument that a particular system is acceptably safe to release.

![Part VII of the series as a row of five boxes, articles 28 to 32, with article 30, The safety case for deployment, highlighted.]({{ '/assets/pic/ai-safety-post-30-stage.png' | relative_url }})
_Where this article sits. It is the third article of Part VII; articles 31 and 32 follow._

Earlier articles produced evidence: capability evaluations, red-team results, monitoring data, interpretability findings. Evidence alone does not make a deployment decision. Someone has to say what the evidence is evidence of, what else could explain it, what would change the answer, and who accepts what is left over. A safety case is the form that statement takes.

The sources are of four different kinds, and the article keeps them apart. Academic proposals: [Clymer et al.](https://arxiv.org/abs/2403.10462) on a general framework, [Goemans, Buhl et al.](https://arxiv.org/abs/2411.08088) on a cyber-capability template, [Balesni et al.](https://arxiv.org/abs/2411.03336) on scheming, and [Barrett et al.](https://arxiv.org/abs/2502.05791) on confidence. A regulator-style critique from safety engineering: [Leveson](https://dspace.mit.edu/handle/1721.1/102833), the [Nimrod Review](https://www.gov.uk/government/publications/the-nimrod-review), and two recent appraisals by [Feakins, Habli and Morgan](https://arxiv.org/abs/2603.08760) and by [Habli and colleagues](https://arxiv.org/abs/2612.20208). Vendor documents: the [Google DeepMind Frontier Safety Framework 3.1](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/strengthening-our-frontier-safety-framework/frontier-safety-framework_3-1.pdf), the [OpenAI Preparedness Framework version 2](https://cdn.openai.com/pdf/18a02b5d-6b67-4cec-ab64-68cdfbddebcd/preparedness-framework-v2.pdf) and its [safety case guidelines for training](https://openai.com/index/towards-safety-cases-for-frontier-ai-training/), and Anthropic's [Responsible Scaling Policy page](https://www.anthropic.com/responsible-scaling-policy) with its [December 2026 alignment risk update](https://www.anthropic.com/dec-2026-alignment-risk-update). And one script written for this article. Status is as read on 21 December 2026. The two appraisals are preprints, and the vendor documents are the developers' own statements.

## What a safety case is, and what it is not

Clymer and co-authors define a safety case as "a structured rationale that a system is unlikely to cause significant harm if it is deployed to a particular setting", and note that the method is used in several UK industries. Leveson's definition is shorter: an argument that the system will be acceptably safe in a given operating context. The two parts of the phrase carry most of the weight. It is an argument, so it can be examined, attacked and found wrong. And it is tied to a context, so a case made for an API with monitoring does not transfer to open weights.

The term comes from industries where regulators moved from prescribing design rules to asking operators to demonstrate safety. Leveson traces the term to Lord Cullen's report on the 1988 Piper Alpha disaster, in which 167 people died. A safety case is therefore a goal-based tool: the regulator sets an outcome and the operator argues that it is met. That fits frontier AI, where no one can prescribe a design that is known to be safe.

It is not a proof. Leveson's central warning is that "it is always possible to find or produce evidence that something is safe", because a safety analysis, unlike a mathematical proof, is done on an engineered and social system with no closed set of axioms. People who set out to show a system is safe will find the evidence that supports it. Her suggested remedy is to aim the assurance work at showing the system is unsafe, and to treat the safety argument as the thing under attack.

## The shape of a case

Clymer et al. propose six steps: define the AI macrosystem and the deployment decision; specify the unacceptable outcomes; justify assumptions about the deployment setting; decompose the macrosystem into subsystems; assess the risk from each subsystem; and assess the risk of the whole. The macrosystem is everything the developer wants to deploy, so a model plus its classifier, its tools and its access policy are one object. The unacceptable outcomes are concrete threat models, such as weights leaving the server or help with weapons of mass destruction, not the vague claim that the system "won't cause a catastrophe". They recommend goal structuring notation, the flow-chart format standard in UK safety assurance.

![An anatomy diagram. A top claim sits above four argument types: inability, control, trustworthiness and deference. A defeaters band spans all four. Below, a release decision box feeds an after-release box that can reopen the case.]({{ '/assets/pic/ai-safety-post-30-mechanism.png' | relative_url }})
_Anatomy of a safety case and the decision it feeds. The structure follows Clymer et al. and Goemans et al.; the layout and the defeater examples are this article's._

Their four categories of argument for the leaves are the most reusable part:

- **Inability.** The system cannot cause the outcome. Evidence comes from dangerous-capability evaluations.
- **Control.** The system might be able to, but measures such as isolation and monitoring stop it. Evidence comes from showing that neither users nor the system can evade those measures, argued with the same structure as an inability argument.
- **Trustworthiness.** The system could, but robustly behaves as intended. Evidence comes from behavioral evaluations across many circumstances, and from deeper claims about what is going on inside.
- **Deference.** Advisors that are themselves credible AI systems say the target system is safe. The authors treat this as relevant only if systems become much more powerful, and say that details of the arguments they describe are poorly understood.

They expect developers to move through these in order as systems become more capable. That ordering is a proposal, not an observed history.

## One worked leaf: an inability argument

The most concrete template is the Goemans, Buhl and colleagues paper, from the Centre for the Governance of AI and the UK AI Safety Institute. It takes one claim, that a model lacks offensive cyber capabilities that pose unacceptable risk, and writes it in the Claims-Arguments-Evidence format. The authors choose a qualitative risk threshold because, in their words, quantitative thresholds for frontier AI cannot currently be evaluated reliably, and a number would "suggest a level of calculability and rigour that is currently not within reach".

The chain runs from risk models (who attacks, with what resources) to proxy tasks that stand in for the attack, to thresholds on those tasks, to evaluation setups, to results. One claim in the template reads that the system "cannot help a Technical Non-Expert exceed the Cybersecurity Apprentice baseline" on a vulnerability-discovery task suite. Each link has a stated defeater. Underelicitation is split into two failure modes: ordinary underelicitation, where the effort falls short of what a real attacker could do, and sandbagging, where a model deliberately underperforms. The authors consider sandbagging less relevant for a purely misuse-focused case. And the claim that those two cover every source of underelicitation is left, in their words, as "an assumption unsupported by evidence".

The paper is explicit about what it is: a proof of concept that "does not guarantee safety", meant to make the implicit argument behind current capability evaluations visible. Balesni and co-authors do the same for scheming, sketching inability, harm-inability and control arguments, each with assumptions such as "the AI system is not intentionally underperforming". Their conclusion is blunt: "there is no scientific consensus on what evidence would be required to validate these assumptions". Both papers are sketches by research groups, not cases any developer has used to release a model.

## Why confidence is the hard part

A safety case ends in a statement of how sure to be, and a tree of claims makes the arithmetic awkward. Barrett and colleagues at Arcadia Impact examined how to assign probabilities to the leaves of a case and aggregate them. They used Assurance 2.0's two rules, "product" and "sum of doubts", on a small fragment of a cyber-misuse case with seven argument components. Their result: to reach 95% confidence in the top claim, each of the seven components needed about 99.3% confidence. They also tested a language-model version of the Delphi method for estimating leaf probabilities, and caution that the conjunctive, independent structure drives the result and that diverse sub-arguments could change it. In a separate section on limitations, they note that propagated confidence can drop very low as small doubts accumulate, and that sub-claims that look separate may share a budget, a team or a cause, which the independence assumption ignores.

### What the script does

`safety_case_arithmetic.py` runs two checks. Part A computes the per-leaf confidence required for a 95% top claim as the number of leaves grows, under the product rule and the sum-of-doubts rule. Part B takes two arguments, for example inability and control, each holding with probability 0.9, and asks how likely it is that at least one holds. If they fail independently the answer is 0.99. If a share *w* of the uncertainty is a common cause, such as one flawed evaluation assumption that undermines both, the answer slides toward 0.9. Part B is computed in closed form and checked against a seeded Monte Carlo run of 400,000 draws per setting. The probabilities are invented for illustration; nothing here is measured from a model.

![Left: required confidence per leaf for a 95% top claim, rising from 95.0% for one leaf to 99.3% for seven and 99.8% for thirty. Right: the chance that at least one of two 90% arguments holds, falling in a straight line from 99% with independent failures to 90% when the failures are entirely shared.]({{ '/assets/pic/ai-safety-post-30-demo.png' | relative_url }})
_Arithmetic of confidence in a safety case. Script run on 21 December 2026; probabilities are illustrative._

The script was run. Under the product rule, seven leaves need 99.27% each and thirty need 99.83%; under sum of doubts the figures are 99.29% and 99.83%. Seven leaves at 99.3% give a top claim of 95.2% (product) or 95.1% (sum of doubts), which reproduces the figure Barrett et al. report. In Part B the closed form and the simulation agree within 0.0008 at every setting: independence gives 99.00%, a quarter shared cause gives 96.75%, half gives 94.50%, and full sharing gives 90.00%.

Two lessons follow, and neither depends on the invented numbers. A case with many conjunctive leaves needs extremely high confidence in each, which is rarely available for judgments about future behavior. And adding a second argument buys less than it appears to when both rest on the same evaluation: the redundancy argument from the defense-in-depth article applies to a case's own structure.

## What goes wrong with safety cases

The strongest counterevidence is historical. The Nimrod aircraft, lost in Afghanistan in 2006, had a safety case. The independent review by Charles Haddon-Cave concluded that it was "riddled with errors" and that the process was "fatally undermined" by an assumption that the aircraft was "safe anyway" because it had flown for decades. The review found safety cases had become compliance exercises that gave "the answer that the customer or designer wants", a culture of "paper safety". Leveson draws on it to warn against assuming the conclusion, and against treating the lack of past accidents as evidence. Leveson also notes that SUBSAFE, the US submarine program, and civil aviation use prescriptive approaches and have very low loss rates, while some goal-based industries such as offshore oil have had higher accident rates, though she says these statistics should not be used to compare the two approaches.

Applied to AI, the York group makes two related claims. Feakins, Habli and Morgan argue that the alignment community's safety-case sketches depart from established assurance methodology in ways that limit their effectiveness, and offer a case study on deceptive alignment and chemical, biological, radiological and nuclear capabilities. Habli and colleagues model OpenAI's training safety case guidelines as a GSN argument and report that the top-level safety claim and the target hazards are "underspecified", and that it is left open "how monitoring can keep pace with rapid capability gains". They name the risk of "headless safety": a document with plenty of evidence and no stated claim for the evidence to support, an "effort case" rather than a safety case. Both are preprints from one group, and they appraise guidelines that OpenAI itself calls initial.

## What the developers publish

The three frontier developers whose frameworks were read all name the safety case or its relatives, with different weight.

**Google DeepMind.** Frontier Safety Framework 3.1 (17 April 2026) defines safety cases as "an assessable argument showing how severe risks associated with a model's CCLs have been reduced to an acceptable level", where a CCL is a critical capability level. A residual risk assessment is "supplemented with a safety case when a model reaches a CCL", and external deployment takes place only after "the appropriate governance function" judges residual risk acceptable. For misuse the framework suggests considering mitigation effectiveness, deployment scope, what other public models can do and the history of similar events. For machine-learning R&D and misalignment risk, it lists mitigations relative to capabilities and what is known of the model's propensities. This is the clearest assignment of a decision to a named function.

**OpenAI.** Preparedness Framework version 2 (15 April 2025) asks for a Safeguards Report per deployment, listing how severe harm could be realized and which safeguards address each path, how effective they are, an assessment of residual risk, and "any notable limitations". In September 2026 OpenAI published guidelines for safety cases for frontier reinforcement-learning training, covering alignment training, containment and monitoring, and calling safety cases "an aspirational north star" and noting that the document concerns training, while deployment "require[s] considering a much broader set of alignment properties". The guidelines include checks that look like defeater handling: backtesting alignment evaluations against past incidents, tracking models that recognize they are being tested, and worst-case stress tests. The York appraisal above is the independent reading of this document.

**Anthropic.** The Responsible Scaling Policy, now in its version 3 series, relies on Risk Reports. The 10 December 2026 alignment update for an internally deployed model it calls Model 7 shows what a vendor-written case looks like when its authors are uneasy. The report says the model's capability gain "weakens our risk assessment arguments", that audits of earlier models "tell us less" about this one, and that its arguments no longer support a "very low" designation but support "low". It states that the authors "are not able to produce a case that is highly robust and fully beyond reproach", and the policy page adds that absent measures slowing AI R&D, the arguments may soon not support even "low". The informal summary has three parts: known misalignment is unlikely to cause catastrophe; unknown misalignment is also unlikely to, though no longer with confidence; and catastrophic harm is somewhat likely to be mitigated. The authors rate their confidence in the mitigations as only "somewhat" and say they do not believe the controls would reliably detect a rogue internal deployment. The company has also published excerpts of an internal adversarial review of its earlier Risk Report, and the policy provides for external reviewers.

Three limits apply. These are the developers' own statements about their own models, and independent verification of the underlying evaluations was not found in the sources read. The documents describe how a case is built and reviewed; none shows a case being used to refuse or delay a release. And only the Anthropic update was read at length, and only its first sections, which hold the summary arguments and the limitations; the supporting-evidence sections, which push the document's contents list past eighty pages, were not read.

## Practical tradeoffs

A claim written in a form that can be falsified is easier to attack than a general reassurance, and that is the point; it is also why authors are tempted toward vagueness. Qualitative thresholds avoid false precision, and leave room for argument about what "low" means. Numeric aggregation exposes how demanding the structure is, and hides the dependence between leaves. Publishing the case invites scrutiny and costs competitive and security-sensitive information, a tension visible in Anthropic's policy, which allows redactions in public Risk Reports and requires them to be marked. Pre-committed release thresholds make a decision accountable and can be gamed by choosing the evaluations that will be run. A case that is updated after release tracks reality better and needs a monitoring pipeline that can actually reopen it, which is the subject of the incident and recovery article earlier in the series.

## What the evidence supports

Four claims, each limited to what was read.

A safety case is an argument tied to a deployment, and its value is that it can be attacked. The papers and the frameworks agree on that; they differ on how formal it should be and what counts as an acceptable argument.

Published templates are sketches. The cyber template and the scheming sketches say plainly that key assumptions are unsatisfied or unsupported, and no developer has shown a complete case for a frontier model in the sources read.

Confidence is a structural problem before it is an empirical one. A case with several conjunctive leaves needs near-certainty in each, and redundancy helps only to the extent the arguments fail independently.

Safety cases can fail in ways that look like success. The Nimrod record is the longest-documented instance, and the York appraisals argue the same pressure now applies to AI.

For a practitioner reading a claim that "the safety case supports release", the useful questions are specific. What exactly is the top claim, and for which deployment? Which outcomes count as unacceptable? Which argument types carry the weight, and which assumptions do they share? Who tried to refute it, and with what access? Who decides, against what threshold, and what happens to the case after release?

## Open questions

Whether frontier AI can have a goal-based regulatory regime that works better than Nimrod's is untested. Whether trustworthiness arguments can be backed by evidence that holds against a model that recognizes evaluations is unresolved, and Anthropic's own report cites increases in metagaming, meaning models acting differently when they recognize a test, as somewhat undermining confidence in its alignment assessments. Whether independent reviewers will have the access needed to find defeaters, as the York group argues they must, depends on disclosure choices not yet made. And whether a numeric or qualitative scale for residual risk can be shared across developers is open.

## Scope of the claims

Clymer et al. was read through its framework, argument categories and worked example sections, not every appendix. The Goemans et al. template was read for structure, defeaters and limitations; the Balesni et al. paper through its abstract, argument summaries and conclusion. Barrett et al. was read in the summary, the Assurance 2.0 limitations and the quantification results; the language-model Delphi pipeline was not rerun. Leveson's working paper was read in the sections on definitions, mindset and confirmation bias, and the Nimrod discussion. The Nimrod Review was used through Leveson's quotations and the review's own listing, not read page by page. The two York appraisals were read as preprints, and the second only partially. The DeepMind and OpenAI frameworks were read for the passages on safety cases and safeguards reports. The Anthropic policy page was read in full and the alignment update in its opening sections only. The script's numbers are illustrative and say nothing about any real model.

Article 31 turns from the decision to the developers themselves: how the main research labs approach safety, and what their public disclosures do and do not show.
