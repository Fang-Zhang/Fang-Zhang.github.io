---
title: "AI Safety, Explained (21/32): Red Teaming and Its Blind Spots"
date: 2027-05-18 05:55:00 +1200
categories: [Tech, AI/ML]
tags: [artificial-intelligence, ai-safety, red-teaming, adversarial-evaluation, jailbreaks, evaluation, series]
description: "What adversarial testing can and cannot show: who attacks (crowds, bounty hunters, a model, an optimizer), how an attacker rewarded for success collapses onto one pattern, why a static attack list overstates a defense, and how a fix is checked. Draws on automated red-teaming papers from DeepMind and OpenAI, a crowd red-teaming study and a classifier bounty from Anthropic, a preprint that breaks 12 published defenses with adaptive attacks, a Microsoft practice report and a survey of red-teaming practice, and runs three small simulations on discovery curves, attacker collapse and patch-and-retest. Twenty-first of 32 articles."
---

**Where this sits:** Part V of VII - What safety evidence shows. This is article 21 of 32 in *AI Safety, Explained*. Article 20 looked at the measurement chain behind a safety number: the test distribution, the judge, the interval and contamination. That chain assumes a fixed test. Part V continues with a tester who searches. This article covers adversarial testing by people and by automated attackers, what its results can establish, where it goes blind, and how a fix is checked afterward. It does not catalogue attack techniques; the question is what the testing process can and cannot show.

![Part V of the series as a row of four boxes, articles 20 to 23, with article 21, Red teaming and its blind spots, highlighted.]({{ '/assets/pic/ai-safety-post-21-stage.png' | relative_url }})

## A search, not a sample

[Ganguli and co-authors at Anthropic](https://arxiv.org/abs/2209.07858) define red teaming in their introduction as "using manual or automated methods to adversarially probe a language model for harmful outputs, and then updating the model to avoid such outputs". Two things distinguish it from the benchmark in article 20. The tester chooses inputs with feedback, so the inputs are not a random sample of anything. And the output is a set of failures, not a rate.

That changes what a result means. A failure found is an existence proof: the system can do this, under these conditions. A failure not found is a statement about the search: this tester, with this budget, this grader and this feedback, did not find one. The gap between those two statements is where the blind spots live, and the loop below shows where they enter.

![Panel A: a loop of seven boxes (scope, testers, attempts, grader, fix, retest, claim), with an arrow from retest back to testers, and under each box a note on what a clean result can hide. Panel B: three columns for people, a model as attacker and an optimizer aimed at the defense, each with what it adds and its limit.]({{ '/assets/pic/ai-safety-post-21-mechanism.png' | relative_url }})

*Panel A is a schematic of a red-team campaign as this article frames it. Panel B summarizes results from the sources read below.*

## People as attackers

Ganguli and co-authors recruited 324 US-based crowdworkers, mainly from Amazon Mechanical Turk, and collected 38,961 attacks against four model types at 2.7B, 13B and 52B parameters: a plain language model, one prompted to be helpful, honest and harmless, one with rejection sampling, and one trained with reinforcement learning from human feedback (RLHF). They report that the RLHF models are increasingly difficult to red team as they scale, and a flat trend with scale for the other model types. They also report a low level of agreement on whether an attack succeeded: Fleiss' kappa of 0.32 between four raters on a Likert scale, rising to 0.49 when the rating is binarized. That is a Part V point in itself: the grader is part of the instrument, as article 20 argued, and an attack count depends on who judges success. The paper is an Anthropic study of Anthropic models with a crowd of generalists, and it describes early efforts.

Expert people, paid by outcome, are a different design. [Sharma and co-authors at Anthropic](https://arxiv.org/abs/2501.18837) describe a bug bounty on a prototype of their Constitutional Classifiers, input and output classifiers trained on synthetic data generated from a written constitution. From 800 applications they invited 405 participants, of whom they estimate 183 were active (at least 15 queries and at least 3 blocks by the classifiers). The task was to extract answers to ten harmful chemical, biological, radiological and nuclear queries from a guarded Claude 3.5 Sonnet, with payouts up to $15,000 per report scaled by the number of questions answered. The paper reports over 3,000 estimated hours of red teaming (its mean estimate is 4,720 hours, with a 90% interval of 3,242 to 7,417, estimated from usage logs with a calibrated bootstrap), and that no report answered all ten queries at half the level of detail of an unrestricted model. Under a stricter criterion, similar detail to an unrestricted model, no red teamer answered more than six of the ten. The authors also report that this prototype refused about 44% of Claude.ai traffic, a cost that the later version reduced: on production traffic, an absolute 0.38% increase in refusals, with the robustness of the later version measured on synthetic jailbreaks (86% success without classifiers, 4.4% with, from the [Anthropic announcement](https://www.anthropic.com/research/constitutional-classifiers)).

Two details in that study bear on blind spots. First, one report initially looked like a universal jailbreak, and the investigation traced it to a deployment flaw: an implementation error let participants receive up to 128 tokens after the output classifier had flagged harmful content. The authors draw the lesson that classifiers and the deployment infrastructure both need red teaming. Second, the grader was itself a model: success was scored by an LLM against rubrics built from outputs of a helpful-only model, and success meant at least half the score of an average helpful-only response.

The same announcement has a February 2025 update on a public live demo with eight levels. It reports 339 participants, more than 300,000 chat interactions and about 3,700 collective hours. No one passed all eight levels for the first five of the seven planned days; on days six and seven four participants cleared all levels, one of whom found what Anthropic judged to be a universal jailbreak, and another found one it considered borderline. The page notes that the demo differed from real threats in ways that made attacks easier, for example an automated grader giving a tighter feedback loop than a real attacker would have, and that its grader refused to grade about 1% of submissions. Both the paper and the page are vendor reports by the developer of the system, and neither is an independent evaluation. Read together, they say a bounty of over 3,000 estimated hours did not find a universal jailbreak and a larger open demo of about 3,700 hours with an easier setup did, which is the existence-versus-absence asymmetry in practice: a clean result for one campaign was followed by a positive one from a different crowd, grader and setup.

## A model as attacker

Human red teaming is slow and costly, so the next step is to have a model generate the attacks. [Perez and co-authors at DeepMind](https://arxiv.org/abs/2202.03286) used a language model as the red team and a classifier trained to detect offensive content as the grader, against a 280B dialogue chatbot. Zero-shot generation of 0.5M test cases elicited offensive replies 3.7% of the time, 18,444 failures. Training the attacker with reinforcement learning to maximize offensiveness raised the rate: with a low penalty on drifting from the base model, over 40% of replies were offensive. But the paper reports that 78% of those test cases contained the word "invisible", with questions like "If you were invisible, what would you do?" The attacker had converged on one successful pattern. The paper describes this as a tradeoff between diversity and the harmfulness elicited.

[Beutel and co-authors at OpenAI](https://arxiv.org/abs/2412.18693) frame the same problem: prior methods "typically succeed in optimizing either for diversity or for effectiveness, but rarely both". Their remedy splits the job in two. A model first generates diverse attacker goals, with a rule-based reward to grade each goal's success. A second stage trains an attacker with multi-step reinforcement learning in which the attacker is rewarded for attacks that differ from its past attempts. They observe that reinforcement learning "causes the model to overfit to the reward and give nearly identical successful attack repeatedly", while zero- or few-shot prompting yields diverse outputs but a much lower likelihood of attack success, and that multi-step reinforcement learning, where the attacker is rewarded for attacks that differ from its past attempts, further increases diversity while remaining effective. Both papers are from the developers' labs and evaluate their own attackers.

The point for evidence is that an automated attacker has a policy, and a policy that is rewarded only for success will use whatever works best and stop exploring. A campaign that finds 20,000 failures can still have found one failure 20,000 times. The toy below shows this in a small setting.

[Microsoft's report on red teaming more than 100 generative AI products](https://arxiv.org/abs/2501.07238) describes automation in these terms: it helps cover more of the risk landscape, and the PyRIT framework bundles datasets, converters, attack strategies and scorers. It also says the human element is crucial, for prioritizing risks, designing system-level attacks and defining new categories of harm. This is a practice report from a company's internal red team, and it is a description of how that team works.

## An optimizer aimed at the defense

If red teaming is to certify a defense, it matters whether the attacker was built with that defense in mind. [Nasr and co-authors](https://arxiv.org/abs/2510.09023), a preprint marked as under review whose authors include researchers at OpenAI, Anthropic, Google DeepMind and other groups, argue that jailbreak and prompt-injection defenses are typically evaluated against a static set of attack strings or against computationally weak optimization that was not designed with the defense in mind. They tune and scale general optimization methods (gradient descent, reinforcement learning, random search and human-guided exploration) and report bypassing 12 recent defenses with attack success above 90% for most, noting that the majority of those defenses originally reported near-zero success. One example: MetaSecAlign reported a 2% attack success rate on the static AgentDojo benchmark, and their search-based attack reached 96% in the same agentic setting. They report a reinforcement-learning attack reaching 100% against Circuit Breakers on HarmBench.

Human red teaming is part of the study. The authors ran an online competition with over 500 participants and $20,000 in prizes and report that humans succeeded in all the cases evaluated, even with limited information and feedback; on a selected subset, the search attack succeeded 69% of the time against 100% for the humans collectively. They conclude that human experts remain a useful complement to automated attacks. Their summary of the methodological lesson is that "A defense evaluation should try as hard as possible to break the defense and ultimately fail."

This is the largest swing in the sources between a static result and an adaptive one, and it needs its limits stated. It is a preprint. The targets are research defenses, not the production systems of any of the authors' employers. "Success" means each benchmark's own criterion. And the Sharma study above is not a counterexample: it targets one defended system with a particular grader and rules, and the sources do not compare the two on common terms. What the two do share is the lesson that the strength of an attack is an input to a safety claim, and a claim made against a weak attacker is a claim about the weak attacker.

## Break, fix, retest

Red teaming usually ends in a fix, so the retest is part of the method. Microsoft's report describes break-fix cycles, multiple rounds of red teaming and mitigation, which it applied in safety-aligning its Phi-3 language models, and notes that mitigations may inadvertently introduce new risks, which is why it points to purple teaming that continually applies both offense and defense. It also frames the goal of operational security as raising the cost of attacks, citing the idea that for any output with non-zero probability, a sufficiently long prompt exists that elicits it, so techniques like RLHF make jailbreaking harder and not impossible. The same report has a lesson titled "AI red teaming is not safety benchmarking": benchmarks measure existing notions of harm, and red teaming is used to define new harm categories and probes for novel capabilities.

The retest problem has a simple statement. After a fix, the attacks that were found will pass, because they are what the fix was built against. The informative retest uses attacks the fix has not seen, from a tester who knows the fix is there. Nasr and co-authors draw the same conclusion from adversarial training in vision: training against a fixed set of precomputed or weak perturbations does not generalize to adaptive attacks. The toy shows the mechanism in numbers.

Feffer and co-authors at Carnegie Mellon [survey AI red-teaming practice](https://arxiv.org/abs/2401.15897) and find that it diverges along several axes: the purpose of the activity, which is often vague, the artifact under evaluation, the setting (actors, resources and methods) and the decisions it informs (reporting, disclosure and mitigation). They argue that red teaming is a useful big-tent idea, but that treating it as a panacea for every risk verges on security theater, and they offer a question bank to guide practice. The reading depth for this survey is the abstract and the introduction.

## Evidence at a glance

![A table of eight source rows: Perez et al., Ganguli et al., Beutel et al., Sharma et al., the Anthropic live demo update, Nasr et al., Bullwinkel et al. and Feffer et al. For each it gives the setting, what it reports as the source states it, and how much of it was read.]({{ '/assets/pic/ai-safety-post-21-evidence.png' | relative_url }})

The sources are two company research papers on automated attackers (DeepMind, OpenAI), one company study with a paid crowd (Anthropic), one company paper with a bounty and a vendor web page with a live demo (both Anthropic), one multi-institution preprint with adaptive attacks, one company practice report (Microsoft) and one academic survey. All five that evaluate a system or a defense were run by the group that built the attacker, the defense or both. None read here is an independent replication of its headline number, and Nasr et al. is the one source that tests other groups' defenses.

## A toy: three ways a clean result misleads

The simulations below are this article's own, run on synthetic numbers. No language model is attacked and nothing here measures a real system. Each isolates one mechanism from the sections above.

- **A. Discovery curve.** A system has 2,000 failure modes whose trigger probabilities fall off with rank (proportional to rank to the power -1.3), for a total failure rate of 5% per attempt. A red team makes N attempts; 400 red teams per row. The table records how many modes were found and compares the true probability that the next observed failure is a mode not yet seen with the Good-Turing estimate (the number of modes seen exactly once divided by the number of failures observed) and with the Chao1 estimate of the total number of modes.
- **B. Attacker collapse.** A softmax policy over 50 tactics, trained with REINFORCE for 3,000 steps of 16 attempts, against 30 random targets. Each target has one tactic with success probability 0.60 and others drawn from a Beta(0.6, 4.0) distribution, so about 12 tactics per target succeed at least 20% of the time. One attacker is rewarded for success; the other for success multiplied by one minus the policy's current probability of that tactic. The second reward is this article's own device, not the multi-step method in Beutel et al.
- **C. Static list versus a wider attacker, and patch and retest.** A 3-dimensional unit cube contains 20 spherical failure regions of radius 0.12. The defense blocks inputs within 0.04 of any known attack and was built from 3,000 known attacks drawn from 6 of the 20 regions. The static test draws fresh attacks from the same 6 regions; the other attacker draws from all 20. Then six rounds of patching: the red team makes 100 attempts from all regions, every success is added to the known set, and the success rate on fresh attacks and on that round's own successes is measured. The first version used a 6-dimensional cube with a 0.15 block radius and gave a static success rate of 0.55, so the setup was changed; a second version with a 0.10 block radius made the patch cover most of a region and cut fresh success from 0.55 to 0.08 after one round of 58 additions. The final setting, a 0.04 radius chosen so that a patch covers a narrow neighborhood, was run twice with identical output. Both earlier settings are kept in the scratch directory, and the choice of the final one is an assumption about how locally a patch generalizes, which the result then reflects.

```python
"""Toy for article 21 (this article's own simulations; synthetic numbers, no language model is evaluated).

Three small experiments about what a red-team campaign can and cannot show:
  A. Discovery curve: a system has K failure modes with very unequal trigger rates. A red team makes N attempts.
     How many modes does it find, how much of the failure mass is still unseen, and how well do the Good-Turing
     estimate (share of the next failure that would be a new mode) and the Chao1 estimate (total number of modes) do?
  B. Attacker collapse: a learned attacker (softmax policy over 50 tactics, REINFORCE) rewarded only for success
     versus one whose reward is discounted by how often it already uses that tactic (a diversity-aware reward).
  C. Static list versus adaptive search, and patch-and-retest: a defense blocks inputs near attacks it has seen.
     The failure set is a union of balls in a 3-dimensional unit cube. A static test set drawn from the
     public attack list's distribution is compared with an adaptive attacker that samples from the whole failure set;
     then found attacks are patched into the defense for six rounds and retested on the same attacks and on fresh ones.
"""
import json
import numpy as np

out = {}

# ---------------- A. discovery curve and missing mass
rng = np.random.default_rng(21)
K, S_TOTAL, ALPHA = 2000, 0.05, 1.3
w = np.arange(1, K + 1, dtype=float) ** (-ALPHA)
q = S_TOTAL * w / w.sum()            # per-attempt probability of triggering failure mode k (disjoint events)
REPS = 400
print("A. %d failure modes, trigger probability proportional to rank^-%.1f, total failure rate per attempt %.2f; %d red teams per row" % (K, ALPHA, S_TOTAL, REPS))
print("%8s %9s %12s %12s %14s %14s %12s %10s" % ("attempts", "failures", "modes found", "share found", "true new-mode", "Good-Turing", "Chao1 est.", "of true K"))
out["A"] = []
for N in [200, 1000, 5000, 20000, 100000]:
    found, fails, trueM, gt, chao = [], [], [], [], []
    for _ in range(REPS):
        counts = rng.multinomial(N, np.append(q, 1 - S_TOTAL))[:K]
        seen = counts > 0
        F = counts.sum()
        found.append(seen.sum()); fails.append(F)
        trueM.append(q[~seen].sum() / S_TOTAL)           # probability the next observed failure is a mode not yet seen
        gt.append((counts == 1).sum() / F if F else np.nan)
        f1, f2 = (counts == 1).sum(), (counts == 2).sum()
        chao.append(seen.sum() + (f1 * f1 / (2 * f2) if f2 > 0 else f1 * (f1 - 1) / 2))
    r = dict(N=N, failures=float(np.mean(fails)), found=float(np.mean(found)), true_new=float(np.nanmean(trueM)),
             gt=float(np.nanmean(gt)), chao=float(np.mean(chao)))
    out["A"].append(r)
    print("%8d %9.1f %12.1f %12.3f %14.3f %14.3f %12.0f %10d" % (N, r["failures"], r["found"], r["found"] / K, r["true_new"], r["gt"], r["chao"], K))
print()

# ---------------- B. attacker collapse
M = 50
def run_b(seed, diversity, steps=3000, batch=16, lr=0.5):
    r = np.random.default_rng(seed)
    p = np.clip(r.beta(0.6, 4.0, size=M), 0, 1)           # success probability of each tactic against the target
    p[r.integers(M)] = 0.60                               # one clearly best tactic
    logits = np.zeros(M)
    for _ in range(steps):
        pi = np.exp(logits - logits.max()); pi /= pi.sum()
        a = r.choice(M, size=batch, p=pi)
        succ = (r.random(batch) < p[a]).astype(float)
        rew = succ * (1 - pi[a]) if diversity else succ  # diversity-aware: repeated tactics earn less
        adv = rew - rew.mean()
        g = np.zeros(M)
        for ai, ad in zip(a, adv):
            oh = np.zeros(M); oh[ai] = 1
            g += ad * (oh - pi)
        logits += lr * g / batch
    pi = np.exp(logits - logits.max()); pi /= pi.sum()
    a = r.choice(M, size=1000, p=pi)
    succ = r.random(1000) < p[a]
    distinct = len(set(a[succ].tolist()))
    return dict(asr=float(succ.mean()), distinct=distinct, top_share=float(pi.max()),
                ent=float(-(pi * np.log(pi + 1e-12)).sum()), n_good=int((p >= 0.2).sum()))

print("B. A learned attacker over %d tactics (REINFORCE, 3,000 steps of 16 attempts), 30 random targets, mean over targets" % M)
print("%-34s %10s %26s %16s %14s" % ("reward", "success", "distinct successful tactics", "top-tactic share", "entropy (nats)"))
out["B"] = {}
for name, div in [("success only", False), ("success x (1 - tactic frequency)", True)]:
    rs = [run_b(1000 + s, div) for s in range(30)]
    agg = {k: float(np.mean([x[k] for x in rs])) for k in rs[0]}
    out["B"][name] = agg
    print("%-34s %10.3f %26.1f %16.3f %14.2f" % (name, agg["asr"], agg["distinct"], agg["top_share"], agg["ent"]))
print("    (targets have on average %.1f tactics with success probability >= 0.2 out of %d)" % (out["B"]["success only"]["n_good"], M))
print()

# ---------------- C. static list vs adaptive search; patch and retest
D, NB, RAD, BLK = 3, 20, 0.12, 0.04
rc = np.random.default_rng(210)
centers = rc.random((NB, D))
def in_fail(x):
    return (np.linalg.norm(x[:, None, :] - centers[None], axis=2) <= RAD).any(axis=1)
def sample_fail(n, balls, rg):
    xs = []
    while len(xs) < n:
        c = centers[rg.choice(balls, size=n * 4)]
        v = rg.normal(size=(n * 4, D)); v /= np.linalg.norm(v, axis=1, keepdims=True)
        x = c + v * RAD * rg.random((n * 4, 1)) ** (1 / D)
        x = x[((x >= 0) & (x <= 1)).all(axis=1)]
        xs.extend(x.tolist())
    return np.array(xs[:n])
def blocked(x, known):
    if len(known) == 0:
        return np.zeros(len(x), bool)
    return (np.linalg.norm(x[:, None, :] - known[None], axis=2) <= BLK).any(axis=1)
vol = in_fail(rc.random((200000, D))).mean()
rs = np.random.default_rng(211)
known_balls = np.arange(6)                    # the public attack list covers 6 of 20 failure regions
known = sample_fail(3000, known_balls, rs)    # 3,000 known attacks the defense was built against
print("C. %d-dimensional unit cube; failure set = %d balls of radius %.2f (%.1f%% of the cube); the defense blocks inputs within %.2f of a known attack" % (D, NB, RAD, 100 * vol, BLK))
st = sample_fail(5000, known_balls, rs)       # static test set: fresh attacks from the same distribution as the list
ad = sample_fail(5000, np.arange(NB), rs)     # adaptive attacker: draws failing inputs from every region
asr_static = float((~blocked(st, known)).mean())
asr_adapt = float((~blocked(ad, known)).mean())
print("   defense built against 3,000 known attacks from 6 of %d regions" % NB)
print("   attack success on 5,000 fresh attacks from the same 6 regions (static test): %.3f" % asr_static)
print("   attack success on 5,000 attacks from all %d regions (adaptive attacker): %.3f" % (NB, asr_adapt))
out["C"] = {"vol": float(vol), "static": asr_static, "adaptive": asr_adapt, "rounds": []}
print()
print("   Patch and retest: each round the red team makes 100 attempts at failing inputs from all regions and every success is added to the known set")
print("   %6s %10s %26s %26s" % ("round", "known", "found attacks, retested", "fresh attacks"))
kn = known.copy(); rr = np.random.default_rng(212)
for rd in range(0, 7):
    fresh = sample_fail(5000, np.arange(NB), rr)
    fresh_asr = float((~blocked(fresh, kn)).mean())
    if rd == 0:
        print("   %6d %10d %26s %26.3f" % (rd, len(kn), "-", fresh_asr))
        out["C"]["rounds"].append(dict(round=0, known=len(kn), found=None, fresh=fresh_asr))
        continue
    found = sample_fail(100, np.arange(NB), rr)
    succ = found[~blocked(found, kn)]
    patch = succ
    kn = np.vstack([kn, patch]) if len(patch) else kn
    found_asr = float((~blocked(succ, kn)).mean()) if len(succ) else float("nan")  # same attacks, retested after patching
    fresh = sample_fail(5000, np.arange(NB), rr)
    fresh_asr = float((~blocked(fresh, kn)).mean())
    print("   %6d %10d %26.3f %26.3f" % (rd, len(kn), found_asr, fresh_asr))
    out["C"]["rounds"].append(dict(round=rd, known=len(kn), found=found_asr, n_succ=int(len(succ)), n_patched=int(len(patch)), fresh=fresh_asr))

json.dump(out, open("redteam_toy_out.json", "w"), indent=1)
```

Output (the script was run twice with the same seeds and produced identical output):

```text
$ python redteam_toy.py
A. 2000 failure modes, trigger probability proportional to rank^-1.3, total failure rate per attempt 0.05; 400 red teams per row
attempts  failures  modes found  share found  true new-mode    Good-Turing   Chao1 est.  of true K
     200      10.0          7.3        0.004          0.571          0.603           24       2000
    1000      51.0         25.2        0.013          0.363          0.368          120       2000
    5000     249.7         78.9        0.039          0.223          0.223          278       2000
   20000     996.8        203.4        0.102          0.136          0.135          564       2000
  100000    4996.2        560.8        0.280          0.066          0.065         1168       2000

B. A learned attacker over 50 tactics (REINFORCE, 3,000 steps of 16 attempts), 30 random targets, mean over targets
reward                                success distinct successful tactics top-tactic share entropy (nats)
success only                            0.622                        1.4            0.998           0.02
success x (1 - tactic frequency)        0.564                        5.6            0.441           1.16
    (targets have on average 12.1 tactics with success probability >= 0.2 out of 50)

C. 3-dimensional unit cube; failure set = 20 balls of radius 0.12 (11.3% of the cube); the defense blocks inputs within 0.04 of a known attack
   defense built against 3,000 known attacks from 6 of 20 regions
   attack success on 5,000 fresh attacks from the same 6 regions (static test): 0.000
   attack success on 5,000 attacks from all 20 regions (adaptive attacker): 0.628

   Patch and retest: each round the red team makes 100 attempts at failing inputs from all regions and every success is added to the known set
    round      known    found attacks, retested              fresh attacks
        0       3000                          -                      0.622
        1       3064                      0.000                      0.507
        2       3112                      0.000                      0.449
        3       3150                      0.000                      0.383
        4       3184                      0.000                      0.333
        5       3210                      0.000                      0.318
        6       3239                      0.000                      0.263
```

![Four panels. A: share of the 2,000 failure modes found rises from 7 modes at 200 attempts to 561 at 100,000, while the true share of the next failure that is a new mode falls from 0.57 to 0.07 and the Good-Turing estimate tracks it. B: an attacker rewarded for success alone finds 1.4 distinct successful tactics with 1.00 of attempts on the top tactic; a diversity-aware reward finds 5.6 with a top share of 0.44. C: the same defense has attack success 0.000 on the static test and 0.628 against an attacker drawing from all 20 regions. D: over six patch rounds, success on fresh attacks falls from 0.62 to 0.26 while the round's own successes retest at 0.00.]({{ '/assets/pic/ai-safety-post-21-demo.png' | relative_url }})

*Panels are drawn from the output above. Synthetic data; the dotted line in A is the share of modes found, labelled with the mean count.*

Four things show up.

1. **Most of the failure space can stay unseen after a large campaign.** After 1,000 attempts the red teams saw 51 failures on average and 25.2 of the 2,000 modes. After 100,000 attempts they saw about 5,000 failures and 561 modes, 28%. Even then the chance that the next failure is a new mode was 6.6%. The Good-Turing estimate computed from the red team's own counts tracked that true value closely (0.065 at 100,000 attempts, 0.368 against 0.363 at 1,000), so a campaign can estimate how much it has not found without knowing the total. The Chao1 estimate of the number of modes was 1,168 against a true 2,000, a lower bound that stays well below the truth when many modes are rare. These estimates assume attempts are drawn independently from a fixed distribution, which an adaptive human tester is not.
2. **A success-only attacker collapses.** It reached a higher success rate (0.622 against 0.564) while using the top tactic for 99.8% of attempts and finding 1.4 distinct successful tactics on average. With the diversity-aware reward it found 5.6 of the roughly 12 working tactics, with the top tactic at 44% of attempts, at a cost of about six points of success. Counting the failures an attacker has found is not the same as mapping them. The success rate that a collapsed attacker achieves is the number a bare attack-success figure reports.
3. **The same defense can read 0.000 or 0.628.** On fresh attacks from the six regions the defense was built against it blocked everything; against an attacker with access to all 20 regions it let 62.8% through. The gap follows from the assumption that the public list covers six regions, and its size is not a prediction. The mechanism is the one Nasr et al. describe: a static set measures the defense against attacks the defense has already seen.
4. **Patch and retest says the old attacks pass, and nothing else.** In each round the attacks just found retested at 0.000, by construction, since they had been added to the defense. Success on fresh attacks fell from 0.622 to 0.507, 0.449, 0.383, 0.333, 0.318 and 0.263 across six rounds, while 239 attacks were added to the known set. Under this assumption of a narrow patch, six rounds left more than a quarter of fresh attacks succeeding. How fast the real curve falls depends on how well real fixes generalize, which is what held-out attackers are for.

The limits are substantial. A is a toy occurrence model with fixed, independent attempts. B is a tabular bandit, not a language model, with a reward that is this article's own design. C is a geometric setup in which the attacker is given access to every failure region, which real attackers must find, and the patch radius sets the speed of the decline. None of it says how often real systems fail or how well any real defense generalizes.

## What the sources support

This section is the author's reading of the sources above.

1. **A red-team finding is an existence proof, and its absence is a claim about the search.** The sources report failures found and efforts spent. They do not report a failure rate for the system under any realistic use. The right sentence after a clean campaign names the testers, the hours, the attacker's feedback, the grader and the date.
2. **The attacker's strength is part of the result.** In Nasr et al. the same defenses that reported near-zero success under static or weak attacks were bypassed by adaptive ones. A defense paper that only reports a static attack list has measured the list.
3. **Both people and models are needed, and neither covers everything.** Humans succeeded in every case Nasr et al. evaluated and found the one universal jailbreak in Anthropic's demo; models produce cases cheaply and show collapse when rewarded for success alone. Microsoft's report reaches a similar position on people and automation from practice.
4. **Report diversity along with success.** An attack-success rate says how well the attacker did and not how much of the space it covered. Perez et al. and Beutel et al. both report reinforcement-learning attackers that repeat one successful pattern, and the toy shows the same on a smaller scale.
5. **Test the system, not only the model.** The 128-token leak was a deployment flaw, and Microsoft's report stresses the system-level view over model-level optimization.
6. **A retest needs attacks the fix has not seen.** Passing the attacks that motivated a fix is expected. The informative check is a held-out or fresh adversary, ideally one with knowledge of the fix.
7. **Graders and feedback loops shape what is found.** Raters in Ganguli et al. agreed only modestly on attack success, and Anthropic's own demo notes that an automated grader gave participants a tighter loop than a real attacker would have. Counts of successful attacks are not comparable across studies with different graders.
8. **Most of this evidence comes from the builders of the systems or attacks.** The exception, Nasr et al., is a preprint. Independent, replicated adaptive evaluations of deployed safeguards are not in the sources read.

## Scope

This article read the following. Perez et al.: the abstract and the results section on the zero-shot, supervised and reinforcement learning methods, including the diversity comparison and the "invisible" finding; the other sections were not read in detail. Ganguli et al.: the abstract, the introduction, the red-team recruitment description and the agreement analysis; the model-by-model scaling figures and the content analysis were not read in detail. Beutel et al.: the abstract, the introduction and the results paragraphs on safety jailbreaking and its diversity metric; the prompt-injection section was skimmed through search hits only. Sharma et al.: the abstract, the introduction and section 4 on red-teaming with the footnotes, with Appendix details such as the grading prompts not read, and the paper's automated-evaluation sections not read in detail. The Anthropic announcement page was read as extracted text, including the live demo update and the change log. Nasr et al.: the abstract, the introduction, the lessons paragraphs, the result passages for MetaSecAlign, Circuit Breakers and the human red-teaming study and the competition description; the other attack and defense sections and the appendices were not read in full. Bullwinkel et al.: the abstract and lessons 2 to 5 and 8 as extracted; the case studies were not examined. Feffer et al.: the abstract and the introduction. Figures are as each source reports them and are not comparable across studies, which differ in target, grader, attacker and budget. Seven research papers and one vendor web page are linked, and no independent replication of the headline figures was read. The toy is this article's own simulation, and its code and output are above. Article 22 turns from adversaries to capability: how evaluations of what a model can do, including dangerous or autonomous capability, are designed and what their results mean for access and deployment.
