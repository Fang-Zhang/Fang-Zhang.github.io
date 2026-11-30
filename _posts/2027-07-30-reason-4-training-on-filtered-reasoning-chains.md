---
title: "Reasoning in LLMs, Explained (4/9): Self-Training on Right Answers Kept 91% Flawed Chains at 8 Steps and Reached 35%; Step-Checked Chains Reached 55%"
date: 2027-07-30 06:00:00 +1300
categories: [Tech, AI/ML]
tags: [LLM reasoning, STaR, rejection sampling, distillation, fine-tuning, Qwen, series]
description: "Part 4 of 9. Training a model on its own filtered reasoning chains (STaR, rejection-sampling fine-tuning) and on a teacher's chains: what the papers claim, and CPU experiments on a toy task and on Qwen2.5-0.5B."
---

## Where this sits

Part 3 paid for search at answer time: sample many chains, let a verifier choose. This part moves the cost to training time: keep the good chains, fine-tune the model on them, and the next sample is better without any search. Everything runs on one 32-core CPU with no GPU, so the experiments are a toy task with exact labels and a very small fine-tune of Qwen2.5-0.5B.

![Self-training on a toy task, and Qwen2.5-0.5B fine-tuned on chains](/assets/pic/reason-4-self-training.png)
_(a, b) Toy task, held-out problems, 3 seeds (mean and one standard deviation). (c) Share of kept chains that contain a wrong step. (d) Qwen2.5-0.5B-Instruct after fine-tuning, 200 GSM8K test problems, 95% Wilson intervals._

## Three recipes from the papers

- **STaR.** [Zelikman et al.](https://arxiv.org/abs/2203.14465) describe "a simple loop: generate rationales to answer many questions, prompted with a few rationale examples; if the generated answers are wrong, try again to generate a rationale given the correct answer; fine-tune on all the rationales that ultimately yielded correct answers; repeat." The second step, rationalization, means "for each problem that the model fails to answer correctly, we generate a new rationale by providing the model with the correct answer". On CommonsenseQA the paper reports that STaR "performs comparably to fine-tuning a 30× larger state-of-the-art language model". Its limitations section names the issue tested below: "settings with a high level of chance performance (e.g. binary decisions) yield many poor rationales, confounding the STaR approach. An open problem is how to filter bad reasoning in these settings." On sampling at higher temperature the authors write that it "substantially increases the likelihood of a correct answer despite incorrect reasoning, and training on bad or irrelevant reasoning prevents generalization".
- **Rejection-sampling fine-tuning.** [Yuan et al.](https://arxiv.org/abs/2308.01825): "RFT uses supervised models to generate and collect correct reasoning paths as augmented fine-tuning datasets", and "with augmented samples containing more distinct reasoning paths, RFT improves mathematical reasoning performance more". Combining samples from several models pushes LLaMA-7B "to an accuracy of 49.3% on GSM8K which outperforms the supervised fine-tuning (SFT) accuracy of 35.9% significantly".
- **Distillation from a teacher.** [Ho et al.](https://arxiv.org/abs/2212.10071) propose "Fine-tune-CoT, a method that generates reasoning samples from very large teacher models to fine-tune smaller models", and find that enriching the data with several distinct rationales per question gives "a substantial performance boost across datasets, even for very small models". [Magister et al.](https://arxiv.org/abs/2212.08410): "the accuracy of T5 XXL on GSM8K improves from 8.11% to 21.99% and 18.42% when finetuned on PaLM 540B and GPT-3 175B generated chains of thought, respectively".

All three keep a chain when its final answer matches the label. A final answer can match for the wrong reasons, and the more answers are possible by guessing, the more often that happens. The experiment measures how much it matters.

## Experiment 1: self-training with three different filters

The base model is the 2-layer scratchpad decoder from Parts 2 and 3, trained 1,500 steps on exact chains, so it is right on held-out problems 75.5%, 54.5%, 41.5% and 19.6% of the time (greedy, k = 2, 4, 6, 8 operations). Each round samples one chain at temperature 1 for 6,000 training prompts at each k from 1 to 8, keeps some of them, and fine-tunes the same model for 1,000 more steps on the kept chains; 6 rounds, 3 seeds. Three filters:

- **Outcome** (STaR, rejection sampling): keep the chain if its last value is right.
- **Process**: keep the chain only if every written value is right (this needs an exact step checker, which the toy has and real tasks mostly do not; Part 3's step verifier is the learned stand-in).
- **Exact chains**: the correct chain for the same prompts, an ideal teacher.

**Greedy accuracy (%) on held-out problems** (mean ± sd over 3 seeds; round 0 is the base model):

| k | Round | Outcome filter | Process filter | Exact chains |
|---|---|---|---|---|
| 4 | 0 | 54.5±10.2 | 54.5±10.2 | 54.5±10.2 |
| 4 | 1 | 63.5±17.5 | 89.7±17.4 | 99.9±0.1 |
| 4 | 2 | 74.3±21.9 | 97.8±2.3 | 100.0±0.0 |
| 4 | 4 | 83.8±24.2 | 100.0±0.0 | 100.0±0.0 |
| 4 | 6 | 91.1±14.5 | 98.7±2.2 | 100.0±0.0 |
| 8 | 0 | 19.6±3.7 | 19.6±3.7 | 19.6±3.7 |
| 8 | 1 | 20.8±6.2 | 17.9±7.6 | 91.7±11.6 |
| 8 | 2 | 21.2±6.3 | 30.1±24.1 | 100.0±0.0 |
| 8 | 4 | 29.5±19.2 | 56.9±42.4 | 100.0±0.0 |
| 8 | 6 | 34.6±27.7 | 55.3±39.2 | 100.0±0.0 |

The exact-chains column is ordinary supervised training and bounds what self-generated data can reach; it needs one round. Both self-training filters improve the model with no new labels beyond the final answers (and, for the process filter, the exact step checker). The gap between them is large at k=4 (91.1 against 98.7 after six rounds) and wider at 8 operations.

**Why the outcome filter lags.** Among chains kept by the outcome filter in round 1, the share containing at least one wrong step is 5% at k=2, 32% at k=4, 62% at k=6 and 91% at k=8. With ten possible final digits, a chain with a wrong step can still end on the right one. In round 1 at k=8, 16.4% of sampled chains have the right final digit but only about 1.5% have every step right, so the lucky chains outnumber the sound ones about ten to one. The model trains on them and the share falls only as it improves (75% of kept chains at k=8 still had a wrong step in round 6). Counting greedy chains where every step is right at k=8, round 0 has 4.2%, the outcome filter reaches 20.3±32.7% and the process filter 50.9±42.7%.

**The process filter starts with almost nothing.** At k=8 it keeps 1.7% of sampled chains in round 1 (about 100 of 6,000) and 65.3% in round 6, which is why it is slow to start there and then moves fast.

**Seed variance is the other result.** At k=8 the outcome filter took one seed from 23.7% to 66.5% and left the others at 18.4 to 20.1% and 16.7 to 17.2%. The process filter took one seed to 100.0% and the others to 38.7% and 27.1%. At k=6 two outcome-filter seeds reached 95.9% and 97.2% while the third reached 47.9%. Averages over three seeds hide that self-training either takes off or does not, depending on how many usable chains the first rounds produce.

## Experiment 2: Qwen2.5-0.5B on its own chains and on a teacher's

The training data are 300 GSM8K training problems (a different split from the 200 test problems of Part 2), with the Part 2 step-by-step prompt.

- **Teacher chains:** Qwen2.5-1.5B-Instruct, greedy. 231 correct, untruncated chains (the 1.5B model answers 77.7% of these training problems correctly).
- **Own chains:** Qwen2.5-0.5B-Instruct, 2 samples per problem at temperature 0.7 (33.7% of samples correct): 202 correct, untruncated chains from 147 problems, outcome filter only.

Each set fine-tunes a copy of Qwen2.5-0.5B-Instruct: full fine-tune, AdamW, learning rate 1e-5, batch of 8, 2 epochs, loss on the answer tokens only (26 to 29 optimizer steps per epoch, about 33 seconds per step on this CPU). Evaluation is greedy step-by-step decoding on the same 200 test problems as Part 2.

| Model | Accuracy | 95% interval | Tokens per answer | Truncated at 400 | Fixed / broken vs base |
|---|---|---|---|---|---|
| base | 29.5% | 23.6 to 36.2 | 194.7 | 2 | |
| fine-tuned on own correct chains | 33.0% | 26.9 to 39.8 | 228.5 | 15 | 29 / 22 |
| fine-tuned on 1.5B teacher chains | 27.5% | 21.8 to 34.1 | 197.0 | 7 | 28 / 32 |

Neither change is distinguishable from zero: the intervals overlap, and each model fixes about as many problems as it breaks (29 and 22 for the own-chains model, 28 and 32 for the teacher model). With about 200 chains and two epochs the fine-tune is too small to move a model that was already tuned on instruction and math data, and the experiment cannot show whether the recipes would work at the scale of the papers. The own-chains model produced longer answers and 15 truncated ones against 2.

## Limits

- The toy filter by step is exact. On GSM8K-style tasks no exact step checker exists, so a process filter needs a learned verifier like Part 3's, with its own errors.
- Three seeds with sd values of 20 to 40 points at k=6 and k=8: the ordering of the filters is clear on average at k=4 and suggestive at k=8.
- Each round samples one chain per prompt and continues training the same model; STaR re-fits from the original model every round and adds rationalization, which was not implemented here.
- A run took a median of about 49 minutes with nine toy runs and a Qwen job sharing the 32 cores, so the times are not a benchmark.
- The Qwen experiment has 300 training problems, one learning rate, one epoch count and one run per condition; its null result says nothing about larger datasets.
- Paper numbers are as reported by their authors and were not reproduced.

Next part: reinforcement learning with verifiable rewards, where the loop above runs online and the model is updated on every sampled chain, correct or not.

## Code and output

The self-training loop on the toy task (`rlib4.py`, built on the Part 2 and Part 3 code), then the Qwen generation and fine-tuning script (`qwen4.py`):

````python
# ---- rlib4.py ----
import os, sys, json, time, numpy as np, torch, torch.nn.functional as F
from rlib import KMAX, PAD, held_out
from rlib2 import LM, build, sample, pack, LT
from rlib3 import train_policy
# Self-training loop on the scratchpad task. Round: sample one chain per training prompt from the current model, keep some chains, fine-tune on the kept ones.
# "outcome": keep chains whose final answer is right (STaR / rejection sampling); "process": keep chains whose every step is right; "gold": exact chains for the same prompts (an ideal teacher).
def make_round(net, rng, variant, per_k):
    Ss, Ms, stat = [], [], {}
    for k in range(1, KMAX + 1):
        P, vals, ans = build(k, per_k * 2, rng); keep = ~held_out(P); P, vals, ans = P[keep][:per_k], vals[keep][:per_k], ans[keep][:per_k]
        with torch.no_grad(): ch = sample(net, torch.as_tensor(P), k, 1.0).numpy()
        fin = ch[:, -1] == ans; allok = (ch == vals).all(1)
        sel = {"outcome": fin, "process": allok, "gold": np.ones(len(P), bool)}[variant]; src = vals if variant == "gold" else ch
        S, M = pack(P[sel], src[sel], k); Ss.append(S); Ms.append(M)
        stat[k] = {"kept": float(sel.mean()), "wrong_steps_among_kept": float(1 - allok[sel].mean()) if sel.any() else None}
    return torch.as_tensor(np.concatenate(Ss)), torch.as_tensor(np.concatenate(Ms)), stat
@torch.no_grad()
def evaluate(net, erng, n_eval=1000):
    out = {}
    for k in (2, 4, 6, 8):
        P, vals, ans = build(k, n_eval * 3, erng); h = held_out(P); P, vals, ans = P[h][:n_eval], vals[h][:n_eval], ans[h][:n_eval]
        g = sample(net, torch.as_tensor(P), k, 0).numpy(); s = sample(net, torch.as_tensor(P), k, 1.0).numpy()
        out[k] = {"greedy": float((g[:, -1] == ans).mean()), "greedy_all_steps": float((g == vals).all(1).mean()), "sampled": float((s[:, -1] == ans).mean())}
    return out
def finetune(net, S, M, steps, seed, bs=128, lr=5e-4):
    g = torch.Generator().manual_seed(seed); opt = torch.optim.AdamW(net.parameters(), lr, weight_decay=0.01); net.train()
    for _ in range(steps):
        idx = torch.randint(0, len(S), (bs,), generator=g); x, m = S[idx], M[idx]; lg = net(x[:, :-1]); mm = m[:, :-1]; loss = F.cross_entropy(lg[mm], x[:, 1:][mm]); opt.zero_grad(); loss.backward(); opt.step()
    net.eval()
def run(seed, variant, rounds, ft_steps, base_steps, per_k):
    t0 = time.time(); base = train_policy(seed, base_steps); net = LM(2); net.load_state_dict(base.state_dict()); net.eval(); rng = np.random.default_rng(20 + seed); res = {"seed": seed, "variant": variant, "rounds": []}
    res["rounds"].append({"round": 0, "eval": evaluate(net, np.random.default_rng(700 + seed)), "stat": None})
    for r in range(1, rounds + 1):
        S, M, stat = make_round(net, rng, variant, per_k); finetune(net, S, M, ft_steps, seed * 100 + r); res["rounds"].append({"round": r, "n_kept": len(S), "eval": evaluate(net, np.random.default_rng(700 + seed)), "stat": stat})
    res["seconds"] = time.time() - t0; return res
if __name__ == "__main__":
    torch.set_num_threads(int(os.environ.get("NT", 4))); seed, variant = int(sys.argv[1]), sys.argv[2]
    r = run(seed, variant, int(os.environ.get("ROUNDS", 8)), int(os.environ.get("FT", 1000)), int(os.environ.get("BASE", 1500)), int(os.environ.get("PERK", 8000))); json.dump(r, open(f"st_{variant}_{seed}.json", "w")); print(seed, variant, round(r["seconds"]), flush=True)

# ---- qwen4.py ----
import os, sys, json, time, random, torch
from transformers import AutoTokenizer, AutoModelForCausalLM
from qwen import M, PR, extract, ok
torch.set_num_threads(int(os.environ.get("NT", 32))); NTRAIN = int(os.environ.get("NTRAIN", 300)); BS = int(os.environ.get("BS", 100))
def train_probs():                                           # GSM8K training questions, a different set from the 200 test questions of Part 2
    rows = [json.loads(l) for l in open("models/gsm8k_train.jsonl")]; random.Random(1).shuffle(rows); rows = rows[:NTRAIN]
    return [(r["question"], float(r["answer"].split("####")[-1].strip().replace(",", ""))) for r in rows]
def gen(size, ns, out):                                      # ns = 1: greedy; ns > 1: ns samples per problem at temperature 0.7
    tok = AutoTokenizer.from_pretrained(M[size], padding_side="left"); model = AutoModelForCausalLM.from_pretrained(M[size], dtype=torch.float32).eval(); probs = train_probs(); f = open(out, "w"); t0 = time.time(); bs = BS if ns == 1 else max(1, BS // ns)
    for i in range(0, len(probs), bs):
        chunk = probs[i:i + bs]; texts = [tok.apply_chat_template([{"role": "system", "content": PR["cot"]}, {"role": "user", "content": q}], tokenize=False, add_generation_prompt=True) for q, _ in chunk]
        enc = tok(texts, return_tensors="pt", padding=True); kw = dict(do_sample=True, temperature=0.7, top_p=0.95, num_return_sequences=ns) if ns > 1 else dict(do_sample=False)
        with torch.no_grad(): g = model.generate(**enc, max_new_tokens=400, pad_token_id=tok.pad_token_id, **kw)
        g = g[:, enc["input_ids"].shape[1]:]
        for j, (q, gold) in enumerate(chunk):
            rs = []
            for s in range(ns):
                ids = g[j * ns + s]; ids = ids[ids != tok.pad_token_id]; txt = tok.decode(ids, skip_special_tokens=True); rs.append({"text": txt, "pred": extract("cot", txt), "trunc": len(ids) >= 400})
            f.write(json.dumps({"q": q, "gold": gold, "samples": rs}) + "\n"); f.flush()
        print(size, ns, i + len(chunk), round(time.time() - t0), flush=True)
def finetune(src, dst, epochs=2, lr=1e-5, bs=8):            # keep chains with a correct, untruncated answer; loss on the assistant tokens only
    tok = AutoTokenizer.from_pretrained(M["0.5B"]); model = AutoModelForCausalLM.from_pretrained(M["0.5B"], dtype=torch.float32); data = []; seen = set()
    for l in open(src):
        r = json.loads(l)
        for s in r["samples"]:
            if ok(s["pred"], r["gold"]) and not s["trunc"] and (r["q"], s["text"]) not in seen:
                seen.add((r["q"], s["text"])); p = tok.apply_chat_template([{"role": "system", "content": PR["cot"]}, {"role": "user", "content": r["q"]}], tokenize=False, add_generation_prompt=True)
                a = tok(p)["input_ids"]; b = tok(s["text"] + "<|im_end|>")["input_ids"]; data.append((a + b, [-100] * len(a) + b))
    print("kept chains", len(data), flush=True); opt = torch.optim.AdamW(model.parameters(), lr=lr, weight_decay=0.0); model.train(); random.seed(0); step = 0; t0 = time.time()
    for ep in range(epochs):
        random.shuffle(data)
        for i in range(0, len(data), bs):
            opt.zero_grad(); tot = 0.0
            for m in range(0, bs, 2):                                  # micro-batches of 2 (memory), gradients summed over the batch of 8
                ch = data[i + m:i + m + 2]
                if not ch: break
                L = max(len(x) for x, _ in ch); ids = torch.full((len(ch), L), tok.pad_token_id); lab = torch.full((len(ch), L), -100); att = torch.zeros((len(ch), L), dtype=torch.long)
                for j, (x, y) in enumerate(ch): ids[j, :len(x)] = torch.tensor(x); lab[j, :len(y)] = torch.tensor(y); att[j, :len(x)] = 1
                loss = model(input_ids=ids, attention_mask=att, labels=lab).loss * len(ch) / min(bs, len(data) - i); loss.backward(); tot += loss.item()
            opt.step(); step += 1; print("ft", dst, ep, step, round(tot, 3), round(time.time() - t0), flush=True)
    model.save_pretrained(dst); tok.save_pretrained(dst)
if __name__ == "__main__":
    if sys.argv[1] == "gen": gen(sys.argv[2], int(sys.argv[3]), sys.argv[4])
    else: finetune(sys.argv[2], sys.argv[3])
````

Output (`agg6.py` for the toy task, `agg7.py` for the Qwen runs):

```text
== self-training on the scratchpad task: base model = 2 layers, 1,500 steps on exact chains; each round: sample 1 chain for 6,000 training prompts per k (k=1..8), keep some, fine-tune 1,000 steps; 3 seeds; greedy final-answer accuracy (%) on ~1,000 held-out problems per k
-- k=2
round  outcome-filtered   process-filtered   exact chains (teacher)
0      75.5±11.3          75.5±11.3          75.5±11.3        
1      84.0±13.9          97.8±3.8           100.0±0.0        
2      89.9±14.1          99.6±0.6           100.0±0.0        
3      92.5±11.9          99.9±0.1           100.0±0.0        
4      94.0±10.3          100.0±0.0          100.0±0.0        
5      97.8±3.7           99.9±0.1           100.0±0.0        
6      98.9±1.9           99.3±1.2           100.0±0.0        
-- k=4
round  outcome-filtered   process-filtered   exact chains (teacher)
0      54.5±10.2          54.5±10.2          54.5±10.2        
1      63.5±17.5          89.7±17.4          99.9±0.1         
2      74.3±21.9          97.8±2.3           100.0±0.0        
3      80.7±25.8          99.7±0.5           100.0±0.0        
4      83.8±24.2          100.0±0.0          100.0±0.0        
5      88.1±20.6          98.3±3.0           100.0±0.0        
6      91.1±14.5          98.7±2.2           100.0±0.0        
-- k=6
round  outcome-filtered   process-filtered   exact chains (teacher)
0      41.5±7.6           41.5±7.6           41.5±7.6         
1      46.7±10.6          76.9±31.8          99.9±0.2         
2      56.1±18.5          90.8±11.3          100.0±0.0        
3      65.4±23.3          99.5±0.9           100.0±0.0        
4      72.1±27.4          99.7±0.4           100.0±0.0        
5      77.8±28.9          97.8±3.8           100.0±0.0        
6      80.3±28.1          95.4±8.0           100.0±0.0        
-- k=8
round  outcome-filtered   process-filtered   exact chains (teacher)
0      19.6±3.7           19.6±3.7           19.6±3.7         
1      20.8±6.2           17.9±7.6           91.7±11.6        
2      21.2±6.3           30.1±24.1          100.0±0.0        
3      22.7±10.5          47.5±42.6          99.9±0.1         
4      29.5±19.2          56.9±42.4          100.0±0.0        
5      31.8±24.0          70.3±47.9          100.0±0.0        
6      34.6±27.7          55.3±39.2          100.0±0.0        
== greedy chains with every step correct (%), round 6 vs round 0
k=2: round 0 74.6±12.3   outcome 98.8±2.1   process 99.3±1.2   teacher 100.0±0.0
k=4: round 0 45.0±14.8   outcome 89.5±17.1   process 98.4±2.8   teacher 100.0±0.0
k=6: round 0 25.1±10.5   outcome 73.1±39.2   process 94.2±10.1   teacher 100.0±0.0
k=8: round 0 4.2±4.2   outcome 20.3±32.7   process 50.9±42.7   teacher 100.0±0.0
== what the filter keeps (round 1 / round 6, mean over seeds): fraction of sampled chains kept, and fraction of kept chains with at least one wrong step
outcome  k=1: kept 82.6% -> 99.6%   wrong steps among kept  0.0% ->  0.0%
outcome  k=2: kept 60.6% -> 95.4%   wrong steps among kept  5.2% ->  0.2%
outcome  k=4: kept 42.5% -> 83.7%   wrong steps among kept 32.0% ->  7.3%
outcome  k=6: kept 34.1% -> 68.6%   wrong steps among kept 61.7% -> 27.6%
outcome  k=8: kept 16.4% -> 27.0%   wrong steps among kept 90.6% -> 75.5%
process  k=1: kept 82.6% -> 99.8%   wrong steps among kept  0.0% ->  0.0%
process  k=2: kept 57.7% -> 99.7%   wrong steps among kept  0.0% ->  0.0%
process  k=4: kept 29.5% -> 97.2%   wrong steps among kept  0.0% ->  0.0%
process  k=6: kept 13.5% -> 95.7%   wrong steps among kept  0.0% ->  0.0%
process  k=8: kept  1.7% -> 65.3%   wrong steps among kept  0.0% ->  0.0%
kept chains per round (outcome, round 1 / round 6): 20731 35360 of 48000 sampled; median seconds per run 2913
== per seed, greedy accuracy (%) at round 0 -> 6, k=8 and k=6
k=6 outcome  seed 0: 44.8 -> 95.9  seed 1: 47.0 -> 97.2  seed 2: 32.8 -> 47.9
k=6 process  seed 0: 44.8 -> 100.0  seed 1: 47.0 -> 86.1  seed 2: 32.8 -> 100.0
k=8 outcome  seed 0: 23.7 -> 66.5  seed 1: 18.4 -> 20.1  seed 2: 16.7 -> 17.2
k=8 process  seed 0: 23.7 -> 100.0  seed 1: 18.4 -> 38.7  seed 2: 16.7 -> 27.1

== Qwen2.5-0.5B-Instruct fine-tuned on GSM8K training chains, evaluated with greedy step-by-step decoding on the same 200 test problems as Part 2
teacher data: Qwen2.5-1.5B greedy on 300 training problems: 231 correct chains (77.7% of problems)
self data: Qwen2.5-0.5B, 2 samples at temperature 0.7 on the same 300 problems: 202 correct chains from 147 problems (33.7% of samples correct)
model                          acc    95% interval   tokens  truncated  no-answer   gained / lost vs base
base (no fine-tuning)             29.5  [23.6, 36.2]   194.7       2         9   0 / 0
fine-tuned on own correct chains  33.0  [26.9, 39.8]   228.5      15         9   29 / 22
fine-tuned on 1.5B teacher chains  27.5  [21.8, 34.1]   197.0       7         5   28 / 32
```
