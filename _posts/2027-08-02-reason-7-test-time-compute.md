---
title: "Reasoning in LLMs, Explained (7/9): Qwen2.5-1.5B Scored 47.0% at 200 Tokens and 63.5% at 400"
date: 2027-08-02 06:00:00 +1300
categories: [Tech, AI/ML]
tags: [LLM reasoning, test-time compute, budget forcing, self-consistency, Qwen, series]
description: "How sample count and reasoning length change inference-time accuracy, with a CPU experiment on a toy model and Qwen2.5."
---

A model can spend more computation on a question in two different ways: generate several answers and select among them, or allow a single answer more room to develop. Both cost tokens. Neither guarantees a better answer.

The distinction matters when comparing reasoning systems. One 400-token chain is not the same experiment as four 100-token chains, and generating 64 answers is useful only if a selection rule can identify a good one. This post examines both choices using existing results from a toy decoder and Qwen2.5-Instruct. The experiments ran on a 32-core CPU without a GPU.

![Voting and reasoning budgets on toy models and Qwen2.5](/assets/pic/reason-7-test-time-compute.png)
_The toy panels show accuracy of voting on the final digit, averaged across three seeds. The Qwen panel shows accuracy on 200 GSM8K problems; shaded bands are 95% Wilson intervals. A budget limits the saved chain before a short forced-answer continuation, not total generated tokens._

## More compute is an allocation problem

[Snell et al.](https://arxiv.org/abs/2408.03314) study verifier-guided search and adaptive revision, finding that their effectiveness depends on problem difficulty. Their compute-optimal allocation improves efficiency by more than four times compared with their best-of-N baseline. That is a result for their models and evaluation, not a universal multiplier.

The [s1 paper](https://arxiv.org/abs/2501.19393) demonstrates another control: budget forcing. It can terminate a reasoning process early or append “Wait” to encourage the model to continue. The authors report that their fine-tuned s1-32B model rose from 50% to 57% on AIME24 with budget forcing. [L1](https://arxiv.org/abs/2503.04697) instead trains a model to follow length constraints specified in the prompt.

Longer is not always better. The [DeepSeek-R1 Thoughtology study](https://arxiv.org/abs/2504.07128) reports a problem-specific range of reasoning lengths in its math analysis, with longer chains sometimes less accurate. Length is therefore a resource to allocate and measure, not a proxy for reasoning quality.

## Several attempts: what voting buys

The toy task applies a sequence of operations to a running digit. A small decoder writes intermediate values and a final digit. For each of three seeds, 200 held-out prompts are evaluated with 64 samples per prompt at temperature 1. For smaller budgets, the table averages votes from random subsets of those same samples; ties go to the smaller digit. The RL models are the outcome-reward policies trained earlier in this series.

**Final-answer voting accuracy (%), mean over three seeds**

| Operations | Model | 1 sample | 8 samples | 64 samples | Gain, 1 to 64 |
|---|---|---:|---:|---:|---:|
| 4 | Base | 44.1 | 51.8 | 56.0 | +11.9 points |
| 4 | RL, group mean | 77.8 | 80.7 | 80.8 | +3.0 points |
| 4 | RL, GRPO advantage | 84.0 | 85.2 | 85.3 | +1.3 points |
| 6 | Base | 33.3 | 39.1 | 44.2 | +10.9 points |
| 6 | RL, group mean | 69.1 | 70.8 | 70.7 | +1.5 points |
| 6 | RL, GRPO advantage | 75.1 | 77.4 | 77.8 | +2.7 points |

For this toy, the base model benefits more from voting, although its accuracy remains lower than the RL models' accuracy. The smaller gains after RL are consistent with more concentrated samples, but the vote experiment does not measure concentration directly. Sixty-four samples also cost far more than one; the table counts samples, not wall-clock time or FLOPs.

At eight operations, voting offers little: base accuracy rises from 18.1% to 20.5%, and the group-mean RL model goes from 31.4% to 31.5%. Agreement is not the same as correctness. Nor is a vote the same as an oracle that checks whether *any* candidate is correct: the latter cannot choose an answer without a reliable checker.

## One attempt: cut the chain and force an answer

The second experiment reuses saved greedy step-by-step answers from Qwen2.5-0.5B-Instruct and Qwen2.5-1.5B-Instruct on the same 200 GSM8K test problems. For each budget B, the procedure keeps up to B tokens of the saved chain, appends “Therefore, the final answer is”, and allows at most 12 new tokens for an answer. If the original chain already ended within the budget, its original answer is kept instead.

This is a simple truncation-and-continuation probe, **not** a reproduction of s1's trained reasoning model or its full budget-forcing method. The chain is saved as text and retokenized before cutting; forced answers and finished chains also use different parsing rules. A chain that hit the original 400-token cap is forced to continue even at B=400.

**Accuracy on 200 problems; unfinished means the saved chain had to be forced to answer**

| Budget B | 0.5B accuracy | 0.5B unfinished | 1.5B accuracy | 1.5B unfinished |
|---:|---:|---:|---:|---:|
| 0 | 5.0% | 200 | 14.5% | 200 |
| 25 | 2.0% | 200 | 11.0% | 200 |
| 50 | 5.5% | 199 | 7.5% | 200 |
| 100 | 7.5% | 184 | 19.5% | 191 |
| 150 | 19.0% | 142 | 37.0% | 160 |
| 200 | 27.0% | 85 | 47.0% | 120 |
| 300 | 29.5% | 17 | 60.5% | 48 |
| 400 | 29.5% | 2 | 63.5% | 11 |

At 200 tokens, 120 of the 1.5B model's 200 chains still require a forced answer; accuracy is 47.0%, versus 63.5% at the 400-token setting. For the 0.5B model the corresponding figures are 85 unfinished and 27.0%, versus 29.5% at 400. The 300- and 400-token settings produce the same rounded 0.5B accuracy, but still intervene on different numbers of chains.

The early cuts also demonstrate a failure mode: a fragment of reasoning followed by a forced answer is not necessarily better than forcing an answer immediately. These are paired observations on the same test set, but the small differences between the earliest budgets are not established as reliable effects.

The unfinished counts support a practical diagnosis: a short budget interrupts many answers. They do **not** prove that extra reasoning caused every improvement. The continuation prompt, answer parser and whether the original answer is reused also change across conditions. No uninterrupted continuation beyond the saved 400-token cap was tested, so this experiment does not establish an optimum or reproduce overthinking.

## Choosing a budget

A useful deployment measurement records accuracy, latency and output length together, including the fraction of outputs that reach a token cap. Then compare a single longer chain with multiple shorter candidates at a stated budget and include the actual selection rule. A separate development set is needed to choose the budget; the test-set results above are descriptive and must not be used to claim a tuned optimum.

If many outputs hit the cap, raising it is a reasonable hypothesis to test, not a guaranteed fix. If a model already produces consistent answers, voting may add little. If it produces diverse answers but no reliable selector exists, additional samples may increase coverage without increasing usable accuracy.

## Reproduction

The scripts below are the ones used for the saved results. They depend on the earlier series files `rlib.py`, `rlib2.py`, `rlib3.py`, `qwen.py`, `agg3.py`, saved model checkpoints and the GSM8K inputs; they are not standalone. Save the blocks as separate files. `agg12.py` re-parses completed Qwen chains consistently with the earlier evaluation. The printed Qwen percentages below are its re-scored results, rather than the raw progress lines from the generation script.

`rlib8.py`:

````python
import os, sys, json, time, numpy as np, torch
from collections import Counter
from rlib import held_out
from rlib2 import LM, build, sample
from rlib3 import train_policy
# Majority vote over N temperature-1 samples (answer = final value), for the base model and the three RL models of Part 5, at 2, 4, 6 and 8 operations.
@torch.no_grad()
def votes(net, k, seed, NS=64, n_prompts=200, reps=10):
    P, vals, ans = build(k, n_prompts * 8, np.random.default_rng(900 + seed)); h = held_out(P); P, ans = P[h][:n_prompts], ans[h][:n_prompts]
    ch = sample(net, torch.as_tensor(np.repeat(P, NS, 0)), k, 1.0).numpy()[:, -1].reshape(len(P), NS); rng = np.random.default_rng(seed); out = {}
    for N in (1, 2, 4, 8, 16, 32, 64):
        acc = []
        for _ in range(reps if N < NS else 1):                                 # random subsets of N of the 64 samples; ties broken by the smaller digit
            sub = np.stack([row[rng.permutation(NS)[:N]] for row in ch]); acc.append(np.mean([np.bincount(s, minlength=10).argmax() == a for s, a in zip(sub, ans)]))
        out[N] = float(np.mean(acc))
    return out
if __name__ == "__main__":
    torch.set_num_threads(int(os.environ.get("NT", 3))); seed = int(sys.argv[1]); t0 = time.time(); res = {}
    models = {"base": train_policy(seed, 1500)}
    for kind in ("reinforce", "mean", "grpo"): net = LM(2); net.load_state_dict(torch.load(f"rl_{kind}_{seed}.pt")); models[kind] = net.eval()
    for name, net in models.items(): res[name] = {k: votes(net, k, seed) for k in (2, 4, 6, 8)}; print(seed, name, round(time.time() - t0), flush=True)
    json.dump(res, open(f"vote_{seed}.json", "w"))
````

`qwen7.py`:

````python
import os, sys, json, time, torch
from qwen import *
# Budget forcing on greedy step-by-step chains: cut the chain after B tokens, append "Therefore, the final answer is" and let the model write at most 12 tokens; chains already shorter than B keep their own answer.
BUD = [0, 25, 50, 100, 150, 200, 300, 400]
def main(size):
    tok = AutoTokenizer.from_pretrained(M[size], padding_side="left"); model = AutoModelForCausalLM.from_pretrained(M[size], torch_dtype=torch.float32).eval(); probs = load_probs()
    R = [json.loads(l) for l in open(f"qwen_{size}_cot.jsonl")]; assert len(R) == len(probs); out = open(f"budget_{size}.jsonl", "w"); t0 = time.time()
    for B in BUD:
        res = {}; todo = []
        for r in R:
            s = r["samples"][0]
            if s["ntok"] <= B and not s["trunc"]: res[r["i"]] = {"pred": s["pred"], "forced": False}
            else: todo.append(r)
        for c in range(0, len(todo), 10):
            ch = todo[c:c + 10]; texts = []
            for r in ch:
                ids = tok(r["samples"][0]["text"], add_special_tokens=False)["input_ids"][:B]; q = probs[r["i"]][0]
                texts.append(tok.apply_chat_template([{"role": "system", "content": PR["cot"]}, {"role": "user", "content": q}], tokenize=False, add_generation_prompt=True) + tok.decode(ids) + "\n\nTherefore, the final answer is ")
            enc = tok(texts, return_tensors="pt", padding=True)
            with torch.no_grad(): g = model.generate(**enc, max_new_tokens=12, do_sample=False, pad_token_id=tok.pad_token_id)
            for r, row in zip(ch, g[:, enc["input_ids"].shape[1]:]): res[r["i"]] = {"pred": extract("direct", tok.decode(row, skip_special_tokens=True)), "forced": True}
        acc = sum(ok(res[r["i"]]["pred"], r["gold"]) for r in R) / len(R); out.write(json.dumps({"budget": B, "acc": acc, "n_forced": len(todo), "preds": {str(k): v for k, v in res.items()}}) + "\n"); out.flush(); print(size, B, round(acc, 3), len(todo), round(time.time() - t0), flush=True)
if __name__ == "__main__": main(sys.argv[1])
````

`agg12.py`:

````python
import json, io, contextlib, os, numpy as np
with contextlib.redirect_stdout(io.StringIO()): import agg3
V = [json.load(open(f"vote_{s}.json")) for s in range(3)]; M = ("base", "reinforce", "mean", "grpo"); NS = ("1", "2", "4", "8", "16", "32", "64")
print("== Majority vote over N samples (temperature 1, final value), held-out prompts, accuracy % (mean of 3 seeds, 200 prompts per seed)")
for k in ("2", "4", "6", "8"):
    print(f"\n{k} operations\nmodel      " + "".join(f"{('N='+n):>8}" for n in NS))
    for m in M: print(f"{m:<10} " + "".join(f"{100*np.mean([v[m][k][n] for v in V]):8.1f}" for n in NS))
print("\nGain from voting, N=64 minus N=1 (points, mean of 3 seeds)")
for k in ("2", "4", "6", "8"): print(f"{k} ops: " + " ".join(f"{m}:{100*np.mean([v[m][k]['64'] - v[m][k]['1'] for v in V]):+.1f}" for m in M))
print("\n== Qwen2.5 greedy chain cut after B tokens, then 'Therefore, the final answer is' (200 GSM8K test problems)")
for size in ("0.5B", "1.5B"):
    f = f"budget_{size}.jsonl"
    if not os.path.exists(f): continue
    R0 = agg3.load(f"qwen_{size}_cot.jsonl"); probs = {r["i"]: r["gold"] for r in R0}; own = {r["i"]: r["samples"][0]["pred"] for r in R0}      # finished chains keep the answer re-parsed from their text, as in Part 2
    print(f"\n{size}\nbudget  accuracy  95% interval   chains still cut")
    for l in open(f):
        r = json.loads(l); c = sum(agg3.ok(own[int(i)] if not v["forced"] else v["pred"], probs[int(i)]) for i, v in r["preds"].items()); p = c / 200; lo, hi = agg3.wil(p, 200); print(f"{r['budget']:>6}  {100*p:7.1f}  [{lo:4.1f}, {hi:4.1f}]  {r['n_forced']:>5}")
````

```text
== Majority vote over N samples (temperature 1, final value), held-out prompts, accuracy % (mean of 3 seeds, 200 prompts per seed)

2 operations
model           N=1     N=2     N=4     N=8    N=16    N=32    N=64
base           62.1    61.4    69.3    71.6    73.9    75.1    75.7
reinforce      93.2    93.1    93.9    94.0    94.2    94.1    94.2
mean           89.5    89.3    90.5    90.9    90.9    91.0    90.8
grpo           91.9    92.4    93.3    93.8    93.8    93.9    93.8

4 operations
model           N=1     N=2     N=4     N=8    N=16    N=32    N=64
base           44.1    44.0    49.8    51.8    54.7    55.7    56.0
reinforce      77.5    77.2    78.6    78.8    78.7    78.8    79.0
mean           77.8    78.3    80.5    80.7    80.9    80.9    80.8
grpo           84.0    83.7    85.1    85.2    85.4    85.4    85.3

6 operations
model           N=1     N=2     N=4     N=8    N=16    N=32    N=64
base           33.3    32.4    35.3    39.1    41.3    42.2    44.2
reinforce      66.0    66.7    67.3    68.1    68.2    68.0    68.0
mean           69.1    68.3    70.1    70.8    71.0    70.9    70.7
grpo           75.1    74.8    77.3    77.4    78.2    77.9    77.8

8 operations
model           N=1     N=2     N=4     N=8    N=16    N=32    N=64
base           18.1    18.4    19.7    20.2    20.3    21.2    20.5
reinforce      27.0    26.6    27.0    26.5    26.6    26.6    26.3
mean           31.4    31.1    31.9    31.8    31.8    31.9    31.5
grpo           19.8    19.6    19.8    20.1    19.8    20.2    20.3

Gain from voting, N=64 minus N=1 (points, mean of 3 seeds)
2 ops: base:+13.6 reinforce:+1.0 mean:+1.3 grpo:+1.9
4 ops: base:+11.9 reinforce:+1.5 mean:+3.0 grpo:+1.3
6 ops: base:+10.9 reinforce:+2.1 mean:+1.5 grpo:+2.7
8 ops: base:+2.4 reinforce:-0.7 mean:+0.1 grpo:+0.5

== Qwen2.5 greedy chain cut after B tokens, then 'Therefore, the final answer is' (200 GSM8K test problems)

0.5B
budget  accuracy  95% interval   chains still cut
     0      5.0  [ 2.7,  9.0]    200
    25      2.0  [ 0.8,  5.0]    200
    50      5.5  [ 3.1,  9.6]    199
   100      7.5  [ 4.6, 12.0]    184
   150     19.0  [14.2, 25.0]    142
   200     27.0  [21.3, 33.5]     85
   300     29.5  [23.6, 36.2]     17
   400     29.5  [23.6, 36.2]      2

1.5B
budget  accuracy  95% interval   chains still cut
     0     14.5  [10.3, 20.0]    200
    25     11.0  [ 7.4, 16.1]    200
    50      7.5  [ 4.6, 12.0]    200
   100     19.5  [14.6, 25.5]    191
   150     37.0  [30.6, 43.9]    160
   200     47.0  [40.2, 53.9]    120
   300     60.5  [53.6, 67.0]     48
   400     63.5  [56.6, 69.9]     11
```

## Limits

- The toy has ten possible final digits, so a correct final answer can be reached by accident. Votes score outcomes, not whether every reasoning step is valid.
- Toy results are averages of three seeds; they do not establish that one RL advantage is generally better for test-time scaling.
- Qwen results use one deterministic saved chain per question, one forced-answer prompt and 200 problems. The budgets were evaluated on the same questions; the intervals shown in the figure are per-condition intervals, not a paired significance test.
- The 12-token forced continuation, text retokenization and differing answer parsers can affect the measurements. The B=400 setting still forces the originally truncated chains, so it is not identical to an unlimited baseline.
- The experiments count sample and token budgets, not measured inference costs. Paper results are the authors' reported results and were not reproduced here.
