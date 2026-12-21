---
title: "AI Safety, Explained (2/32): When an AI System Harms People"
date: 2027-05-08 05:55:01 +1200
categories: [Tech, AI/ML]
tags: [artificial-intelligence, ai-safety, algorithmic-bias, hallucination, series]
description: "How a wrong or biased AI output turns into harm for a person: a health-cost predictor that under-selected sicker patients, hallucinated text in speech transcripts, group differences in rankings and classifiers, and a runnable toy example of a proxy label. Second of 32 articles."
---

**Where this sits:** Part I of VII - Problems and objectives. This is article 2 of 32 in *AI Safety, Explained*. Article 1 supplied the vocabulary: four lenses on what can go wrong, the difference between hazard, exposure and consequence, and a scale for how strong the evidence is. This article takes the accident and bias lenses and follows a bad output along its path to a person who is worse off. Article 3 then asks why a system can optimize its objective well and still miss the goal, and article 4 asks what happens when the world stops resembling the training data.

![Part I of the series as a row of four boxes, articles 1 to 4, with article 2, When an AI System Harms People, highlighted.]({{ '/assets/pic/ai-safety-post-2-stage.png' | relative_url }})

*Part I, articles 1 to 4, with this article highlighted. Part and article groupings are this series' own.*

A model output is not a harm. A risk score sitting in a database, a transcript nobody reads and a ranking nobody opens hurt no one. Harm needs a further step: someone or some process acts on the output, and a person ends up worse off than they would have been without the system. This article uses four empirical studies to show where the error enters and how far each study follows it. None studies a chat assistant, and that matters: the systems are a health-cost predictor, a speech-to-text model, text-embedding models used for resume matching and commercial face classifiers. What they share is the path from output to consequence. A theory paper on why language models produce plausible falsehoods covers the language-model side, and a systematic review covers what happens when a person checks the output.

## Four stages between a model and a harm

This article's working path has four stages. The names are its own.

1. **Model output.** A score, a label, a transcript, a ranking or a sentence.
2. **Decision.** A person or a rule decides what to do with the output: a threshold, a referral, a shortlist, an acceptance.
3. **Action on someone.** Enrolment in a programme, an interview offered or refused, a statement entered into a record.
4. **Harm.** The person is worse off than without the system.

Most evaluations of AI systems measure stage 1: error rates, calibration, benchmark scores. Harm is defined at stage 4 and depends on stages 2 and 3, which belong to the deploying organization and not to the model. That is why a model with good aggregate accuracy can still be harmful, and why a model with a visible flaw can be harmless in a setting where nobody acts on its output. The figure below places the studies in this article on the path and marks how far each one actually measured.

![A table of four studies against the four stages model output, decision, action on someone and harm, showing which stages each study measured, simulated or described, or did not cover.]({{ '/assets/pic/ai-safety-post-2-pathway.png' | relative_url }})

*How far each study follows a bad output toward harm. Every study measures the output; only the health-cost study links outputs to an outcome for patients, and it does so with a proxy. Stage names and cell placement are this article's reading of the sections read.*

## A health-cost predictor that selected fewer sick patients

[Obermeyer, Powers, Vogeli and Mullainathan](https://pubmed.ncbi.nlm.nih.gov/31649194/) (Science, 2019) studied a commercial algorithm used by health systems to decide which patients are offered extra help. It is a risk-prediction model built on insurance claims, not a language model. The paper describes the tool as typical of a class applied, by industry estimates, to roughly 200 million people in the United States each year, and analyzes one academic hospital's data on 6,079 patients who identified as Black and 43,539 who identified as White without another race or ethnicity, observed from 2013 to 2015.

**Mechanism.** The algorithm takes the previous year's claims as input and predicts the next year's total medical expenditure. Race is not an input. In the studied health system, patients above the 97th percentile of score were automatically identified for a care-management programme, and those above the 55th percentile were referred to their physician for consideration. The paper says health systems assume that the patients with the greatest needs benefit most, which turns targeting into a prediction problem. The algorithm answers it with cost as the label.

**What the paper found.** At the same risk score, Black patients had more illness than White patients. At the 97th percentile, Black patients had 26.3% more chronic conditions than White patients (4.8 versus 3.8; P < 0.001), and the paper reports worse severity markers for diabetes, hypertension, renal failure, cholesterol and anemia at the same score. Costs, by contrast, were roughly the same at a given score: at the median risk score Black patients had costs of $5,147 against $4,995 for White patients. So by a cost-based calibration check the algorithm looks unbiased, and by a health-based check it does not. The paper traces the gap to a wedge between need and spending: at a given number of chronic conditions, Black patients generated $1,801 less in costs per year, and the paper discusses access barriers and clinical-interaction effects as candidate channels, without isolating one.

**Effect on who is enrolled.** The authors simulated a counterfactual in which the score had no health gap between the groups, by swapping healthier patients above a threshold for sicker patients below it. At the 97th percentile, the share of Black patients among those auto-identified would rise from 17.7% to 46.5%. This is a simulation in the paper, not a measured change in what happened to patients, and the paper's health measures are proxies for need.

Mapped to the four stages: the error enters through the label (stage 1, upstream of the output), reaches the decision through the percentile rules (stage 2), and changes who is enrolled (stage 3). The paper's conclusion is about problem formulation: a convenient proxy for the quantity of interest can be accurate on its own terms and still be biased with respect to the target. The cost label was a reasonable choice for a programme that also aims to reduce costs, and the paper notes that cost prediction was the industry-wide approach, not one manufacturer's quirk.

## A toy version of the proxy-label mechanism

The sketch below is this article's own demonstration, run to check the mechanism. It uses fabricated data. It is not a reproduction of the study, and its numbers cannot be compared with it.

Setup: 200,000 synthetic patients; group B is about 12% of the population. Both groups have the same distribution of true need, a count of chronic conditions. Group B generates 30% less cost per unit of need. Four group-blind linear models rank patients, and the top 3% are enrolled. Model A predicts next-year cost from two years of prior cost, a much simpler version of predicting cost from claims. Model B uses the same inputs but is trained on true need. Model C is trained on true need with an added diagnosis-based signal that does not pass through spending. D ranks by true need, which is not observable in real settings and is the reference.

```python
"""Synthetic proxy-label demo (this article's own; not data from any study).
Two groups have the SAME distribution of true need H (count of chronic conditions).
Group B generates 30% less cost per unit of need. Group-blind linear models rank
patients; the top 3% are 'enrolled'. All numbers come from this fabricated generating rule."""
import numpy as np, json
rng = np.random.default_rng(2026)
N = 200_000
B = rng.random(N) < 0.12                                   # group B share about 12%
H = rng.poisson(2.0, N) + rng.poisson(1.0, N) * (rng.random(N) < 0.5)   # need: same law in both groups
access = np.where(B, 0.7, 1.0)                              # cost per unit of need
def cost(): return access * 1000 * (H + 0.5) * rng.lognormal(0, 0.6, N)
c1, c2, c_next = cost(), cost(), cost()                     # two prior years, next year
d_obs = H + rng.normal(0, 1.0, N)                           # noisy need signal not routed through spending
X_cost = np.column_stack([np.ones(N), np.log(c1), np.log(c2)])
X_both = np.column_stack([X_cost, d_obs])
def fit(X, y):
    beta, *_ = np.linalg.lstsq(X, y, rcond=None); return X @ beta
scores = {"A_cost_label_cost_features": fit(X_cost, np.log(c_next)),
          "B_need_label_cost_features": fit(X_cost, H.astype(float)),
          "C_need_label_cost_plus_diagnosis_signal": fit(X_both, H.astype(float)),
          "D_oracle_true_need": H + rng.random(N) * 0.01}
out = {"N": N, "share_B": round(float(B.mean()), 4), "mean_need_B": round(float(H[B].mean()), 3),
       "mean_need_A": round(float(H[~B].mean()), 3), "mean_next_cost_B": round(float(c_next[B].mean())),
       "mean_next_cost_A": round(float(c_next[~B].mean()))}
sA = scores["A_cost_label_cost_features"]
q = np.quantile(sA, [0.5, 0.9, 0.97]); bands = []
for name, lo, hi in [("50th-90th pct", q[0], q[1]), ("90th-97th pct", q[1], q[2]), ("top 3%", q[2], np.inf)]:
    m = (sA >= lo) & (sA < hi)
    bands.append({"band": name, "cost_B": round(float(c_next[m & B].mean())), "cost_A": round(float(c_next[m & ~B].mean())),
                  "need_B": round(float(H[m & B].mean()), 2), "need_A": round(float(H[m & ~B].mean()), 2)})
out["score_bands_model_A"] = bands
res = {}
for k, s in scores.items():
    t = s >= np.quantile(s, 0.97)
    res[k] = {"enrolled": int(t.sum()), "share_B": round(float(B[t].mean()), 4), "mean_need_enrolled": round(float(H[t].mean()), 3)}
out["top3_enrolment"] = res
print(json.dumps(out, indent=1)); json.dump(out, open("proxy_sim_out.json", "w"), indent=1)
```

Output of that script, rounded:

| Ranking | Group B share of the enrolled 3% | Mean need of those enrolled |
|---|---|---|
| A: cost label, cost inputs | 3.0% | 5.38 |
| B: need label, cost inputs | 3.0% | 5.38 |
| C: need label, cost and diagnosis inputs | 9.1% | 6.58 |
| D: oracle ranking by true need | 13.2% | 6.90 |

Group B is 12.1% of the population, so a ranking that tracked need equally well in both groups would enroll them in roughly that proportion, as the oracle ranking D does. Within the top 3% by model A's score, group B's mean need is 6.31 against 5.35 for group A: at the same score, group B is sicker, the same direction as the study's finding. In this toy, group B's mean next-year cost within that band is also lower (5,760 against 7,060), so unlike the study's reported cost calibration the toy is not calibrated across groups on cost.

![A bar chart of group B's share among the enrolled top 3 percent in four synthetic rankings: 3.0 percent for cost label with cost inputs, 3.0 percent for need label with cost inputs, 9.1 percent for need label with cost and diagnosis inputs, and 13.2 percent for an oracle ranking by true need, against a dashed line at 12.1 percent for group B's share of all patients.]({{ '/assets/pic/ai-safety-post-2-proxy-demo.png' | relative_url }})

*Synthetic example. Changing the label alone (A to B) did nothing here, because the inputs still carried the spending gap; adding an input that does not pass through spending (C) moved enrolment about 60% of the way from A to the oracle. The gap size, noise and linear models are arbitrary choices, not estimates for any real system.*

The toy supports one narrow point: a proxy label can bias a ranking even when the model is group-blind and the groups are identical in need, and a cleaner label does not help when every input is routed through the same distorted channel. It says nothing about how large the effect is in practice. The published paper reports the real magnitude.

## Words that were never spoken

[Koenecke, Choi, Mei, Schellmann and Sloane](https://arxiv.org/abs/2402.08021) (ACM FAccT 2024) evaluated OpenAI's Whisper speech-to-text service on recordings from AphasiaBank, a research repository of speech from people with aphasia and from control speakers. The paper describes the hallucinations it studies as language-model-based, in the sense that the system writes fluent text that does not exist in the audio. The study ran 13,140 sentence-length audio segments (7,805 from the control group and 5,335 from the aphasia group) through the Whisper API in April and May 2023. Because hallucinated text tends to change from run to run, the authors flagged candidates where two runs differed by multiple tokens and the output was longer than the ground truth, and manual review confirmed 187 segments that reliably produced hallucinations.

**Results.** The abstract says roughly 1% of transcriptions contained entire hallucinated phrases or sentences; in the results section the average is 1.4% across the two runs, with 312 hallucinated transcriptions drawn from those 187 audio segments. Thematically, 38% of hallucinated transcriptions contained at least one explicit harm: 19% perpetuated violence, 13% made inaccurate associations and 8% implied false authority. Segments from speakers with aphasia had a higher rate (1.7% against 1.2% for the control group), and the authors link this to longer non-vocal stretches in the audio.

**Caveats the paper states.** The comparison involves a relatively small set of speakers answering a standard interview script, and the authors expect their count to be an undercount because hallucinations that appeared identically in both runs were not tabulated. A re-run in December 2023 showed improvement: of the 187 segments that had produced hallucinations, 12 still did. The paper says the improvement is likely the result of late-November 2023 updates to Whisper, and concludes that the model still hallucinates regularly and reproducibly on this data. The measured quantity is the text. Whether a particular transcript was acted on, and what followed, is outside the study; its harm categories are the authors' classification of the content, and it says the stakes depend on downstream use such as medical care or surveillance.

This is a study of a speech model, and its result need not transfer to a chat assistant. Its lesson for the path is the position of the error: the output looks like a legitimate record, so whoever acts on it has no signal that a sentence was invented.

## Why language models produce plausible falsehoods

[Kalai, Nachum, Vempala and Zhang](https://arxiv.org/abs/2509.04664) (2025) offer a theoretical argument about language models. It is a theory paper with illustrations, not a measurement of production systems. They argue that hallucination, which they describe as plausible but incorrect statements, is not mysterious: it can arise as an error of binary classification. If a model cannot tell valid from invalid answers about a kind of fact, it will generate invalid answers at a corresponding rate. Their example is arbitrary facts that appear only once in training data: they state that if 20% of birthday facts appear exactly once in the pretraining data, a base model is expected to hallucinate on at least 20% of birthday facts. The paper then argues a second cause: most benchmarks grade answers as right or wrong with no credit for abstaining, so a model that guesses when uncertain scores better than one that says it does not know, and training that optimizes benchmark scores reinforces guessing. Their proposed remedy is to change how existing benchmarks score abstention, not to add more hallucination tests.

The paper's claims concern what the pretraining and evaluation incentives predict. It does not show that any given deployed model's errors come from these causes. For this article its value is that it explains why a fluent wrong answer is an expected behaviour and not a rare glitch, which raises the importance of stages 2 and 3: what the surrounding process does with an answer that cannot be told from a correct one by its wording.

## Group differences in rankings and classifiers

Two studies measure how a system's behaviour differs across groups. Both stop at stage 1.

[Buolamwini and Gebru](https://proceedings.mlr.press/v81/buolamwini18a.html) (Gender Shades, 2018) evaluated three commercial gender-classification systems on a new face dataset balanced by gender and skin type. Per the abstract, darker-skinned women were the most misclassified group, with error rates up to 34.7%, against a maximum of 0.8% for lighter-skinned men. They also report that two common benchmark datasets were overwhelmingly lighter-skinned (79.6% and 86.2%). This is a face classifier and an audit of those versions at that date, and this article read the abstract only.

[Wilson and Caliskan](https://arxiv.org/abs/2407.20371) (AIES 2024) audited three text-embedding models built on a language model, as used in a simulated resume-screening step. Resumes in nine occupations were augmented with names associated with four groups, each job description was matched to resumes by embedding similarity, and the top 10% most similar resumes were tested for uneven selection across groups. In 85.1% of 27 tests, resumes with White-associated names were selected significantly more than those with Black-associated names, and in 8.6% the reverse. The paper's current version (v3, 29 August 2026) carries a correction: a code bug inverted its gender-only comparisons, so the gender-only results in the original abstract and text are not reliable as published, while the race-only and intersectional results were replicated by an outside team. This article therefore uses only the race result. The study is a controlled audit of embedding retrieval with synthetic name insertion. It simulates one early stage of screening, not a hiring decision, and it measures no outcomes for applicants. The paper reports an effect of name frequency and resume length as well.

An audit and the study of a deployed system differ in what they can establish. Both audits show a measurable group difference under specified conditions. Only the health-cost study links a group difference in scores to a difference in a health outcome for people, which is why it carries more weight on this path and still rests on proxies.

## Where a human check fits

Human review is often proposed as the step between output and action. The evidence is mixed. A [systematic review of automation bias in clinical decision support](https://pmc.ncbi.nlm.nih.gov/articles/PMC3240751/) (Goddard, Roudsari and Wyatt, 2012) found 74 studies meeting its criteria out of 13,821 papers retrieved. It defines automation bias as the tendency to over-rely on automation, and it distinguishes errors of commission, following wrong advice, from errors of omission, failing to act without a prompt. Most research shows improved overall performance with decision support, but systems can introduce new errors that users fail to recognize. The review cites one study in which clinicians overrode their own correct decisions in favour of erroneous system advice in 6% of cases. It reports that workload, task complexity, time pressure, trust and experience affect the bias, and that training and emphasizing accountability, or presenting information instead of a recommendation, are among the mitigators. That review concerns clinical decision-support systems from before current language models, so it is evidence about human reliance on automated advice, not about modern chat assistants. A reviewer is a stage-2 control only if the process gives that person the time, information and incentive to disagree.

## What the sources support

This section is this article's reading.

1. **The error often enters before the output.** The health-cost study's error was in the label, so no amount of tuning the model to predict cost better would remove it. Checking whether the training target is the thing the programme cares about is a separate check from measuring accuracy.
2. **Fluency hides error.** Whisper's invented sentences and a language model's plausible wrong answer both read like valid content. Downstream controls cannot rely on the look of the output.
3. **Aggregate accuracy hides group structure.** Each audit found a difference that an overall figure would conceal, and in the health-cost case the overall calibration looked good.
4. **Most studies stop at the output.** Three of the four studies do not follow a person through a decision, so they show that a hazard exists, not how often it leads to harm. That limits any claim about frequency of real harm.
5. **Evidence types differ.** One is a peer-reviewed analysis of a deployed algorithm's data; one an evaluation of a vendor API at a date; one a controlled audit; one an abstract-level read of an older audit; one a theory paper; one a systematic review of an older technology. None is an independent evaluation of a current chat assistant in use.

## Scope

This article read the full text of the Obermeyer paper as extracted, up to the section on problem formulation, so what the authors propose as alternatives to the cost label was not read, and it did not read the supplementary materials. It read the Koenecke paper's abstract, data and method sections, results and limitations from the PDF; its figures and analysis section were not inspected. For Wilson and Caliskan, it read the abstract, correction notice, method and results for the race analysis, not the appendix. For Kalai and co-authors it read the abstract and parts of the introduction, not the proofs. It read the Gender Shades abstract only and the abstract and background of the automation-bias review. No claim was independently replicated, and no external system was run. The demonstration is the one script above: executed with NumPy 2.5.4 using a fixed seed, on fabricated data. All numbers from the studies are as reported by their authors. The study of how model errors reach people in language-model deployments specifically, such as legal and medical use, was not surveyed here.

The next article takes up the label problem in general. The health-cost predictor did what its objective asked, and the objective was a proxy for what was wanted. Article 3 covers the objective, the proxy and the ways optimization finds the gap between them.
