---
title: "Reasoning in LLMs, Explained (2/9): Writing the Steps Took Qwen2.5-1.5B From 15% to 63.5% on GSM8K and a 2-Layer Toy From 32% to 100%"
date: 2027-07-28 06:00:00 +1300
categories: [Tech, AI/ML]
tags: [LLM reasoning, chain of thought, self-consistency, PAL, Qwen, GSM8K, series]
description: "Part 2 of 9. Chain-of-thought prompting, zero-shot CoT, self-consistency and program-aided reasoning: what each does, why writing steps helps, and CPU experiments on a toy task and on Qwen2.5 0.5B and 1.5B."
---

## Where this sits

Part 1 measured how a single forward pass runs out of steps. This part covers the cheapest fix, which needs no training at all: let the model write the steps before the answer. Everything below runs on one 32-core CPU with no GPU, so the Qwen experiments use the two smallest open models and a few hundred problems. They illustrate the mechanisms; they are not benchmark results.

![Toy task with and without written steps, and Qwen2.5 on GSM8K](/assets/pic/reason-2-chain-of-thought.png)
_(a) The Part 1 chain task: 3 seeds, error bars are one standard deviation. (b) Qwen2.5-0.5B-Instruct and 1.5B-Instruct on random GSM8K test problems; error bars are 95% Wilson intervals._

## Four techniques, from the papers

- **Chain-of-thought prompting.** [Wei et al.](https://arxiv.org/abs/2201.11903) define a chain of thought as "a series of intermediate reasoning steps" and show that a few exemplars containing such steps elicit it: "prompting a PaLM 540B with just eight chain-of-thought exemplars achieves state-of-the-art accuracy on the GSM8K benchmark of math word problems, surpassing even finetuned GPT-3 with a verifier". They describe the ability as emerging in sufficiently large models.
- **Zero-shot chain of thought.** [Kojima et al.](https://arxiv.org/abs/2205.11916) show that "adding 'Let's think step by step' before each answer" is enough, with no exemplars: with InstructGPT (text-davinci-002), MultiArith rises from 17.7% to 78.7% and GSM8K from 10.4% to 40.7%.
- **Self-consistency.** [Wang et al.](https://arxiv.org/abs/2203.11171) replace greedy decoding with a vote: the method "first samples a diverse set of reasoning paths instead of only taking the greedy one, and then selects the most consistent answer by marginalizing out the sampled reasoning paths", with a reported gain of +17.9% on GSM8K.
- **Program-aided language models (PAL).** [Gao et al.](https://arxiv.org/abs/2211.10435) generate "programs as the intermediate reasoning steps, but offloads the solution step to a runtime such as a Python interpreter", so the model decomposes the problem and the interpreter does the arithmetic. They report that PAL with Codex surpasses PaLM-540B with chain of thought on GSM8K by an absolute 15% top-1.

## Why written steps help

A transformer does a fixed amount of computation per generated token. A chain of k dependent operations needs k serial steps, and a single pass has only as many as it has layers (Part 1 saw the cutoff move with depth). Every token written into the context is another pass whose result later tokens can read. Writing the running value after each operation turns one long dependent computation into k short ones, each of which the model already does reliably. That is the mechanism the toy below isolates; the paper results above show the effect on real models.

## Experiment 1: the same model, with and without a scratchpad

The task is the Part 1 chain: `3+4*2-5=` evaluated left to right, modulo 10, with k from 1 to 8 operations and the same held-out split. The difference is the output. A decoder-only transformer with 2 layers and width 64 (103,888 parameters) reads the prompt and then writes the running value after every operation (`7 4 9`, so the last digit is the answer), trained for 10,000 steps with 3 seeds (22 minutes per model with six running at once).

**Final-answer accuracy on held-out instances (%), mean over 3 seeds:**

| Steps k | direct, 2 layers | direct, 8 layers | written steps, 2 layers |
|---|---|---|---|
| 1 | 100.0 | 100.0 | 100.0 |
| 2 | 90.3 | 100.0 | 100.0 |
| 3 | 57.6 | 97.1 | 100.0 |
| 4 | 41.2 | 86.8 | 100.0 |
| 5 | 35.6 | 73.6 | 100.0 |
| 6 | 34.1 | 64.0 | 100.0 |
| 7 | 34.2 | 56.8 | 100.0 |
| 8 | 32.1 | 51.1 | 100.0 |

The 2-layer model with written steps matches or beats the 8-layer model without them, which has four times the parameters, and every step in the chain was correct for every held-out instance (the sd over seeds is 0.0 in the full output below). Sampling at temperature 1 gives 99.8 to 99.9% per sampled chain and 100% with a vote of 5 or 10: the toy is too easy to leave errors for a vote to repair, so self-consistency is tested on the real models below.

## Experiment 2: Qwen2.5-0.5B-Instruct and 1.5B-Instruct on GSM8K

The [Qwen2.5 report](https://arxiv.org/abs/2412.15115) lists open-weight instruction-tuned models at 0.5B, 1.5B, 3B, 7B, 14B, 32B and 72B parameters; the two smallest are used here in float32 on the CPU. The problems are 200 random GSM8K test questions (fixed seed). Each mode uses one prompt:

- **Direct:** the system prompt asks for only the final number, and the assistant turn starts with "The final answer is ", so the model must emit the number (at most 12 new tokens).
- **Step by step:** "Solve the problem step by step. End with a final line of the form 'Answer: <number>'." Greedy decoding, at most 400 new tokens.
- **PAL:** "Write a Python function solution() that returns the numeric answer", the code is executed and the printed value is the answer.
- **Self-consistency:** the step-by-step prompt, 5 samples per problem at temperature 0.7 and top-p 0.95, majority vote over the parsed answers.

**Accuracy and cost** (95% Wilson interval; n = 200):

| Model | Mode | Accuracy | Interval | Tokens per answer |
|---|---|---|---|---|
| 0.5B | direct | 6.5% | 3.8 to 10.8 | 4.7 |
| 0.5B | step by step | 29.5% | 23.6 to 36.2 | 194.7 |
| 0.5B | PAL | 31.0% | 25.0 to 37.7 | 131.8 |
| 1.5B | direct | 15.0% | 10.7 to 20.6 | 4.3 |
| 1.5B | step by step | 63.5% | 56.6 to 69.9 | 231.0 |
| 1.5B | PAL | 59.5% | 52.6 to 66.1 | 116.8 |

Writing the steps multiplies accuracy by 4.5 for the 0.5B model and 4.2 for the 1.5B model, at roughly 41 to 54 times as many generated tokens. PAL lands in the same place as written steps with about 70% of the tokens for 0.5B and 50% for 1.5B, and the intervals overlap, so the data does not separate them.

**Self-consistency** (5 samples, temperature 0.7):

| Model | Problems | Greedy step by step | One sample (mean) | Vote of 1 / 3 / 5 | Any of 5 correct | Tokens per problem |
|---|---|---|---|---|---|---|
| 0.5B | 200 | 29.5% | 25.3% | 24.5 / 29.0 / 37.5% | 56.5% | 1,064 |
| 1.5B | 120 | 63.3% | 56.2% | 56.7 / 62.5 / 67.5% | 83.3% | 1,066 |

Three readings. A sampled chain is on average worse than the greedy one (25.3 against 29.5 and 56.2 against 63.3), because temperature adds slips. The vote recovers that and more: vote of 5 is 8 points above greedy for 0.5B and 4 points for 1.5B. And the gap between "any of 5 correct" (56.5% and 83.3%) and the vote shows how much the right answer is present in the samples but not selected, which is the room that verifiers in Part 3 try to use. The 1.5B vote is on 120 problems (the run was stopped there for time) and the 4-point gain sits inside the sampling noise of such a set; the 0.5B gain of 8 points on 200 problems is larger than its interval half-width of about 6 but only just.

## What the measurements depend on

- **Prompt format changes the number.** The first direct prompt (system instruction only, no answer prefix) gave the 0.5B model 1.5% because it explained itself and was cut off at 12 tokens (115 of 200 truncated); adding the answer prefix gave 6.5%. Score differences of that size come from the harness as much as from the model.
- **Parsing rules matter.** The step-by-step prompt asks for an "Answer:" line, but the 1.5B model omitted it in many answers and ended with a sentence such as "Therefore, Ahito ran 16 miles". With a strict parser 91 of 200 answers had no result; the reported numbers take the last number in the last line when there is no "Answer:" line, which leaves 7 unparsed.
- **PAL needs a runnable-program rule.** Asked for a function named `solution()`, many answers were bare scripts. Counting only runs of that function gives 31.5% for 1.5B (94 answers with no result) and 16.0% for 0.5B; running the script and taking its last expression or last assigned variable gives the 59.5% and 31.0% in the table. Both numbers are measurements of the same generations.
- **Cost is part of the result.** The vote costs 5 times the tokens of one chain and, here, 1,064 tokens per problem against 195 for greedy on the 0.5B model.

## Limits

- Two models of 0.5B and 1.5B parameters, 200 problems (120 for the 1.5B vote), one prompt per mode; interval widths of about 12 to 13 points mean differences of a few points are not established.
- The models were downloaded from a mirror (ModelScope) because the Hugging Face host was blocked on this network, and the questions from the public GSM8K repository. Whether GSM8K-style data was in the models' training data was not checked.
- The toy has no errors for a vote to fix; the vote result comes from the Qwen runs only.
- The extraction rules were adjusted after inspecting outputs (last-line fallback, lenient PAL execution), so the table reflects a harness tuned to these two models.
- The paper numbers are as reported by their authors for much larger models and were not reproduced.

Next part: search with verifiers, where the pool of sampled answers is ranked by a trained scorer instead of a vote.

## Code and output

Scratchpad model (`rlib2.py`, reuses the task and split from Part 1) followed by the Qwen harness (`qwen.py`):

````python
# ---- rlib2.py ----
import os, sys, json, time, numpy as np, torch, torch.nn as nn, torch.nn.functional as F
from rlib import gen, held_out, KMAX, TOK, PAD      # same task and same held-out split as the direct-answer models
# Scratchpad version: the model sees the prompt and then writes the running value after every operation, ending with EOS.
# Decoder-only (causal) transformer, width 64. The final digit is the last digit written.
V2 = 15; EOS = 15; NV = 16; LP = 2 * KMAX + 2; LT = LP + KMAX + 1
def build(k, n, rng):
    T, ans = gen(k, n, rng); P = T                                           # prompt tokens (padded to LP on the right)
    vals = np.zeros((n, k), np.int64); cur = T[:, 0].copy()
    for i in range(k):
        op = T[:, 1 + 2 * i] - 10; d = T[:, 2 + 2 * i]; cur = np.where(op == 0, (cur + d) % 10, np.where(op == 1, (cur - d) % 10, (cur * d) % 10)); vals[:, i] = cur
    assert (vals[:, -1] == ans).all(); return P, vals, ans
def pack(P, vals, k):                                                       # sequence = prompt (unpadded, length 2k+2) + k values + EOS, padded to LT
    n = len(P); S = np.full((n, LT), PAD, np.int64); S[:, :2 * k + 2] = P[:, :2 * k + 2]; S[:, 2 * k + 2:2 * k + 2 + k] = vals; S[:, 2 * k + 2 + k] = EOS
    M = np.zeros((n, LT), bool); M[:, 2 * k + 1:2 * k + 2 + k] = True       # positions whose NEXT token is a scratchpad token or EOS
    return S, M
def batch(n, rng, ks, train=True):
    Ss, Ms = [], []; got = 0
    while got < n:
        kk = rng.choice(ks, size=n)
        for k in ks:
            m = int((kk == k).sum())
            if not m: continue
            P, vals, _ = build(k, m, rng); h = held_out(P); keep = ~h if train else h; S, M = pack(P[keep], vals[keep], k); Ss.append(S); Ms.append(M); got += len(S)
    return torch.tensor(np.concatenate(Ss)[:n]), torch.tensor(np.concatenate(Ms)[:n])
class LM(nn.Module):
    def __init__(s, depth, d=64, heads=4):
        super().__init__(); s.emb = nn.Embedding(NV, d); s.pos = nn.Parameter(torch.randn(1, LT, d) * 0.02)
        s.tr = nn.TransformerEncoder(nn.TransformerEncoderLayer(d, heads, 4 * d, 0.0, "gelu", batch_first=True, norm_first=True), depth, enable_nested_tensor=False); s.ln = nn.LayerNorm(d); s.head = nn.Linear(d, NV)
    def forward(s, x):
        n = x.shape[1]; mask = torch.triu(torch.full((n, n), float("-inf")), 1); return s.head(s.ln(s.tr(s.emb(x) + s.pos[:, :n], mask=mask, is_causal=True)))
@torch.no_grad()
def sample(net, P, k, temp):                                                # P: (n, 2k+2) prompt tokens; returns (n, k) written values
    x = P[:, :2 * k + 2].clone()
    for _ in range(k):
        lg = net(x)[:, -1, :10]; nxt = lg.argmax(-1) if temp == 0 else torch.multinomial(F.softmax(lg / temp, -1), 1)[:, 0]; x = torch.cat([x, nxt[:, None]], 1)
    return x[:, 2 * k + 2:]
def run(depth, seed, steps, bs=128):
    torch.manual_seed(seed); rng = np.random.default_rng(seed); net = LM(depth); opt = torch.optim.AdamW(net.parameters(), 1e-3, weight_decay=0.01)
    sched = torch.optim.lr_scheduler.OneCycleLR(opt, 1e-3, total_steps=steps, pct_start=0.1); ks = list(range(1, KMAX + 1)); t0 = time.time()
    for st in range(steps):
        S, M = batch(bs, rng, ks); lg = net(S[:, :-1]); tgt = S[:, 1:]; m = M[:, :-1]; loss = F.cross_entropy(lg[m], tgt[m]); opt.zero_grad(); loss.backward(); opt.step(); sched.step()
    net.eval(); res = {"depth": depth, "seed": seed, "steps": steps, "train_s": time.time() - t0, "params": sum(p.numel() for p in net.parameters()), "k": {}}
    erng = np.random.default_rng(2000 + seed)
    for k in ks:
        P, vals, ans = build(k, 4000, erng); h = held_out(P); P, vals, ans = torch.tensor(P[h][:2000]), torch.tensor(vals[h][:2000]), torch.tensor(ans[h][:2000])
        if k == 1: Pu, idx = np.unique(P.numpy(), axis=0, return_index=True); P, vals, ans = torch.tensor(Pu), vals[idx], ans[idx]
        g = sample(net, P, k, 0); r = {"n": len(P), "greedy_final": (g[:, -1] == ans).float().mean().item(), "greedy_all_steps": (g == vals).all(1).float().mean().item()}
        torch.manual_seed(5000 + k); S = torch.stack([sample(net, P, k, 1.0)[:, -1] for _ in range(10)], 1)          # 10 sampled chains per problem, temperature 1
        r["sample_final"] = (S == ans[:, None]).float().mean().item()
        for nv in (5, 10):
            cnt = F.one_hot(S[:, :nv], 10).sum(1); r[f"vote{nv}"] = (cnt.argmax(1) == ans).float().mean().item()
        r["pass10"] = (S == ans[:, None]).any(1).float().mean().item(); res["k"][k] = r
    return res
if __name__ == "__main__":
    torch.set_num_threads(int(os.environ.get("NT", 4))); steps = int(os.environ.get("STEPS", 10000)); shard, nsh = int(sys.argv[1]), int(sys.argv[2])
    jobs = [(d, s) for d in (2, 4) for s in range(3)]; out = open(f"sp_{shard}.jsonl", "a")
    for j, (d, s) in enumerate(jobs):
        if j % nsh == shard: r = run(d, s, steps); out.write(json.dumps(r) + "\n"); out.flush(); print(shard, d, s, round(r["train_s"]), flush=True)

# ---- qwen.py ----
import os, sys, re, json, time, random, subprocess, tempfile, torch
from transformers import AutoTokenizer, AutoModelForCausalLM
torch.set_num_threads(int(os.environ.get("NT", 32)))
M = {"0.5B": "models/q05", "1.5B": "models/q15"}; N = int(os.environ.get("NPROB", 200)); BS = int(os.environ.get("BS", 20)); NS = 5
PR = {"direct": "Reply with only the final numeric answer, with no explanation.",
      "cot": "Solve the problem step by step. End with a final line of the form 'Answer: <number>'.",
      "pal": "Write a Python function solution() that returns the numeric answer to the problem. Output only the code in one ```python block."}
def load_probs():
    rows = [json.loads(l) for l in open("models/gsm8k_test.jsonl")]; random.Random(0).shuffle(rows); rows = rows[:N]
    return [(r["question"], float(r["answer"].split("####")[-1].strip().replace(",", ""))) for r in rows]
def num(s):
    s = s.replace(",", "").replace("$", ""); m = re.findall(r"-?\d+(?:\.\d+)?", s); return float(m[-1]) if m else None
def extract(mode, txt):
    if mode == "cot":
        m = re.findall(r"answer\s*:\s*(.*)", txt, re.I)                       # an 'Answer:' line if the model wrote one,
        if m: return num(m[-1])
        lines = [l for l in txt.strip().split("\n") if l.strip()]; return num(lines[-1]) if lines else None     # otherwise the last number of the last line
    if mode == "direct": m = re.findall(r"-?\d[\d,]*(?:\.\d+)?", txt); return float(m[0].replace(",", "")) if m else None
    m = re.search(r"```python\n(.*?)```", txt, re.S); code = m.group(1) if m else txt
    try:
        with tempfile.NamedTemporaryFile("w", suffix=".py", delete=False) as f: f.write(code + "\nprint(solution())\n")
        o = subprocess.run([sys.executable, f.name], capture_output=True, text=True, timeout=5).stdout.strip(); os.unlink(f.name); return num(o)
    except Exception: return None
def ok(p, g): return p is not None and abs(p - g) < 1e-4
def main(size, mode):
    tok = AutoTokenizer.from_pretrained(M[size], padding_side="left"); model = AutoModelForCausalLM.from_pretrained(M[size], torch_dtype=torch.float32).eval(); probs = load_probs()
    sc = mode == "sc"; pm = "cot" if sc else mode; maxnew = {"direct": 12, "cot": 400, "pal": 300}[pm]; out = open(f"qwen_{size}_{mode}.jsonl", "w"); t0 = time.time()
    for i in range(0, len(probs), BS):
        chunk = probs[i:i + BS]; texts = [tok.apply_chat_template([{"role": "system", "content": PR[pm]}, {"role": "user", "content": q}], tokenize=False, add_generation_prompt=True) + ("The final answer is " if pm == "direct" else "") for q, _ in chunk]
        enc = tok(texts, return_tensors="pt", padding=True); kw = dict(do_sample=True, temperature=0.7, top_p=0.95, num_return_sequences=NS) if sc else dict(do_sample=False)
        with torch.no_grad(): g = model.generate(**enc, max_new_tokens=maxnew, pad_token_id=tok.pad_token_id, **kw)
        g = g[:, enc["input_ids"].shape[1]:]; n = NS if sc else 1
        for j, (q, gold) in enumerate(chunk):
            rs = []
            for s in range(n):
                ids = g[j * n + s]; ids = ids[ids != tok.pad_token_id]; txt = tok.decode(ids, skip_special_tokens=True); rs.append({"text": txt, "ntok": len(ids), "pred": extract(pm, txt), "trunc": len(ids) >= maxnew})
            out.write(json.dumps({"i": i + j, "gold": gold, "samples": rs}) + "\n"); out.flush()
        print(size, mode, i + len(chunk), round(time.time() - t0), flush=True)
if __name__ == "__main__": main(sys.argv[1], sys.argv[2])
````

Output (`agg2.py` toy tables, then `agg3.py` for the Qwen runs):

```text
6 scratchpad jobs; params: {2: 103888, 4: 203856} median train s: {2: 1352, 4: 1895}
== final-answer accuracy (%) on held-out instances, mean±sd over 3 seeds
k   direct-2L     direct-8L     scratch-2L(greedy) scratch-4L(greedy)  all-steps-correct-2L
1   100.0±0.0     100.0±0.0     100.0±0.0          100.0±0.0          100.0±0.0
2   90.3±2.9      100.0±0.0     100.0±0.0          100.0±0.0          100.0±0.0
3   57.6±0.6      97.1±2.1      100.0±0.0          100.0±0.0          100.0±0.0
4   41.2±1.3      86.8±5.7      100.0±0.0          100.0±0.0          100.0±0.0
5   35.6±1.1      73.6±5.2      100.0±0.0          100.0±0.0          100.0±0.0
6   34.1±0.6      64.0±6.4      100.0±0.0          100.0±0.0          100.0±0.0
7   34.2±1.7      56.8±5.5      100.0±0.0          100.0±0.0          100.0±0.0
8   32.1±0.2      51.1±5.4      100.0±0.0          100.0±0.0          100.0±0.0
== scratchpad 2 layers: sampled chains at temperature 1 (10 per problem)
k   greedy        1 sample      vote of 5     vote of 10    pass@10
1   100.0±0.0     99.8±0.3      100.0±0.0     100.0±0.0     100.0±0.0
2   100.0±0.0     100.0±0.0     100.0±0.0     100.0±0.0     100.0±0.0
3   100.0±0.0     100.0±0.0     100.0±0.0     100.0±0.0     100.0±0.0
4   100.0±0.0     99.9±0.0      100.0±0.0     100.0±0.0     100.0±0.0
5   100.0±0.0     99.9±0.1      100.0±0.0     100.0±0.0     100.0±0.0
6   100.0±0.0     99.9±0.1      100.0±0.0     100.0±0.0     100.0±0.0
7   100.0±0.0     99.9±0.0      100.0±0.0     100.0±0.0     100.0±0.0
8   100.0±0.0     99.8±0.1      100.0±0.0     100.0±0.0     100.0±0.0
== scratchpad 4 layers: sampled chains at temperature 1 (10 per problem)
k   greedy        1 sample      vote of 5     vote of 10    pass@10
1   100.0±0.0     100.0±0.0     100.0±0.0     100.0±0.0     100.0±0.0
2   100.0±0.0     100.0±0.0     100.0±0.0     100.0±0.0     100.0±0.0
3   100.0±0.0     100.0±0.0     100.0±0.0     100.0±0.0     100.0±0.0
4   100.0±0.0     100.0±0.0     100.0±0.0     100.0±0.0     100.0±0.0
5   100.0±0.0     100.0±0.0     100.0±0.0     100.0±0.0     100.0±0.0
6   100.0±0.0     99.9±0.0      100.0±0.0     100.0±0.0     100.0±0.0
7   100.0±0.0     99.9±0.1      100.0±0.0     100.0±0.0     100.0±0.0
8   100.0±0.0     99.9±0.0      100.0±0.0     100.0±0.0     100.0±0.0

== accuracy on 200 random GSM8K test problems (95% Wilson interval), mean generated tokens per answer, answers cut off at the token limit, answers with no parsable number
0.5B direct  acc   6.5  [ 3.8, 10.8]  tokens    4.7  truncated   4  no-answer   0  n=200
0.5B cot     acc  29.5  [23.6, 36.2]  tokens  194.7  truncated   2  no-answer   9  n=200
0.5B pal strict (needs a function named solution): acc  16.0  no-answer 107
0.5B pal     acc  31.0  [25.0, 37.7]  tokens  131.8  truncated   3  no-answer  33  n=200
1.5B direct  acc  15.0  [10.7, 20.6]  tokens    4.3  truncated   1  no-answer   0  n=200
1.5B cot     acc  63.5  [56.6, 69.9]  tokens  231.0  truncated  11  no-answer   7  n=200
1.5B pal strict (needs a function named solution): acc  31.5  no-answer 94
1.5B pal     acc  59.5  [52.6, 66.1]  tokens  116.8  truncated   2  no-answer  10  n=200
== self-consistency: 5 samples per problem at temperature 0.7, top-p 0.95, chain-of-thought prompt
0.5B single-sample mean  25.3  greedy CoT on the same 200 problems  29.5  vote@1  24.5  vote@3  29.0  vote@5  37.5  pass@5  56.5  tokens/problem  1064.2
1.5B single-sample mean  56.2  greedy CoT on the same 120 problems  63.3  vote@1  56.7  vote@3  62.5  vote@5  67.5  pass@5  83.3  tokens/problem  1065.6
```
