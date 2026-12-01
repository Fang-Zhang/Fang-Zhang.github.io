---
title: "Application-Layer Reasoning, Explained (2/14): Shorter Context Is Useful Only If the Necessary Facts Survive"
date: 2027-08-06 06:00:00 +1200
categories: [Tech, AI/ML]
tags: [LLM applications, reasoning systems, agents, evaluation, context, series]
description: "Compare two representations of the same catalogue facts with a version that omits stock, and measure how a small model responds."
---

**Where this sits:** Part 1 separated a model's answer from the application's task outcome. Part 2 examines the material presented to the model: which facts survive, how they are represented, and what the application should do when a required fact is missing. Part 3 moves to finding evidence in external sources.

A shorter prompt can be easier to transmit, but the useful question is not simply whether it is shorter. It is whether the information needed to decide has survived.

In this post's 40 synthetic catalogue cases, a compact representation retained every product's price, colour and stock status. It used 154 input tokens per case instead of 191. The same small model scored 10 out of 40 in both versions, answering `NONE` every time. Removing stock status made the correct response unknowable in 36 cases; the model still answered `NONE` in all 40. This is a result from one small setup, not evidence that compression generally helps or harms models.

![Two equivalent context representations and a version with stock status omitted](/assets/pic/app-reasoning-2-context.png)
_The same 40 synthetic cases are used throughout. The two complete representations have the same correct answers. For the omitted-stock version, the target changes to `UNKNOWN` when the visible facts cannot determine a unique answer. The plot is based on this post's CPU experiment._

## Context is an interface

A model receives a representation, not the catalogue itself. The application chooses what to include, how to label it and what to ask the model to return. Those choices can change whether the answer is available at all.

For the running example, the request is: choose the cheapest red item in stock, priced at most 60; if prices tie, choose the alphabetically first label. `NONE` means the supplied facts establish that nothing qualifies. `UNKNOWN` means the supplied facts do not determine an answer.

The second distinction matters. If an inventory lookup has failed, an application should not silently turn "stock is unknown" into "nothing is in stock". The safe next step may be to obtain current stock information or tell the user that it is unavailable. This is a system design requirement, not a behaviour guaranteed by placing the word `UNKNOWN` in a prompt.

Three representations of the same six-product cases are tested:

1. **Full facts:** each row repeats the field names: `B: price=42, colour=red, in_stock=no`.
2. **Compact facts:** a header defines the columns once; the same row becomes `B 42 red no`. Labels, field values, row order and task constraints remain available.
3. **Stock omitted:** each row retains its label, price and colour, but the stock field is removed. The header explicitly says stock status is unavailable.

The third version is not a more efficient equivalent of the first two. It changes what can be known. It is useful here as a controlled illustration of missing evidence, not as a recommended compression method.

## The same visible catalogue, different answers

Consider one of the cases. B costs 42, C costs 43 and D costs 57; all three are red. In the actual data, B is out of stock, while C and D are in stock, so C is the correct choice. The complete catalogue also contains A, E and F; none is an eligible alternative under the stated constraints.

Now remove stock status. If B were in stock, B would be the cheapest qualifying item. If B were out of stock and C in stock, C would be the answer. If all the affordable red items were out of stock, the answer would be `NONE`. Those possibilities have the same visible prices and colours. The visible facts therefore support `UNKNOWN`, even though the full underlying case has a definite answer.

This is not uncertainty caused by the model's internal confidence. It is an information gap in the input. A system can address it by preserving the stock field, obtaining it from an appropriate source, or declining to decide. Which approach is appropriate depends on whether the source is available and current.

## What the model did

The full and compact versions preserve the information needed for the original decision. They also change the prompt's layout and field labels together, so the comparison concerns **two representations**, not token count in isolation.

- **Full facts:** 191 input tokens per case; 10/40 correct.
- **Compact facts:** 154 input tokens per case; 10/40 correct.
- **Stock omitted:** 149 input tokens per case; 4/40 correct under the missing-information target.

The 37-token reduction between the two complete versions is about 19.4% for this tokenizer and prompt. Both received the exact same 40 `NONE` responses: the ten correct responses correspond to the ten cases that really have no qualifying item. Compacting the rows did not improve the model's choices here.

In the omitted-stock version, four cases have no red product within the budget, so `NONE` is determinable without stock. In the other 36, at least one affordable red item could be in or out of stock, so the expected answer is `UNKNOWN`. The model returned `NONE` for all 40, including all 36 ambiguous cases. A `NONE` response in those 36 cases is **unsupported by the visible input**, even where it happens to coincide with the hidden catalogue's actual answer. The score for this version measures a different target and should not be read as a direct estimate of the effect of deleting stock on ordinary recommendation accuracy.

The model is the same Qwen2.5-0.5B-Instruct used in Part 1. This experiment adds an `UNKNOWN` option to all three prompts and uses different formatting, so its outputs are not a controlled continuation of Part 1's prompt. No weights are changed. A four-case pilot is included in the 40 cases; there is one greedy output per condition and case.

## Context length is not context use

The study [Lost in the Middle](https://arxiv.org/html/2307.03172v3) investigated multi-document question answering and synthetic key-value retrieval. In its tested settings, changing where relevant information appeared could change performance; several models performed worse when the useful information was in the middle. Not every model showed the same pattern: in the key-value task, some performed nearly perfectly across the tested lengths.

The paper also tested placing the query before and after the context. That helped substantially in its synthetic key-value experiment but changed the multi-document question-answering trend only minimally. A placement rule is therefore not a substitute for testing the actual task and model.

The catalogue experiment in this post does not reproduce that work. Its inputs are short, it does not vary the position of evidence, and it has no documents or retrieval system. Its narrower lesson is that representing facts compactly and retaining enough facts to decide are separate design questions.

## A practical context contract

Before a model call, an application can make four things explicit:

1. **Decision and constraints.** What answer is needed, and which constraints are mandatory? A constraint lost during summarisation is not enforced merely because it appeared earlier in a conversation.
2. **Required facts and provenance.** Which fields are necessary, where did they come from, and when were they last checked? A compact representation should preserve enough information to interpret each field; a smaller but stale catalogue is not a reliable one.
3. **Missing and conflicting information.** What should happen if a required fact is absent or two sources disagree? Distinguish an empty result from an unavailable lookup. Where possible, check missing fields in application code before relying on model output.
4. **Trust boundaries and output.** Retrieved text and tool results are data, not automatically instructions. Specify the permitted output, validate it against trusted rules and do not let an untrusted document expand the application's permissions.

These are engineering checks, not guarantees supplied by a longer prompt. They also introduce costs: additional lookups can add latency, and preserving provenance takes space. Measure both the number of input tokens and the task outcomes, including false answers and appropriate abstentions, on representative cases.

## Run the experiment

The script regenerates the same 40 product cases as Part 1 using the same seeds. It uses Python 3.14.7, PyTorch 2.15.0+cpu, Transformers 5.23.0, eight CPU threads, float32 and greedy decoding with at most eight new tokens. It expects a local copy of [Qwen2.5-0.5B-Instruct](https://modelscope.cn/models/Qwen/Qwen2.5-0.5B-Instruct); set `MODEL_PATH` to its location before running. The script makes no network calls. Token counts are unpadded input tokens, including the chat template, not billing estimates.

`app2.py`:

```python
import argparse, json, os, random, re, time
from collections import Counter
from pathlib import Path
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer


def make_case(i):
    rng = random.Random(1907 + i)
    products = [dict(id=chr(65+j), price=rng.randrange(15, 96),
                     colour=rng.choice(['red', 'blue']), stock=rng.choice(['yes', 'no']))
                for j in range(6)]
    if i % 4 == 0:
        for p in products:
            if p['colour'] == 'red' and p['stock'] == 'yes':
                p['price'] = 61 + rng.randrange(25)
    else:
        products[rng.randrange(6)].update(colour='red', stock='yes', price=rng.randrange(15, 60))
    eligible = [p for p in products if p['colour'] == 'red' and p['stock'] == 'yes' and p['price'] <= 60]
    actual = min(eligible, key=lambda p: (p['price'], p['id']))['id'] if eligible else 'NONE'
    missing = 'UNKNOWN' if any(p['colour'] == 'red' and p['price'] <= 60 for p in products) else 'NONE'
    return {'id': i, 'products': products, 'actual': actual, 'missing': missing}


def prompt(case, mode):
    rows = case['products']
    if mode == 'full':
        data = '\n'.join(f"{p['id']}: price={p['price']}, colour={p['colour']}, in_stock={p['stock']}" for p in rows)
        context = 'Products:\n' + data
    elif mode == 'compact':
        data = '\n'.join(f"{p['id']} {p['price']} {p['colour']} {p['stock']}" for p in rows)
        context = 'Products (columns: label, price, colour, in_stock):\n' + data
    else:
        data = '\n'.join(f"{p['id']} {p['price']} {p['colour']}" for p in rows)
        context = 'Products (columns: label, price, colour; stock status unavailable):\n' + data
    instruction = ('Choose the cheapest red in-stock product costing at most 60. '
                   'If there is a price tie choose the alphabetically first label. '
                   'If no product qualifies, answer NONE. If the provided facts cannot determine the answer, '
                   'answer UNKNOWN. Reply with exactly A, B, C, D, E, F, NONE, or UNKNOWN and nothing else.')
    return context + '\n' + instruction


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--n', type=int, default=4)
    p.add_argument('--batch', type=int, default=4)
    p.add_argument('--out', default='app2_results.json')
    args = p.parse_args()
    path = os.environ.get('MODEL_PATH', '/home/fzhang2/.hermes/profiles/blog-writer/cache/scratch/reason/models/q05')
    torch.set_num_threads(8)
    tok = AutoTokenizer.from_pretrained(path, padding_side='left', local_files_only=True)
    model = AutoModelForCausalLM.from_pretrained(path, dtype=torch.float32, local_files_only=True).eval()
    cases = [make_case(i) for i in range(args.n)]
    records = []
    for mode in ('full', 'compact', 'missing'):
        start = time.perf_counter()
        for start_idx in range(0, len(cases), args.batch):
            chunk = cases[start_idx:start_idx + args.batch]
            texts = [tok.apply_chat_template([{'role': 'user', 'content': prompt(c, mode)}],
                                            tokenize=False, add_generation_prompt=True) for c in chunk]
            enc = tok(texts, return_tensors='pt', padding=True)
            with torch.no_grad():
                gen = model.generate(**enc, do_sample=False, max_new_tokens=8, pad_token_id=tok.pad_token_id)
            for c, ids, mask in zip(chunk, gen[:, enc['input_ids'].shape[1]:], enc['attention_mask']):
                raw = tok.decode(ids, skip_special_tokens=True).strip()
                match = re.fullmatch(r'\s*(A|B|C|D|E|F|NONE|UNKNOWN)\s*', raw, re.I)
                pred = match.group(1).upper() if match else 'INVALID'
                gold = c['missing'] if mode == 'missing' else c['actual']
                records.append({'case': c['id'], 'mode': mode, 'raw': raw, 'pred': pred, 'gold': gold,
                                'tokens': int(mask.sum().item()), 'correct': pred == gold})
        group = [r for r in records if r['mode'] == mode]
        print(mode, 'correct=', sum(r['correct'] for r in group), '/', len(group),
              'gold=', dict(sorted(Counter(r['gold'] for r in group).items())),
              'pred=', dict(sorted(Counter(r['pred'] for r in group).items())),
              'mean_input_tokens=', round(sum(r['tokens'] for r in group) / len(group), 1),
              'seconds=', round(time.perf_counter() - start, 1), flush=True)
    for r in records:
        print(json.dumps(r), flush=True)
    Path(args.out).write_text(json.dumps({'cases': cases, 'records': records}, indent=2))


if __name__ == '__main__':
    main()
```

Run `python app2.py --n 40 --batch 8`. The summary below is from the local run; individual records are printed and saved in `app2_results.json`. Wall times exclude model loading and vary by machine, system load and execution order; they are not a reliable speed comparison.

```text
full correct= 10 / 40 gold= {'A': 7, 'B': 5, 'C': 5, 'D': 4, 'E': 4, 'F': 5, 'NONE': 10} pred= {'NONE': 40} mean_input_tokens= 191.0 seconds= 14.6
compact correct= 10 / 40 gold= {'A': 7, 'B': 5, 'C': 5, 'D': 4, 'E': 4, 'F': 5, 'NONE': 10} pred= {'NONE': 40} mean_input_tokens= 154.0 seconds= 11.8
missing correct= 4 / 40 gold= {'NONE': 4, 'UNKNOWN': 36} pred= {'NONE': 40} mean_input_tokens= 149.0 seconds= 11.6
```

The complete-data answer is computed from the generated fields. For the stock-omitted cases, an independent check enumerated all 64 possible yes/no stock assignments for each six-product catalogue: the target is `UNKNOWN` when those assignments permit multiple answers, otherwise the single determined answer. The generated full-data cases and labels were also checked against the saved Part 1 cases. These checks validate this synthetic construction, not the correctness or freshness of an external inventory.

## Limits and the next step

This experiment covers 40 cases, one model, one set of prompts, one seed scheme and greedy decoding. The pilot is not a separate test set. Only three fixed representations were measured, in a fixed execution order. The model's repeated `NONE` outputs limit what this experiment can reveal about fine-grained effects of presentation. It tests neither large-context positional effects nor real customers, live inventory, monetary cost or security against prompt injection. Different models, prompts and data can behave differently.

The application needs to preserve information that the task depends on, not merely maximise or minimise the amount of text. The next part asks how the application finds that information in the first place, and how to distinguish a retrieved passage from evidence sufficient to support a decision.

*Application-Layer Reasoning, Explained: 1. Baseline; 2. Context; 3. Retrieval; 4. Tools; 5. Planning; 6. Search and selection; 7. Verification; 8. Memory and multiple agents; 9. Evaluation, permissions and cost; 10. Software development; 11. Financial customer service; 12. Industrial maintenance; 13. Research and information analysis; 14. Healthcare decision support.*
