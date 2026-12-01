---
title: "Reasoning in LLMs, Explained (5/9): A Group Baseline Lifted 4-Step Accuracy to 87% Against 80% With None, but Three Seeds Cannot Separate Them"
date: 2027-07-31 06:00:00 +1300
categories: [Tech, AI/ML]
tags: [LLM reasoning, reinforcement learning, GRPO, RLVR, DeepSeek-R1, policy gradient, series]
description: "Part 5 of 9. Reinforcement learning with verifiable rewards: how GRPO and DeepSeek-R1-Zero work, and a CPU experiment comparing no baseline, a group-mean baseline and the GRPO advantage on a toy reasoning task."
---

## Where this sits

Part 4 trained on chains kept by a filter. Reinforcement learning with verifiable rewards removes the filter: every sampled chain gets a reward from a program that checks the final answer, and the model is pushed toward chains with above-average reward and away from the rest. This part covers the algorithm the field converged on, then tests its central design choice, the baseline, on a toy task. Everything runs on a 32-core CPU with no GPU.

![Policy gradient on the toy task: baselines compared](/assets/pic/reason-5-policy-gradient.png)
_(a, b) Held-out greedy accuracy during training, 3 seeds per method (thin lines) and their mean (thick). (c) Coverage on 8-operation prompts, 64 samples per prompt, before and after training._

## What the papers say

- **GRPO.** [DeepSeekMath](https://arxiv.org/abs/2402.03300) introduces "Group Relative Policy Optimization (GRPO), a variant reinforcement learning (RL) algorithm of Proximal Policy Optimization (PPO)"; "GRPO foregoes the critic model, instead estimating the baseline from group scores, significantly reducing training resources". The baseline is "the average reward of multiple sampled outputs, produced in response to the same question". For outcome supervision the rewards are "normalized by subtracting the group average and dividing by the group standard deviation", and that normalized reward becomes the advantage of every token of the output. The paper reports GSM8K 82.9% to 88.2% and MATH 46.8% to 51.7% for DeepSeekMath-Instruct 7B after GRPO.
- **R1-Zero.** [DeepSeek-R1](https://arxiv.org/abs/2501.12948) states that reasoning abilities "can be incentivized through pure reinforcement learning (RL), obviating the need for human-labeled reasoning trajectories". The reward is rule-based, "accuracy rewards and format rewards", and the authors "abstain from applying neural reward models—whether outcome-based or process-based—to reasoning tasks" because those "are susceptible to reward hacking during large-scale reinforcement learning". The setup used GRPO with learning rate 3e-6, KL coefficient 0.001, temperature 1, and 16 sampled outputs per question with a maximum length of 32,768 tokens. Average pass@1 on AIME 2024 rose "from an initial 15.6% to 77.9%", and the model showed an "aha moment", "characterized by a sudden increase in the use of the word 'wait' during reflections".

So the method has three parts: a program that scores answers, a group of samples per prompt, and a baseline computed from the group. Part 3's verifiers were learned and fallible; here the checker is exact, which is why the recipe applies to math and code and not to open-ended answers.

## The update rule in one line

For a prompt, sample G chains with rewards r<sub>i</sub> in {0, 1}. The gradient step raises the log-probability of each chain in proportion to its advantage A<sub>i</sub>:

- **No baseline:** A<sub>i</sub> = r<sub>i</sub>. Correct chains are pushed up; wrong chains are ignored.
- **Group mean:** A<sub>i</sub> = r<sub>i</sub> minus the group mean. Correct chains in a mostly-correct group get a small push and wrong chains a push down.
- **GRPO:** the group-mean advantage divided by the group standard deviation, so a group with one success in eight gives that success an advantage of about +2.6 while a group with seven successes gives its one failure about −2.6.

A baseline does not change the expected gradient; it changes the variance. Whether the variance matters is an empirical question, and the experiment measures it.

## Experiment: three advantages, same model, same task

The model is the 2-layer scratchpad decoder from Parts 2 to 4, trained 1,500 steps on exact chains as the starting point, so each seed begins at the same place for all three methods. Each policy-gradient step takes 16 fresh prompts at every operation count from 1 to 8, samples 8 chains per prompt at temperature 1, scores each chain 1 if the last value matches the answer and 0 otherwise, and takes one AdamW step (learning rate 3e-4, no KL term, no clipping since each batch is used once and the policy is therefore on-policy). Three seeds per method, 1,500 steps, 9 runs of 1 hour 44 minutes to 1 hour 51 minutes each, sharing the 32 cores.

**Greedy accuracy (%) on held-out prompts, mean ± sd over 3 seeds:**

| Operations | Step | No baseline | Group mean | GRPO |
|---|---|---|---|---|
| 4 | 0 | 52.0±11.2 | 52.0±11.2 | 52.0±11.2 |
| 4 | 600 | 73.9±40.8 | 75.0±34.5 | 78.4±30.7 |
| 4 | 1500 | 79.9±27.3 | 81.0±30.1 | 87.0±21.7 |
| 6 | 0 | 42.0±6.0 | 42.0±6.0 | 42.0±6.0 |
| 6 | 1500 | 68.2±35.0 | 69.2±40.7 | 78.3±35.0 |
| 8 | 0 | 18.1±5.0 | 18.1±5.0 | 18.1±5.0 |
| 8 | 1200 | 30.0±26.9 | 32.3±28.9 | 18.8±7.0 |
| 8 | 1500 | 25.0±15.9 | 33.2±28.4 | 17.1±5.8 |

Three results:

1. **Reward alone improves the model.** With an exact checker and no chain labels, 4-operation accuracy rises from 52.0% to 80 to 87% and 6-operation accuracy from 42.0% to 68 to 78%.
2. **The three advantages are not separated at this size.** GRPO finishes highest at 4 and 6 operations (87.0% and 78.3%), but the standard deviations are 20 to 40 points. Per seed at 4 operations, GRPO ends at 99.0, 100.0 and 61.9, the group mean at 96.6, 100.0 and 46.2, and no baseline at 90.9, 100.0 and 48.8: GRPO is at or above the other two in all three seeds, which is suggestive and not a test. At 8 operations GRPO is lowest (17.1% against 25.0% and 33.2%, where the differences come from one seed each).
3. **Seed matters more than method.** One seed of every method ended at 4 operations between 46% and 62%, and at 8 operations two seeds of every method ended between 14% and 18%. Each method starts from the same three base models, one per seed, so these gaps are between seeds and not between methods.

**Most groups carry no signal.** Averaged over training, 63% to 66% of the prompt groups had the same reward for all 8 samples (all right or all wrong) and therefore a zero advantage under either group baseline. At 8 operations the starting sampled accuracy is only 16.7%, so many groups are all wrong at first, which would slow learning there; the number of samples per group (16 in R1-Zero) controls how often a group contains at least one success.

**Coverage fell while accuracy rose.** The 8-operation pass@j with temperature-1 samples (64 per prompt) started at 16.7% for one sample and 97.8% for 64. After 1,500 steps one-sample accuracy is higher for the group-mean baseline (31.3%) and no baseline (25.8%), and 64-sample coverage is lower for all three: 68.3%, 59.9% and 61.9%. At 4 operations 64-sample coverage fell from 100.0% to 92.4% (no baseline), 95.2% (group mean) and 96.2% (GRPO). Training moved probability toward the answers the model already got right and away from solutions it only sometimes found. Part 6 takes up that question.

## Limits

- The toy task is tiny (a 2-layer decoder, 10 possible answers) with exact rewards; real chains are thousands of tokens and rewards are sparser.
- Three seeds with sd values of 20 to 40 points. No ordering of the three methods is established; the table reports what these 9 runs did.
- The learning rate (3e-4) was chosen from a short pilot on one GRPO seed (1e-4 barely moved the model in 200 steps and 1e-3 collapsed it), so it may favor GRPO somewhat; the two other methods did not get their own search.
- No KL penalty, no clipping, one update per batch: this is the on-policy core of GRPO, not the full algorithm of the paper (which also runs several updates per batch, with clipping, and a reference-model penalty).
- The pass@j figures use one fine-tuned model per seed and one set of 64 samples; the drop in coverage is measured, its cause is not established here.
- Paper numbers are as reported by their authors and were not reproduced; nothing here says how GRPO behaves on a billion-parameter model.

Next part: what RL teaches a model, with the coverage question above as the starting point.

## Code and output

The policy-gradient loop (`rlib5.py`, built on the Part 2 to 4 code):

````python
# ---- rlib5.py ----
import os, sys, json, time, numpy as np, torch, torch.nn.functional as F
from rlib import KMAX, PAD, held_out
from rlib2 import LM, build, sample, pack, LT
from rlib3 import train_policy
from rlib4 import evaluate
# Policy gradient with a 0/1 outcome reward on the scratchpad task (verifiable: the last written value is compared with the answer).
# Each step: for every k in 1..8, NP training prompts, G sampled chains per prompt (temperature 1), one gradient step on the sampled chains (on-policy, so no ratio clipping; no KL term).
# advantage: "reinforce" = r;  "mean" = r - mean(group);  "grpo" = (r - mean(group)) / std(group)  (the GRPO outcome-supervision advantage; a group with no variance gets 0).
def advantage(r, kind):                                                   # r: (n_prompts, G)
    if kind == "reinforce": return r
    a = r - r.mean(1, keepdims=True)
    if kind == "grpo": a = a / (r.std(1, keepdims=True) + 1e-6)
    return a
def rl_step(net, opt, rng, kind, NP, G):
    Ss, Ms, As, rs, flat = [], [], [], [], 0
    for k in range(1, KMAX + 1):
        P, vals, ans = build(k, NP * 6, rng); keep = ~held_out(P); P, vals, ans = P[keep][:NP], vals[keep][:NP], ans[keep][:NP]
        Pr = torch.as_tensor(np.repeat(P, G, 0))
        with torch.no_grad(): ch = sample(net, Pr, k, 1.0).numpy()
        r = (ch[:, -1] == np.repeat(ans, G)).astype(np.float32).reshape(NP, G); a = advantage(r, kind)
        flat += int((r.std(1) == 0).sum()); rs.append(r.mean())
        S, M = pack(np.repeat(P, G, 0), ch, k); M[:, 2 * k + 1 + k] = False            # drop the EOS position: only the written values are trained
        Ss.append(S); Ms.append(M); As.append(np.repeat(a.reshape(-1), 1))
    S = torch.as_tensor(np.concatenate(Ss)); M = torch.as_tensor(np.concatenate(Ms)); A = torch.as_tensor(np.concatenate(As))
    lp = torch.log_softmax(net(S[:, :-1]), -1).gather(-1, S[:, 1:, None])[..., 0]; m = M[:, :-1]
    loss = -((lp * m).sum(1) / m.sum(1) * A).mean(); opt.zero_grad(); loss.backward(); opt.step()
    return float(np.mean(rs)), flat / (KMAX * NP)
@torch.no_grad()
def passk(net, erng, k, n_prompts=300, n=64):                             # coverage: share of held-out prompts where at least one of n samples is right, plus the unbiased pass@j curve
    P, vals, ans = build(k, n_prompts * 8, erng); h = held_out(P); P, ans = P[h][:n_prompts], ans[h][:n_prompts]
    ch = sample(net, torch.as_tensor(np.repeat(P, n, 0)), k, 1.0).numpy(); c = (ch[:, -1] == np.repeat(ans, n)).reshape(len(P), n).sum(1)
    from math import comb
    return {j: float(np.mean([1 - comb(n - ci, j) / comb(n, j) if n - ci >= j else 1.0 for ci in c])) for j in (1, 2, 4, 8, 16, 32, 64)}
def run(seed, kind, steps, base_steps, NP, G, lr, eval_every):
    t0 = time.time(); base = train_policy(seed, base_steps); net = LM(2); net.load_state_dict(base.state_dict()); net.eval()
    rng = np.random.default_rng(50 + seed); opt = torch.optim.AdamW(net.parameters(), lr, weight_decay=0.0)
    res = {"seed": seed, "kind": kind, "curve": [], "passk": {}}
    def snap(step, rew=None, flat=None):
        net.eval(); res["curve"].append({"step": step, "eval": evaluate(net, np.random.default_rng(700 + seed), 500), "train_reward": rew, "flat_groups": flat}); print(seed, kind, step, {k: round(v["greedy"], 3) for k, v in res["curve"][-1]["eval"].items()}, round(time.time() - t0), flush=True)
    snap(0); res["passk"]["0"] = {k: passk(net, np.random.default_rng(900 + seed), k) for k in (4, 8)}
    for s in range(1, steps + 1):
        net.train(); rew, flat = rl_step(net, opt, rng, kind, NP, G); net.eval()
        if s % eval_every == 0: snap(s, rew, flat)
    res["passk"][str(steps)] = {k: passk(net, np.random.default_rng(900 + seed), k) for k in (4, 8)}
    torch.save(net.state_dict(), f"rl_{kind}_{seed}.pt"); res["seconds"] = time.time() - t0; return res
if __name__ == "__main__":
    torch.set_num_threads(int(os.environ.get("NT", 4))); seed, kind = int(sys.argv[1]), sys.argv[2]
    r = run(seed, kind, int(os.environ.get("STEPS", 300)), int(os.environ.get("BASE", 1500)), int(os.environ.get("NP", 16)), int(os.environ.get("G", 8)), float(os.environ.get("LR", 1e-4)), int(os.environ.get("EVERY", 25)))
    json.dump(r, open(f"rl_{kind}_{seed}.json", "w")); print("done", seed, kind, round(r["seconds"]), flush=True)
````

Output (`agg8.py`):

```text
== Policy gradient on the scratchpad task: 0/1 outcome reward, 16 prompts x 8 samples per operation count per step, 1,500 steps, lr 3e-4; mean +- sd over seeds
runs: {'reinforce': 3, 'mean': 3, 'grpo': 3}

greedy accuracy (%), 2 operations, held-out prompts
step           reinforce            mean            grpo
0             75.7+-11.1      75.7+-11.1      75.7+-11.1
300           86.6+-17.3      84.8+-18.0      84.8+-17.3
600           89.2+-17.6      88.4+-18.2      89.4+-17.1
900           92.9+-12.0      89.7+-16.7      89.9+-16.9
1200          93.8+-10.8      91.8+-14.3      91.9+-14.1
1500          95.0+- 8.0      92.0+-13.8      94.4+- 9.7

greedy accuracy (%), 4 operations, held-out prompts
step           reinforce            mean            grpo
0             52.0+-11.2      52.0+-11.2      52.0+-11.2
300           63.4+-23.0      56.4+-20.1      56.7+-22.0
600           73.9+-40.8      75.0+-34.5      78.4+-30.7
900           82.4+-27.0      77.3+-36.6      76.7+-37.8
1200          85.8+-22.4      81.0+-31.5      83.6+-27.5
1500          79.9+-27.3      81.0+-30.1      87.0+-21.7

greedy accuracy (%), 6 operations, held-out prompts
step           reinforce            mean            grpo
0             42.0+- 6.0      42.0+- 6.0      42.0+- 6.0
300           42.7+-15.5      39.5+-12.5      40.2+-19.7
600           60.8+-38.2      56.8+-32.0      62.7+-35.2
900           72.5+-33.7      67.8+-39.8      63.3+-37.4
1200          73.4+-33.4      72.3+-39.7      73.6+-36.9
1500          68.2+-35.0      69.2+-40.7      78.3+-35.0

greedy accuracy (%), 8 operations, held-out prompts
step           reinforce            mean            grpo
0             18.1+- 5.0      18.1+- 5.0      18.1+- 5.0
300           17.8+- 4.3      17.4+- 3.3      17.6+- 3.6
600           22.0+- 9.4      20.7+- 5.8      18.7+- 5.9
900           24.6+-12.8      25.7+-17.4      18.4+- 5.6
1200          30.0+-26.9      32.3+-28.9      18.8+- 7.0
1500          25.0+-15.9      33.2+-28.4      17.1+- 5.8

share of prompt groups whose 8 samples all got the same reward (zero advantage under a group baseline), mean over steps 100-1500 and operation counts
reinforce 65.9%
mean 63.3%
grpo 63.1%

pass@j on held-out prompts (%), temperature 1, n=64 samples per prompt, first -> last step
k=4 reinforce  start  43.4  61.0  78.9  92.1  98.2  99.8 100.0  | end  79.5  83.2  85.5  87.3  88.8  90.5  92.4
k=4 mean       start  43.4  61.0  78.9  92.1  98.2  99.8 100.0  | end  80.0  84.2  87.0  89.4  91.5  93.5  95.2
k=4 grpo       start  43.4  61.0  78.9  92.1  98.2  99.8 100.0  | end  85.8  89.9  92.1  93.6  94.6  95.4  96.2
k=8 reinforce  start  16.7  28.3  45.0  65.0  83.0  93.8  97.8  | end  25.8  31.4  36.8  42.2  47.8  53.7  59.9
k=8 mean       start  16.7  28.3  45.0  65.0  83.0  93.8  97.8  | end  31.3  37.2  42.9  48.7  55.0  61.6  68.3
k=8 grpo       start  16.7  28.3  45.0  65.0  83.0  93.8  97.8  | end  17.9  23.7  30.5  38.1  46.3  54.5  61.9
(columns: j = 1 2 4 8 16 32 64)
```
