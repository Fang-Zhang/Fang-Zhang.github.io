---
title: "Reasoning in LLMs, Explained (3/9): A Step-Level Verifier Lifted a Toy Policy From 41% to 74% on 4-Step Problems; a Weaker One Left It at 40%"
date: 2027-07-29 06:00:00 +1300
categories: [Tech, AI/ML]
tags: [LLM reasoning, verifiers, best-of-N, process reward model, tree of thoughts, Qwen, series]
description: "Part 3 of 9. Sampling many reasoning chains and picking one with a verifier: outcome versus process verifiers, step-level search, and CPU experiments on a toy task and on Qwen2.5 0.5B and 1.5B."
---

## Where this sits

Part 2 ended on a gap: for Qwen2.5-1.5B, 83% of problems had a correct chain among 5 samples, but majority voting reached 67.5%. The right answer was often present and not selected. This part covers the techniques that try to close that gap by scoring chains with a separate model, a verifier. The experiments run on one 32-core CPU with no GPU, so the verifiers are tiny models trained from scratch on a toy task, plus a test of Qwen models as zero-training scorers.

![Best-of-N with verifiers on the toy task, and Qwen scorers on GSM8K](/assets/pic/reason-3-verifiers.png)
_(a, b) Toy task, held-out problems, 3 seeds (each with its own policy and verifiers), error bars are one standard deviation. (c) Qwen2.5-1.5B chains from Part 2, 120 problems._

## What the papers established

- **Train a verifier, rank many samples.** [Cobbe et al.](https://arxiv.org/abs/2110.14168) propose "training verifiers to judge the correctness of model completions. At test time, we generate many candidate solutions and select the one ranked highest by the verifier", and report that verification "significantly improves performance on GSM8K".
- **Outcome versus process feedback.** [Uesato et al.](https://arxiv.org/abs/2211.14275) ask whether to supervise "the final result" (outcome-based) or "the reasoning process itself" (process-based), and track two metrics: the final-answer error rate and the trace error rate, "how often the model makes any mistake in its reasoning trace according to human annotators". Their best results improve the final-answer error rate from 16.8% to 12.7% and the reasoning error among final-answer-correct solutions from 14.0% to 3.4%.
- **Process reward models at scale.** [Lightman et al.](https://arxiv.org/abs/2305.20050) evaluate a reward model "by its ability to perform best-of-N search over uniformly sampled solutions from the generator", report that their process-supervised model "solves 78% of problems from a representative subset of the MATH test set", and release PRM800K, "the complete dataset of 800,000 step-level human feedback labels".
- **Search over steps.** [Yao et al.](https://arxiv.org/abs/2305.10601) frame reasoning as search over a tree of partial solutions where the model proposes and evaluates its own steps. On Game of 24, "GPT-4 with chain-of-thought prompting only solved 4% of tasks, our method achieved a success rate of 74%".

An outcome reward model (ORM) scores a finished chain and is trained on the final answer's correctness only. A process reward model (PRM) scores every step and needs a correctness label per step. Best-of-N samples N chains and returns the top-scored one; step-level search spends the same samples one step at a time and keeps the best candidate at each step.

## Experiment 1: verifiers on a task with exact labels

The task is the Part 1 chain (k operations modulo 10, held-out split by hash). The policy is the 2-layer scratchpad model from Part 2, but trained for 1,500 steps instead of 10,000 so that it makes mistakes: one sampled chain at temperature 1 is right 61.3% of the time at k=2, 40.9% at k=4, 35.9% at k=6 and 16.0% at k=8.

Verifier data: 20,000 chains sampled from the policy for each k from 1 to 8 (160,000 chains, 42.7% with a correct final answer). Labels come from the exact program: a step is labelled correct if it and every step before it are correct (PRM), and a chain is labelled correct if its last value is right (ORM). Both verifiers are 4-layer, width-64 causal transformers reading the prompt and the written values, with one output per value; the PRM is trained on every step, the ORM only on the last one, 20,000 steps each. A chain's PRM score is the product of its step probabilities. Evaluation uses about 550 to 580 held-out problems per k, 16 sampled chains per problem, 3 seeds.

**k=4: accuracy (%) when choosing one of N chains** (mean ± sd over 3 seeds):

| N | one chain | majority vote | ORM top-1 | PRM top-1 | any chain correct |
|---|---|---|---|---|---|
| 1 | 40.9±7.9 | 40.9±7.9 | 40.9±7.9 | 40.9±7.9 | 40.9±7.9 |
| 2 | 41.1±7.1 | 41.1±7.9 | 49.2±8.1 | 50.7±10.8 | 58.3±8.5 |
| 4 | 41.0±5.3 | 44.4±5.5 | 55.3±4.7 | 62.4±10.0 | 76.3±5.0 |
| 8 | 41.4±5.1 | 48.4±5.9 | 57.4±5.6 | 71.4±10.4 | 90.5±1.5 |
| 16 | 41.6±4.9 | 50.5±5.8 | 54.4±6.8 | 74.3±12.8 | 97.6±1.2 |

Reading the table: a vote gains 10 points by N=16, the ORM about 14 and then flattens, and the PRM gains 33 points and is still rising. The last column is the ceiling, 97.6%: nearly every problem has a correct chain among 16, so the verifier decides the result. At k=2 the same ordering holds at N=16 (vote 72.9, ORM 88.3, PRM 94.0 against 61.3 for one chain).

**Step-level search with the same PRM** keeps, at each step, the best of M sampled candidate values. For equal sampling effort, M candidates per step costs the same number of sampled values as best-of-N with N = M:

| M or N | step-level search | best-of-N, PRM |
|---|---|---|
| 2 | 60.4±7.6 | 50.7±10.8 |
| 4 | 72.1±11.8 | 62.4±10.0 |
| 8 | 77.7±12.1 | 71.4±10.4 |
| 16 | 70.6±14.1 | 74.3±12.8 |

Search is ahead by 6 to 10 points at M of 2 to 8, because an early mistake is discarded before later steps build on it. At 16 candidates per step it falls behind: the more candidates, the more often the PRM's own errors get picked.

**Where the verifier fails.** At k=8 the verifiers have nothing to hold on to. The ORM gains 10 points over one chain at N=16 (26.3±1.8 against 16.1), the PRM none (17.7±5.4), the vote 2.4, and step-level search none, while 81.5% of problems do have a correct chain among the 16. The data does not say why the ORM and PRM diverge here. One possible reason, untested: at 8 operations most policy chains are wrong somewhere, so the late-step PRM labels are mostly negative.

**A weaker verifier makes best-of-N worse as N grows.** The first run used 2-layer verifiers, 8,000 steps and 64,000 chains. At k=4 the ORM goes 42.7, 41.4, 39.7, 36.1 for N = 2, 4, 8, 16, below the 40.0 of one chain, and the PRM peaks at 45.2 (N=4) and falls to 40.0 at N=16; the vote still rises to 49.8. Choosing the maximum of more noisy scores favours the chains the verifier is most wrong about, so a verifier has to be accurate where the generator is wrong, not on average.

## Experiment 2: Qwen models as scorers, with no training

No GSM8K reward model is available here and training one on CPU is out of reach, so the 5 sampled chains per problem from Part 2 were scored with Qwen2.5 models used as they are, and the top-scored chain was taken. Two scorers: the mean token log-probability of the chain under the generator itself, and a judge prompt ("Is the final answer of the proposed solution correct? Reply with only Yes or No.") scored as P(Yes) minus P(No). The AUC is the chance that a random correct chain scores above a random wrong one (pooled over all chains).

| Generator | n | One sample | Majority vote | Own log-prob top-1 | Judge top-1 | Any of 5 correct |
|---|---|---|---|---|---|---|
| 0.5B | 100 | 24.4 | 39.0 | 34.0 (AUC 0.68) | 0.5B judge 30.0 (0.69); 1.5B judge 35.0 (0.79) | 54.0 |
| 1.5B | 120 | 56.2 | 67.5 | 61.7 (AUC 0.69) | 1.5B judge 61.7 (0.75) | 83.3 |

Every scorer carries some signal (AUC 0.68 to 0.79) and beats a single sample, and a judge three times the generator's size does better than the generator judging itself (35.0 against 30.0, AUC 0.79 against 0.69). None beats the vote. With 100 to 120 problems the 95% interval around a top-1 accuracy is about 18 points wide (for example 26.4 to 44.7 for the 1.5B judge), so the ranking of the scorers is not established; the vote's lead of 4 to 9 points is suggestive only.

## What the experiments say

- The verifier sets the ceiling. The same 16 chains give 41.6% by chance, 50.5% by vote, 54.4% with an ORM, 74.3% with a PRM and 97.6% at the oracle.
- Verifier accuracy has to hold where the generator is weak: at k=8, the hardest operating point, the best selector gained 10 points and the step-level search gained nothing.
- More samples help only if the scorer is good enough; below that, best-of-N declines.
- Generic models used as judges are a weak verifier on GSM8K. The reported gains in the papers come from verifiers trained on labelled solutions (Cobbe et al.) or step annotations (Lightman et al.).

## Limits

- The toy labels are exact and free. The papers pay for human step annotation or run learned reward models whose labels are noisy; none of that is simulated here.
- The policy was under-trained on purpose, and each seed has its own policy, so the ± combines policy and verifier variation (the single-chain accuracy alone varies by 4 to 8 points across seeds).
- The step-level search and the best-of-N comparison hold the number of sampled values equal and not the number of verifier calls or wall-clock time.
- The ORM/PRM split at k=8 was not investigated further. The 4-layer verifiers were trained for about 3 hours per seed on CPU with three seeds and a Qwen job sharing the cores, so no timing is reported.
- The Qwen scorer tests use one judge prompt, 100 and 120 problems, and the first problems of the Part 2 sample; the 1.5B generator's chains are the 120 completed in Part 2.
- Tree of Thoughts, Cobbe et al. and Lightman et al. were not reproduced; their numbers are quoted from the papers.

Next part: using verified chains as training data for the model itself, so the search cost is paid once.

## Code and output

Policy, verifiers and the evaluation (`rlib3.py`, builds on the Part 2 scratchpad model), then the Qwen scorers (`judge.py`):

```python
# ---- rlib3.py ----
import os, sys, json, time, numpy as np, torch, torch.nn as nn, torch.nn.functional as F
from rlib import KMAX, PAD, held_out
from rlib2 import LM, build, sample, LT, batch as sp_batch
# Policy: the scratchpad model from Part 2, deliberately under-trained so that it makes mistakes. Verifiers: same architecture, one logit per written value.
class Ver(LM):
    def __init__(s, depth): super().__init__(depth); s.head = nn.Linear(64, 1)
VD = int(os.environ.get("VDEPTH", 2))                                  # verifier depth
def train_policy(seed, steps, bs=128):
    torch.manual_seed(seed); rng = np.random.default_rng(seed); net = LM(2); opt = torch.optim.AdamW(net.parameters(), 1e-3, weight_decay=0.01); ks = list(range(1, KMAX + 1))
    sched = torch.optim.lr_scheduler.OneCycleLR(opt, 1e-3, total_steps=steps, pct_start=0.1)
    for _ in range(steps):
        S, M = sp_batch(bs, rng, ks); lg = net(S[:, :-1]); m = M[:, :-1]; loss = F.cross_entropy(lg[m], S[:, 1:][m]); opt.zero_grad(); loss.backward(); opt.step(); sched.step()
    return net.eval()
def seqs(P, vals, k):                                       # prompt + written values, padded to LT; the value i sits at position 2k+2+i
    n = len(P); S = torch.full((n, LT), PAD, dtype=torch.long); S[:, :2 * k + 2] = torch.as_tensor(P)[:, :2 * k + 2]; S[:, 2 * k + 2:3 * k + 2] = torch.as_tensor(vals); return S
@torch.no_grad()
def make_pool(policy, rng, per_k):
    Ss, Ks, PC, FC = [], [], [], []
    for k in range(1, KMAX + 1):
        P, vals, ans = build(k, per_k * 2, rng); keep = ~held_out(P); P, vals, ans = P[keep][:per_k], vals[keep][:per_k], ans[keep][:per_k]
        ch = sample(policy, torch.as_tensor(P), k, 1.0).numpy(); ok = (ch == vals); pc = np.cumprod(ok, 1); Ss.append(seqs(P, ch, k)); Ks += [k] * len(P)
        pcf = np.zeros((len(P), KMAX), np.float32); pcf[:, :k] = pc; PC.append(pcf); FC.append((ch[:, -1] == ans).astype(np.float32))
    return torch.cat(Ss), torch.tensor(Ks), torch.tensor(np.concatenate(PC)), torch.tensor(np.concatenate(FC))
def train_ver(S, K, PC, FC, kind, steps, seed, bs=128):
    torch.manual_seed(seed); net = Ver(VD); opt = torch.optim.AdamW(net.parameters(), 1e-3, weight_decay=0.01); sched = torch.optim.lr_scheduler.OneCycleLR(opt, 1e-3, total_steps=steps, pct_start=0.1); g = torch.Generator().manual_seed(seed)
    for _ in range(steps):
        idx = torch.randint(0, len(S), (bs,), generator=g); x, k = S[idx], K[idx]; lg = net(x)[..., 0]; pos = 2 * k[:, None] + 2 + torch.arange(KMAX)[None]; valid = torch.arange(KMAX)[None] < k[:, None]
        pl = lg.gather(1, pos.clamp(max=LT - 1))                         # logits at the value positions, shape (bs, KMAX)
        if kind == "prm": loss = F.binary_cross_entropy_with_logits(pl[valid], PC[idx][valid])
        else: last = pl.gather(1, (k - 1)[:, None])[:, 0]; loss = F.binary_cross_entropy_with_logits(last, FC[idx])
        opt.zero_grad(); loss.backward(); opt.step(); sched.step()
    return net.eval()
@torch.no_grad()
def score(net, P, ch, k):                                            # ch: (n, N, k) -> sigmoid logits at every value position, (n, N, k)
    n, N, _ = ch.shape; S = seqs(np.repeat(P, N, 0), ch.reshape(n * N, k), k); lg = net(S)[..., 0]; return torch.sigmoid(lg[:, 2 * k + 2:3 * k + 2]).reshape(n, N, k)
@torch.no_grad()
def guided(policy, prm, P, k, M):                                    # step-level search: M candidate next values per step, keep the one the PRM likes best
    x = torch.as_tensor(P)[:, :2 * k + 2].clone(); n = len(x)
    for _ in range(k):
        cand = torch.multinomial(F.softmax(policy(x)[:, -1, :10], -1), M, replacement=True); xs = torch.cat([x[:, None].expand(n, M, x.shape[1]), cand[..., None]], 2).reshape(n * M, -1)
        pad = torch.full((n * M, LT - xs.shape[1]), PAD, dtype=torch.long); sc = torch.sigmoid(prm(torch.cat([xs, pad], 1))[..., 0][:, xs.shape[1] - 1]).reshape(n, M)
        x = torch.cat([x, cand.gather(1, sc.argmax(1, keepdim=True))], 1)
    return x[:, 2 * k + 2:]
def run(seed, pol_steps, ver_steps, per_k=6000, n_eval=1000, NMAX=16):
    t0 = time.time(); torch.manual_seed(seed); rng = np.random.default_rng(10 + seed); policy = train_policy(seed, pol_steps); S, K, PC, FC = make_pool(policy, rng, per_k)
    prm = train_ver(S, K, PC, FC, "prm", ver_steps, seed); orm = train_ver(S, K, PC, FC, "orm", ver_steps, seed + 100)
    res = {"seed": seed, "pol_steps": pol_steps, "ver_steps": ver_steps, "pool": len(S), "pool_final_acc": FC.mean().item(), "train_s": time.time() - t0, "k": {}}; erng = np.random.default_rng(500 + seed)
    for k in (2, 4, 6, 8):
        P, vals, ans = build(k, n_eval * 3, erng); h = held_out(P); P, vals, ans = P[h][:n_eval], vals[h][:n_eval], ans[h][:n_eval]; n = len(P)
        torch.manual_seed(900 + k); ch = torch.stack([sample(policy, torch.as_tensor(P), k, 1.0) for _ in range(NMAX)], 1).numpy()         # (n, N, k)
        correct = (ch[:, :, -1] == ans[:, None]); o = score(orm, P, torch.as_tensor(ch), k)[:, :, -1].numpy(); pr = score(prm, P, torch.as_tensor(ch), k).numpy()
        r = {"n": n, "greedy": (sample(policy, torch.as_tensor(P), k, 0)[:, -1].numpy() == ans).mean().item(), "bon": {}}
        for N in (1, 2, 4, 8, 16):
            c = correct[:, :N]; vote = np.array([np.bincount(ch[i, :N, -1], minlength=10).argmax() for i in range(n)]); ar = np.arange(n)
            r["bon"][N] = {"random": c.mean().item(), "vote": (vote == ans).mean().item(), "orm": c[ar, o[:, :N].argmax(1)].mean().item(), "prm_prod": c[ar, pr[:, :N].prod(2).argmax(1)].mean().item(),
                           "prm_min": c[ar, pr[:, :N].min(2).argmax(1)].mean().item(), "oracle": c.any(1).mean().item()}
        r["guided"] = {M: (guided(policy, prm, P, k, M)[:, -1].numpy() == ans).mean().item() for M in (2, 4, 8, 16)}; res["k"][k] = r
    return res
if __name__ == "__main__":
    torch.set_num_threads(int(os.environ.get("NT", 8))); seed = int(sys.argv[1]); r = run(seed, int(os.environ.get("POL", 2000)), int(os.environ.get("VER", 6000)), per_k=int(os.environ.get("PERK", 6000)))
    r["verifier_depth"] = VD; json.dump(r, open(f"ver{os.environ.get('TAG', '')}_{seed}.json", "w")); print(seed, round(r["train_s"]), r["pool_final_acc"], flush=True)

# ---- judge.py ----
import os, sys, json, time, torch
from transformers import AutoTokenizer, AutoModelForCausalLM
from qwen import load_probs, M, PR
torch.set_num_threads(int(os.environ.get("NT", 32)))
# usage: python judge.py <judge model size> <generator size> <mode: yes|lp> <n problems>
def main(js, gs, mode, n, BS=8):
    tok = AutoTokenizer.from_pretrained(M[js], padding_side="left" if mode == "yes" else "right"); model = AutoModelForCausalLM.from_pretrained(M[js], dtype=torch.float32).eval()
    probs = load_probs(); rows = [json.loads(l) for l in open(f"qwen_{gs}_sc.jsonl")][:n]; items = [(i, s, r["samples"][s]["text"]) for i, r in enumerate(rows) for s in range(5)]; items.sort(key=lambda t: len(t[2]))
    yes, no = tok.encode("Yes")[0], tok.encode("No")[0]; out = {}; t0 = time.time()
    for b in range(0, len(items), BS):
        chunk = items[b:b + BS]
        if mode == "yes":
            texts = [tok.apply_chat_template([{"role": "user", "content": f"Problem: {probs[i][0]}\n\nProposed solution:\n{t}\n\nIs the final answer of the proposed solution correct? Reply with only Yes or No."}], tokenize=False, add_generation_prompt=True) for i, s, t in chunk]
            enc = tok(texts, return_tensors="pt", padding=True)
            with torch.no_grad(): lg = model(**enc).logits[:, -1].float()
            sc = (lg[:, yes] - lg[:, no]).tolist()
        else:
            pre = [tok.apply_chat_template([{"role": "system", "content": PR["cot"]}, {"role": "user", "content": probs[i][0]}], tokenize=False, add_generation_prompt=True) for i, s, t in chunk]
            pi = [tok(p)["input_ids"] for p in pre]; ci = [tok(t)["input_ids"] for _, _, t in chunk]; L = max(len(a) + len(c) for a, c in zip(pi, ci))
            ids = torch.full((len(chunk), L), tok.pad_token_id); att = torch.zeros((len(chunk), L), dtype=torch.long)
            for j, (a, c) in enumerate(zip(pi, ci)): ids[j, :len(a) + len(c)] = torch.tensor(a + c); att[j, :len(a) + len(c)] = 1
            with torch.no_grad(): lp = torch.log_softmax(model(input_ids=ids, attention_mask=att).logits.float(), -1)
            sc = [lp[j, len(a) - 1:len(a) + len(c) - 1].gather(1, torch.tensor(c)[:, None]).mean().item() for j, (a, c) in enumerate(zip(pi, ci))]
        for (i, s, _), v in zip(chunk, sc): out[f"{i}_{s}"] = v
        if (b // BS) % 10 == 0: print(js, gs, mode, b + len(chunk), len(items), round(time.time() - t0), flush=True)
    json.dump(out, open(f"judge_{js}_{gs}_{mode}.json", "w"))
if __name__ == "__main__": main(sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4]))
```

Output (`agg4.py` for the toy task, first the 4-layer verifiers and then the 2-layer ablation; `agg5.py` for the Qwen scorers):

```text
##### big: 3 seeds; policy 2 layers trained 1500 steps (under-trained on purpose); verifiers: 4 layers, 20,000 steps, 160,000 sampled chains; pool final-answer accuracy 42.7±6.3; median wall-clock 11655 s
== k=2 operations, 569 held-out problems per seed, 16 sampled chains per problem at temperature 1; greedy chain accuracy 75.3±8.3
N    random        majority vote  ORM top-1     PRM top-1     any correct
1    61.3±6.5      61.3±6.5       61.3±6.5      61.3±6.5      61.3±6.5
2    61.5±6.7      62.7±5.7       76.4±4.2      76.5±4.7      78.1±4.7
4    61.3±7.8      68.6±8.3       87.8±0.8      88.9±2.3      91.9±2.0
8    60.6±8.1      70.6±7.7       90.5±3.2      94.6±1.1      98.2±0.3
16   60.4±8.6      72.9±9.4       88.3±3.9      94.0±1.1      100.0±0.0
step-level search with the PRM, M candidates per step:  M=2: 79.6±5.4  M=4: 92.8±0.2  M=8: 95.0±0.9  M=16: 92.5±1.6
== k=4 operations, 567 held-out problems per seed, 16 sampled chains per problem at temperature 1; greedy chain accuracy 52.8±7.8
N    random        majority vote  ORM top-1     PRM top-1     any correct
1    40.9±7.9      40.9±7.9       40.9±7.9      40.9±7.9      40.9±7.9
2    41.1±7.1      41.1±7.9       49.2±8.1      50.7±10.8     58.3±8.5
4    41.0±5.3      44.4±5.5       55.3±4.7      62.4±10.0     76.3±5.0
8    41.4±5.1      48.4±5.9       57.4±5.6      71.4±10.4     90.5±1.5
16   41.6±4.9      50.5±5.8       54.4±6.8      74.3±12.8     97.6±1.2
step-level search with the PRM, M candidates per step:  M=2: 60.4±7.6  M=4: 72.1±11.8  M=8: 77.7±12.1  M=16: 70.6±14.1
== k=6 operations, 580 held-out problems per seed, 16 sampled chains per problem at temperature 1; greedy chain accuracy 43.6±7.9
N    random        majority vote  ORM top-1     PRM top-1     any correct
1    35.9±5.9      35.9±5.9       35.9±5.9      35.9±5.9      35.9±5.9
2    34.2±5.9      36.1±5.3       38.6±7.0      38.7±8.3      50.1±6.8
4    34.4±5.5      38.0±6.4       41.4±6.5      43.6±9.8      69.0±5.5
8    34.6±5.9      40.8±7.5       41.7±5.6      45.6±11.3     86.3±3.8
16   34.4±5.4      41.8±7.2       40.1±4.3      46.1±9.7      96.5±1.5
step-level search with the PRM, M candidates per step:  M=2: 42.4±7.1  M=4: 45.8±9.1  M=8: 42.6±11.5  M=16: 36.4±10.0
== k=8 operations, 551 held-out problems per seed, 16 sampled chains per problem at temperature 1; greedy chain accuracy 19.1±5.7
N    random        majority vote  ORM top-1     PRM top-1     any correct
1    16.0±3.6      16.0±3.6       16.0±3.6      16.0±3.6      16.0±3.6
2    16.2±3.7      17.6±3.5       19.5±4.9      15.4±4.2      27.5±5.5
4    16.2±2.8      18.4±3.1       23.5±2.2      16.2±4.1      44.7±3.5
8    16.4±3.4      19.2±5.0       24.7±2.3      18.2±5.1      63.9±4.0
16   16.1±3.8      18.5±5.0       26.3±1.8      17.7±5.4      81.5±3.1
step-level search with the PRM, M candidates per step:  M=2: 16.4±4.3  M=4: 17.7±5.6  M=8: 16.9±3.0  M=16: 16.1±2.1
##### weak: 3 seeds; policy 2 layers trained 1500 steps (under-trained on purpose); verifiers: 2 layers, 8,000 steps, 64,000 sampled chains; pool final-answer accuracy 42.1±6.7; median wall-clock 1162 s
== k=2 operations, 569 held-out problems per seed, 16 sampled chains per problem at temperature 1; greedy chain accuracy 70.8±14.8
N    random        majority vote  ORM top-1     PRM top-1     any correct
1    60.0±8.7      60.0±8.7       60.0±8.7      60.0±8.7      60.0±8.7
2    59.6±9.0      60.3±8.4       62.2±5.2      67.9±7.2      76.7±7.0
4    59.4±9.6      66.0±10.4      60.1±2.7      71.0±6.7      90.3±3.7
8    58.7±9.7      67.7±9.2       55.6±3.1      69.2±4.7      97.1±0.7
16   58.9±10.2     70.3±11.8      50.9±4.8      64.8±5.0      99.5±0.3
step-level search with the PRM, M candidates per step:  M=2: 68.0±10.9  M=4: 70.6±8.5  M=8: 68.1±7.7  M=16: 60.6±4.9
== k=4 operations, 567 held-out problems per seed, 16 sampled chains per problem at temperature 1; greedy chain accuracy 51.5±9.5
N    random        majority vote  ORM top-1     PRM top-1     any correct
1    40.0±6.7      40.0±6.7       40.0±6.7      40.0±6.7      40.0±6.7
2    40.5±6.5      40.4±7.8       42.7±4.1      43.1±7.6      57.1±8.2
4    40.4±5.5      44.1±6.5       41.4±1.8      45.2±6.2      75.4±5.8
8    40.9±5.1      47.2±6.6       39.7±0.5      43.0±4.0      90.8±2.2
16   41.0±4.7      49.8±5.8       36.1±1.7      40.0±4.1      97.1±1.0
step-level search with the PRM, M candidates per step:  M=2: 44.7±5.0  M=4: 42.0±6.9  M=8: 38.7±6.7  M=16: 34.0±5.1
== k=6 operations, 580 held-out problems per seed, 16 sampled chains per problem at temperature 1; greedy chain accuracy 44.8±7.5
N    random        majority vote  ORM top-1     PRM top-1     any correct
1    36.5±5.8      36.5±5.8       36.5±5.8      36.5±5.8      36.5±5.8
2    34.5±4.5      36.7±4.0       34.9±2.5      35.6±3.7      50.0±5.0
4    34.8±4.5      38.7±4.8       34.3±1.2      36.0±1.5      70.0±4.7
8    35.1±4.5      41.3±5.5       32.6±0.7      35.4±3.0      87.6±2.8
16   34.9±4.0      42.8±5.9       29.9±1.4      33.2±1.6      97.0±0.4
step-level search with the PRM, M candidates per step:  M=2: 33.7±6.6  M=4: 33.1±6.9  M=8: 29.8±2.0  M=16: 23.3±4.8
== k=8 operations, 551 held-out problems per seed, 16 sampled chains per problem at temperature 1; greedy chain accuracy 18.1±6.6
N    random        majority vote  ORM top-1     PRM top-1     any correct
1    17.0±3.3      17.0±3.3       17.0±3.3      17.0±3.3      17.0±3.3
2    17.1±3.4      18.0±3.6       19.7±4.3      17.7±4.0      29.0±5.1
4    17.3±2.6      18.9±4.3       20.4±3.0      17.3±3.1      46.3±3.4
8    17.1±3.3      19.9±4.0       21.2±3.1      17.9±3.9      64.7±4.5
16   16.7±3.5      19.5±5.0       21.1±2.4      17.3±3.8      82.7±3.2
step-level search with the PRM, M candidates per step:  M=2: 16.7±4.1  M=4: 17.0±2.1  M=8: 16.3±2.0  M=16: 16.5±1.2

== choosing one of 5 sampled chains (temperature 0.7) with a Qwen model as scorer; first n problems of the Part 2 sample
generator 0.5B, scorer 0.5B [mean token log-prob of the chain under the generator itself], n=100: one sample 24.4  vote of 5 39.0  scorer top-1 34.0 [25.5, 43.7]  any of 5 correct 54.0  AUC(correct vs wrong chains) 0.68
generator 0.5B, scorer 1.5B [P(Yes)-P(No) for 'is the final answer correct?'], n=100: one sample 24.4  vote of 5 39.0  scorer top-1 35.0 [26.4, 44.7]  any of 5 correct 54.0  AUC(correct vs wrong chains) 0.79
generator 0.5B, scorer 0.5B [P(Yes)-P(No) for 'is the final answer correct?'], n=100: one sample 24.4  vote of 5 39.0  scorer top-1 30.0 [21.9, 39.6]  any of 5 correct 54.0  AUC(correct vs wrong chains) 0.69
generator 1.5B, scorer 1.5B [mean token log-prob of the chain under the generator itself], n=120: one sample 56.2  vote of 5 67.5  scorer top-1 61.7 [52.7, 69.9]  any of 5 correct 83.3  AUC(correct vs wrong chains) 0.69
generator 1.5B, scorer 1.5B [P(Yes)-P(No) for 'is the final answer correct?'], n=120: one sample 56.2  vote of 5 67.5  scorer top-1 61.7 [52.7, 69.9]  any of 5 correct 83.3  AUC(correct vs wrong chains) 0.75
```
