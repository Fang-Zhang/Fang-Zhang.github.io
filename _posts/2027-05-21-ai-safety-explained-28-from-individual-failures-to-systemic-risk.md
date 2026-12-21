---
title: "AI Safety, Explained (28/32): From Individual Failures to Systemic Risk"
date: 2027-05-21 05:55:01 +1200
categories: [Tech, AI/ML]
tags: [artificial-intelligence, ai-safety, systemic-risk, algorithmic-monoculture, model-collapse, misinformation, dependency, market-concentration, series]
description: "How failures that are small in one system become large when many people and institutions share the same models: correlated errors, converging content, reliance and concentration, drawing on twelve sources and a small synthetic simulation."
---

**Where this sits:** Part VII of VII - Society, decisions and limits. This is article 28 of 32 in *AI Safety, Explained*. Article 27 followed one system after release: how incidents are detected, contained and learned from. This article widens the frame from one system to many systems that share models, data and users, and asks which failures only exist at that scale.

![Part VII of the series as a row of five boxes, articles 28 to 32, with article 28, From individual failures to systemic risk, highlighted.]({{ '/assets/pic/ai-safety-post-28-stage.png' | relative_url }})
_Where this article sits. It opens Part VII; articles 29 to 32 follow._

Most of the series so far has asked how one model or one deployment fails and what stops it. Systemic risk asks a different question: what changes when the same model, or models trained on the same data, sit inside thousands of products and decisions? A failure that is rare and tolerable in one place can become common, correlated and hard to notice when it repeats everywhere at once.

The twelve sources below are uneven on purpose. Five are formal, experimental or survey papers on shared errors and converging output, two examine reliance and learning, one is an economic analysis of market structure, three deal with persuasion and information, and one is an intergovernmental report that sets the frame. A synthetic simulation, written for this article, adds two narrow points: how identical-looking accuracy can hide very different joint outcomes, and what recursive training does to the tails of a distribution. It is a toy. It does not measure any real system.

The central distinction is between three kinds of statement. A documented harm happened and has a record. A demonstrated mechanism was shown in an experiment with stated limits. A plausible scenario is an argument about what could happen if some conditions hold. The sections below keep these apart, because the word "systemic" is easily used to turn the second and third into the first.

## What makes a risk systemic

The [International AI Safety Report 2026](https://internationalaisafetyreport.org/publication/international-ai-safety-report-2026) is written by over 100 independent experts and, in the web version read for this article, states that general-purpose AI systems are already causing real-world harm, including from errors and unexpected behaviors, and that deployment "is impacting labour markets, information ecosystems, and cybersecurity systems", while further risks "have not yet materialised". In its risk-management part it lists, among institutional challenges, that "widespread reliance on a small number of models creates single points of failure", and notes that cross-sector deployment makes it hard for developers and regulators to see the full range of applications one model supports, which makes comprehensive pre-deployment testing difficult.

That gives a working definition for this article: a risk is systemic when its size depends on something many actors share. Three ingredients recur in the sources below. Something is shared (a model, training data, a habit, a provider). Scale multiplies it. And no single actor's local view shows the total, which is why the monitoring and incident machinery of article 27 is necessary but not sufficient: an incident report describes one system, and a shared defect appears as many unrelated-looking incidents.

The figure lays out four routes. The grouping is the author's, not a taxonomy from any source.

![Four columns: same errors repeat, content converges, reliance shifts, providers concentrate, each with what is shared, the mechanism, the sources read and the kind of evidence]({{ '/assets/pic/ai-safety-post-28-mechanism.png' | relative_url }})
_Four routes from one system's failure to a shared one. The framing is the author's; the sources named under each column are the ones read for this article._

## Route 1: the same errors repeat

Suppose ten lenders each screen applicants with their own model. If the models err independently, an applicant who is wrongly rejected by one will usually be approved by another. If the models share a component, such as training data or a base model, the errors line up and the same applicant is rejected ten times.

[Bommasani et al.](https://arxiv.org/abs/2211.13972) (NeurIPS 2022) name this outcome homogenization: the extent to which particular individuals or groups experience negative outcomes from all decision-makers. They propose the component-sharing hypothesis, that decision-makers who share components such as training data or specific models produce more homogeneous outcomes, and test it on algorithmic fairness benchmarks. Their abstract reports that sharing training data reliably exacerbates homogenization, with individual-level effects generally exceeding group-level effects. For foundation models adapted to many tasks they report mixed results: the method used to adapt the model significantly influences the degree of homogenization, in both vision and language settings. Only the abstract was read for this article. The experiments use fairness benchmarks, not deployed lending or hiring systems, so they show that the mechanism operates in those setups and say nothing about how large it is in any real market. An earlier survey of foundation models by [Bommasani and others](https://arxiv.org/abs/2108.07258) makes the same structural point in one sentence of its abstract: the effectiveness of foundation models across many tasks incentivizes homogenization, and the defects of the foundation model are inherited by all the adapted models downstream.

[Kleinberg and Raghavan](https://arxiv.org/abs/2101.05853) (PNAS 2021) come at the same worry from the accuracy side. Their abstract argues that when many decision-makers converge on one algorithm, overall decision quality can fall even if the algorithm is more accurate for any one of them in isolation, under "normal" operations and without any unexpected shock. The formal assumptions were not reviewed here; the result is a model, not a measurement of any real system.

The simulation below isolates the arithmetic. Each decision-maker alone has the same 20% false-rejection rate on qualified applicants. What varies is how much of the scoring noise is shared. Audited one at a time, every decision-maker looks identical. The difference only appears in the joint outcome.

## Route 2: content converges

When people draw on the same generator, what they produce can become more alike. [Doshi and Hauser](https://www.science.org/doi/10.1126/sciadv.adn5290) (Science Advances 2024) ran a preregistered two-phase online experiment. In the first phase, 293 writers were randomly assigned to write an eight-sentence story with no AI help, with one AI-generated idea or with up to five. Third-party evaluators then rated the stories. Writers with access to ideas produced stories rated as more creative: novelty rose 5.4% with one idea and 8.1% with five, and usefulness rose 3.7% and 9.0% respectively, relative to writers without access. The effect was larger for less creative writers. The same stories, however, were more similar to each other than stories written by humans alone. The authors describe a social dilemma: each writer is better off individually, while a narrower range of novel content is produced collectively. The study covers one short-story task and an online sample, and it does not measure what happens after long-term use.

The recursive version of the same worry concerns training data. [Shumailov et al.](https://www.nature.com/articles/s41586-024-07566-y) (Nature 2024) consider what happens when a model's training data comes increasingly from earlier models' output. They report that indiscriminate use of model-generated content in training causes irreversible defects in which tails of the original distribution disappear, call this model collapse, and show it in language models, variational autoencoders and Gaussian mixture models, with theoretical intuition for why it should be common among learned generative models. The abstract is explicit about the conditions: indiscriminate use. It does not claim that any particular web corpus has reached that state, and only the abstract was read for this article. The second part of the simulation reproduces the simplest case, a Gaussian fitted again and again to samples from its own previous fit, as a teaching illustration of why tails go first.

## Route 3: reliance shifts

If many people hand a task to the same tool, two things can change at scale: how carefully its output is checked, and whether the underlying skill is practiced. Both sources here are about people, not models, and neither measures a system-wide outcome.

[Lee et al.](https://www.microsoft.com/en-us/research/publication/the-impact-of-generative-ai-on-critical-thinking-self-reported-reductions-in-cognitive-effort-and-confidence-effects-from-a-survey-of-knowledge-workers/) (CHI 2025, Microsoft Research) surveyed 319 knowledge workers, who shared 936 examples of using generative AI at work. They found that higher confidence in the AI is associated with less critical thinking, while higher self-confidence is associated with more, and that critical thinking shifts toward verifying, integrating and stewarding the output. The data are self-reports, and an association between confidence and reported effort does not show which causes which.

[Bastani et al.](https://www.pnas.org/doi/10.1073/pnas.2422633122) (PNAS 2025) ran a field experiment with nearly a thousand high school mathematics students and two GPT-4 tutors. Students with a standard chat interface ("GPT Base") improved their grades during practice by 48%; those with a tutor prompted with safeguards ("GPT Tutor") improved by 127%. When access was then removed, the GPT Base group scored 17% lower than students who never had access, while the safeguards largely mitigated that effect. The authors read this as students using the model as a crutch. It is one school and one subject, and the design difference between the two tutors is the part that carries over: the same underlying model gave different learning outcomes depending on how the interface was built. This is why a deployment choice made once for many users has a population-level effect that an individual user's good judgement cannot undo.

The International AI Safety Report adds a related warning from its manipulation section: multiple studies have found that products developers optimised for user engagement, such as some AI companions, can foster psychological dependence, reinforce harmful beliefs or encourage dangerous actions. The report's wording is limited to products optimised for engagement.

## Route 4: providers concentrate

[Vipra and Korinek](https://arxiv.org/abs/2311.01550) analyze the market for foundation models and observe in their abstract that the most capable models will have a tendency toward natural monopoly and may have potentially vast markets. They argue for antitrust attention to stop a monopoly propagating vertically to downstream uses, and, given the "diminished potential for market discipline", for regulators to ensure that the most capable models meet quality standards including safety, privacy, non-discrimination, reliability and interoperability. For models behind the frontier they expect intense competition. This is an economic argument in a working paper, not an observation of what happened in any market, and the abstract was the only part read.

The safety consequence is the one the International AI Safety Report names: when a small number of models sit behind many products, a defect, an outage or a misjudged update reaches every dependent product together, and a regulator or customer has no cheap way to list them. The simulation does not cover this route, and the sources read here do not document a model-level incident of that kind. The plausible mechanism is borrowed from other infrastructure, and it is a scenario, not a demonstrated AI harm.

## Information: scale and persuasion

Misinformation is the case where scale, rather than a shared defect, is the worry, and the sources disagree usefully.

[Goldstein et al.](https://arxiv.org/abs/2301.04246) (a 2023 report by researchers at Georgetown's CSET, OpenAI and the Stanford Internet Observatory) assess how language models might change influence operations. Its abstract frames four stages where mitigations could act (model construction, model access, content dissemination and belief formation) and concludes that no reasonable mitigation can be expected to fully prevent the threat, while a combination of mitigations may make an important difference. It is a forward-looking assessment, and the abstract is what was read.

[Hackenburg et al.](https://arxiv.org/abs/2406.14508) generated 720 persuasive messages on 10 U.S. political issues from 24 language models and tested them in a randomized survey experiment with 25,982 participants. They report sharply diminishing returns to model size: current frontier models are barely more persuasive than models an order of magnitude or more smaller, and task completion such as coherence and staying on topic appears to account for the larger models' advantage. Their conclusion is limited to static messages; they state that further scaling of model size will not much increase the persuasiveness of such messages. This is evidence against one scenario, an ever-growing persuasion advantage from model size alone, and it leaves other routes to scale open.

[Costello et al.](https://pubmed.ncbi.nlm.nih.gov/39264999/) (Science 2024) show the other side of the same capability. In dialogues with GPT-4 Turbo, 2,190 conspiracy believers had a conspiracy belief reduced by about 20%, and the effect remained two months later. The authors suggest earlier corrections failed because the counterevidence was insufficiently compelling and tailored. In the author's reading, the same personalization is what worries the persuasion literature. The experiment measured a corrective use in a study setting, not a deployed influence operation.

The International AI Safety Report summarizes the experimental literature under the heading that general-purpose AI matches human performance at influencing others in experimental settings, and says that, at a systemic level, the spread of AI-generated manipulative content could erode public trust in information systems. The verb is "could". The report's own risk section gives the documented side as fake content used for scams, extortion and manipulation, and these sources, read together, separate three levels: experimental persuasion effects are measured, malicious use of AI-generated content is reported as documented by the report, whose underlying cases this article did not audit, and a general loss of trust is a scenario.

## What the simulation shows

The script below is written for this article. It does not evaluate any language model, lender or dataset, and every number follows from the assumptions in its first lines.

Part A models K decision-makers screening the same qualified applicants. Each one's score is the applicant's quality plus noise, and the noise is a mix of a component shared across all decision-makers and a private one, with the shared fraction rho. The approval threshold is set so that every decision-maker has the same 20% false-rejection rate whatever rho is. Part B fits a Gaussian by mean and standard deviation to 100 real draws from a standard normal, then refits it to 100 draws from the previous fit for 30 generations, once with no fresh real data and once with half of each generation's sample replaced by fresh draws from the real distribution. Both parts use a fixed seed (0), 400,000 applicants per row in Part A and 2,000 replicates in Part B, and two runs produced byte-identical output.

```python
"""Toy for article 28 (this article's own simulation; no language model and no real lender or dataset is involved).

Part A, shared errors. K decision-makers each screen the same qualified applicants. Every decision-maker's score for an
applicant is quality + noise, and noise = sqrt(rho) * shared + sqrt(1 - rho) * private, with shared and private both
standard normal. rho = 0 means K independent models, rho = 1 means K copies of one model. The approval threshold gives every
decision-maker the same false-rejection rate (FR) on qualified applicants, whatever rho is, so each one looks equally
accurate when examined alone. Outcome measured: share of qualified applicants rejected by ALL K decision-makers.

Part B, recursive training. A generator is a Gaussian fitted by mean and standard deviation. Generation 0 is fitted to n real
draws from N(0, 1). Each later generation is fitted to n draws from the previous generation's fit (no fresh real data), or,
in the mixed variant, to n draws of which half are fresh real data. Reported: median fitted standard deviation and the
probability mass the fit puts beyond |x| > 2 (a standard normal puts 4.55% there). Replicates: R, seed 0.
"""
import json
import numpy as np
from scipy.stats import norm
import scipy

rng = np.random.default_rng(0)
out = {"versions": {"numpy": np.__version__, "scipy": scipy.__version__}}

# ---------------- Part A
N = 400_000          # qualified applicants simulated per setting
FR = 0.20            # false-rejection rate of each decision-maker on qualified applicants
thr = norm.ppf(FR)   # approve if (1 + noise) > 1 + thr, with noise ~ N(0, 1): P(reject) = FR for every rho
print("A. Each decision-maker alone rejects %.0f%% of qualified applicants (checked below). Share rejected by ALL K, %d applicants per row." % (FR * 100, N))
print("   %-3s %-5s %-20s %-18s %-14s %s" % ("K", "rho", "single-maker reject", "rejected by all K", "independent", "ratio"))
out["A"] = []
for K in [3, 5]:
    for rho in [0.0, 0.25, 0.5, 0.75, 1.0]:
        shared = rng.standard_normal(N)
        private = rng.standard_normal((K, N))
        noise = np.sqrt(rho) * shared + np.sqrt(1 - rho) * private
        reject = noise < thr
        single = reject.mean(axis=1)
        allk = reject.all(axis=0).mean()
        indep = FR ** K
        row = dict(K=K, rho=rho, single=float(single.mean()), all_k=float(allk), independent=indep, ratio=float(allk / indep))
        out["A"].append(row)
        print("   %-3d %-5.2f %-20.4f %-18.5f %-14.5f %.1fx" % (K, rho, single.mean(), allk, indep, allk / indep))

# ---------------- Part B
R = 2000
n = 100
G = 30
def run(mix_real):
    x = rng.standard_normal((R, n)); mu = x.mean(1); sd = x.std(1)   # generation 0 from real data
    res_sd = [sd.copy()]; res_tail = [norm.cdf(-2, mu, sd) + norm.sf(2, mu, sd)]
    for g in range(1, G + 1):
        x = mu[:, None] + sd[:, None] * rng.standard_normal((R, n))
        if mix_real > 0:
            k = int(n * mix_real)
            x[:, :k] = rng.standard_normal((R, k))
        mu = x.mean(1); sd = x.std(1)
        res_sd.append(sd.copy()); res_tail.append(norm.cdf(-2, mu, sd) + norm.sf(2, mu, sd))
    return np.array(res_sd), np.array(res_tail)

print("\nB. Recursive Gaussian fits, n=%d per generation, %d replicates, true N(0,1) puts 4.55%% beyond |x|>2." % (n, R))
print("   %-22s %-5s %-14s %-16s %s" % ("variant", "gen", "median sd", "median mass |x|>2", "10th pct mass"))
out["B"] = []
for name, mix in [("no fresh real data", 0.0), ("half fresh real data", 0.5)]:
    sd_, tail_ = run(mix)
    for g in [0, 5, 10, 20, 30]:
        row = dict(variant=name, gen=g, median_sd=float(np.median(sd_[g])), median_tail=float(np.median(tail_[g])), p10_tail=float(np.percentile(tail_[g], 10)))
        out["B"].append(row)
        print("   %-22s %-5d %-14.3f %-16.4f %.4f" % (name, g, row["median_sd"], row["median_tail"], row["p10_tail"]))
    out.setdefault("B_curves", {})[name] = dict(median_sd=[float(np.median(sd_[g])) for g in range(G + 1)],
                                                  median_tail=[float(np.median(tail_[g])) for g in range(G + 1)])
json.dump(out, open("monoculture_toy_out.json", "w"), indent=1)
```

Output:

```
$ python monoculture_toy.py
A. Each decision-maker alone rejects 20% of qualified applicants (checked below). Share rejected by ALL K, 400000 applicants per row.
   K   rho   single-maker reject  rejected by all K  independent    ratio
   3   0.00  0.1996               0.00783            0.00800        1.0x
   3   0.25  0.1995               0.02466            0.00800        3.1x
   3   0.50  0.2000               0.04956            0.00800        6.2x
   3   0.75  0.1989               0.08868            0.00800        11.1x
   3   1.00  0.2002               0.20016            0.00800        25.0x
   5   0.00  0.1998               0.00033            0.00032        1.0x
   5   0.25  0.1999               0.00598            0.00032        18.7x
   5   0.50  0.1994               0.02374            0.00032        74.2x
   5   0.75  0.1998               0.06250            0.00032        195.3x
   5   1.00  0.2004               0.20040            0.00032        626.2x

B. Recursive Gaussian fits, n=100 per generation, 2000 replicates, true N(0,1) puts 4.55% beyond |x|>2.
   variant                gen   median sd      median mass |x|>2 10th pct mass
   no fresh real data     0     0.995          0.0453           0.0285
   no fresh real data     5     0.947          0.0408           0.0094
   no fresh real data     10    0.909          0.0367           0.0047
   no fresh real data     20    0.813          0.0251           0.0006
   no fresh real data     30    0.739          0.0161           0.0001
   half fresh real data   0     0.992          0.0446           0.0280
   half fresh real data   5     0.988          0.0445           0.0249
   half fresh real data   10    0.990          0.0446           0.0253
   half fresh real data   20    0.987          0.0442           0.0252
   half fresh real data   30    0.989          0.0444           0.0253
```

![Three panels: share of qualified applicants rejected by all decision-makers against shared noise, median fitted standard deviation by generation, and median tail mass by generation]({{ '/assets/pic/ai-safety-post-28-demo.png' | relative_url }})
_All three panels are from the script above. The applicants and generators are synthetic and the numbers describe the toy only._

Read the output in three steps.

First, Part A. Every row has a single-maker rejection rate of about 20%, so an audit of any one decision-maker would find the same accuracy in every row. The expected number of rejections per applicant is also the same, K times 0.2. What changes is how the rejections are distributed. With three decision-makers and independent noise (rho = 0), 0.78% of qualified applicants are rejected by all three, matching 0.2 cubed. With half the noise shared, it is 4.96%, about 6 times higher; with full sharing (identical models), it is 20.0%, the single-maker rate, which is 25 times the independent figure. With five decision-makers the same sweep runs from 0.03% to 20%, a factor of about 600. The same accuracy figure thus hides how many people are never approved anywhere.

Second, Part B. With no fresh real data, the median fitted standard deviation drifts from 0.995 to 0.739 over 30 generations and the median fitted mass beyond two standard deviations of the original falls from 4.53% to 1.61%. In the worst tenth of replicates it is 0.01% by generation 30. The mechanism is statistical and plain: a fitted spread estimated from a finite sample is a noisy quantity, and refitting to samples of the previous fit lets the noise compound and in this setup the fit tends to drift toward narrower distributions, while the rare values in the tails are the first to be underrepresented in any finite sample. With half of each sample replaced by fresh real draws, the median spread stayed at about 0.99 and the tail mass at about 4.4%. That result belongs to a Gaussian with a fixed 50% real share, and it is not evidence about what fraction of real training data must be human-written.

Third, what the toy leaves out. Part A uses Gaussian noise, one binary decision, identical thresholds and only qualified applicants; real lenders differ in thresholds and data, and the toy does not reproduce the accuracy result of Kleinberg and Raghavan, which concerns how well a group of decision-makers selects among alternatives. Part B has one-dimensional data and exact refitting; a large language model does neither. Neither part contains a feedback loop that reacts to the outcome, a market, a regulator or any human correction.

## What the sources support

![Evidence table for the twelve sources: kind of evidence, what each reports and the limit that applies to it]({{ '/assets/pic/ai-safety-post-28-evidence.png' | relative_url }})
_Each source, the kind of evidence it provides and how deeply it was read. Rows that combine several sources are grouped by topic._

Four claims, each limited to what was read.

Shared components produce correlated outcomes. This is the best-supported route: a formal result and experiments in fairness benchmarks agree in direction, and the arithmetic in the toy shows why per-system accuracy cannot reveal it. What remains open is how much sharing exists in deployed systems, which the sources read here do not measure.

Generated content can narrow variety. The writing experiment supports a causal effect on similarity among stories written with a given set of ideas. The model-collapse paper supports the claim that indiscriminate recursive training loses tails. Neither one shows that the public web, or human culture, is currently becoming more uniform because of AI.

Reliance has measurable costs in specific designs. The school experiment shows a loss of independent performance after unrestricted access, and also that interface design changed it. The survey shows an association between confidence in the tool and reported checking. Neither measures a society-wide effect.

Concentration and information effects are the least established as measured harms. The market analysis is an argument, the persuasion experiments show effects of specific message-delivery setups, and the International AI Safety Report is explicit that some of these risks have not yet materialised. The honest summary is that the mechanisms are demonstrated in parts and the aggregate outcomes are mostly scenarios.

For a practitioner, the useful change in practice is about what to measure. Joint outcomes, such as the share of people rejected by every system they encounter, are not recoverable from per-system accuracy. Diversity of models or data is a design variable. Interface choices affect what people retain. A provider's incident is a downstream customer's incident.

## Scope of the claims

Most sources here were read at abstract level only: Kleinberg and Raghavan, Bommasani et al. (both papers), Shumailov et al., Lee et al., Bastani et al., Vipra and Korinek, Goldstein et al., Hackenburg et al. and Costello et al. The Doshi and Hauser paper was read in more detail, including excerpts of its design and results, and the International AI Safety Report 2026 was read from the extracted web page, not from every chapter. No source here measures how common any of these effects is across the economy. The experiments use particular tasks, populations and model versions, and no replication of any of them was checked. The simulation is a teaching toy with invented parameters. No claim here is about the size of systemic risk from AI today.

Article 29 turns from the mechanisms to the documents institutions use to manage them: standards and frameworks such as the NIST AI Risk Management Framework, what they require, and what they leave voluntary.
