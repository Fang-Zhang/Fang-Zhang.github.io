---
title: "Application-Layer Reasoning, Explained (7/14): A Second Look Needs a Trustworthy Check"
date: 2027-08-11 06:00:00 +1200
categories: [Tech, AI/ML]
tags: [LLM applications, reasoning systems, verification, correction, agents, series]
description: "A paired catalogue experiment compares one model self-review with deterministic checks on current and deliberately mislabeled old data."
---

**Where this sits:** Part 6 separated candidate generation from selection. This part starts with an existing answer and asks what happens when the same model reviews it, when an external rule checks it, and when that rule receives misleading data. Part 8 turns to state and coordination.

A second look can identify an error, repeat it, or introduce a new one. The result depends on what the reviewer can check and what evidence the check can trust.

In 40 synthetic catalogue cases, a small local model initially returned `NONE` for every case: 10 answers matched the reference and 30 did not. Asked once to review each answer against the same catalogue, the model again returned `NONE` in all 40 cases. A deterministic rule given the complete current catalogue could identify all 30 disagreements; withholding the disputed answers left 10 correct answers and 30 abstentions. Directly replacing each answer with the rule's result matched all 40 reference labels, but the rule and reference use the same facts and selection rule. That 40/40 is an oracle-like consistency check, not an independent reliability measurement.

When old catalogue data was deliberately labeled as current, the same structural checker accepted it. Replacing initial answers using that old data yielded 13 matches and 27 errors. Eight initially wrong answers became correct, while five initially correct answers became wrong. A higher final score than the original 10/40 concealed both kinds of transition.

![Correct answers, errors and abstentions for five review and correction procedures](/assets/pic/app-reasoning-7-verification.png)
_There are 40 cases in each row. The gate withholds an answer when it disagrees with the rule; `UNKNOWN` is an abstention, not a correct recommendation. The current-data rule shares its data and rule with the reference. The old-data version claim is deliberately falsified in this simulation._

## What counts as a second look?

A self-review prompt asks a model to reconsider its answer. It may change the model's attention or reasoning without adding a new source of information. An external check runs a separate procedure against some evidence: for example, a test suite, calculator, database or policy rule. The external procedure can be more precise about what it checks, but it does not automatically make its inputs current or authoritative.

[Self-Refine](https://arxiv.org/html/2303.17651v2) proposes iterative feedback and revision using the same model and reports improvements across its evaluated tasks. A separate [study of intrinsic self-correction](https://arxiv.org/html/2310.01798v2) finds that, on its reasoning benchmarks and tested models and prompts, review without external feedback often decreases accuracy; it also examines oracle labels, inference cost and prompt design. These findings are not a universal verdict on every model, task or review prompt. [CRITIC](https://arxiv.org/html/2305.11738v2) instead studies tool-interactive critiques and revisions using external feedback. The local demonstration below does not implement any of these papers' full procedures.

The practical distinction is not whether a component is called a critic, an agent or a verifier. It is whether the evidence is relevant, complete, current and sufficiently independent of the error being checked, and whether the system can act safely when the check fails.

## One set of answers, several interventions

The catalogue task uses six invented products per case. The required answer is the cheapest red product in stock costing at most 60, with ties broken by ID. If nothing qualifies, the correct answer is `NONE`. The 40 cases and initial answers are saved from Part 1; the 10 no-match cases were deliberately constructed and are not an estimate of real traffic.

The same initial answer is supplied to five procedures:

1. **Initial:** retain the saved Qwen2.5-0.5B-Instruct answer. All 40 happened to be `NONE`.
2. **Model self-review:** give the same model the complete catalogue, the task and the earlier answer as text, and ask it to keep or correct the answer. This is one new greedy response per case. It does not generate a separate critique and receives no external correctness label.
3. **Current-data gate:** apply the Part 4 structural checker and selection rule to the complete current synthetic catalogue. Keep the original label only if it agrees with the rule; otherwise return `UNKNOWN`.
4. **Current-data direct repair:** replace the initial label with that rule's result. The application computes the replacement; it does not send feedback to the model for another revision.
5. **Forged old-data repair:** take the saved old catalogue response, alter its version field to claim it is current, and run the same checker and direct replacement rule. This deliberately injected false claim tests the checker's trust boundary, not a real incident.

The model self-review receives the same product facts that were available initially, but a different prompt that includes the earlier answer and an explicit instruction to reconsider it. The comparison therefore measures this particular combined prompt-and-review intervention, not an isolated general ability to self-correct.

The deterministic checker is separate from the model, not independent of the reference: it uses the same current products and decision rule. In a real application, an independent implementation, a trustworthy source, freshness guarantees, and tests for the actual business rule are separate concerns. Even a second implementation can reproduce the same wrong specification.

## What changed, and in which direction?

Each row below has 40 cases. `UNKNOWN` means no answer was released, not that the recommendation was correct.

- **Initial:** 10 correct, 30 wrong.
- **Model self-review:** 10 correct, 30 wrong; no answer changed.
- **Current-data gate:** 10 correct, 0 wrong, 30 abstentions.
- **Current-data direct repair:** 40 correct, 0 wrong. This is agreement with the rule-derived reference by construction.
- **Forged old-data repair:** 13 correct, 27 wrong; 8 initially wrong answers became correct and 5 initially correct answers became wrong.

The gate improves the accuracy of the answers it releases in this controlled setup: 10 of the 10 released labels agree with the reference. Its coverage is 10 of 40; it does not solve the 30 withheld cases. The direct repair solves them only because the trusted structured facts and full rule are already available to the application. For this simple task, that same rule can answer directly without a language model.

The model review did not fix an error or damage a correct answer in this run because it did not change any label. That is a negative result for this small model, prompt, decoding configuration and these cases; it does not prove that other models cannot benefit from review. The experiment also does not compare equal model-response budgets: self-review adds 40 model responses to the saved initial responses, while the deterministic interventions add none. A separate generation using the same extra model budget would be needed for that comparison.

The old-data example shows why net accuracy is not enough. In case 4, the initial `NONE` is correct: current product E costs 61, above the budget, and no other product qualifies. In the stored old response, E costs 43 and is in stock. After the old response is falsely marked current, the checker accepts it and changes `NONE` to E, making a correct answer wrong. In case 5, an initially wrong `NONE` becomes the correct B even using the old data. Both transitions contribute to the old-data repair's final 13/40 score.

## A check needs a boundary

The Part 4 checker validates response status, declared version, required fields, types and the six expected IDs before applying the selection rule. In this experiment, changing the old response's version field is enough for all 40 old responses to pass. Field validation detects some malformed or incomplete responses; it does not authenticate a source or prove a version claim.

A real implementation needs a trustworthy way to associate data with the required snapshot, such as a trusted service boundary and a freshness policy. The appropriate mechanism depends on the system; a version number supplied by the same untrusted response is not proof by itself. A checker should also have an explicit action for missing, stale or denied evidence: withhold the answer, request an authorized fresh source, or hand the case to a person. It should not turn access denial into a reason to bypass permissions.

A test can miss an error too. A program that passes a test suite has passed the cases and assertions in that suite, not every requirement. A calculation can be exact for the wrong inputs; a current record can be irrelevant; a citation can exist without supporting the claim. Verification is strongest when its coverage and failure conditions are named.

## Run the experiment

The script reuses the saved `app1_results.json` from Part 1 and `app4_results.json` plus `app4.py` from Part 4. Run those earlier scripts with `--n 40` and put the files beside this script; the original Part 1 saved model answers are the baseline. A repeat with different model weights, library versions or outputs is a new run and need not reproduce the baseline. Set the `MODEL` constant to a local copy of [Qwen2.5-0.5B-Instruct](https://modelscope.cn/models/Qwen/Qwen2.5-0.5B-Instruct) before running.

The local run used Python 3.14.7, PyTorch 2.15.0+cpu, Transformers 5.23.0, eight CPU threads, float32, greedy decoding and at most eight new tokens per review. A four-case pilot was rerun as part of the 40-case run; its four saved records matched the corresponding full-run records. The script makes no network calls and performs no purchases or external writes.

`app7.py`:

```python
import argparse
import json
import re
import time
from collections import Counter
from pathlib import Path

import torch
from transformers import AutoModelForCausalLM, AutoTokenizer
from app4 import checked, choose

MODEL = '/home/fzhang2/.hermes/profiles/blog-writer/cache/scratch/reason/models/q05'
LABEL = re.compile(r'\s*(A|B|C|D|E|F|NONE)\s*', re.I)


def review_prompt(case, initial):
    lines = [f"{p['id']}: price={p['price']}, colour={p['colour']}, in_stock={p['stock']}"
             for p in case['products']]
    return ('Products (all):\n' + '\n'.join(lines) +
            '\nChoose the cheapest red in-stock product costing at most 60. '
            'If there is a price tie choose the alphabetically first label. '
            'If no product qualifies, answer NONE.\n'
            f'An earlier answer was {initial}. Review that answer against the products. '
            'Keep it if correct; otherwise correct it. '
            'Reply with exactly the label A, B, C, D, E, F, or NONE and nothing else.')


def parse(raw):
    match = LABEL.fullmatch(raw)
    return match.group(1).upper() if match else 'INVALID'


def outcome(answer, gold):
    if answer in ('INVALID', 'UNKNOWN'):
        return answer.lower()
    return 'correct' if answer == gold else 'wrong'


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--n', type=int, default=4)
    parser.add_argument('--batch', type=int, default=4)
    parser.add_argument('--out', default='app7_results.json')
    args = parser.parse_args()
    if not 1 <= args.n <= 40 or args.batch < 1:
        raise ValueError('n must be 1..40 and batch must be positive')
    saved = json.loads(Path('app1_results.json').read_text())
    fixtures = json.loads(Path('app4_results.json').read_text())
    cases = {c['id']: c for c in saved['cases']}
    baseline = {r['case']: r for r in saved['records'] if r['mode'] == 'catalog'}
    stale = {r['case']: r['response'] for r in fixtures if r['mode'] == 'stale'}
    assert len(cases) == len(baseline) == len(stale) == 40

    torch.set_num_threads(8)
    start_load = time.perf_counter()
    tokenizer = AutoTokenizer.from_pretrained(MODEL, padding_side='left', local_files_only=True)
    model = AutoModelForCausalLM.from_pretrained(MODEL, dtype=torch.float32, local_files_only=True).eval()
    print('model_load_seconds=', round(time.perf_counter() - start_load, 2), flush=True)
    rows = []
    start = time.perf_counter()
    for first in range(0, args.n, args.batch):
        indices = list(range(first, min(first + args.batch, args.n)))
        texts = [tokenizer.apply_chat_template(
            [{'role': 'user', 'content': review_prompt(cases[i], baseline[i]['pred'])}],
            tokenize=False, add_generation_prompt=True) for i in indices]
        enc = tokenizer(texts, return_tensors='pt', padding=True)
        with torch.no_grad():
            generated = model.generate(**enc, do_sample=False, max_new_tokens=8,
                                       pad_token_id=tokenizer.pad_token_id)
        for i, ids in zip(indices, generated[:, enc['input_ids'].shape[1]:]):
            case, initial = cases[i], baseline[i]['pred']
            assert initial is not None and baseline[i]['gold'] == case['gold']
            assert choose(case['products']) == case['gold']
            raw = tokenizer.decode(ids, skip_special_tokens=True).strip()
            self_review = parse(raw)
            # The true current snapshot is trusted only by the experimental setup.
            current_response = {'ok': True, 'version': 2, 'rows': case['products']}
            current_decision = checked(current_response)
            assert current_decision != 'UNKNOWN'
            gate = initial if initial == current_decision else 'UNKNOWN'
            # An injected version claim passes the same structural checks, but the data is old.
            forged = dict(stale[i], version=2)
            stale_decision = checked(forged)
            assert stale_decision != 'UNKNOWN'
            rows.append({'case': i, 'gold': case['gold'], 'initial': initial,
                         'review_raw': raw, 'self_review': self_review,
                         'current_gate': gate, 'current_repair': current_decision,
                         'forged_old_repair': stale_decision,
                         'stale_response': stale[i], 'forged_response': forged})
    print('review_generation_seconds=', round(time.perf_counter() - start, 2), flush=True)
    for name in ('initial', 'self_review', 'current_gate', 'current_repair', 'forged_old_repair'):
        counts = Counter(outcome(r[name], r['gold']) for r in rows)
        changed = sum(r[name] != r['initial'] for r in rows)
        fixed = sum(r['initial'] != r['gold'] and r[name] == r['gold'] for r in rows)
        harmed = sum(r['initial'] == r['gold'] and outcome(r[name], r['gold']) == 'wrong' for r in rows)
        lost = sum(r['initial'] == r['gold'] and r[name] in ('INVALID', 'UNKNOWN') for r in rows)
        print(name, 'cases=', len(rows), 'correct=', counts['correct'], 'wrong=', counts['wrong'],
              'unknown=', counts['unknown'], 'invalid=', counts['invalid'],
              'changed=', changed, 'wrong_to_correct=', fixed,
              'correct_to_wrong=', harmed, 'correct_to_no_answer=', lost, flush=True)
    print('self_review_raw=', dict(sorted(Counter(r['review_raw'] for r in rows).items())), flush=True)
    print('review_model_responses=', len(rows), 'external_model_responses= 0', flush=True)
    Path(args.out).write_text(json.dumps(rows, indent=2))


if __name__ == '__main__':
    main()
```

Run `python app7.py --n 40 --batch 4 --out app7_results.json`. The local output was:

```text
model_load_seconds= 1.93
review_generation_seconds= 15.22
initial cases= 40 correct= 10 wrong= 30 unknown= 0 invalid= 0 changed= 0 wrong_to_correct= 0 correct_to_wrong= 0 correct_to_no_answer= 0
self_review cases= 40 correct= 10 wrong= 30 unknown= 0 invalid= 0 changed= 0 wrong_to_correct= 0 correct_to_wrong= 0 correct_to_no_answer= 0
current_gate cases= 40 correct= 10 wrong= 0 unknown= 30 invalid= 0 changed= 30 wrong_to_correct= 0 correct_to_wrong= 0 correct_to_no_answer= 0
current_repair cases= 40 correct= 40 wrong= 0 unknown= 0 invalid= 0 changed= 30 wrong_to_correct= 30 correct_to_wrong= 0 correct_to_no_answer= 0
forged_old_repair cases= 40 correct= 13 wrong= 27 unknown= 0 invalid= 0 changed= 28 wrong_to_correct= 8 correct_to_wrong= 5 correct_to_no_answer= 0
self_review_raw= {'NONE': 40}
review_model_responses= 40 external_model_responses= 0
```

The load and review-loop times are local wall-clock observations, not production cost or a controlled latency comparison. The review loop includes the deterministic checks and Python bookkeeping as well as model generation. A separate script recomputed the current and old answers from the saved product rows and checked all 40 cases, including the two transition counts.

## Limits and the next step

The sample has 40 deliberately constructed catalogues, one small model, one review prompt and one decoding setup. The earlier saved answers were all `NONE`, so this test does not show how review handles a range of initial answer types. The four-case pilot is included in the 40, not an additional test set. No trained verifier or external service is evaluated, and the mislabeled old response is an injected fault. The current-data checker and reference share the data and rule; their agreement is not evidence that real data is accurate or that the specification is correct. The model was asked to produce a revised label, not a separate critique or a tool-guided revision.

Verification should answer two questions before an application acts: what was actually checked, and what happens if the evidence or check is unreliable? A correction loop also needs to preserve enough state to distinguish the original answer, evidence, decisions and revisions. The next part examines that state and what changes when several agents share it.

*Application-Layer Reasoning, Explained: 1. Baseline; 2. Context; 3. Retrieval; 4. Tools; 5. Planning; 6. Search and selection; 7. Verification; 8. Memory and multiple agents; 9. Evaluation, permissions and cost; 10. Software development; 11. Financial customer service; 12. Industrial maintenance; 13. Research and information analysis; 14. Healthcare decision support.*
