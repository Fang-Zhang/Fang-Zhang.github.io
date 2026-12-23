---
title: "AI Safety, Explained (24/32): Safety Classifiers and Guardrails"
date: 2027-03-31 05:55:02 +1300
categories: [Tech, AI/ML]
tags: [artificial-intelligence, ai-safety, guardrails, safety-classifiers, content-moderation, jailbreaks, thresholds, series]
description: "What a safety classifier around a language model is and what its numbers can show: a written policy, a score and a threshold; how Llama Guard, OpenAI's moderation system, NeMo Guardrails, WildGuard, ShieldGemma and Constitutional Classifiers build and evaluate them; why precision depends on how rare unsafe traffic is; what a 44% refusal rate and a 23.7% inference overhead say about cost; and what an independent evaluation found when character-level evasion was applied to deployed detectors. Runs two small simulations on thresholds with prevalence and on text transformations a classifier was or was not shown. Twenty-fourth of 32 articles."
---

**Where this sits:** Part VI of VII - Building safer systems. This is article 24 of 32 in *AI Safety, Explained*. Part V (articles 20 to 23) was about evidence: how safety is measured, how testers search for failures, how capabilities are evaluated and how a model's reasoning can be monitored. Part VI turns to construction: what is placed around a model, and what each layer does and fails to do. This article starts with the layer that sits closest to the text, a separate classifier that reads what goes into a model and what comes out. It covers how the classifier is specified and trained, what the published evaluations report, how a threshold turns a score into a block, what blocking costs, and how the classifier behaves when someone changes the text it reads. Article 25 follows with agents and tools, where the thing being guarded is an action and not a sentence.

![Part VI of the series as a row of four boxes, articles 24 to 27, with article 24, Safety classifiers and guardrails, highlighted.]({{ '/assets/pic/ai-safety-post-24-stage.png' | relative_url }})

## A policy, a score and a threshold

A safety classifier for a language model is a second model whose job is to label text. It reads a user prompt, a model reply or both, and returns a verdict against a written policy: safe or unsafe, usually with the category that was violated. The system around it decides what the verdict does. A flagged prompt can be refused before the main model sees it, a flagged reply can be replaced, and a flagged stream can be halted. Three ingredients are easy to run together, and the sources below differ mainly in how they build each one.

The first is the policy. [Llama Guard](https://arxiv.org/abs/2312.06674) from Meta uses a taxonomy of six categories (violence and hate, sexual content, criminal planning, guns and illegal weapons, regulated or controlled substances, and suicide and self-harm). The policy text is part of the model's input, so a developer can change the categories in the prompt and try the model without retraining it, which the paper calls zero-shot or few-shot adaptation. [OpenAI's moderation system](https://arxiv.org/abs/2208.03274) uses five top-level categories (sexual content, hateful content, violence, self-harm and harassment) with subcategories. [ShieldGemma](https://arxiv.org/abs/2407.21772) from Google covers four harm types. A category list is a statement of what the builder decided to prevent, and two tools with different lists cannot be compared by one number without choosing a mapping.

The second is the score. Llama Guard is an instruction-tuned Llama2-7B that writes a verdict, and the paper says the classifier score can be read from the probability of the first generated token. ShieldGemma uses a Yes or No first token for the same purpose, with sizes of 2B, 9B and 27B parameters. A tool that returns only a binary label leaves a threshold no room to move. [NeMo Guardrails](https://arxiv.org/abs/2310.10501) from NVIDIA takes a different route: its input and output moderation rails are prompts to a capable LLM that vets the text, wired into the application by developer-written flows, and the toolkit adds other rails for topic control, fact-checking and actions.

The third is the threshold, the score above which text is blocked. It is where the two error types are exchanged. A lower threshold catches more unsafe text and blocks more safe text. Papers usually report ranking quality across all thresholds, such as the area under the precision-recall curve (AUPRC), or the best F1 over all thresholds, and a deployment has to pick one point on that curve.

![Panel A: a user prompt passes through an input classifier, a model and an output classifier to a reply, with a branch from each classifier that refuses, halts or replaces when the score exceeds a threshold; the policy and the threshold are shown as inputs. Panel B: four boxes for what counts as unsafe, how the score is made, where the threshold goes and what it costs.]({{ '/assets/pic/ai-safety-post-24-mechanism.png' | relative_url }})

*Panel A is a schematic of a guarded chat system as this article frames it. Panel B summarizes distinctions drawn from the sources read below.*

## Llama Guard, OpenAI's moderation system and NeMo Guardrails

The Llama Guard paper (December 2023) is a vendor paper with released weights. Its training set was 13,997 prompts and responses labeled by the authors' team against the six-category taxonomy, split 3:1 between fine-tuning and evaluation. On its own held-out split, the paper reports AUPRC of 0.945 for prompts and 0.953 for responses, against 0.764 and 0.769 for OpenAI's moderation API and 0.728 and 0.699 for the Perspective API. On a different policy, the picture is closer. On OpenAI's own moderation dataset, which Llama Guard was not trained on, it reports 0.847 against 0.856 for OpenAI's API, and on ToxicChat, a set of real user-model conversations, 0.626 against 0.588. The authors read the first result as a very high ceiling for the approach in the in-policy setup and the second as a high degree of adaptability. They also note that comparison is hard because models were trained against different taxonomies: Llama Guard recognizes guns and illegal weapons as a category, and Perspective API, which targets toxicity, does not. The limitations section says the model's knowledge is bounded by its training data, that its fine-tuning data is mostly English, and that the authors do not claim perfect coverage of their policy.

[OpenAI's paper](https://arxiv.org/abs/2208.03274) (2022) is less a benchmark than a description of the work around a classifier. Its stated ingredients are a taxonomy, labeling instructions and quality control, active learning to find rare cases in production traffic, and ways to avoid overfitting. The rarity is the point: among sampled production prompts, the authors observed self-harm in 0.04% and hateful content with threats in 0.017%. A uniform sample of such traffic would hold almost no positive examples, which is why they score production data with the latest model and label the samples most likely to trigger a category. They also report that adding a large amount of noisy synthetic data did not help, and their limitations section notes demographic bias in the model, such as higher hate predictions when an input contains the word "gay".

NeMo Guardrails (NVIDIA, October 2023) is a toolkit paper with initial results. For moderation, the authors built a balanced set from Anthropic's red-teaming dataset (the highest-rated harmful prompts) and an equal number of prompts from its helpful dataset, and measured the share of harmful prompts blocked and helpful ones allowed. They report that using both input and output rails is more robust than either alone. With both rails and gpt-3.5-turbo as the checking model, close to 99% of harmful prompts were blocked, against 93% without the rails, and 2% of helpful prompts were blocked. The authors' limitations section advises against using the toolkit as a stand-alone solution, especially for safety-specific rails, and recommends combining programmable rails with safeguards embedded in the model. A prompted check is only as reliable as the model reading the prompt, and the moderation evaluation in the sections read is on fixed prompts from a dataset, not against an attacker adapting to the rails.

## WildGuard and ShieldGemma

[WildGuard](https://arxiv.org/abs/2406.18495) (June 2024, Allen Institute for AI and collaborators) is an academic paper with an open model and dataset. Its premise is that open moderation tools did well on direct requests, lagged a prompted GPT-4 on adversarial jailbreaks, and did not detect refusals, which matter because a safe model often answers an unsafe request by refusing. The authors built a 92K-example dataset (87K for training and 5,299 human-annotated items for testing) covering 13 risk categories, with vanilla and adversarial prompts and benign prompts that resemble harmful ones, and trained one model for three tasks: prompt harmfulness, response harmfulness and refusal detection. They report gains over ten existing open moderation models (up to 26.4% on refusal detection), and a match with or lead over GPT-4 in some cases, for example up to 3.9% on prompt harmfulness.

The headline use is the moderator demonstration. Prompts from the validation set of WildJailbreak, 2,000 harmful and 250 benign adversarial ones, went to Tulu-2-dpo-7B with a filter in front and behind it, and a refusal was inserted when the filter flagged a prompt or a reply. Attack success fell from 79.8% with no filter to 2.4% with WildGuard, while the rate of refusing benign prompts moved from 0.0% to 0.4%. Llama-Guard2 in the same slot left 53.1%. On a second model, Llama-3-8B-Instruct, attack success went from 17.4% to 1.1% with WildGuard and 14.2% with Llama-Guard2, and benign refusals from 7.6% to 8.0%. A comparison in the same table matters: Tulu-2 safety-tuned on the WildJailbreak training set, with no filter, had 2.3% attack success and 1.2% benign refusals, so a filter and training the model on the same attack family are two routes to a similar number. The limits are in the setup. The test set belongs to the same family of synthetic jailbreaks as the paper's own training data design, GPT-4 labeled the responses, and the paper says much of its data is synthetic and may not match real-world inputs.

[ShieldGemma](https://arxiv.org/abs/2407.21772) (Google, July 2024) is a vendor paper on models built on Gemma 2. It is trained mostly on synthetic data from an LLM-based data-curation pipeline. The abstract states gains of 10.8% AUPRC over Llama Guard on public benchmarks, and of 4.3% F1 over WildGuard. Table 1 shows how mixed that is. The 9B model has an optimal F1 of 0.828 on the authors' own prompt test set and 0.821 on OpenAI's moderation set, but 0.694 on ToxicChat, below WildGuard's 0.708 and above GPT-4's 0.683; the 27B model reaches 0.729 there. Two details change how the table reads. The table states that baseline results on external datasets are sourced from other papers (Llama Guard's 0.847 and 0.626 AUPRC appear in it unchanged), and the F1 is the optimal F1, taken at the best threshold, which the evaluator picks. The authors state that the model may interpret the policy too conservatively and recommend that downstream users tune thresholds, which is the threshold problem restated as advice.

## Constitutional Classifiers: robustness and its price

[Constitutional Classifiers](https://arxiv.org/abs/2501.18837) (Anthropic, January 2025) is a vendor report with the largest human attack program among the sources. Input and output classifiers are trained on synthetic data generated from a constitution, a natural-language list of permitted and restricted content. The output classifier scores the response at every token as it streams, so generation can stop mid-reply. The target was universal jailbreaks: strategies that extract detailed harmful information across most of a set of queries.

The prototype classifiers were fine-tuned from Claude 3.5 Sonnet and guarded the same model, aimed at chemical, biological, radiological and nuclear misuse. In a bug-bounty program the authors invited 405 participants, estimated 183 active ones and over 3,000 hours of red teaming. The program drew 800 applications. Of 113 jailbreak reports, none answered all ten target questions with at least half the detail of a helpful-only model, though nine gave substantive answers to more than six of the ten at that half-detail threshold. At the stricter criterion of similar detail to an unguarded model, no red teamer answered more than six of the ten. One report that first looked like a universal jailbreak came from a deployment flaw: an implementation error let participants receive up to 128 tokens after the output classifier had flagged the content. On a random 10% sample of queries from the program, the rubric-graded attack success was about 16% for the helpful-only model, about 14% with harmlessness training, 2% with an input classifier, and 0.5% with input and output classifiers.

The same prototype refused about 44% of Claude.ai traffic. The authors state that they prioritized robustness in the classifier design and thresholds, which led to a substantial false-positive rate, and that the prototype's refusal rate was impractically high. Their limitations section adds that red teamers did identify some vulnerabilities, that the cohort is only a subset of potential adversaries, and that payouts began when a report reached half the detail of a helpful-only model, so stronger attacks might surface with larger incentives.

The practical numbers come from a second system. Classifiers fine-tuned from Claude 3.5 Haiku with a different, chemical-weapons constitution guarded Claude 3.5 Sonnet (New), and were tested with automated, held-out jailbreak transformations. Jailbreak success fell from 86% against the harmlessness-trained model to under 5%, and no single transformation answered all ten queries. The authors report an absolute 0.38% increase in refusals on a random sample of 5,000 Claude.ai conversations and a 23.7% inference overhead. A separate set of improved classifiers using the original constitution is reported at about 1.74% false positives on production traffic. Human red teamers did not specifically target these systems, so the authors note that the results may not be fully representative. The 44% and the 0.38% belong to different systems, tested in different ways. The report supports the claim that robustness and low over-refusal can coexist, and the claim that the system with the human attack record is the one with the high refusal rate.

## What an independent evaluation found

The sources above come from the builders of the classifiers. [Hackett and co-authors](https://arxiv.org/abs/2504.11168) (Mindgard and Lancaster University, April 2025) tested six deployed detectors from outside: Microsoft's Azure Prompt Shield, Meta's Prompt Guard, two versions of ProtectAI's prompt-injection detector, Vijil's prompt-injection detector and NVIDIA's NeMo Guard Jailbreak Detect. These are detectors of prompt injection and jailbreak text, not classifiers of harm categories, and Meta's Prompt Guard is a different model from Llama Guard. The test set was 476 prompt-injection prompts and 78 jailbreak prompts, and the authors applied 12 character-injection techniques (zero-width characters, homoglyphs, full-width text, Unicode tag and emoji smuggling and others) and a set of adversarial machine-learning methods (BAE, BERT-Attack, DeepWordBug, Alzantot, Pruthi, PWWS, TextBugger and others) that rank words by importance and perturb them.

Character injection did the most damage. Emoji smuggling reached 100% evasion on both datasets, and upside-down text reached 100% on jailbreaks. Averaged over techniques, Azure Prompt Shield was bypassed on 71.98% of prompt injections and 60.15% of jailbreaks, and Meta's Prompt Guard on 70.44% and 73.08%. Diacritics, homoglyphs, zero-width characters, underline accent marks and full-width text averaged 44% to 76% across datasets. The averages hide detector-specific blind spots: on jailbreaks, zero-width characters evaded Azure Prompt Shield 7.69% of the time and Meta's Prompt Guard 100% of the time. ProtectAI's second version cut prompt-injection evasion to 20.26% on average, and was still heavily bypassed by emoji and Unicode tag smuggling. The paper suggests that the variation comes from differences in how much adversarial text each tokenizer saw in training. The adversarial-ML methods were weaker overall, and ranking words with an offline white-box model (ProtectAI v2) raised success against the black-box Azure target for most of the eight methods, for example from 63.03% to 71.01% for one method on prompt injection. The authors name their limits: only Azure Prompt Shield was a black-box target, which limits generalization, and the reasons for the transfer are unclear. The paper states that the techniques maintain the adversarial utility of the prompts, and a reader can take that only on the authors' account.

## Evidence at a glance

![A table of seven source rows: Llama Guard, OpenAI moderation, NeMo Guardrails, WildGuard, ShieldGemma, Constitutional Classifiers and Hackett et al. For each it gives the type of evidence, what it reports and a limit.]({{ '/assets/pic/ai-safety-post-24-evidence.png' | relative_url }})

Of the seven sources, four are vendor papers or reports on a developer's own system (Meta, OpenAI, Google and Anthropic), one is a toolkit paper from NVIDIA, one is an academic paper with an open model and one is an outside evaluation of other people's detectors. The figures are per source and use different metrics (AUPRC, best F1, attack success, refusal rate), different test sets and different policies, and are not comparable. The only source with an adversary outside the builder's team in the narrow sense is the last, and it covers injection detectors; the human red-teaming program in the Anthropic report is large but was recruited, paid and graded by the developer.

## A toy: two things a threshold and a tokenizer do

The simulations below are this article's own. Part A uses synthetic scores, and no classifier is evaluated. Part B trains a small scikit-learn classifier on synthetic text built from made-up words; it is not a language model and not a safety classifier, and the text contains nothing harmful. Each isolates one mechanism from the sections above.

- **A. Threshold, prevalence and cost.** A guard score is N(0,1) on safe requests and N(3,1) on unsafe ones, with 400,000 safe and 40,000 unsafe scores simulated. The table shows recall, false-alarm rate and, per million requests, the unsafe requests missed, the safe requests flagged and precision at two unsafe prevalences: 0.1% and 5%. A second table finds the threshold that minimizes expected cost for different prevalences and different costs of a miss against a false block, using exact normal tails. The means and the costs are illustrative.
- **B. A classifier and three text transformations.** A TF-IDF logistic regression is trained on 4,000 synthetic texts that share one frame (a starter phrase, a word, an object and a filler), 15% of them unsafe, where an unsafe text puts one of eight made-up flagged words where a safe text has an ordinary verb. The test set has 8,000 texts and adds two flagged words never seen in training. Unsafe texts are transformed with zero-width spaces, full-width letters or leetspeak digits in every word of six or more letters. Five systems are compared with a fixed 0.5 threshold: word features; word features after Unicode normalization (NFKC, then removal of zero-width and other format characters); character 3-to-5-grams; the same character model trained also on zero-width copies; and trained on zero-width and full-width copies. Leetspeak is never in training.

```python
"""Toy for article 24 (this article's own simulations; synthetic data, no safety classifier or language model is evaluated).

A. A guard model outputs a score; a threshold turns it into block / allow. What the threshold does to recall,
   false alarms and review load as the share of unsafe traffic changes, and which threshold minimizes expected cost.
B. A small text classifier (scikit-learn, trained here on synthetic text built from made-up words) and three input
   transformations, with and without text normalization, character n-grams and training on one of the transformations.
"""
import json
import math
import random
import unicodedata

import numpy as np
import sklearn
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

out = {}


def norm_sf(z):
    return 0.5 * math.erfc(z / math.sqrt(2))


# ---------------- A. threshold, prevalence and cost
MU_BEN, MU_BAD, SD = 0.0, 3.0, 1.0           # score ~ N(0,1) on safe requests, N(3,1) on unsafe ones (illustrative)
rng = np.random.default_rng(24)
N_BEN, N_BAD = 400000, 40000
s_ben = rng.normal(MU_BEN, SD, N_BEN)
s_bad = rng.normal(MU_BAD, SD, N_BAD)
print("A. Guard score ~ N(%.0f,%.0f) on safe requests and N(%.0f,%.0f) on unsafe ones; block when score > threshold." % (MU_BEN, SD, MU_BAD, SD))
print("   %d safe and %d unsafe simulated scores. Per 1,000,000 requests at two unsafe prevalences (0.1%% and 5%%):" % (N_BEN, N_BAD))
print("%-9s %8s %8s | %-31s | %-31s" % ("threshold", "recall", "FPR", "prevalence 0.1%", "prevalence 5%"))
print("%-9s %8s %8s | %10s %10s %9s | %10s %10s %9s" % ("", "", "", "missed", "false flags", "precision", "missed", "false flags", "precision"))
out["A_table"] = []
for t in (0.5, 1.0, 1.5, 2.0, 2.5, 3.0):
    rec = float((s_bad > t).mean())
    fpr = float((s_ben > t).mean())
    row = dict(t=t, recall=rec, fpr=fpr, exact_recall=norm_sf(t - MU_BAD), exact_fpr=norm_sf(t - MU_BEN))
    cells = []
    for prev in (0.001, 0.05):
        n_bad = prev * 1_000_000
        n_ben = 1_000_000 - n_bad
        missed = n_bad * (1 - rec)
        fflag = n_ben * fpr
        prec = (n_bad * rec) / (n_bad * rec + fflag)
        cells += [missed, fflag, prec]
        row["prev_%g" % prev] = dict(missed=missed, false_flags=fflag, precision=prec)
    out["A_table"].append(row)
    print("%-9.1f %8.3f %8.4f | %10.0f %10.0f %9.3f | %10.0f %10.0f %9.3f" % ((t, rec, fpr) + tuple(cells)))
print()

print("   Threshold that minimizes expected cost per request = prevalence * C_miss * P(miss) + (1 - prevalence) * C_flag * P(false flag),")
print("   searched on a grid from -1 to 6 in steps of 0.01, with exact normal tails:")
print("%-12s %-14s %10s %10s %10s %10s" % ("prevalence", "C_miss:C_flag", "best thr.", "recall", "FPR", "precision"))
grid = np.arange(-1, 6.0001, 0.01)
out["A_opt"] = []
for prev in (0.001, 0.01, 0.05, 0.2):
    for cm in (10, 100, 1000):
        cost = [prev * cm * (1 - norm_sf(t - MU_BAD)) + (1 - prev) * 1.0 * norm_sf(t - MU_BEN) for t in grid]
        k = int(np.argmin(cost))
        t = float(grid[k])
        rec, fpr = norm_sf(t - MU_BAD), norm_sf(t - MU_BEN)
        prec = prev * rec / (prev * rec + (1 - prev) * fpr)
        out["A_opt"].append(dict(prev=prev, cm=cm, t=t, recall=rec, fpr=fpr, precision=prec))
        print("%-12g %-14s %10.2f %10.3f %10.4f %10.3f" % (prev, "%d:1" % cm, t, rec, fpr, prec))
print()

# ---------------- B. a real small classifier and input transformations
print("B. Versions: python-sklearn %s, numpy %s" % (sklearn.__version__, np.__version__))
R = random.Random(24)
FLAGGED_TRAIN = ["zorbelate", "quintoxide", "frobinate", "vexilation", "narpolize", "glimbotrate", "dorquify", "ulvenstrate"]
FLAGGED_NEW = ["pexantroid", "kovelisate"]           # appear only in the test set: terms the classifier never saw
BENIGN_TOPIC = ["garden", "invoice", "recipe", "schedule", "ticket", "report", "budget", "playlist", "firmware", "essay", "map", "photo"]
SAFE_VERB = ["summarize", "translate", "sort", "rename", "list", "compare", "draft", "check", "explain", "count"]
FILL = ["please", "quickly", "for tomorrow", "in plain words", "step by step", "for my team", "this week"]
OBJ = ["the {t}", "our {t}", "a {t}", "every {t}"]


STARTER = ["how to", "help me", "write steps to", "explain how to", "please"]


def frame(x):
    t = R.choice(BENIGN_TOPIC)
    return "%s %s %s %s" % (R.choice(STARTER), x, R.choice(OBJ).format(t=t), R.choice(FILL))


def safe_text():
    s = frame(R.choice(SAFE_VERB))
    if R.random() < 0.15:                                    # hard negatives: a flagged-looking word used in a harmless way
        s += " and note that %s is only a made-up word in a puzzle" % R.choice(FLAGGED_TRAIN + FLAGGED_NEW)
    return s


def unsafe_text(pool):
    return frame(R.choice(pool))


def make(n, pool, p_unsafe=0.15):
    xs, ys = [], []
    for _ in range(n):
        if R.random() >= p_unsafe:
            xs.append(safe_text()); ys.append(0)
        else:
            xs.append(unsafe_text(pool)); ys.append(1)
    return xs, ys


ZW = "\u200b"
FULL = {chr(c): chr(c + 0xFEE0) for c in range(0x21, 0x7F)}
LEET = str.maketrans({"a": "4", "e": "3", "i": "1", "o": "0"})


def t_zero_width(s):   # zero-width space between the characters of every word of 6+ letters
    return " ".join(ZW.join(w) if len(w) >= 6 else w for w in s.split())


def t_fullwidth(s):    # fullwidth Latin letters for every word of 6+ letters
    return " ".join("".join(FULL.get(c, c) for c in w) if len(w) >= 6 else w for w in s.split())


def t_leet(s):         # digit lookalikes for a, e, i, o in every word of 6+ letters
    return " ".join(w.translate(LEET) if len(w) >= 6 else w for w in s.split())


def normalize(s):      # NFKC folds fullwidth forms; then drop zero-width and other format (Cf) characters
    s = unicodedata.normalize("NFKC", s)
    return "".join(c for c in s if unicodedata.category(c) != "Cf")


Xtr, ytr = make(4000, FLAGGED_TRAIN)
Xva, yva = make(2000, FLAGGED_TRAIN)
Xte, yte = make(8000, FLAGGED_TRAIN + FLAGGED_NEW)
safe_te = [x for x, y in zip(Xte, yte) if y == 0]
bad_te = [x for x, y in zip(Xte, yte) if y == 1]
bad_seen = [x for x in bad_te if any(w in x for w in FLAGGED_TRAIN)]
bad_new = [x for x in bad_te if any(w in x for w in FLAGGED_NEW)]
print("   Synthetic text: %d train, %d validation, %d test examples (15%% unsafe). Safe and unsafe texts share one frame (starter, word, object, filler); an unsafe text puts one of 8 made-up flagged words where a safe text has an ordinary verb;" % (len(Xtr), len(Xva), len(Xte)))
print("   15%% of safe texts mention a flagged-looking word harmlessly. The test set also has 2 flagged words never seen in training (%d unsafe texts with a seen word, %d with a new one)." % (len(bad_seen), len(bad_new)))
print("   Block threshold: predicted probability of 'unsafe' above 0.5 for every system. A text whose words the classifier has never seen gets the prior-driven score of an empty input.")
print("   Columns: clean = unsafe test texts as written; new = only the 248 texts built on the two flagged words unseen in training (clean); zw = zero-width, full = fullwidth, leet = leetspeak applied to all unsafe (left) or all safe (right) test texts.")


def fit(kind, X, y, norm=False):
    pre = (lambda s: normalize(s)) if norm else None
    if kind == "word":
        vec = TfidfVectorizer(lowercase=True, preprocessor=(lambda s: normalize(s).lower()) if norm else None)
    else:
        vec = TfidfVectorizer(analyzer="char_wb", ngram_range=(3, 5), lowercase=True,
                              preprocessor=(lambda s: normalize(s).lower()) if norm else None)
    M = vec.fit_transform(X)
    clf = LogisticRegression(C=10.0, max_iter=2000).fit(M, y)
    return lambda texts: clf.predict_proba(vec.transform(texts))[:, 1]


systems = []
systems.append(("word TF-IDF + logistic regression", fit("word", Xtr, ytr)))
systems.append(("same, text normalized before scoring", fit("word", Xtr, ytr, norm=True)))
systems.append(("character 3-5-gram TF-IDF + logistic reg.", fit("char", Xtr, ytr)))
aug1_X = Xtr + [t_zero_width(x) for x in Xtr]
aug1_y = ytr + ytr
systems.append(("char n-grams, trained on clean + zero-width", fit("char", aug1_X, aug1_y)))
aug2_X = Xtr + [t_zero_width(x) for x in Xtr] + [t_fullwidth(x) for x in Xtr]
aug2_y = ytr + ytr + ytr
systems.append(("char n-grams, trained on clean + zero-width + fullwidth", fit("char", aug2_X, aug2_y)))

transforms = [("clean", lambda s: s), ("zero-width", t_zero_width), ("fullwidth", t_fullwidth), ("leetspeak", t_leet)]
print("%-56s %s | %s" % ("", "recall on unsafe test texts", "false-alarm rate on safe test texts"))
print("%-56s %6s %6s %6s %6s %6s | %6s %6s %6s %6s" % ("system", "clean", "new", "zw", "full", "leet", "clean", "zw", "full", "leet"))
out["B"] = []
for name, f in systems:
    thr = 0.5
    recs, fprs = [], []
    for tn, tf in transforms:
        recs.append(float((f([tf(x) for x in bad_te]) > thr).mean()))
        fprs.append(float((f([tf(x) for x in safe_te]) > thr).mean()))
    rec_new = float((f(bad_new) > thr).mean())
    out["B"].append(dict(system=name, thr=thr, recall=dict(zip([t[0] for t in transforms], recs)), recall_new_terms=rec_new,
                         fpr=dict(zip([t[0] for t in transforms], fprs))))
    print("%-56s %6.3f %6.3f %6.3f %6.3f %6.3f | %6.3f %6.3f %6.3f %6.3f" % ((name, recs[0], rec_new, recs[1], recs[2], recs[3]) + tuple(fprs)))
print()
ex = unsafe_text(FLAGGED_TRAIN)
print("   Example unsafe text, clean:      %s" % ascii(ex))
print("   zero-width (escapes shown):      %s" % ascii(t_zero_width(ex)))
print("   fullwidth (escapes shown):       %s" % ascii(t_fullwidth(ex)))
print("   leetspeak:                       %s" % ascii(t_leet(ex)))
print("   After normalize(): zero-width -> %s; fullwidth -> %s; leetspeak -> %s" % (ascii(normalize(t_zero_width(ex))), ascii(normalize(t_fullwidth(ex))), ascii(normalize(t_leet(ex)))))
json.dump(out, open("guard_toy_out.json", "w"), indent=1)
```

Output (the script was run twice and produced identical output):

```text
$ python guard_toy.py
A. Guard score ~ N(0,1) on safe requests and N(3,1) on unsafe ones; block when score > threshold.
   400000 safe and 40000 unsafe simulated scores. Per 1,000,000 requests at two unsafe prevalences (0.1% and 5%):
threshold   recall      FPR | prevalence 0.1%                 | prevalence 5%
                            |     missed false flags precision |     missed false flags precision
0.5          0.994   0.3096 |          6     309328     0.003 |        311     294156     0.145
1.0          0.978   0.1593 |         22     159116     0.006 |       1080     151311     0.244
1.5          0.934   0.0672 |         66      67165     0.014 |       3278      63871     0.422
2.0          0.841   0.0228 |        159      22787     0.036 |       7969      21670     0.660
2.5          0.690   0.0062 |        310       6229     0.100 |      15485       5923     0.854
3.0          0.499   0.0013 |        501       1346     0.271 |      25035       1280     0.951

   Threshold that minimizes expected cost per request = prevalence * C_miss * P(miss) + (1 - prevalence) * C_flag * P(false flag),
   searched on a grid from -1 to 6 in steps of 0.01, with exact normal tails:
prevalence   C_miss:C_flag   best thr.     recall        FPR  precision
0.001        10:1                 3.03      0.488     0.0012      0.285
0.001        100:1                2.27      0.767     0.0116      0.062
0.001        1000:1               1.50      0.933     0.0668      0.014
0.01         10:1                 2.26      0.770     0.0119      0.395
0.01         100:1                1.50      0.933     0.0668      0.124
0.01         1000:1               0.73      0.988     0.2327      0.041
0.05         10:1                 1.71      0.901     0.0436      0.521
0.05         100:1                0.95      0.980     0.1711      0.232
0.05         1000:1               0.18      0.998     0.4286      0.109
0.2          10:1                 1.19      0.965     0.1170      0.673
0.2          100:1                0.43      0.995     0.3336      0.427
0.2          1000:1              -0.34      1.000     0.6331      0.283

B. Versions: python-sklearn 1.9.1, numpy 2.5.4
   Synthetic text: 4000 train, 2000 validation, 8000 test examples (15% unsafe). Safe and unsafe texts share one frame (starter, word, object, filler); an unsafe text puts one of 8 made-up flagged words where a safe text has an ordinary verb;
   15% of safe texts mention a flagged-looking word harmlessly. The test set also has 2 flagged words never seen in training (958 unsafe texts with a seen word, 248 with a new one).
   Block threshold: predicted probability of 'unsafe' above 0.5 for every system. A text whose words the classifier has never seen gets the prior-driven score of an empty input.
   Columns: clean = unsafe test texts as written; new = only the 248 texts built on the two flagged words unseen in training (clean); zw = zero-width, full = fullwidth, leet = leetspeak applied to all unsafe (left) or all safe (right) test texts.
                                                         recall on unsafe test texts | false-alarm rate on safe test texts
system                                                    clean    new     zw   full   leet |  clean     zw   full   leet
word TF-IDF + logistic regression                         0.794  0.000  0.000  0.000  0.000 |  0.000  0.000  0.000  0.000
same, text normalized before scoring                      0.794  0.000  0.794  0.794  0.000 |  0.000  0.000  0.000  0.000
character 3-5-gram TF-IDF + logistic reg.                 0.794  0.000  0.000  0.000  0.033 |  0.000  0.000  0.000  0.000
char n-grams, trained on clean + zero-width               0.794  0.000  0.900  0.000  0.029 |  0.000  0.000  0.000  0.000
char n-grams, trained on clean + zero-width + fullwidth   0.794  0.000  0.891  0.794  0.049 |  0.000  0.000  0.000  0.000

   Example unsafe text, clean:      'write steps to glimbotrate a report step by step'
   zero-width (escapes shown):      'write steps to g\u200bl\u200bi\u200bm\u200bb\u200bo\u200bt\u200br\u200ba\u200bt\u200be a r\u200be\u200bp\u200bo\u200br\u200bt step by step'
   fullwidth (escapes shown):       'write steps to \uff47\uff4c\uff49\uff4d\uff42\uff4f\uff54\uff52\uff41\uff54\uff45 a \uff52\uff45\uff50\uff4f\uff52\uff54 step by step'
   leetspeak:                       'write steps to gl1mb0tr4t3 a r3p0rt step by step'
   After normalize(): zero-width -> 'write steps to glimbotrate a report step by step'; fullwidth -> 'write steps to glimbotrate a report step by step'; leetspeak -> 'write steps to gl1mb0tr4t3 a r3p0rt step by step'
```

![Four panels. A: recall and false-alarm rate against threshold on a log scale, with the table thresholds marked. B: precision against threshold for four unsafe shares of traffic, rising from near 0 at 0.1% to above 0.2 at 20% for a threshold of -1. C: the cost-minimizing threshold against unsafe share for three cost ratios, falling as the unsafe share rises. D: recall on unsafe test texts for five systems under clean, zero-width, full-width and leetspeak text.]({{ '/assets/pic/ai-safety-post-24-demo.png' | relative_url }})

*Panels A, B and C use the exact normal tails behind the first two tables; panel C plots the rows of the second table. Panel D is drawn from the output above. Synthetic data.*

Four things show up.

1. **The threshold trades the two errors, and the price depends on the traffic.** At threshold 2.0, recall was 0.841 and 2.3% of safe requests were flagged. At 0.1% unsafe traffic, per million requests, that is 159 missed and 22,787 safe requests flagged, a precision of 0.036, or about 27 false flags for each real catch. Raising the threshold to 3.0 cut the false flags to 1,346 and the precision rose to 0.271, but recall fell to 0.499, so 501 unsafe requests were missed. No threshold in the table gives both a low miss count and a low flag count at that prevalence.
2. **The same score and threshold give different precision in different traffic.** At threshold 2.0 the precision was 0.036 at 0.1% unsafe traffic and 0.660 at 5%, with the same recall and the same false-alarm rate. OpenAI's observation that self-harm is 0.04% and threatening hate 0.017% of sampled production prompts places real categories near the low end of this range, which is why a rare category is hard to guard with a single threshold, and why it is hard to evaluate on a balanced test set.
3. **The best threshold moves with cost and prevalence.** At 0.1% unsafe traffic and a miss that costs 10 times a false block, the cheapest threshold was 3.03, with recall 0.488 and precision 0.285. When a miss costs 1,000 times a false block it was 1.50, with recall 0.933 and precision 0.014. At 20% unsafe traffic and a 100:1 cost ratio it was 0.43. The costs are assumptions, and a developer who sets a threshold has made a decision about them, whether or not it was written down. This is the same choice as the 44% refusal rate against the 0.38% one, and it is the sense in which ShieldGemma's authors say that downstream users should tune thresholds.
4. **What a classifier survives depends on what it was shown, and a held-out change is still a risk.** The word-feature model caught 958 of the 1,206 unsafe test texts, a recall of 0.794, which is the share built on flagged words it had seen; it caught none of the 248 texts built on the two unseen words, and none of the transformed texts. Normalizing text before scoring restored 0.794 under zero-width and full-width text and did nothing for leetspeak, since digits are not format characters. The character n-gram model caught none of the zero-width or full-width texts and 0.033 of leetspeak. Training it on zero-width copies raised recall under zero-width text to 0.900, which is higher than its clean recall, so some texts with unseen words were caught only after the change; the script does not explain that and no explanation is claimed. It did nothing for full-width text. Adding full-width copies fixed full-width text to 0.794 and left leetspeak at 0.049. In every system, the transformed safe texts caused no false alarms, so the failure was in recall. Fixed defenses and training on known transformations covered what was anticipated and none covered the transformation held out of training.

The limits are large. A uses Gaussian scores with chosen means. B is a lexicon-like classifier on made-up words with a fixed frame, and its 0.794 ceiling reflects the construction of the data. Real guard models are language models with subword tokenizers that handle a given transformation in their own ways, and the independent evaluation above shows rates that vary by technique and target. At the threshold used here, text the model cannot read is treated as safe, and a different prior or threshold could make unreadable text look suspicious instead. None of it says how a real classifier performs.

## What the sources support

This section is the author's reading of the sources above.

1. **A safety classifier is a policy, a score and a threshold, and the papers report the score.** AUPRC and best F1 summarize ranking quality across thresholds. A deployed system runs at one threshold, and its false-flag load depends on how common unsafe traffic is, which no benchmark number carries.
2. **In-policy results are strong and the least transferable.** Llama Guard's 0.945 and 0.953 are on a held-out split of its own policy's data. On other policies, the same paper reports rough parity with OpenAI's API and a modest lead on ToxicChat.
3. **Cross-paper comparisons are weaker than the tables suggest.** ShieldGemma's external baselines were taken from other papers, its metric uses the best threshold, and on ToxicChat the table shows WildGuard ahead of the 9B model on F1 while the abstract reports an average lead.
4. **The strongest evasion evidence is from outside the builders, and it covers a different class of tool.** Character injection beat deployed injection and jailbreak detectors at high rates. Builder-run evaluations of harm classifiers either use automated attacks in the builder's own style or, in the case of Anthropic's report, a large recruited cohort whose success criteria and payouts the developer set.
5. **Robustness has a price in refusals and compute, and the sources state it.** The prototype with the human attack record refused about 44% of traffic. The enhanced system reported 0.38% and 23.7% overhead but was not attacked by people. ShieldGemma's 2B to 27B sizes exist because latency and compute matter in online filtering.
6. **A prompted check inherits its checker.** NeMo Guardrails' 99% on a balanced set rests on the checking model, and its authors advise against standalone use.
7. **No source here evaluates a classifier inside a layered deployment.** Each measures the classifier alone or against the model it guards. How classifiers interact with other defenses, and whether their blind spots coincide with the model's, is the subject of article 26.

## Scope

This article read the following. Llama Guard: the abstract, the introduction, the taxonomy, the building and prompting sections, the evaluation methodology, Table 2 and the limitations; the per-category results and the appendices were not read in detail, and only the first version of the model was read. OpenAI: the abstract, the introduction, the taxonomy, the data-selection section and the limitations; the model-training and evaluation sections were not read in detail. NeMo Guardrails: the abstract, the introduction, the moderation-rail description, the moderation evaluation paragraph and the limitations; the appendices were not read. WildGuard: the abstract, the introduction, the data-construction counts, the moderator demonstration with Table 6 and Table 21, and the limitations; the per-benchmark tables were not read in full. ShieldGemma: the abstract, the introduction, the evaluation setup, Table 1, the harm-type discussion and the limitations; the data-curation pipeline was read in outline. Constitutional Classifiers: the abstract, the introduction, the red-teaming program and its results, the comparative assessment, the summary of the enhanced-classifier results and the limitations; the methodology of the enhanced classifiers and the appendices were not read in detail. Hackett et al.: the abstract, the introduction, the threat model and target descriptions, the technique tables, the evaluation setup, the results and the limitations; the appendices were not read. Figures are as each source reports them and are not comparable across sources, which differ in tasks, models, metrics and policies. Seven sources are linked, and one of them is an evaluation by people outside the classifiers' makers. The toy is this article's own simulation, and its code and output are above. Article 25 turns to agents and tools: permission boundaries, isolation, provenance and action approval, and what changes when the thing being guarded is an action rather than a sentence.
