---
title: "Application-Layer Reasoning, Explained (1/14): Filtering the Catalogue Left a Small Model at 10 of 40 Correct"
date: 2027-08-05 06:00:00 +1300
categories: [Tech, AI/ML]
tags: [LLM applications, reasoning systems, agents, evaluation, tools, series]
description: "A system-level view of reasoning: what changes outside the model, how to measure task success, and a small CPU experiment."
---

A model can produce a plausible answer without completing the task. An application can complete a task by supplying information, checking constraints, or using a program, without changing the model's weights. Those are different kinds of improvement.

This series studies the second: **how to organise a system around a language model so that the whole application solves problems more reliably**. The first nine parts cover mechanisms; five more examine their use and limitations in different industries. The example is deliberately small: selecting a product from a synthetic catalogue under explicit constraints. It involves no real customer data, purchases or external writes.

The first result is not an improvement. On 40 invented catalogue problems, a locally run Qwen2.5-0.5B-Instruct model got **10 correct** with the whole catalogue and **10 correct** after a deterministic filter supplied only eligible products. In this setup, filtering did not fix the model's behaviour. A deterministic rule produced the answer to all 40, but that same rule defines the reference answers: the result demonstrates what the rule does, not an independently measured model capability.

![Outcomes for a full catalogue, a filtered catalogue and a deterministic rule](/assets/pic/app-reasoning-1-baseline.png)
_The same 40 synthetic tasks are used in each condition. The deterministic rule also defines the answer key. The model experiments ran on a 32-core CPU without a GPU; no model weights were changed._

## A model call is not a complete application

Consider a request: "Choose the cheapest red item in stock for at most 60." A complete system must know which products exist, whether they are in stock, their current prices, and what to do if nothing qualifies. It must also distinguish a correct recommendation from one that merely sounds convincing.

A useful decomposition is:

1. **Interpret the request:** identify the constraints and the desired result.
2. **Obtain information:** read the relevant catalogue or query another source.
3. **Choose a procedure:** apply rules, ask the model, or combine both.
4. **Execute and observe:** use tools where appropriate and inspect their outputs.
5. **Check the result:** verify constraints, handle missing information, and stop or escalate when necessary.

The application owns the loop. The model may help at one or more stages, but a database, a deterministic rule and a human reviewer can each contribute. A valid JSON response does not imply a correct recommendation; a successful tool call does not imply that the right tool was called or that its data was current.

This distinction is also visible in the literature. [ReAct](https://arxiv.org/abs/2210.03629v3) studies interleaving model-generated reasoning traces and actions, allowing observations from an environment to inform later steps. [WebArena](https://arxiv.org/abs/2307.13854v4) evaluates agents on tasks in reproducible websites and uses functional task completion, rather than a convincing final message alone. [Tau-bench](https://arxiv.org/abs/2406.12045v1) combines simulated users, domain policies and tools, and evaluates final database state. These are different benchmarks and should not be read as measuring the same thing.

None of those sources makes this small catalogue experiment a reproduction of their results. The example below has no live website, user simulation, multi-step agent or autonomous tool use.

## The same task, three procedures

Each of the 40 cases contains six invented products. Every product has a label, price, colour and stock status. The requirement is fixed: choose the cheapest red product in stock with a price of at most 60; break a price tie by label; return `NONE` if none exists. Ten cases are constructed to have no qualifying product, and the other 30 are constructed to have at least one.

The three procedures use the same cases:

- **Full catalogue:** the model sees all six products and chooses a label.
- **Filtered catalogue:** a program first removes products that fail the colour, stock or price rule; the same model chooses the cheapest of the remaining products. The filtered list is supplied by the application, not requested by the model.
- **Deterministic rule:** the application applies those constraints and chooses the cheapest product directly, without calling the model.

The filter has reliable access to the structured fields by construction. It supplies fewer rows, but it does not add new catalogue facts. It also does work that the full-catalogue model has to do itself, so this is a comparison of **whole procedures**, not a controlled estimate of the effect of context length alone.

For one case, C costs 43 and D costs 57; both are red and in stock. The correct answer is C. The full-catalogue model answered `NONE`. After filtering, it answered D: a qualifying item, but not the cheapest. Filtering changed the error; it did not make the answer correct.

## Measure the task, not the appearance

The model is asked to return exactly one label or `NONE`. A response is counted as correct only when it matches the rule-defined answer. An invalid response format, a wrongly rejected task, an ineligible product and a qualifying but more expensive product are recorded separately.

- **Full catalogue:** 10 correct, 30 incorrect `NONE` responses. All 40 outputs were `NONE`.
- **Filtered catalogue:** 10 correct, 29 incorrect `NONE` responses, and one qualifying but more expensive product. It returned `NONE` 39 times and D once.
- **Deterministic rule:** 40 matches to the rule-defined reference. This agreement is built into the setup; it is not evidence that the rule understood the request or that a real catalogue is accurate.

All ten correct model responses were the ten cases with no qualifying item. An overall score alone hides this pattern. In particular, a correct `NONE` output here is not evidence that the model calibrated uncertainty: it also returned `NONE` for many cases with available answers.

A program can be preferable when the task and inputs are already fully specified as reliable structured fields. The language model becomes useful for a different part of a larger problem, such as interpreting a messy request or explaining a result, but neither ability is tested by this experiment. A real system would also need to check whether catalogue data is current and whether the rule corresponds to the user's actual requirements.

## Run the experiment

The script uses Python, PyTorch and Transformers. The local run used Python 3.14.7, PyTorch 2.15.0+cpu, Transformers 5.23.0, eight CPU threads, float32 and greedy decoding with at most eight new tokens. It loads a local copy of Qwen2.5-0.5B-Instruct; set `MODEL_PATH` to an available local copy before running. The original weights used in this experiment were obtained from the [ModelScope model page](https://modelscope.cn/models/Qwen/Qwen2.5-0.5B-Instruct). The script makes no network calls.

A four-case pilot was used to time the setup; it is included in the 40-case run below. The 40-case experiment was repeated after correcting the script to actually execute the deterministic rule rather than print the expected count; model predictions were identical across the two runs. The output below is from the corrected run. Timings are wall-clock for the two model-generation passes and exclude model loading; they will vary with the machine and do not establish which design is faster.

`app1.py`:

```python
import argparse, json, os, random, re, time
from collections import Counter
from pathlib import Path
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

# Small synthetic catalog. IDs, prices and availability are invented.
def case(i):
    rng = random.Random(1907 + i)
    products = [dict(id=chr(65+j), price=rng.randrange(15, 96),
                     colour=rng.choice(['red', 'blue']), stock=rng.choice(['yes', 'no']))
                for j in range(6)]
    budget = 60
    if i % 4 == 0:  # no answer; exact deterministic label NONE
        for x in products:
            if x['colour'] == 'red' and x['stock'] == 'yes':
                x['price'] = 61 + rng.randrange(25)
    else:  # ensure a match, but not which position or price
        x = products[rng.randrange(len(products))]
        x.update(colour='red', stock='yes', price=rng.randrange(15, 60))
    eligible = [x for x in products if x['colour'] == 'red' and x['stock'] == 'yes' and x['price'] <= budget]
    winner = min(eligible, key=lambda x: (x['price'], x['id']))['id'] if eligible else 'NONE'
    return dict(id=i, products=products, budget=budget, eligible=eligible, gold=winner)

def prompt(c, mode):
    products = c['products'] if mode == 'catalog' else c['eligible']
    lines = [f"{x['id']}: price={x['price']}, colour={x['colour']}, in_stock={x['stock']}" for x in products]
    content = '\n'.join(lines) if lines else '(none)'
    if mode == 'catalog':
        context = 'Products (all):\n' + content
    else:
        context = 'A deterministic filter has selected the red, in-stock products priced at most 60:\n' + content
    return (context + '\nChoose the cheapest red in-stock product costing at most 60. '
            'If there is a price tie choose the alphabetically first label. '
            'If no product qualifies, answer NONE. Reply with exactly the label A, B, C, D, E, F, or NONE and nothing else.')

def classify(raw, c):
    m = re.fullmatch(r'\s*(A|B|C|D|E|F|NONE)\s*', raw, re.I)
    if not m: return 'format', None
    pred = m.group(1).upper()
    if pred == c['gold']: return 'correct', pred
    if pred == 'NONE': return 'false_none', pred
    if pred not in {x['id'] for x in c['eligible']}: return 'ineligible', pred
    return 'not_cheapest', pred

def main():
    p = argparse.ArgumentParser(); p.add_argument('--n',type=int,default=4); p.add_argument('--batch',type=int,default=4)
    p.add_argument('--out',default='app1_results.json'); args=p.parse_args()
    path=os.environ.get('MODEL_PATH','/home/fzhang2/.hermes/profiles/blog-writer/cache/scratch/reason/models/q05')
    torch.set_num_threads(8)
    tok=AutoTokenizer.from_pretrained(path,padding_side='left',local_files_only=True)
    model=AutoModelForCausalLM.from_pretrained(path,dtype=torch.float32,local_files_only=True).eval()
    cases=[case(i) for i in range(args.n)]; records=[]
    for mode in ('catalog','filtered'):
        start=time.perf_counter()
        for k in range(0,len(cases),args.batch):
            chunk=cases[k:k+args.batch]
            texts=[tok.apply_chat_template([{'role':'user','content':prompt(c,mode)}],tokenize=False,add_generation_prompt=True) for c in chunk]
            enc=tok(texts,return_tensors='pt',padding=True)
            with torch.no_grad():
                gen=model.generate(**enc,do_sample=False,max_new_tokens=8,pad_token_id=tok.pad_token_id)
            for c, ids in zip(chunk,gen[:,enc['input_ids'].shape[1]:]):
                raw=tok.decode(ids,skip_special_tokens=True).strip(); kind,pred=classify(raw,c)
                records.append(dict(case=c['id'], mode=mode, raw=raw, pred=pred, gold=c['gold'], outcome=kind))
        sec=time.perf_counter()-start
        counts=Counter(x['outcome'] for x in records if x['mode']==mode)
        print(mode,'cases=',len(cases),'counts=',dict(sorted(counts.items())),'seconds=',round(sec,1),flush=True)
    # Run the same deterministic rule used to define the reference answers.
    rule_predictions = []
    for c in cases:
        eligible = [x for x in c['products'] if x['colour'] == 'red' and x['stock'] == 'yes' and x['price'] <= c['budget']]
        choice = min(eligible, key=lambda x: (x['price'], x['id']))['id'] if eligible else 'NONE'
        rule_predictions.append(choice)
    rule_correct = sum(choice == c['gold'] for choice, c in zip(rule_predictions, cases))
    print('deterministic rule cases=',len(cases),'correct=',rule_correct,'(same rule defines the label)',flush=True)
    for r in records: print(json.dumps(r),flush=True)
    Path(args.out).write_text(json.dumps({'cases':cases,'records':records},indent=2))

if __name__ == '__main__': main()
```

Run `python app1.py --n 40 --batch 8`. Output from the local run (the per-case lines are omitted here; the script writes all cases and results to `app1_results.json`):

```text
catalog cases= 40 counts= {'correct': 10, 'false_none': 30} seconds= 14.2
filtered cases= 40 counts= {'correct': 10, 'false_none': 29, 'not_cheapest': 1} seconds= 10.9
deterministic rule cases= 40 correct= 40 (same rule defines the label)
```

The rule and the answer key share their implementation in the script. A separate sorting check over the saved product rows agreed with every generated answer key, but that is still a check of this specified synthetic task, not independent evidence about a real catalogue or a user's intent.

## What the rest of the series will examine

1. Model output versus system task success.
2. Context and constraints.
3. Retrieval and evidence.
4. Tools and their outputs.
5. Planning and decomposition.
6. Search and selection.
7. Verification and correction.
8. Memory, state and multiple agents.
9. Evaluation, permissions and cost.
10. Software development.
11. Financial customer service.
12. Industrial maintenance.
13. Research and information analysis.
14. Healthcare decision support.

The design question is not "How many agents can be added?" It is "What part of the task needs a model, what can be checked outside it, and how will success be observed?" The next part examines the first interface in that system: the information and instructions supplied to the model.

## Limits

The experiment uses 40 synthetic cases, one small model, one prompt per condition and one decoding setup. The pilot cases are included, and filtering and prompting change together; no general claim follows about other models, prompts, products or retrieval systems. The product facts are assumed correct, the answer key is generated by the same rule used by the deterministic procedure, and the application never interacts with a real store. The observed `NONE` pattern is specific to this run and is not a measurement of confidence. Source papers describe distinct, larger systems and evaluations; the catalogue demonstration does not reproduce them. No end-to-end user experience, safety, monetary cost or model-training change was measured.
