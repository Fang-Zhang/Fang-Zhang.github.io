---
title: "Reasoning in LLMs, Explained (1/9): A Small Transformer Answering in One Pass Fell From 100 to 37 Percent as the Chain Grew From 2 to 8 Steps, While pass@10 Still Showed 90 Percent"
date: 2027-07-27 06:00:00 +1300
categories: [Tech, AI/ML]
tags: [LLM reasoning, evaluation, pass@k, benchmarks, chain of thought, series]
description: "Part 1 of 9. What reasoning means for a language model, how it is measured, why single scores mislead, and a small CPU experiment on how accuracy depends on the number of steps."
---

## What this series covers

Nine parts on one question: how does a language model get better at reasoning? The scope is the model itself: prompting, search with verifiers, training on reasoning traces, reinforcement learning with checkable rewards, extra computation at answer time, and where all of it stops working. Agents and tool use are a different topic and are left out. Each part gives the current state, the mechanism, and a small experiment on one 32-core CPU with no GPU, so every result here is a toy-scale measurement and none of it is a claim about large models.

This first part is about measuring. Before any method can be called an improvement, "reasoning" needs an operational meaning and a score that can be trusted.

![One-pass accuracy against the number of steps, and pass@j](/assets/pic/reason-1-measuring.png)
_(a) Accuracy on held-out instances for three model depths, 3 seeds each, error bars are one standard deviation. The dotted line is a model that always answers the most common digit. (b) The same task scored as pass@j for the 4-layer model._

## What the benchmarks and papers say

- **GSM8K.** [Training Verifiers to Solve Math Word Problems](https://arxiv.org/abs/2110.14168) introduced "a dataset of 8.5K high quality linguistically diverse grade school math word problems", and reported that "even the largest transformer models fail to achieve high test performance, despite the conceptual simplicity of this problem distribution". Its remedy is a verifier: sample many solutions and select the one the verifier ranks highest, "verification being a simpler task than generation in general". That idea returns in Part 3.
- **MATH.** [MATH](https://arxiv.org/abs/2103.03874) has 12,500 competition problems (7,500 for training and 5,000 for testing), each with a step-by-step solution. In 2021 its authors wrote that "scaling is not currently solving MATH". That sentence is dated; later parts of this series cover the methods that changed it.
- **Reported progress.** The [DeepSeek-R1 report](https://arxiv.org/abs/2501.12948) says the average pass@1 score of its R1-Zero model on AIME 2024 rose "from an initial 15.6% to 77.9%" during reinforcement learning, and that self-consistency decoding (majority vote over sampled answers, cons@16 in its figure) raised it further.
- **Contamination.** [GSM1k](https://arxiv.org/abs/2405.00332) is a new set of grade-school problems written to mirror GSM8K. The authors observe "accuracy drops of up to 8%" for some model families, report a positive relationship (Spearman's r² = 0.36) between a model's probability of generating GSM8K examples and its GSM8K-to-GSM1k gap, and also find that "many models, especially those on the frontier, show minimal signs of overfitting".
- **pass@k.** The [Codex paper](https://arxiv.org/abs/2107.03374) defines the metric: "k code samples are generated per problem, a problem is considered solved if any sample passes the unit tests". Its estimator draws n samples, counts the c correct ones and computes 1 minus the probability that a random subset of k contains none of them, because plugging an estimated success rate into 1 - (1 - p)^k is biased.

Three practical consequences follow. Benchmarks age and leak. A single number hides how the score was obtained (one sample, k samples, a vote). And a score on a final answer says nothing about how the answer was reached.

## Experiment: how many serial steps fit in one forward pass

**Task.** A chain of k operations on a running value modulo 10, evaluated left to right: `3+4*2-5=` means ((3+4)*2)-5 mod 10 = 9. Each operation is plus, minus or times a digit. The model reads the prompt and must output the final digit in a single forward pass, with no written intermediate steps. The number of operations k is the number of reasoning steps the task needs.

**Models.** Transformer encoders with width 64 and 2, 4 or 8 layers (102,858, 202,826 and 402,762 parameters), trained on a mix of all k from 1 to 8 with fresh random instances each step, 10,000 steps, batch 128, 3 seeds each. Training took 22, 33 and 43 minutes per model with nine running at once.

**Held-out protocol.** Every instance is hashed, and the 20% with hash remainder 0 are never used for training. Scores are computed only on those. For k = 1 that is just 60 distinct instances, for k = 2 and above 2,000.

**Result: accuracy on held-out instances (%), mean ± standard deviation over 3 seeds.**

| Steps k | 2 layers | 4 layers | 8 layers | Most-common-digit baseline |
|---|---|---|---|---|
| 1 | 100.0 ± 0.0 | 100.0 ± 0.0 | 100.0 ± 0.0 | 16.7 |
| 2 | 90.3 ± 2.9 | 99.9 ± 0.1 | 100.0 ± 0.0 | 16.9 |
| 3 | 57.6 ± 0.6 | 83.8 ± 3.6 | 97.1 ± 2.1 | 18.6 |
| 4 | 41.2 ± 1.3 | 63.3 ± 7.0 | 86.8 ± 5.7 | 18.2 |
| 5 | 35.6 ± 1.1 | 48.3 ± 6.3 | 73.6 ± 5.2 | 17.2 |
| 6 | 34.1 ± 0.6 | 40.5 ± 3.7 | 64.0 ± 6.4 | 18.2 |
| 7 | 34.2 ± 1.7 | 38.6 ± 1.7 | 56.8 ± 5.5 | 18.9 |
| 8 | 32.1 ± 0.2 | 36.6 ± 1.7 | 51.1 ± 5.4 | 17.7 |

Every model is perfect at one step and degrades as the chain grows. The deeper model keeps its accuracy to more steps, and at eight steps it is at 51% against 32% for the 2-layer model. Accuracy does not reach the baseline of an answer-only prior: that baseline is about 17 to 19%, not the 10% of a uniform guess, because multiplying by an even digit or by zero makes some answers more common than others. A reader who compared an accuracy of 33% with a chance level of 10% would conclude that the model reasons a little. Against the real prior the margin is 15 points.

**Seen versus held-out.** For the 4-layer model, accuracy on instances drawn from the training pool and on held-out instances is the same at every k (for example 83.8 against 83.8 at k = 3, and 37.1 against 36.6 at k = 8). The held-out protocol would reveal memorisation of specific instances, and here it reveals none: even the 60 held-out one-step instances are all answered correctly, so the models learned the operations, not a lookup table. The comparison would only be informative on a model that did memorise.

**pass@j on the same model.** Treating the answer distribution as a sampler, the share of problems solved by at least one of j independent samples, for the 4-layer model:

| Steps k | pass@1 | pass@2 | pass@4 | pass@8 | pass@10 |
|---|---|---|---|---|---|
| 3 | 79.3 | 86.2 | 91.9 | 96.3 | 97.4 |
| 5 | 44.0 | 57.2 | 73.1 | 88.3 | 92.0 |
| 8 | 34.3 | 47.7 | 66.0 | 84.8 | 89.6 |

At eight steps a model whose single answer is right a third of the time scores 89.6% at pass@10. The reason is the size of the answer space: with ten possible digits, a list of ten distinct answers contains the right one every time, so pass@10 saturates for any procedure that spreads its guesses. The metric is informative only when the answer space is large or when the k samples must be distinguished by a verifier or a vote; without one, a high pass@k says the correct answer is reachable, not that it was found. Here the success probabilities are the exact softmax probabilities (not estimates from n samples), so the pass@j values are the expectation of 1 - (1 - p)^j over problems, with no sampling bias.

## Reading the evidence

1. **Define the number of steps.** A reasoning score without the length of the chain behind it is hard to interpret. Here the same architecture scored 100% and 37% depending only on k.
2. **Compare against the right floor.** The prior of an answer-only model was 17 to 19%, not 10%. Real benchmarks have the same problem when answer formats are skewed (multiple choice, yes/no, small integers).
3. **Say how the sample was drawn.** pass@1, pass@k and majority vote answer different questions; the first measures one try, the second the reachable set, the third what a consistent majority says.
4. **Use fresh or held-out problems when training data is opaque.** The GSM1k authors did this with new problems and found model-dependent drops. A held-out split by construction is the toy version of the same control. Here it found nothing, which is also a result.
5. **A score on the final answer cannot show how it was derived.** Later parts examine traces and whether they can be trusted (Part 8).

## Limits

- A synthetic task with one operation family on a ten-symbol alphabet, and three small encoder models; no natural-language reasoning, no pretrained language model, no claim about frontier systems.
- 10,000 training steps for each model; longer training or a different learning rate could shift the position of the knee in each curve. Depth was varied with width fixed at 64, so depth is confounded with parameter count.
- Seed spread is large at the middle depths (up to about 7 points); differences of a few points between neighbouring cells are within noise.
- The held-out split removed only 20% of instances, and the models generalised across it, so the experiment does not demonstrate contamination. The GSM1k results above are the paper's, not reproduced here.
- Training times are contended (nine jobs at once) and are not a cost measurement.

Next part: chain of thought in the prompt, and what changes when the model is allowed to write its steps.

## Code and output

Training and evaluation (`rlib.py`):

```python
import os, sys, json, time, zlib, numpy as np, torch, torch.nn as nn, torch.nn.functional as F
# Task: a chain of k operations on a running value mod 10, evaluated left to right, e.g. "3+4*2-5=" -> ((3+4)*2-5) mod 10 = 9.
# One forward pass has to produce the final digit directly (no scratchpad).
V = list("0123456789+-*=") + ["<pad>"]; TOK = {c: i for i, c in enumerate(V)}; PAD = TOK["<pad>"]; KMAX = 8; L = 2 * KMAX + 2
KEY = np.random.default_rng(99).integers(1, 2 ** 62, L, dtype=np.uint64)
def gen(k, n, rng):                                                         # n instances with k operations, vectorised
    v = rng.integers(10, size=n); T = np.full((n, L), PAD, dtype=np.int64); T[:, 0] = v; cur = v.copy()
    for i in range(k):
        op = rng.integers(3, size=n); d = rng.integers(10, size=n); T[:, 1 + 2 * i] = 10 + op; T[:, 2 + 2 * i] = d
        cur = np.where(op == 0, (cur + d) % 10, np.where(op == 1, (cur - d) % 10, (cur * d) % 10))
    T[:, 1 + 2 * k] = TOK["="]; return T, cur
def held_out(T):                                                            # 20% of all instances never appear in training
    h = (T.astype(np.uint64) * KEY).sum(1); h ^= h >> np.uint64(29); h *= np.uint64(0x9E3779B97F4A7C15); h ^= h >> np.uint64(32); return h % np.uint64(5) == 0
def batch(n, rng, ks, train=True):
    X, Y = [], []; got = 0
    while got < n:
        kk = rng.choice(ks, size=n); T = np.zeros((0, L), np.int64); Yv = np.zeros(0, np.int64)
        for k in ks:
            m = int((kk == k).sum())
            if m: t, y = gen(k, m, rng); T = np.concatenate([T, t]); Yv = np.concatenate([Yv, y])
        keep = ~held_out(T) if train else held_out(T); X.append(T[keep]); Y.append(Yv[keep]); got += keep.sum()
    return torch.tensor(np.concatenate(X)[:n]), torch.tensor(np.concatenate(Y)[:n])
class Net(nn.Module):
    def __init__(s, depth, d=64, heads=4):
        super().__init__(); s.emb = nn.Embedding(len(V), d); s.pos = nn.Parameter(torch.randn(1, L, d) * 0.02)
        s.tr = nn.TransformerEncoder(nn.TransformerEncoderLayer(d, heads, 4 * d, 0.0, "gelu", batch_first=True, norm_first=True), depth, enable_nested_tensor=False); s.ln = nn.LayerNorm(d); s.head = nn.Linear(d, 10)
    def forward(s, x):
        h = s.tr(s.emb(x) + s.pos, src_key_padding_mask=(x == PAD)); m = (x != PAD).float(); last = (m.cumsum(1) == m.sum(1, keepdim=True)).float() * m   # read the '=' position
        return s.head(s.ln((h * last[..., None]).sum(1)))
def run(depth, seed, steps, bs=128):
    torch.manual_seed(seed); rng = np.random.default_rng(seed); net = Net(depth); opt = torch.optim.AdamW(net.parameters(), 1e-3, weight_decay=0.01)
    sched = torch.optim.lr_scheduler.OneCycleLR(opt, 1e-3, total_steps=steps, pct_start=0.1); ks = list(range(1, KMAX + 1)); t0 = time.time()
    for st in range(steps):
        x, y = batch(bs, rng, ks); loss = F.cross_entropy(net(x), y); opt.zero_grad(); loss.backward(); opt.step(); sched.step()
    net.eval(); res = {"depth": depth, "seed": seed, "steps": steps, "train_s": time.time() - t0, "params": sum(p.numel() for p in net.parameters()), "final_loss": loss.item(), "k": {}}
    erng = np.random.default_rng(1000 + seed)
    with torch.no_grad():
        for k in ks:
            x, y = batch(2000, erng, [k], train=False); x = x.numpy()
            if k == 1: x, idx = np.unique(x, axis=0, return_index=True); y = y[idx]                  # k=1 has only 60 held-out instances
            x, y = torch.tensor(x), torch.as_tensor(y); p = F.softmax(net(x), -1); pc = p[torch.arange(len(y)), y]
            tr_x, tr_y = batch(2000, erng, [k], train=True); acc_tr = (net(tr_x).argmax(1) == tr_y).float().mean().item()
            maj = float(np.bincount(y.numpy(), minlength=10).max() / len(y))                         # accuracy of always answering the most common digit
            res["k"][k] = {"n_heldout": len(x), "acc_heldout": (p.argmax(1) == y).float().mean().item(), "acc_train_dist": acc_tr, "majority": maj,
                           "pass_at": {str(j): float((1 - (1 - pc) ** j).mean()) for j in (1, 2, 4, 8, 10)}}
    return res
if __name__ == "__main__":
    torch.set_num_threads(int(os.environ.get("NT", 3))); steps = int(os.environ.get("STEPS", 6000)); shard, nsh = int(sys.argv[1]), int(sys.argv[2])
    jobs = [(d, s) for d in (2, 4, 8) for s in range(3)]; out = open(f"res_{shard}.jsonl", "a")
    for j, (d, s) in enumerate(jobs):
        if j % nsh == shard: r = run(d, s, steps); out.write(json.dumps(r) + "\n"); out.flush(); print(shard, d, s, round(r["train_s"]), flush=True)
```

Aggregated output (`agg1.py`):

```text
9 jobs; params by depth: {2: 102858, 4: 202826, 8: 402762} steps 10000
median train seconds (9 jobs concurrent): {2: 1318, 4: 1986, 8: 2590}
== accuracy on HELD-OUT instances (%), mean±sd over 3 seeds; last column: always answering the most common digit
k   n_heldout  depth 2         depth 4         depth 8         majority
1   60         100.0±0.0       100.0±0.0       100.0±0.0       16.7
2   2000       90.3±2.9        99.9±0.1        100.0±0.0       16.9
3   2000       57.6±0.6        83.8±3.6        97.1±2.1        18.6
4   2000       41.2±1.3        63.3±7.0        86.8±5.7        18.2
5   2000       35.6±1.1        48.3±6.3        73.6±5.2        17.2
6   2000       34.1±0.6        40.5±3.7        64.0±6.4        18.2
7   2000       34.2±1.7        38.6±1.7        56.8±5.5        18.9
8   2000       32.1±0.2        36.6±1.7        51.1±5.4        17.7
== accuracy on instances drawn from the TRAINING pool (seen or equivalent), depth 4 vs held-out
k=1  train-pool 100.0±0.0   held-out 100.0±0.0
k=2  train-pool 100.0±0.1   held-out 99.9±0.1
k=3  train-pool 83.8±3.2   held-out 83.8±3.6
k=4  train-pool 63.5±7.4   held-out 63.3±7.0
k=5  train-pool 47.4±7.4   held-out 48.3±6.3
k=6  train-pool 42.5±3.6   held-out 40.5±3.7
k=7  train-pool 38.6±0.5   held-out 38.6±1.7
k=8  train-pool 37.1±1.1   held-out 36.6±1.7
== pass@j from the answer distribution (depth 4, %), j samples; chance is j/10 for a uniform guess
k   pass@1    pass@2    pass@4    pass@8    pass@10 
1     99.8   100.0   100.0   100.0   100.0
2     98.9    99.9   100.0   100.0   100.0
3     79.3    86.2    91.9    96.3    97.4
4     57.2    68.6    80.7    91.4    93.9
5     44.0    57.2    73.1    88.3    92.0
6     37.8    51.4    69.2    86.8    91.1
7     35.9    49.4    67.5    85.9    90.5
8     34.3    47.7    66.0    84.8    89.6
```
