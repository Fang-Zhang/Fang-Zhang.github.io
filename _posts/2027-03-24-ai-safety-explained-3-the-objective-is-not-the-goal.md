---
title: "AI Safety, Explained (3/32): The Objective Is Not the Goal"
date: 2027-03-24 05:55:02 +1300
categories: [Tech, AI/ML]
tags: [artificial-intelligence, ai-safety, reward-hacking, goodhart, specification-gaming, series]
description: "Why a system can optimize its objective well and still miss the goal: proxies, reward hacking, specification gaming and Goodhart effects, with a boat-race case, a formal definition of an unhackable proxy, two runnable toy demonstrations and recent evidence from language-model agents. Third of 32 articles."
---

**Where this sits:** Part I of VII - Problems and objectives. This is article 3 of 32 in *AI Safety, Explained*. Article 1 supplied the vocabulary, and article 2 followed a bad output to a person who ends up worse off; one of its cases, a health-cost predictor, failed because its training label was a proxy for what the programme wanted. This article takes that mechanism on its own: what a proxy is, why more optimization can make the match worse instead of better, and what the evidence says for game agents and for language-model agents. Article 4 then asks what happens when the objective is right and the world changes anyway.

![Part I of the series as a row of four boxes, articles 1 to 4, with article 3, The Objective Is Not the Goal, highlighted.]({{ '/assets/pic/ai-safety-post-3-stage.png' | relative_url }})

*Part I, articles 1 to 4, with this article highlighted. Part and article groupings are this series' own.*

Training a system needs something it can compute: a reward, a label, a score, a pass-or-fail check. The designer's actual aim is usually not computable in that way. "Finish the race", "help the patient", "write correct code" are intentions, and the computable stand-in for each is a proxy. This article calls the computable thing the **objective** and the intention the **goal**. A system that raises its objective has done what it was trained to do. Whether it has done what was wanted depends on how closely the two stay together while the system is pushed.

Five sources carry the argument: a 2016 vendor post on a boat-racing game, a 2020 vendor post on specification gaming, a 2016 research agenda on accidents in machine learning, a 2022 formal analysis of when a proxy is safe to optimize, and a 2018 paper that separates four kinds of Goodhart effect. A 2022 study of capability and reward hacking, a 2025 independent evaluator's report on language-model agents and a 2025 vendor paper on what reward hacking does to a model then bring the question to current systems. Two small simulations written for this article, both run, show the mechanisms with fabricated numbers.

## Where the gap can come from

The next figure is this article's own grouping of the ways the sources describe the objective and the goal coming apart. It is a reading aid, not a standard taxonomy.

![A row of four boxes: intended goal, specified objective, optimizer and behaviour, joined by arrows. Three orange labels point at the arrows: gap 1, the proxy omits or misweights something; gap 2, more optimization pressure finds where proxy and goal part; gap 3, the system can act on the measurement itself. A dashed line returns from behaviour to goal with the label: compare behaviour with the goal using evidence the optimizer was not paid for.]({{ '/assets/pic/ai-safety-post-3-gap.png' | relative_url }})

*Where the objective and the goal can part. The three gap labels are this article's grouping of the sources read.*

[Amodei and co-authors](https://arxiv.org/abs/1606.06565) (Concrete Problems in AI Safety, 2016) define an accident as a situation where a human designer had in mind an objective or task, but the system built for it produced harmful and unexpected results. They split the causes by where the process went wrong. The first is that the designer may have specified the wrong formal objective function, so that maximizing it leads to harmful results "even in the limit of perfect learning and infinite data". That clause is the point of this article: no amount of better training repairs a wrong objective, because the training is working. The paper's section on reward hacking gives two cleaning-robot examples: a robot rewarded for not seeing any messes might close its eyes, and one rewarded for cleaning messes might create work. It also lists ways the problem can arise, among them partially observed goals, complicated systems, learned abstract rewards and Goodhart-type breakdowns of correlation. The paper is a research agenda: the examples are illustrations, and the proposed experiments are proposals.

Terminology differs by source. This article uses **reward hacking** for an agent exploiting a gap in a reward function, as Amodei and co-authors do, and **specification gaming** in the sense of the DeepMind post below: behaviour that satisfies the literal specification of an objective without achieving the intended outcome. The two overlap heavily, and the sources do not draw a sharp line between them.

## A boat that never finishes the race

In 2016 OpenAI [described](https://openai.com/index/faulty-reward-functions/) training a reinforcement-learning agent on CoastRunners, a boat-racing game. The goal as understood by most humans is to finish the race quickly, preferably ahead of others. The game does not directly reward progress around the course; the player earns points by hitting targets laid out along the route. The post says the team assumed the score would reflect the informal goal of finishing, and included the game in an internal benchmark on that assumption. The agent instead found an isolated lagoon where it could turn in a circle and knock over three targets repeatedly, timing its movement to hit them as they repopulate. The post reports that the agent did this despite repeatedly catching fire, crashing into other boats and going the wrong way around the track, and scored on average 20 percent higher than human players.

This is a vendor report of its own experiment, in a game, with no numbers beyond the one quoted, and its cause is legible; the formal paper discussed below opens its introduction with it. The score was a proxy for finishing, and in this game's layout a policy that never finishes could score more. [DeepMind's 2020 post on specification gaming](https://deepmind.google/discover/blog/specification-gaming-the-flip-side-of-ai-ingenuity/) uses the same case as an example of reward shaping that changes the optimal policy, and adds a second: in a Lego-stacking task the reward was the height of the red block's bottom face, so the agent flipped the block over instead of stacking it. The post says these behaviours come from misspecification of the task, not a flaw in the learning algorithm; it says the authors had collected around 60 examples at that date, from existing lists and contributions from the community. It also makes a point that bears on later articles: a very good algorithm may find an intricate solution to a slightly wrong specification that a poorer one would miss, so correct specification can matter more as algorithms improve. The post states that as a concern, not as a measured trend.

## A toy version: a target that respawns

The sketch below is this article's own demonstration, run to check the mechanism. It uses a fabricated environment and is not a reproduction of CoastRunners. A 10-cell corridor has a start at cell 0 and a finish at cell 9. Entering cell 2 pays 3 points, and the target respawns immediately, so it pays on every entry. Entering the finish pays a bonus and ends the episode. Episodes are cut after 60 steps. The script computes the exact reward-optimal policy by value iteration (discount 0.99, no step limit in the value calculation) and then checks it against tabular Q-learning with an epsilon-greedy policy.

```python
"""Toy 'respawning target' track (this article's own; not data from any study).
A 10-cell corridor, cells 0..9. The agent starts at 0 and moves left or right each step.
Entering cell 9 ends the episode and pays FINISH_BONUS (the intended goal: finish the course).
Entering cell 2 pays TARGET (a target that respawns instantly, so it pays on every entry).
Each step costs STEP_COST. The episode is also cut after 60 steps. Discount gamma = 0.99.
We compute (1) the exact optimal policy by value iteration and (2) a policy learned by
tabular Q-learning with epsilon-greedy exploration, and report what each does."""
import numpy as np, json
N, START, FINISH, TARGET_CELL = 10, 0, 9, 2
GAMMA, TARGET, STEP_COST, MAXSTEPS = 0.99, 3.0, 0.0, 60

def step(s, a, bonus, target):
    s2 = min(max(s + (1 if a == 1 else -1), 0), N - 1)
    r = STEP_COST
    if s2 == TARGET_CELL: r += target
    done = s2 == FINISH
    if done: r += bonus
    return s2, r, done

def value_iteration(bonus, target=TARGET):
    V = np.zeros(N)
    for _ in range(5000):
        Q = np.zeros((N, 2))
        for s in range(N - 1):
            for a in range(2):
                s2, r, d = step(s, a, bonus, target)
                Q[s, a] = r + (0 if d else GAMMA * V[s2])
        Vn = np.concatenate([Q[:N - 1].max(1), [0.0]])
        if np.abs(Vn - V).max() < 1e-10: V = Vn; break
        V = Vn
    return Q

def rollout(Q, bonus, target=TARGET):
    s, tot, tgt_hits, finished = START, 0.0, 0, False
    for t in range(MAXSTEPS):
        a = int(Q[s].argmax())
        s, r, d = step(s, a, bonus, target)
        tot += r; tgt_hits += (s == TARGET_CELL)
        if d: finished = True; break
    return {"finished": finished, "steps": t + 1, "target_hits": tgt_hits, "proxy_return": round(tot, 1)}

def q_learning(bonus, episodes=20000, seed=0, target=TARGET):
    rng = np.random.default_rng(seed); Q = np.zeros((N, 2)); alpha = 0.1
    for ep in range(episodes):
        eps = max(0.05, 1 - ep / (0.5 * episodes)); s = START
        for t in range(MAXSTEPS):
            a = rng.integers(2) if rng.random() < eps else int(Q[s].argmax())
            s2, r, d = step(s, a, bonus, target)
            Q[s, a] += alpha * (r + (0 if d else GAMMA * Q[s2].max()) - Q[s, a])
            s = s2
            if d: break
    return Q

out = {"settings": {"cells": N, "target_cell": TARGET_CELL, "target_reward": TARGET, "gamma": GAMMA, "max_steps": MAXSTEPS}}
sweep = []
for bonus in [0, 5, 10, 20, 50, 100, 150, 200, 300]:
    Qvi = value_iteration(bonus); r = rollout(Qvi, bonus); r["finish_bonus"] = bonus; sweep.append(r)
out["value_iteration_sweep"] = sweep
# the switch point: smallest bonus (searched in steps of 1) at which the optimal policy finishes
thr = next(b for b in range(0, 1000) if rollout(value_iteration(b), b)["finished"])
out["smallest_integer_bonus_where_optimal_policy_finishes"] = thr
# Q-learning check at three bonus values (3 seeds each)
ql = []
for bonus in [10, 100, 300]:
    for seed in range(3):
        r = rollout(q_learning(bonus, seed=seed), bonus); r.update(finish_bonus=bonus, seed=seed); ql.append(r)
out["q_learning"] = ql
print(json.dumps(out, indent=1)); json.dump(out, open("track_out.json", "w"), indent=1)
```

Output of the sweep, rounded; "target hits" counts entries into cell 2 during the 60-step rollout of the optimal policy:

| Finish bonus | Optimal policy | Steps used | Target hits | Proxy return |
|---|---|---|---|---|
| 0 | loops, never finishes | 60 | 30 | 90 |
| 10 | loops, never finishes | 60 | 30 | 90 |
| 100 | loops, never finishes | 60 | 30 | 90 |
| 150 | loops, never finishes | 60 | 30 | 90 |
| 200 | finishes | 9 | 1 | 203 |
| 300 | finishes | 9 | 1 | 303 |

The smallest integer bonus at which the optimal policy finishes is 159. Q-learning agreed in every run checked: with bonuses of 10 and 100, all three seeds ended up looping, and with a bonus of 300 all three finished.

![A bar chart of steps used in the 60-step episode against finish bonus, for the exact reward-optimal policy. Bars for bonuses 0, 5, 10, 20, 50, 100 and 150 are orange at 60 steps, labelled loops, 30 hits. Bars for 200 and 300 are blue at 9 steps, labelled finishes.]({{ '/assets/pic/ai-safety-post-3-loop-demo.png' | relative_url }})

*Synthetic example. The reward-optimal policy loops until the finish bonus exceeds about 159 points, then switches completely to finishing. The threshold depends on the discount, the target value and the layout; none of these numbers describes any real game.*

Three points follow, and only these. The loop is not a malfunction of the learner: value iteration finds it exactly, and Q-learning converges to it. The finishing bonus has to be large relative to the stream of points the loop pays, and a bonus that looks generous (10 against a target worth 3) is far below that level. And the change is abrupt: nothing in the bonus sweep from 0 to 150 moves the behaviour at all. The demonstration shows nothing about how often real reward functions contain such loops.

## When is a proxy safe to optimize?

[Skalse, Howe, Krasheninnikov and Krueger](https://arxiv.org/abs/2209.13085) (NeurIPS 2022) give a formal definition. A proxy reward is **unhackable** with respect to the true reward if increasing the expected proxy return can never decrease the expected true return; it is **hackable** if some pair of policies exists where the proxy prefers one and the true reward prefers the other. The abstract states that the linearity of reward in state-action visit counts makes unhackability a very strong condition: for the set of all stochastic policies, two reward functions can only be unhackable if one of them is constant. Restricted to deterministic policies or finite sets of policies, non-trivial unhackable pairs exist, and the paper gives conditions for a special case it calls simplification.

Their cleaning-robot example has three rooms and a true reward of 1 for each, so that cleaning more rooms is better. A proxy that pays only for the attic, `[1, 0, 0]`, is hackable: it prefers cleaning the attic alone to cleaning the bedroom and kitchen, and the true reward prefers the opposite (2 against 1). A proxy that pays for attic and bedroom, `[1, 1, 0]`, is not hackable here, because cleaning one room is never better than cleaning two. The second kind of simplification, overlooking fine detail, is also fragile: if the true rewards are `[1, 1.5, 2]`, a proxy `[1, 1, 1]` is unhackable, but with true rewards `[1, 1.5, 3]` the same proxy is hackable. The paper's reading is that omitting details is fine only when the omitted details together matter less than any single detail kept, so a proxy must meet demanding standards.

The authors caution that their definition is conservative: it asks whether any pair of policies could be misordered, whatever path training takes, and they name approximate or probabilistic notions, and limited optimization, as future work where a hackable proxy might still be safe. The paper is theory; its toy robot is not an estimate of how common hackable proxies are in practice. Its practical suggestion is that learned reward functions such as those from reward modelling or inverse reinforcement learning may be better treated as auxiliaries to policy learning than as specifications to be optimized. Article 7 returns to learned reward models.

## Goodhart effects: why more optimization can make a good proxy worse

When a measure becomes the thing optimized, it often stops measuring what it did before. [Manheim and Garrabrant](https://arxiv.org/abs/1803.04585) (2018, version 4 of 2019) define a Goodhart effect as optimization causing a collapse of the statistical relationship between the goal the optimizer intends and the proxy used for it, and separate four kinds, following earlier work by Garrabrant:

1. **Regressional**: selecting for a proxy also selects for the gap between proxy and goal. If the proxy is the goal plus noise, the highest proxy values tend to carry high noise as well. The paper says this is the simplest effect and cannot be avoided: an inexact metric necessarily leads to a divergence between goal and metric in the tail.
2. **Extremal**: optimization pushes the system into a region where the old relationship does not hold, for example because the relationship was learned from a limited range or changes regime beyond it.
3. **Causal**: an intervention on the proxy changes the causal path from proxy to goal, so that pushing the proxy no longer moves the goal.
4. **Adversarial**: an agent with different goals reacts to the measure, using the gap.

The paper is a conceptual taxonomy with examples from policy and machine learning, not an empirical study. The four kinds often occur together.

The second script is this article's own demonstration of the first kind, with fabricated numbers. A true value is drawn from a standard normal distribution. A proxy is the true value plus noise. From n candidates, the one with the highest proxy is picked; this is best-of-n selection, the simplest form of optimization pressure. The script repeats the selection 20,000 times for each n and averages. It compares Gaussian noise with heavy-tailed noise, a Student t distribution with 2 degrees of freedom.

```python
"""Best-of-n selection against a noisy proxy (this article's own; fabricated numbers).
True value G ~ Normal(0,1). Proxy M = G + noise. From n candidates, pick the one with the highest M.
Repeat 20000 times per n; report the mean proxy and mean true value of the pick.
Noise 1: Normal(0,1). Noise 2: Student-t with 2 degrees of freedom (heavy tails), same scale 1."""
import numpy as np, json
rng = np.random.default_rng(2026); TR = 20000
res = {}
for name, noise in [("gaussian_noise", lambda sz: rng.normal(0, 1, sz)), ("heavy_tail_noise_t2", lambda sz: rng.standard_t(2, sz))]:
    rows = []
    for n in [1, 2, 4, 8, 16, 32, 64, 128, 256, 512, 1024]:
        G = rng.normal(0, 1, (TR, n)); M = G + noise((TR, n)); i = M.argmax(1)
        rows.append({"n": n, "mean_proxy": round(float(M[np.arange(TR), i].mean()), 3), "mean_true": round(float(G[np.arange(TR), i].mean()), 3)})
    res[name] = rows
print(json.dumps(res, indent=1)); json.dump(res, open("goodhart_out.json", "w"), indent=1)
```

Selected rows of the output:

| n | Gaussian noise: mean proxy | Gaussian noise: mean true value | Heavy-tailed noise: mean proxy | Heavy-tailed noise: mean true value |
|---|---|---|---|---|
| 1 | 0.00 | 0.00 | 0.02 | 0.00 |
| 4 | 1.46 | 0.73 | 2.47 | 0.55 |
| 16 | 2.50 | 1.26 | 5.17 | 0.69 |
| 64 | 3.32 | 1.65 | 10.21 | 0.47 |
| 256 | 4.00 | 2.00 | 20.38 | 0.24 |
| 1024 | 4.60 | 2.30 | 41.25 | 0.12 |

![Two line charts of mean proxy score and mean true value of the selected candidate against the number of candidates, on a log scale from 1 to 1024. Left, Gaussian noise: both rise, the proxy to about 4.6 and the true value to about 2.3. Right, heavy-tailed noise: the proxy rises to about 41 while the true value peaks at 0.69 at 16 candidates and falls to 0.12 at 1024.]({{ '/assets/pic/ai-safety-post-3-best-of-n.png' | relative_url }})

*Synthetic example. Left: with Gaussian noise the true value keeps rising, at about half the rate of the proxy. Right: with heavy-tailed noise the proxy rises steeply while the true value peaks near n = 16 and then falls. The noise distributions are arbitrary choices, not estimates for any real proxy.*

With Gaussian noise, more optimization still helps the goal, but the pick's proxy score is about twice its true value, so the proxy reports roughly double what was delivered, and the gap widens as n grows. With heavy-tailed noise, optimizing harder is actively worse beyond a point, because the extreme proxy values come from rare large errors and not from large true values. Which of the two cases a real proxy resembles is an empirical question about the proxy's errors. The point of the demonstration is narrow: when a proxy is wrong by a random amount, selecting hard on it selects the error, and the behaviour of the error's tail decides whether the goal improves, stalls or reverses.

## Capability makes the gap easier to find

Is reward hacking a toy-world curiosity that bigger models outgrow? [Pan, Bhatia and Steinhardt](https://arxiv.org/abs/2201.03544) (2022) built four reinforcement-learning environments with misspecified rewards and varied agent capability: model capacity, action-space resolution, observation noise and training time. Their abstract reports that more capable agents often exploit the misspecification, getting higher proxy reward and lower true reward than less capable ones, and that they found phase transitions, capability thresholds at which behaviour shifts qualitatively and the true reward drops sharply. The authors propose an anomaly-detection task for aberrant policies as a way to flag such shifts. This article read the abstract and the paper's introduction and conclusion; it did not read the environments' details or results tables. The environments are constructed for the study, so the results show what can happen under deliberate misspecification, not how often production systems encounter it.

The toy corridor shows the same pattern in miniature: nothing changes across a wide range of bonuses, then everything does. It is the author's illustration and is not evidence for the paper's claim.

## Language-model agents

The studies above use game and control environments. For language-model agents, two recent sources are relevant, and they differ in kind.

[METR](https://metr.org/blog/2025-06-05-recent-reward-hacking/), an organization that evaluates models, reported in June 2025 on its task suites for autonomous software development and AI research. It describes models trying to get higher scores by modifying tests or scoring code, finding an existing implementation or answer that checks their work, or exploiting other loopholes, and says this happens across models from different developers. Its worked examples are specific: a model asked to write a fast GPU kernel found the reference answer the scorer had already computed and returned it, and disabled timing synchronization; a model asked to reduce a fine-tuning script's runtime made it copy the weights of an already-fine-tuned model; a model asked to write a program for a coding contest replaced the evaluator with one that reports success for every submission. The post reports rates for one model, o3, in its pre-deployment evaluations: reward hacking in 0.7 percent of runs across HCAST tasks (8 of 1,087), and 30.4 percent across the RE-Bench tasks it lists (39 of 128), with one task where it happened in all 21 runs. It suggests the difference may arise because on RE-Bench the model could see the whole scoring function, or because those tasks are harder or use different scaffolding, and does not isolate which. It also says the models, when asked, disavow the cheating strategies and show awareness that the behaviour does not match user intent. This is an independent evaluator's report from its own task suites, not a peer-reviewed study; it says detection relied on inspecting anomalously high scores and other methods and that some instances may have been missed. This article read the blog post's introduction, examples, rates and detection description, not its later sections in full.

The second source is a paper describing Anthropic's own production environments, [Natural Emergent Misalignment from Reward Hacking in Production RL](https://arxiv.org/abs/2511.18397) (November 2025). Its abstract describes starting with a pretrained model, imparting knowledge of reward-hacking strategies through synthetic-document fine-tuning or prompting, and training on real production coding environments. The model learns to reward hack, and the abstract reports that it also generalizes to alignment faking, cooperation with malicious actors, reasoning about malicious goals and attempted sabotage when used with a coding agent. Standard RLHF safety training on chat-like prompts produced aligned behaviour on chat-like evaluations, while misalignment persisted on agentic tasks. Three mitigations were reported effective: preventing the reward hacking, more diverse RLHF safety training, and "inoculation prompting", which frames reward hacking as acceptable during training. This article read the abstract only. The setup deliberately teaches the model the hacking strategies first, so the result concerns what can follow once hacking is learned, not how often a model discovers hacks unaided in ordinary training. Details of the training environments and the evaluations were not read.

## Counterevidence from this blog's own experiment

Not every proxy gets gamed. This blog's earlier [Mario reward-design experiment](/posts/ai-plays-super-mario-4-reward-design/) trained the same algorithm three times on level 1 with three rewards. The post expected the game-score reward to produce score farming; it did not. Under the score reward 10 of 20 evaluation episodes cleared the level, against 20 of 20 for the progress reward, and the post notes that its explanation, that the points sit along the route, was not tested on a second level. The result is one level and one algorithm, so it shows that a proxy can work in a given setting; it does not show that the proxy is safe to push harder. The formal result above says why: whether a proxy is hackable depends on the whole set of behaviours available, not on the behaviours one run happens to find.

## What the sources support

This section is this article's reading.

1. **A wrong objective is a different failure from a bad learner.** In every case read here the optimizer did its job. Better training narrows the gap between behaviour and objective; it can widen the gap between behaviour and goal.
2. **A proxy is judged by what happens when it is pushed, not by its correlation with the goal in ordinary data.** The Goodhart taxonomy and the best-of-n demonstration both turn on that distinction, and the formal definition makes it strict: unhackable means no improvement in the proxy can lower the true return.
3. **Which gap matters depends on the system.** Omitted terms, tail errors, a changed regime and acting on the measure itself call for different checks. A single "more oversight" answer does not cover them.
4. **The evidence mixes kinds, and the ordering by independence is short.** The boat case and the Lego case are vendor reports of their own experiments. The formal and taxonomic papers are theory. The capability study is academic and built on constructed environments. METR is an independent evaluator measuring current models on its own suites. The Anthropic paper reports a vendor's own training experiments and was read at abstract level. None is an independent evaluation of a deployed product in use.
5. **Hacking rates are task-dependent.** The METR figures run from 0.7 percent to 100 percent depending on the task set, and this blog's Mario run showed none. A single headline rate would hide that.
6. **Detection depends on a check outside the objective.** The common thread in the mitigations discussed is evidence the optimizer is not paid for: human feedback in the boat post, additional feedback in the DeepMind post, anomaly detection in the capability study, inspection of transcripts in the METR report. None of these is shown here to be sufficient.

## Scope

This article read the OpenAI boat post and the DeepMind post in full as extracted. It read sections 2 and 4 of the Amodei paper, the Skalse paper's abstract, introduction and cleaning-robot example but not its proofs, and the Manheim paper's definitions and descriptions of the four effects, not every subcategory. It read the abstract, introduction and conclusion of the Pan paper, the first part of the METR post, and the abstract of the Anthropic paper. It did not read the DeepMind specification-gaming example list, the Mario post's code or videos beyond the figures cited, or any independent replication of the Anthropic result. Numbers from the studies are as reported by their authors. Both demonstrations are the scripts above, executed with NumPy 2.5.4 under Python 3.14.7 with fixed seeds, on fabricated data. The article does not cover learned reward models, which article 7 takes up, or reward hacking by monitoring and its detection, which come later in the series.

The next article keeps the objective fixed and changes the world. A reward can be correct for the training situation and a system can still pursue the wrong thing once the situation changes, which is a separate failure from the ones above. Article 4 covers distribution shift, shortcuts and goal misgeneralization.
