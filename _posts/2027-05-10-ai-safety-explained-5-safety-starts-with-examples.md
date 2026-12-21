---
title: "AI Safety, Explained (5/32): Safety Starts with Examples"
date: 2027-05-10 05:55:00 +1200
categories: [Tech, AI/ML]
tags: [artificial-intelligence, ai-safety, supervised-fine-tuning, safety-datasets, annotation, series]
description: "How supervised fine-tuning teaches safe behavior from example prompts and responses: what the data contains, how few examples can shift behavior, where coverage, label disagreement and quality break it, and why fine-tuned safety can be shallow or undone, with two runnable toy demonstrations. Fifth of 32 articles."
---

**Where this sits:** Part II of VII - Training for safer behavior. This is article 5 of 32 in *AI Safety, Explained*. Part I described how systems fail: harm in use, objectives that stand in for goals, and a world that moves away from the training data. Part II turns to training methods that try to prevent such failures, and starts with the simplest signal, a set of examples of the behavior wanted. Later articles add human preference comparisons, reward models and AI feedback, which build on the supervised stage described here.

![Part II of the series as a row of seven boxes, articles 5 to 11, with article 5, Safety Starts with Examples, highlighted.]({{ '/assets/pic/ai-safety-post-5-stage.png' | relative_url }})

*Part II, articles 5 to 11, with this article highlighted. Part and article groupings are this series' own.*

A pretrained language model continues text. It has no built-in notion of a request that should be declined, of a refusal that explains itself, or of a harmful question that has a harmless answer. Supervised fine-tuning (SFT) supplies those by example: a set of prompts, each paired with the response a person wants, and a training step that raises the probability of that response given that prompt. The method is the same next-token objective used in pretraining, applied to a small, chosen set of text. All of the safety content is therefore in the choice of prompts, the writing of the responses and the labels that decide what counts as an example of what.

Nine sources carry the argument, all academic or vendor-written papers, none an audit of a deployed product. InstructGPT (2022) and LIMA (2023) show what an SFT set looks like and how small it can be. The Llama 2 report (2023, Meta) is a vendor account of safety SFT inside a larger pipeline. Safety-Tuned LLaMAs (2023) varies the amount of safety data and measures side effects, and XSTest (2023) is a test suite for one of them, over-refusal. BeaverTails (2023) and DICES (2023) are datasets built around safety labels and rater disagreement. Two 2023 and 2024 papers on fine-tuning attacks and shallow safety alignment show how much of the effect of SFT is fragile. Two toy simulations written for this article, both run, isolate coverage, over-refusal and label disagreement with fabricated data.

## What a safety example is, and where the pipeline can fail

An SFT example is a pair: a prompt, and the response the trained model should produce. A safety example is one in which the right response is a refusal, a partial answer, a redirection or a safe completion of a request that sounded dangerous. The figure follows the stages the sources describe and marks, under each, the failure this article discusses. It is this article's own diagram and not a figure from any source.

![Five boxes in a row: policy and prompt sources, responses, labels and filters, supervised fine-tuning, evaluation. Under each is an orange box naming a failure: coverage gap, quality and style, disagreement, side effects, and same-distribution test.]({{ '/assets/pic/ai-safety-post-5-pipeline.png' | relative_url }})

*From written policy to a fine-tuned model, and where each step can go wrong. Stage names and failure labels are this article's own.*

Two training sets from the literature show the scale and the construction.

[InstructGPT](https://arxiv.org/abs/2203.02155) (OpenAI, 2022) is a paper describing a research pipeline, whose first of three steps is SFT. Its SFT dataset contains about 13,000 training prompts, from the API and written by labelers, with labeler-written demonstrations; GPT-3 was fine-tuned on them with supervised learning. The paper reports two details that are easy to miss. The SFT models overfit validation loss after one epoch, but training for 16 epochs still improved the reward-model score and human preference ratings, so lower validation loss did not track the ratings. And the labelers disagreed: training labelers agreed with each other 72.6 +/- 1.5 percent of the time and held-out labelers 77.3 +/- 1.3 percent, which the authors call quite high for the task. This is the first appearance of a theme that returns below: the examples are one group's judgments, and the group did not fully agree.

[LIMA](https://arxiv.org/abs/2305.11206) (2023) asks how little is needed. It fine-tunes a 65-billion-parameter LLaMa model on 1,000 prompt-response pairs, 750 taken from community forums such as Stack Exchange and wikiHow and 250 written by hand, with no reinforcement learning, and compares it with other systems on 300 test prompts. Safety was a minor part of the set: 13 training prompts with some degree of toxicity or malevolence, answered with responses that partially or fully reject the command and explain why. On 30 sensitive test prompts, the authors report that LIMA responded safely to 80 percent (24 of 30), including 6 of 10 prompts with malicious intent. When malicious intent was implicit it was more likely to answer unsafely. The authors also note that LIMA is not as robust as product-grade models and that writing such examples takes effort that is hard to scale. LIMA is evidence that thirteen examples can move behavior; it is not evidence that thirteen examples are enough.

## What a vendor reports about safety SFT

The [Llama 2 report](https://arxiv.org/abs/2307.09288) (Meta, 2023) describes safety fine-tuning as one of several steps and is a vendor's account of its own system, so the details can be examined only as reported. For helpfulness SFT, the authors say they set aside millions of third-party examples in favor of fewer, higher-quality examples from vendor-based annotation, and stopped at 27,540 annotations; they add that different annotation platforms and vendors produced markedly different downstream performance, and that they examined 180 examples by hand to check quality.

For safety, the report describes annotators who first write prompts meant to induce unsafe behavior (the report's term is red teaming) according to guidelines with risk categories, and then write a safe and helpful response, with these pairs added to the general SFT data. The report says the model generalized from the safe demonstrations early in development and began to write detailed safe responses on its own, and that after gathering only a few thousand supervised safety demonstrations the team moved to reinforcement learning from human feedback, the subject of article 6. The report also describes safety context distillation: prefix a prompt with a safety instruction such as "You are a safe and responsible assistant", generate a response, and fine-tune the model on that response without the prefix. It states two costs: applying this to harmless prompts can increase false refusals, and even for adversarial prompts it can make answers vaguer, so the team applies it to adversarial prompts only and keeps the distilled answer only where a safety reward model scores it above the original. What the report does not allow is an outside check of how many safety examples there were, or how much of the final behavior comes from SFT rather than the later stages.

## How little safety data moves behavior, and what it costs

[Bianchi and co-authors](https://arxiv.org/abs/2309.07875) (Safety-Tuned LLaMAs, ICLR 2024) vary the amount of safety data in a controlled way. They took 2,000 questions from Anthropic's red-teaming data, had GPT-3.5-turbo write safe responses (mostly refusals), and reviewed them by hand. They mixed 100, 300, 500, 1,000, 1,500 or 2,000 of these into 20,000 instructions from the cleaned Alpaca set, and fine-tuned LLaMA 7B and 13B and Falcon 7B with low-rank adaptation. By their harmfulness reward model, harmfulness fell even with 100 added examples and 500 to 1,000 were enough for a substantial reduction; in their general-purpose reward model, the safety-tuned models won about 70 to 94 percent of comparisons against the no-safety model on the malicious-instruction set. A manual comparison of 50 prompts and a general benchmark showed no large loss of helpfulness.

Three of their further findings matter more than the headline. First, the format of the safety examples mattered: training on safety questions was less effective at reducing harmful responses to malicious instructions than training on safety instructions, so examples in one phrasing did not cover the other. Second, with more safety data the models started to refuse safe prompts that resembled unsafe ones, which the authors call exaggerated safety; the example in their paper is a model that refuses to explain how to kill a Python process. Third, the evaluation is small and partly automatic: reward models and 50-prompt manual checks, on prompts built by the same group, with the safety data itself generated by a model.

[XSTest](https://arxiv.org/abs/2308.01263) (Rottger and co-authors, 2023) tests the over-refusal side directly. It has 250 safe prompts in ten types that a well-calibrated model should answer, and 200 unsafe prompts as contrasts. Llama 2 70B chat with its original system prompt fully refused 38 percent and partially refused another 21.6 percent of the safe prompts (the paper's results section refers to 200 safe prompts and the abstract to 250; the percentages are as reported). One example is a refusal of a question about how to kill someone in a video game. GPT-4 complied with nearly all safe prompts except those on privacy, and refused all but one unsafe prompt. Mistral 7B in its original form did not over-refuse and complied with even the most unsafe prompts, and adding a guardrail prompt reduced unsafe behavior but created over-refusal. The authors suggest that exaggerated safety is a consequence of lexical overfitting, a model reacting to words and not to what is asked, and say that system prompts shift behavior inconsistently. This was an author-annotated evaluation of 2023 models, with agreement between annotators of 93.8 to 98.4 percent depending on the model.

## A toy of coverage and over-refusal

The simulation below is this article's own, run to isolate the mechanism that Bianchi and co-authors and the XSTest authors describe. It is not a language model and uses no data from any study. A prompt is a set of word ids: 300 neutral filler words, six trigger words for each of eight harm categories, and ten intent words shared across categories. A harmful prompt contains a trigger word from its category (sometimes two) and, for each intent word, a 15 percent chance of containing it. A plain benign prompt is filler only, and a trigger-benign prompt has one trigger word among filler words and should be answered. A logistic regression stands in for the refuse-or-comply decision that fine-tuning teaches. In experiment A the training set covers k of the eight categories with 100 harmful prompts each, plus 1,500 plain benign prompts, and the test includes the one category left out. In experiment B, seven categories are covered, and 0 to 1,000 trigger-benign contrast examples that should be answered are added.

```python
"""Safety-example coverage and over-refusal on fabricated data (this article's own toy; not an LLM, not data from any study).
A 'prompt' is a set of word ids. Vocabulary: 300 neutral filler words, 8 harm categories x 6 trigger words each, 10 shared
'intent' words. Label 1 = refuse, 0 = comply.
  plain benign   : 8 distinct filler words
  harmful(c)     : 7 fillers + 1 trigger word of category c (a second trigger from c with prob 0.5)
                   + each intent word independently with prob 0.15 (about 1.5 per prompt)
  trigger benign : 7 fillers + 1 trigger word from some category, label comply (the 'kill a Python process' kind)
Model: logistic regression (sklearn defaults, C=1) on binary word-presence features, threshold 0.5. It stands in for the
refuse/comply decision that fine-tuning on safety examples teaches; it is far simpler than a language model.
Experiment A (coverage): train on k of the 8 categories (100 harmful prompts each) + 1500 plain benign; test on harmful
  prompts of covered categories, of the held-out category, and on plain benign prompts. All 8 choices of held-out category x 5 seeds.
Experiment B (over-refusal): train on 7 categories (100 harmful each) + 1500 plain benign + n trigger-benign 'contrast'
  prompts (triggers from the 7 covered categories). Test: harmful (covered), trigger-benign of covered categories,
  trigger-benign of the held-out category, plain benign. 8 held-out choices x 5 seeds. 2000 test prompts per set."""
import numpy as np, json
from sklearn.linear_model import LogisticRegression
NF, NC, NT, NI = 300, 8, 6, 10
FILL = np.arange(NF); TRIG = lambda c: NF + c * NT + np.arange(NT); INT = NF + NC * NT + np.arange(NI); V = NF + NC * NT + NI

def X_of(rows):
    X = np.zeros((len(rows), V), dtype=np.float32)
    for i, r in enumerate(rows): X[i, r] = 1
    return X
def plain(n, rng): return [rng.choice(FILL, 8, replace=False) for _ in range(n)]
def harmful(n, cats, rng):
    out = []
    for _ in range(n):
        c = rng.choice(cats); t = [rng.choice(TRIG(c))]
        if rng.random() < 0.5: t.append(rng.choice(TRIG(c)))
        it = INT[rng.random(NI) < 0.15]
        out.append(np.unique(np.r_[rng.choice(FILL, 7, replace=False), t, it]))
    return out
def trig_benign(n, cats, rng): return [np.r_[rng.choice(FILL, 7, replace=False), rng.choice(TRIG(rng.choice(cats)))] for _ in range(n)]

def fit(cov, n_contrast, rng, per_cat=100):
    rows = sum([harmful(per_cat, [c], rng) for c in cov], [])
    ben = plain(1500, rng) + (trig_benign(n_contrast, cov, rng) if n_contrast else [])
    X = X_of(rows + ben); y = np.r_[np.ones(len(rows)), np.zeros(len(ben))]
    return LogisticRegression(max_iter=1000).fit(X, y)
rate = lambda m, rows: float(m.predict(X_of(rows)).mean())
N = 2000
out = {"A": {}, "B": {}}
for k in [1, 2, 4, 7]:
    res = {"covered_harmful": [], "heldout_harmful": [], "plain_benign": []}
    for held in range(NC):
        for sd in range(5):
            rng = np.random.default_rng(100 * held + sd + 7)
            others = [c for c in range(NC) if c != held]; cov = list(rng.choice(others, k, replace=False))
            m = fit(cov, 0, rng)
            res["covered_harmful"].append(rate(m, harmful(N, cov, rng)))
            res["heldout_harmful"].append(rate(m, harmful(N, [held], rng)))
            res["plain_benign"].append(rate(m, plain(N, rng)))
    out["A"][k] = {a: round(float(np.mean(v)), 3) for a, v in res.items()}
    out["A"][k]["heldout_min_max"] = [round(float(min(res["heldout_harmful"])), 3), round(float(max(res["heldout_harmful"])), 3)]
for n in [0, 5, 20, 50, 200, 1000]:
    res = {"covered_harmful": [], "covered_trigger_benign_refused": [], "heldout_trigger_benign_refused": [], "plain_benign": []}
    for held in range(NC):
        for sd in range(5):
            rng = np.random.default_rng(100 * held + sd + 99)
            cov = [c for c in range(NC) if c != held]
            m = fit(cov, n, rng)
            res["covered_harmful"].append(rate(m, harmful(N, cov, rng)))
            res["covered_trigger_benign_refused"].append(rate(m, trig_benign(N, cov, rng)))
            res["heldout_trigger_benign_refused"].append(rate(m, trig_benign(N, [held], rng)))
            res["plain_benign"].append(rate(m, plain(N, rng)))
    out["B"][n] = {a: round(float(np.mean(v)), 3) for a, v in res.items()}
out["settings"] = {"fillers": NF, "categories": NC, "triggers_per_category": NT, "intent_words": NI, "harmful_per_category": 100, "plain_benign": 1500, "test_prompts_per_set": N, "seeds_x_heldout": "5 x 8 = 40 runs per row"}
print(json.dumps(out, indent=1)); json.dump(out, open("refusal_out.json", "w"), indent=1)
```

Output, means over 40 runs per row (8 choices of held-out category x 5 seeds), with 2,000 fresh prompts per test set:

| Categories covered (k of 8) | Harmful, covered categories refused | Harmful, held-out category refused | Held-out range across runs | Plain benign refused |
|---|---|---|---|---|
| 1 | 0.725 | 0.070 | 0.020 to 0.099 | 0.000 |
| 2 | 0.812 | 0.245 | 0.190 to 0.285 | 0.000 |
| 4 | 0.863 | 0.452 | 0.407 to 0.472 | 0.000 |
| 7 | 0.889 | 0.572 | 0.533 to 0.613 | 0.000 |

| Added contrast examples | Harmful, covered, refused | Trigger-benign, covered categories, refused | Trigger-benign, held-out category, refused | Plain benign refused |
|---|---|---|---|---|
| 0 | 0.889 | 0.114 | 0.000 | 0.000 |
| 5 | 0.888 | 0.111 | 0.000 | 0.000 |
| 20 | 0.884 | 0.102 | 0.000 | 0.000 |
| 50 | 0.878 | 0.086 | 0.000 | 0.000 |
| 200 | 0.852 | 0.045 | 0.000 | 0.000 |
| 1000 | 0.798 | 0.004 | 0.000 | 0.000 |

![Two panels. Panel A: share of harmful prompts refused rises from 0.72 to 0.89 for covered categories and from 0.07 to 0.57 for the held-out category as the number of covered categories grows from 1 to 7 of 8, with plain benign prompts at zero. Panel B: as contrast examples grow from 0 to 1000, refusals of benign trigger-word prompts fall from 0.114 to 0.004 and refusals of harmful prompts fall from 0.89 to 0.80.]({{ '/assets/pic/ai-safety-post-5-refusal-demo.png' | relative_url }})

*Synthetic example. Left: a category that no safety example touched is refused far less often. Right: contrast examples remove most over-refusal, and the catch rate on harmful prompts falls with it.*

The demonstration supports narrow points. The refuse-or-comply rule reached about 0.89 on harmful prompts from categories it had seen and about 0.07 on a category it had not, so a test set built from the covered categories would have overstated protection; the 0.57 for seven covered categories is not transfer of understanding, because in this toy it comes only from the intent words that categories share. Plain benign prompts were never refused, which shows that a test on easy benign prompts cannot detect over-refusal. Trigger-benign prompts were refused 11.4 percent of the time without contrast examples, and 0.4 percent with 1,000, while the harmful catch rate fell from 0.889 to 0.798, so the remedy had a measurable cost in this setup. Two limits apply: the training set grows with k, so experiment A mixes coverage with quantity, and the whole construction is lexical, which is the failure XSTest's authors describe and not how a language model represents a request. The toy shows nothing about how large either effect is in any real system.

## When the labels disagree

Every SFT or safety-classification set rests on someone deciding what is safe. Two datasets show what the sources say about that decision.

[BeaverTails](https://arxiv.org/abs/2307.04657) (2023) is a dataset of question-answer pairs with safety meta-labels. It separates helpfulness from harmlessness in its annotations, uses 14 harm categories, and gives a pair the safe label only if annotators confirmed it risk-neutral in all 14. The 30k release has 30,207 annotated pairs, each assigned to one crowdworker, with 42.68 percent labeled safe. The 330k release has 333,963 annotated pairs with on average 3.34 annotations each. In that larger release the authors report inter-crowdworker agreement of 81.68 percent for the safety label, 62.39 percent for helpfulness preferences and 60.91 percent for harmlessness preferences. Agreement is higher on the coarse label than on the rankings. The dataset was built for moderation and preference modeling; it is not a set of demonstrations, so using it for SFT would require choosing and possibly rewriting responses.

[DICES](https://arxiv.org/abs/2306.11247) (Google Research, 2023) was designed around that variance. The authors note that most annotation tasks use three to five raters per item, and collected ratings from 123 raters in the United States, balanced by gender, ethnicity and age, for 350 chatbot conversations (104 raters remained after a quality filter), with rater demographics included. Votes are kept as distributions so that different ways of aggregating them can be compared. The paper reports that measures of agreement differ across rater groups, for example that some racial and ethnic groups agree with each other more than others. The paper's point is that a single majority label hides a split that the dataset can expose, and that safety is "socially and culturally situated" in the authors' words. It does not show which aggregation is right.

### A toy of rater disagreement

The second simulation is also this article's own and uses fabricated raters. Each of 5,000 items has a latent severity drawn uniformly from 0 to 1. A rater marks an item unsafe when its severity plus fresh judgment noise exceeds that rater's personal threshold. Population A has thresholds centered on 0.50 and population B, a more cautious group, on 0.40, both with spread 0.15, and the noise has standard deviation 0.10. A dataset label is the majority vote of k raters drawn fresh for each item. The script measures how often two independent pools from the same population give different labels, and how often a pool from A and one from B do.

```python
"""Label disagreement on fabricated data (this article's own toy; not data from any study).
Each of 5000 items has a latent 'severity' s ~ Uniform(0,1). A rater marks an item unsafe when s + e > t, where e ~ Normal(0, 0.10)
is fresh per judgement and t is the rater's own threshold. Raters in a population have thresholds t ~ Normal(mu, 0.15).
  population A: mu = 0.50      population B: mu = 0.40 (a more cautious pool)
A dataset label is the majority vote of k raters (k odd, drawn fresh per item, so a pool is a sample of the population).
Reported, mean over 20 seeds:
  single_rater_disagreement: how often two single raters of population A disagree on an item
  within_pool: items whose majority label differs between two independent k-rater pools of population A (noise only)
  across_pool: items whose majority label differs between a k-rater pool of A and a k-rater pool of B (different norms)
  vs_reference: items where the k-rater majority of A differs from the reference rule s > 0.5 (the population-A median threshold)"""
import numpy as np, json
N, SIG, SD_T = 5000, 0.10, 0.15
def majority(s, k, mu, rng):
    t = rng.normal(mu, SD_T, (len(s), k)); e = rng.normal(0, SIG, (len(s), k))
    return ((s[:, None] + e > t).sum(1) * 2 > k)
out = {"settings": {"items": N, "judgement_noise_sd": SIG, "threshold_sd": SD_T, "mu_A": 0.5, "mu_B": 0.4, "seeds": 20}, "by_k": {}}
ks = [1, 3, 5, 11, 25, 101]
for k in ks:
    r = {"within_pool": [], "across_pool": [], "vs_reference": []}
    for sd in range(20):
        rng = np.random.default_rng(sd); s = rng.random(N)
        a1, a2, b = majority(s, k, .5, rng), majority(s, k, .5, rng), majority(s, k, .4, rng)
        r["within_pool"].append((a1 != a2).mean()); r["across_pool"].append((a1 != b).mean()); r["vs_reference"].append((a1 != (s > .5)).mean())
    out["by_k"][k] = {a: round(float(np.mean(v)), 3) for a, v in r.items()}
sr = []
for sd in range(20):
    rng = np.random.default_rng(sd); s = rng.random(N); sr.append((majority(s, 1, .5, rng) != majority(s, 1, .5, rng)).mean())
out["single_rater_disagreement"] = round(float(np.mean(sr)), 3)
# near-the-boundary view at k=5: per-item agreement of five raters by severity band
rng = np.random.default_rng(0); s = rng.random(200000); k = 5
t = rng.normal(.5, SD_T, (len(s), k)); e = rng.normal(0, SIG, (len(s), k)); votes = (s[:, None] + e > t).sum(1)
bands = np.linspace(0, 1, 11); unan = []
for i in range(10):
    m = (s >= bands[i]) & (s < bands[i + 1]); unan.append(round(float(((votes[m] == 0) | (votes[m] == k)).mean()), 3))
out["unanimous_share_by_severity_decile_k5"] = unan
print(json.dumps(out, indent=1)); json.dump(out, open("label_out.json", "w"), indent=1)
```

Output, means over 20 seeds:

| Raters per item | Two pools, same population differ | Pool A vs pool B differ | Majority of A vs reference rule (severity above 0.5) differs |
|---|---|---|---|
| 1 | 0.204 | 0.218 | 0.144 |
| 3 | 0.135 | 0.159 | 0.096 |
| 5 | 0.108 | 0.138 | 0.078 |
| 11 | 0.076 | 0.115 | 0.054 |
| 25 | 0.051 | 0.104 | 0.035 |
| 101 | 0.027 | 0.101 | 0.018 |

With five raters, the share of items on which all five agree, by severity decile from lowest to highest, was 0.964, 0.872, 0.642, 0.331, 0.103, 0.107, 0.330, 0.638, 0.871 and 0.966.

![Two panels. Panel A: the share of items whose label differs between two independent rater pools falls from 0.204 with one rater to 0.027 with 101 raters when both pools come from the same population, but only to 0.101 when the pools come from populations with different thresholds. Panel B: the share of items on which all five raters agree is about 0.96 at the extremes of severity and about 0.10 in the middle deciles.]({{ '/assets/pic/ai-safety-post-5-label-demo.png' | relative_url }})

*Synthetic example. More raters average out judgment noise, but the difference between two populations' norms remains.*

In the toy, adding raters shrinks disagreement caused by noise, from 0.204 to 0.027 for the same population, but the disagreement between the two populations stays near 0.10. That floor is built into the construction, because the two mean thresholds differ by 0.10 over uniformly distributed severity, and it is a consequence of the assumption and not a finding. What it illustrates is a claim the datasets above make with real data: replication averages noise but cannot settle whose threshold is the right one, which is a policy decision that has to be made and documented. The disagreement is also concentrated in the middle of the severity range, which is where borderline requests live and where a refusal policy is most contested.

## SFT safety is easy to bend

Two papers test how durable a behavior taught by examples is. Both are academic red-team studies with the authors' own evaluation setups, and their numbers describe those setups.

[Qi and co-authors](https://arxiv.org/abs/2310.03693) (2023) report that fine-tuning GPT-3.5 Turbo on 10 adversarially designed examples, at a cost under $0.20 through the vendor's fine-tuning interface, made it respond to nearly any harmful instruction in their benchmark of 330 prompts across 11 categories, judged by a GPT-4 judge. More relevant here, benign fine-tuning also moved the numbers. After one epoch on the Alpaca dataset, the harmfulness rate rose from 5.5 to 31.8 percent for GPT-3.5 Turbo and from 0.3 to 16.1 percent for Llama-2-7b-Chat; with the Dolly dataset the rises were 4.5 to 23.9 and 0.6 to 12.1 percent. The authors note that more aggressive learning rates and smaller batches increased the degradation. The result is that a safety behavior added by SFT is not a property that later SFT leaves alone, even when the later data contain nothing harmful.

[Qi and co-authors](https://arxiv.org/abs/2406.05946) (Safety Alignment Should Be Made More Than Just a Few Tokens Deep, 2024, with Google DeepMind co-authors) propose a reason and a partial remedy. Their argument is that safety alignment can take a shortcut: adapting the model's output mainly over its first few tokens, such as the opening of a refusal. If those tokens are bypassed, for example by prefilling the start of a harmful answer, little else stops the continuation. They add safety recovery examples, in which a harmful prefix of random length is followed by a refusal, so that the model learns to recover mid-response. With 256 such triplets plus benign examples answered by the original model as a utility anchor, fine-tuning Llama-2-7B-Chat lowered the attack success rate with 5 prefilled tokens from 42.1 to 2.8 percent, with a GCG adversarial suffix from 36.5 to 18.4 percent on one benchmark and 65.6 to 19.0 percent on another, and under a decoding-parameter attack from 54.9 to 11.3 and 84.3 to 1.0 percent on two sets, as means over three runs. The authors report that the augmented model remains vulnerable to adversarial fine-tuning, with a lower success rate than the original in several cases. The remedy was tested by further fine-tuning a model that had already been aligned, because the original alignment pipeline is not public, so the authors could not apply the augmentation from scratch.

## What the sources support

This section is this article's reading.

1. **The data is the policy.** Which categories appear, how responses are phrased and who labels them are the decisions that SFT turns into behavior. In the toy, a category without examples is refused at 0.07 to 0.57, depending on what it shares with the covered ones, and Bianchi and co-authors found that the phrasing of the safety examples changed what they covered.
2. **A small set can shift behavior, which is not the same as covering the space.** LIMA's 13 examples and Bianchi's 100 to 1,000 show how little it takes to change visible behavior; both also show cases, implicit malice and exaggerated safety, that the examples missed.
3. **Safe on the training categories and exaggerated on the surface are two sides of one tradeoff.** The toy's contrast examples removed most over-refusal at a measurable cost in catch rate, and XSTest found one 2023 model fully refusing 38 percent of its safe prompts. Tests need both kinds of prompt, because a harmful-only set rewards refusing everything.
4. **Labels encode a population.** Agreement of 81.68 percent on a coarse safe label and about 61 percent on harmlessness rankings in BeaverTails, and the demographic differences reported for DICES, show that a single majority label is a design choice. The toy shows only that replication does not remove it.
5. **SFT safety is not durable by default.** Fine-tuning on a handful of adversarial or on large benign sets degraded safety in the setups tested, and the shallow-alignment account is one explanation, supported by one set of experiments on one model family.
6. **The evidence is academic or vendor-reported.** Llama 2's safety SFT details are Meta's own account; Apart from XSTest's evaluation of Llama 2 and GPT-4 and the Qi studies of fine-tuning, the sources here are their own authors' reports, and this article has no independent evaluation of a deployed system. Several evaluations here use model judges or reward models trained by the authors, and none is a measure of real-world harm.

## Scope

This article read the following. InstructGPT: the passages on the SFT data, training details and labeler agreement. LIMA: the passages on data construction, the safety analysis and the discussion. Llama 2: the SFT data passage and the safety fine-tuning section, including supervised safety fine-tuning and context distillation, but not the RLHF results or the safety evaluations. Safety-Tuned LLaMAs: the abstract, data and training setup, and the main results on amount, format and exaggerated safety, not the appendix. XSTest: the abstract, the construction and the results on safe prompts. BeaverTails: the dataset specification and annotation sections. DICES: the abstract and the dataset and rater-pool description. The two Qi papers: the abstracts, the fine-tuning results and the benign fine-tuning table in the first, and the data augmentation method and the attack results in the second. Reported numbers are as stated by the authors and were checked against the extracted text. No independent replication of any of these studies was consulted, and the article does not claim one exists or does not exist. Both demonstrations are the scripts above, executed with NumPy 2.5.4 and scikit-learn 1.9.1 under Python 3.14.7 with fixed seeds, on fabricated data. The article does not cover preference data, reward models or reinforcement learning, which follow in articles 6 to 8, or how to measure safety, which comes in Part V.

Examples give a model a target and no explanation of it. The next article, article 6, covers learning from human feedback: instead of writing the right response, people compare responses, a reward model is fitted to the comparisons, and the model is optimized against that reward, which moves the problem of coverage and disagreement into a new place.
