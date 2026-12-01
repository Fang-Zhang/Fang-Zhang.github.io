---
title: "Application-Layer Reasoning, Explained (6/14): More Candidates Do Not Guarantee a Better Answer"
date: 2027-08-10 06:00:00 +1200
categories: [Tech, AI/ML]
tags: [LLM applications, reasoning systems, agents, search, verification, series]
description: "A synthetic catalogue experiment separates candidate coverage, voting, weak checks and an exact reference-based checker."
---

**Where this sits:** Part 5 followed a single workflow with a bounded fallback. This part considers several candidate answers and how a system chooses among them. Part 7 examines verification and correction in more detail.

Generating more candidates increases the opportunity to find a good answer. It does not ensure the selection procedure will recognize that answer, and a checker can accept a plausible candidate that misses a global requirement.

On 40 synthetic catalogue cases, a uniform random sampler draws one, two, four, eight or sixteen candidates per case. The correct label appears in 10, 14, 21, 28 and 37 cases respectively. A frequency vote over the same candidates selects the correct label in 10, 7, 4, 2 and 2 cases. This sampler is deliberately unrelated to the product facts; those vote counts are not results for an LLM or evidence that voting generally gets worse with more samples.

A weak checker followed by a cheapest-passing-candidate rule matches the reference in 37 cases at sixteen draws, returns two wrong answers and abstains once. An exact checker with the complete trusted catalogue returns 37 correct answers and abstains three times. It knows the same rule and current data as the reference: that is an oracle-like consistency check, not an independent production evaluation.

![Candidate coverage, selection outcomes and exact-check work for five sample sizes](/assets/pic/app-reasoning-6-search.png)
_There are 40 cases per row. Coverage means the correct label appeared among the candidates; it is not itself a selected answer. `UNKNOWN` is an abstention. The exact checker is reference-based, and its inspection counts describe this implementation._

## Generation, selection and verification are different steps

A candidate generator proposes possibilities. A selector chooses or rejects them. A verifier assesses a candidate against some conditions. Those components can fail separately:

- The correct answer may never be generated.
- It may be generated but lose to a more frequent or higher-scored wrong answer.
- A verifier may accept an answer that meets a local requirement but fails a global one.
- A verifier may reject every candidate, leaving an abstention rather than a solution.

[Self-Consistency](https://arxiv.org/html/2203.11171v4) samples multiple model reasoning paths and aggregates their final answers. [Tree of Thoughts](https://arxiv.org/html/2305.10601v2) explores intermediate language-model-generated steps and uses evaluations to guide search. [Training Verifiers to Solve Math Word Problems](https://arxiv.org/html/2110.14168v2) studies a trained verifier that ranks generated solutions. Those papers use models and tasks different from the demonstration here. The local script samples labels uniformly, contains no model, and implements none of those methods.

## A deliberately simple candidate generator

The task is the same catalogue decision as earlier in the series: among six products, choose the cheapest red item in stock costing at most 60, breaking ties by ID. If none qualifies, return `NONE`.

For each case, the generator samples with replacement from seven labels: A through F and `NONE`. Every label has the same sampling probability, regardless of the catalogue. A fixed per-case pseudorandom seed makes the larger candidate sets extensions of the smaller ones. The four-case pilot is included in the 40 cases; the five candidate-set sizes are not independent samples of new cases.

All three selection procedures receive the same candidates for a case and a given budget:

1. **Vote:** choose the most frequent label, breaking frequency ties alphabetically. It always answers, even when every candidate is wrong.
2. **Weak check:** accept a product if that product is red, in stock and within budget, without checking whether an unsampled product is cheaper. Accept `NONE` without checking the full catalogue. Among accepted products, choose the cheapest; if no accepted product exists, choose `NONE` if it was sampled, otherwise abstain.
3. **Exact check:** for each distinct candidate, scan all six current products and accept it only if it equals the cheapest qualifying product, or if it is `NONE` and no product qualifies. If the correct label was not sampled, return `UNKNOWN`.

The weak rule is deliberately incomplete, not a trained verifier. The exact checker is deliberately given the complete current catalogue and applies the same rule that defines the reference. If that catalogue is stale or untrusted, the check inherits the problem. It cannot certify facts it has not independently established.

## Coverage is not a selected answer

For each candidate budget below, the denominator is 40 cases:

- **1 draw:** target present 10; vote correct 10; weak correct 10, wrong 6, abstain 24; exact correct 10, abstain 30.
- **2 draws:** target present 14; vote correct 7; weak correct 14, wrong 6, abstain 20; exact correct 14, abstain 26.
- **4 draws:** target present 21; vote correct 4; weak correct 21, wrong 7, abstain 12; exact correct 21, abstain 19.
- **8 draws:** target present 28; vote correct 2; weak correct 28, wrong 6, abstain 6; exact correct 28, abstain 12.
- **16 draws:** target present 37; vote correct 2; weak correct 37, wrong 2, abstain 1; exact correct 37, abstain 3.

The vote always returns one of the sampled labels, so its remaining cases are wrong, not abstentions. Its fall in this run reflects a uniform, uninformed generator, deterministic alphabetical tie-breaking and a particular finite sample. It is not a test of the distribution of LLM-generated reasoning paths.

In case 0 at four draws, the target `NONE` is present alongside A, D and F. All four appear once, so alphabetical tie-breaking selects A. The exact checker selects `NONE`. The right answer was available, but a frequency tie did not identify it.

In case 7 at four draws, the candidates are `NONE`, `NONE`, C and C. The correct answer F is absent. The weak checker accepts C because it satisfies the local product constraints; it does not establish that no cheaper qualifying item exists. The exact checker returns `UNKNOWN`. No selector restricted to these sampled labels can return F in this case without generating or looking it up separately.

## A checker can pass the wrong candidate

At sixteen draws, the exact checker evaluates 252 distinct candidate-case pairs. Against the reference-derived exact check, the weak checker has 37 true accepts, 43 false accepts, no false rejects and 172 true rejects. Thus 43 of its 80 accepted candidate-case pairs are not the globally correct label. These are counts of distinct candidates within each case, not 252 independent tasks or a probability for a real verifier.

The weak selection rule still returns only two wrong final answers at this budget: when the correct product is among the accepted candidates, choosing the cheapest accepted product recovers it in this particular task. Candidate-level false acceptance and final-answer error are different measurements. This selection rule can mask some weak checks; it does not make the checks reliable.

The exact checker abstains on all three cases whose target is absent at sixteen draws. It has no wrong final labels by construction, because its full-catalogue rule defines the reference. This is a useful ceiling for this toy setup, not evidence that an actual verifier is perfect.

## Search has a cost

The sixteen-draw condition considers 640 sampled labels across 40 cases. After deduplication within each case, the exact checker processes 252 distinct candidate-case pairs and inspects six product rows for each, for 1,512 row inspections. At one draw, it inspects 240 rows across the 40 cases. These counts exclude fixture generation, reference-label computation and weak-check work.

The implementation intentionally rescans the catalogue for each distinct candidate to make verification work visible. It is not an efficient production design: with a complete trusted six-item catalogue, the system could scan each catalogue once and directly compute the answer. That would make random candidate search unnecessary for this task. Real applications differ in their evidence access, candidate costs and verification requirements; these row counts are not service latency, token usage or prices.

## Run the experiment

The script uses `make_case` and `choose` from `app4.py` in Part 4. Save that earlier script beside the following `app6.py`. Both use the Python standard library; the local run used Python 3.14.7 on Linux. No model or network service is called.

`app6.py`:

```python
import argparse, json, random
from collections import Counter
from pathlib import Path
from app4 import make_case, choose

KS = (1, 2, 4, 8, 16)
CHOICES = list('ABCDEF') + ['NONE']


def weak_accept(candidate, by_id):
    # Deliberately incomplete: NONE is accepted without proving no item qualifies.
    if candidate == 'NONE':
        return True
    p = by_id[candidate]
    return p['colour'] == 'red' and p['stock'] == 'yes' and p['price'] <= 60


def exact_accept(candidate, products):
    # Deliberately scan every row for each distinct candidate.
    eligible = []
    inspections = 0
    for p in products:
        inspections += 1
        if p['colour'] == 'red' and p['stock'] == 'yes' and p['price'] <= 60:
            eligible.append(p)
    target = min(eligible, key=lambda p: (p['price'], p['id']))['id'] if eligible else 'NONE'
    return candidate == target, inspections


def evaluate(i, k):
    products = make_case(i)
    by_id = {p['id']: p for p in products}
    gold = choose(products)
    rng = random.Random(6800 + i)
    candidates = [rng.choice(CHOICES) for _ in range(k)]
    counts = Counter(candidates)
    vote = min(counts, key=lambda x: (-counts[x], x))
    unique = list(dict.fromkeys(candidates))
    checks = []
    for c in unique:
        weak = weak_accept(c, by_id)
        exact, inspections = exact_accept(c, products)
        checks.append({'candidate': c, 'weak_accept': weak, 'exact_accept': exact,
                       'row_inspections': inspections})
    passing = [x['candidate'] for x in checks if x['weak_accept']]
    items = [by_id[c] for c in passing if c != 'NONE']
    weak_choice = (min(items, key=lambda p: (p['price'], p['id']))['id'] if items
                   else ('NONE' if 'NONE' in passing else 'UNKNOWN'))
    exact_choices = [x['candidate'] for x in checks if x['exact_accept']]
    assert len(exact_choices) <= 1
    exact_choice = exact_choices[0] if exact_choices else 'UNKNOWN'
    return {'case': i, 'k': k, 'gold': gold, 'candidates': candidates,
            'checks': checks, 'vote': vote, 'weak': weak_choice, 'exact': exact_choice}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--n', type=int, default=4)
    parser.add_argument('--out', default='app6_results.json')
    args = parser.parse_args()
    if args.n < 1:
        raise ValueError('n must be positive')
    results = [evaluate(i, k) for k in KS for i in range(args.n)]
    for k in KS:
        group = [r for r in results if r['k'] == k]
        all_checks = [c for r in group for c in r['checks']]
        print('k=', k, 'cases=', len(group), 'draws=', len(group)*k,
              'target_in_candidates=', sum(r['gold'] in r['candidates'] for r in group),
              'vote_correct=', sum(r['vote'] == r['gold'] for r in group),
              'weak_correct=', sum(r['weak'] == r['gold'] for r in group),
              'weak_wrong=', sum(r['weak'] not in (r['gold'], 'UNKNOWN') for r in group),
              'weak_unknown=', sum(r['weak'] == 'UNKNOWN' for r in group),
              'exact_correct=', sum(r['exact'] == r['gold'] for r in group),
              'exact_unknown=', sum(r['exact'] == 'UNKNOWN' for r in group))
        print('  unique_checks=', len(all_checks),
              'weak_TP=', sum(c['weak_accept'] and c['exact_accept'] for c in all_checks),
              'weak_FP=', sum(c['weak_accept'] and not c['exact_accept'] for c in all_checks),
              'weak_FN=', sum(not c['weak_accept'] and c['exact_accept'] for c in all_checks),
              'weak_TN=', sum(not c['weak_accept'] and not c['exact_accept'] for c in all_checks),
              'exact_row_inspections=', sum(c['row_inspections'] for c in all_checks))
    Path(args.out).write_text(json.dumps(results, indent=2))


if __name__ == '__main__':
    main()
```

Run `python app6.py --n 40 --out app6_results.json`. Local output:

```text
k= 1 cases= 40 draws= 40 target_in_candidates= 10 vote_correct= 10 weak_correct= 10 weak_wrong= 6 weak_unknown= 24 exact_correct= 10 exact_unknown= 30
  unique_checks= 40 weak_TP= 10 weak_FP= 6 weak_FN= 0 weak_TN= 24 exact_row_inspections= 240
k= 2 cases= 40 draws= 80 target_in_candidates= 14 vote_correct= 7 weak_correct= 14 weak_wrong= 6 weak_unknown= 20 exact_correct= 14 exact_unknown= 26
  unique_checks= 77 weak_TP= 14 weak_FP= 11 weak_FN= 0 weak_TN= 52 exact_row_inspections= 462
k= 4 cases= 40 draws= 160 target_in_candidates= 21 vote_correct= 4 weak_correct= 21 weak_wrong= 7 weak_unknown= 12 exact_correct= 21 exact_unknown= 19
  unique_checks= 127 weak_TP= 21 weak_FP= 24 weak_FN= 0 weak_TN= 82 exact_row_inspections= 762
k= 8 cases= 40 draws= 320 target_in_candidates= 28 vote_correct= 2 weak_correct= 28 weak_wrong= 6 weak_unknown= 6 exact_correct= 28 exact_unknown= 12
  unique_checks= 192 weak_TP= 28 weak_FP= 33 weak_FN= 0 weak_TN= 131 exact_row_inspections= 1152
k= 16 cases= 40 draws= 640 target_in_candidates= 37 vote_correct= 2 weak_correct= 37 weak_wrong= 2 weak_unknown= 1 exact_correct= 37 exact_unknown= 3
  unique_checks= 252 weak_TP= 37 weak_FP= 43 weak_FN= 0 weak_TN= 172 exact_row_inspections= 1512
```

A separate checker re-scored all 200 case-budget records against the saved Part 1 products and labels, checked the nested candidate streams and verifier decisions, and confirmed the inspection counts. The first implementation generated sixteen random choices even for smaller budgets and sliced the prefix. It was corrected to generate exactly the budgeted number, then the pilot and full run were repeated; all 200 saved candidate and decision records matched the first run. The reported counts use the corrected script.

## Limits and the next step

This experiment has 40 synthetic catalogues, one fixed set of per-case seeds, five nested budgets and an intentionally uninformed uniform candidate generator. It does not test a model, model-generated diversity, a learned verifier, tree search or a production service. The exact checker and reference share the same catalogue and rule; `UNKNOWN` is counted separately from correct answers. The weak checker and ranking rule are hand-designed for this task, and the same result need not hold for different candidates or selectors.

Search expands the set of possibilities; selection determines what happens to that opportunity. Verification adds another dependency: the quality and trustworthiness of the evidence used to check an answer. The next part examines how checks and corrections interact when the first answer is already available.

*Application-Layer Reasoning, Explained: 1. Baseline; 2. Context; 3. Retrieval; 4. Tools; 5. Planning; 6. Search and selection; 7. Verification; 8. Memory and multiple agents; 9. Evaluation, permissions and cost; 10. Software development; 11. Financial customer service; 12. Industrial maintenance; 13. Research and information analysis; 14. Healthcare decision support.*
