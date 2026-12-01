---
title: "Application-Layer Reasoning, Explained (3/14): Finding the Right Record Is Not Enough"
date: 2027-08-07 06:00:00 +1200
categories: [Tech, AI/ML]
tags: [LLM applications, reasoning systems, agents, retrieval, evidence, series]
description: "A synthetic retrieval experiment separates finding a relevant record from having current, sufficient evidence for a decision."
---

**Where this sits:** Part 2 examined what survives in the context supplied to a model. Part 3 moves one step earlier: how an application finds candidate evidence, checks which version applies, and decides whether it has enough information to answer. Part 4 examines tool calls and their results.

A search result can contain the right answer and still lead to the wrong decision. The reason is not necessarily a failure to retrieve the right document. An obsolete record, an omitted competitor or a conflict between sources can change what the evidence supports.

In this post's 40 synthetic catalogue cases, a simple keyword retriever returned the current winning product record in all 30 cases that had a winner. Yet a deterministic decision made from the six retrieved records matched the current answer in only 29 of the 40 cases. Eleven wrong decisions selected an old record. The result is a deliberately small demonstration of evidence selection, not an evaluation of a real search engine or a language model.

![A synthetic comparison of retrieved evidence, recommendations and abstention](/assets/pic/app-reasoning-3-retrieval.png)
_The winner-record measure applies only to the 30 cases with a current winner; the decision measures cover all 40. Latest-by-ID uses the same current records that define the answer key. The guarded method abstains when it cannot verify complete current coverage, using an assumed trusted manifest._

## Retrieval brings candidates, not guarantees

A retrieval-augmented application typically takes a question, searches an external collection, selects candidate material and presents some of it to a model or another decision procedure. The candidates may be useful without being sufficient or current.

The original [Retrieval-Augmented Generation paper](https://arxiv.org/html/2005.11401v4) combined a sequence-to-sequence generator with a neural retriever over a dense Wikipedia index. It studied two ways to condition generated output on retrieved passages. That architecture is more specific than the broad application pattern often called RAG today: the toy below has neither a trained retriever nor a generator.

There are several distinct questions at the retrieval boundary:

- **Relevance:** does the result concern the product or question?
- **Identity:** which product, document or policy does it describe?
- **Version and authority:** which source and version apply to this decision?
- **Coverage:** are the other facts needed to compare alternatives also available?
- **Support:** do the returned facts actually justify this answer, or only make it plausible?

A similarity score addresses a ranking problem. It is not, by itself, a certificate that a result is authoritative, complete or still valid. A citation identifies an item; checking whether that item supports the claim is a separate step.

## The catalogue gains a history

The starting point is the same 40 invented cases used in the previous posts. Each current catalogue has six products, A to F. The request remains: select the cheapest red product in stock and priced at most 60, breaking ties alphabetically; return `NONE` if none exists.

Each product now has two synthetic records: an older version 1 and a current version 2. Version 2 contains the original case's data. Version 1 keeps the same product and colour but may have a different price and stock status, generated with a fixed seed. There are 12 records per case. The experiment assumes that a trusted manifest identifies A to F and version 2 as current. This is a strong toy assumption: the program does not establish that a real timestamp or source is trustworthy.

Three procedures are evaluated:

1. **Keyword top 6.** Rank records by how many of the two toy terms `red` and `yes` they contain; ties are broken by product label and then older version first. Take six records and apply the price, colour and stock rules to those records. This simple term counter is not BM25 or a production retriever. The final choice uses the cheapest qualifying retrieved record, even if it is old.
2. **Guarded top 6.** Retrieve the same six records, but answer only if the trusted manifest confirms that all six current product records are present. Otherwise return `UNKNOWN`. This is a conservative completeness rule chosen for the demonstration; an omitted record is not proof that no product qualifies.
3. **Latest by ID.** For each known product ID, take its highest version and apply the same selection rule. This uses all six current records by construction. Those same records define the reference answer, so its score is an oracle-like sanity check, not an independent measure of retrieval quality.

All three methods inspect the same 12-record synthetic collection; the first two return six ranked records, while latest-by-ID selects one current record for each product. The procedures differ in ranking, coverage requirements and use of version metadata. The experiment does not isolate a single one of those changes.

## A right record beside a wrong one

In one case, current C is red, in stock and costs 43. Current D is also red and in stock but costs 57, so C is the correct choice. An older D record says the price is 41. The top six contain both current C and both versions of D. The decision rule sees the old price of 41 and chooses D.

The current winner record was present, but its presence did not make the decision correct. This particular failure requires both an outdated record and a decision procedure that treats the old and current records as alternatives rather than resolving their versions. Finding C is useful; it does not automatically resolve the conflict about D.

## What the experiment measured

Across the 40 cases:

- **Winner-record hit rate:** the current winning record appeared in the keyword top six in 30/30 cases with a winner. This does not cover the ten `NONE` cases and does not establish complete evidence for a cheapest-item comparison.
- **Current coverage:** the keyword top six contained all six current records in 0/40 cases. Of the 240 returned records, 129 were older versions.
- **Keyword decision:** 29/40 final labels matched the current answer. Of the 11 mismatches, five selected a product where the current answer was `NONE`; six selected the wrong product where a current winner existed. All 11 mismatches selected an older record. Four additional selections used older records but happened to produce the correct product label.
- **Guarded decision:** 0 answers and 40 `UNKNOWN` responses. The guard avoids making an unsupported catalogue decision in this construction, but provides no recommendation on any case. An abstention is not counted as a correct recommendation.
- **Latest by ID:** 40/40 answer-key matches. This follows from using the same current records and rule as the reference; it does not demonstrate that a real inventory is complete or that a model can use the records.

The 29 matches count final labels, not verified evidence. A label can match by coincidence even when the selected record is old. Conversely, the 30/30 winner-record figure is a narrow positive-case hit rate, not recall of every record needed to prove the cheapest answer.

The four-case pilot is included in the 40 cases. The experiment uses no model inference, embeddings, real inventory, external search or live updates. It demonstrates application-level information handling without claiming that the small model from Parts 1 and 2 has improved.

## Ranking, provenance and coverage

Different tasks need different evidence. To answer a simple fact lookup, one reliable current passage may be enough. To identify the cheapest eligible item, the system needs either all relevant candidates or an authoritative query that guarantees the minimum under the specified constraints. A top-k similarity list alone does not provide that guarantee.

A practical design can separate the following steps:

1. **Form a query from the task.** Preserve the product attributes, budget and eligibility conditions. Record which parts are search terms and which require exact checks.
2. **Retrieve candidates.** Keyword, dense-vector and hybrid retrieval have different strengths. A second-stage reranker can reorder candidates, but cannot recover a relevant item that was never retrieved unless the system searches again.
3. **Apply source and version rules.** Track document ID, origin, version and applicable time. Resolve superseded records where the application has a trustworthy rule; otherwise retain the conflict and escalate or seek confirmation.
4. **Check coverage and support.** Determine whether the returned set supports the intended claim. For a database-backed minimum, prefer an authoritative structured query when available; for an unstructured collection, measure retrieval coverage on labelled examples and avoid treating missing search results as proof of absence.
5. **Present and validate the answer.** Associate claims with supporting records, preserve uncertainty and validate constraints independently where possible. A model-generated citation still needs checking.

The [BEIR benchmark](https://arxiv.org/html/2104.08663v4) evaluated diverse retrieval approaches across multiple datasets and tasks. Its authors found BM25 a strong zero-shot baseline and did not find one approach that consistently outperformed the others across all datasets; they also discuss annotation biases and computational trade-offs. That supports evaluating retrieval against the actual task rather than assuming that a particular ranking method always wins. The tiny term counter in this post is not an implementation or reproduction of BEIR.

## Run the experiment

The following script uses only the Python standard library. The local run used Python 3.14.7 on CPU. It regenerates the same 40 current cases and adds seeded historical records; it writes the full collection, retrieved records and decisions to JSON. The script makes no network calls and performs no external writes beyond its local output file.

`app3.py`:

```python
import argparse, json, random
from collections import Counter
from pathlib import Path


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
    return products


def records_for(i):
    rng = random.Random(40000 + i)
    docs = []
    for p in make_case(i):
        old = dict(p, price=max(1, p['price'] + rng.randrange(-20, 21)),
                   stock=rng.choice(['yes', 'no']), version=1)
        current = dict(p, version=2)
        docs.extend([old, current])
    return docs


def choose(docs):
    eligible = [d for d in docs if d['colour'] == 'red' and d['stock'] == 'yes' and d['price'] <= 60]
    if not eligible:
        return 'NONE', None
    best = min(eligible, key=lambda d: (d['price'], d['id'], d['version']))
    return best['id'], best['version']


def lexical_top6(docs):
    # Count the query terms red and yes. Ties use label, then older version.
    def key(d):
        terms = {d['colour'], d['stock']}
        return (-len(terms & {'red', 'yes'}), d['id'], d['version'])
    return sorted(docs, key=key)[:6]


def latest_by_id(docs):
    # Toy source manifest: exactly one version 2 record per known product.
    return [max((d for d in docs if d['id'] == label), key=lambda d: d['version'])
            for label in 'ABCDEF']


def run(i):
    docs = records_for(i)
    current = latest_by_id(docs)
    gold, _ = choose(current)
    lexical = lexical_top6(docs)
    raw, cited_version = choose(lexical)
    visible = {(d['id'], d['version']) for d in lexical}
    complete = all((label, 2) in visible for label in 'ABCDEF')
    # Guard uses the trusted toy manifest; it does not guess missing inventory.
    guarded = raw if complete else 'UNKNOWN'
    return {'case': i, 'docs': docs, 'gold': gold, 'lexical_docs': lexical,
            'lexical_answer': raw, 'lexical_answer_version': cited_version,
            'guarded_answer': guarded,
            'gold_current_document_found': gold != 'NONE' and (gold, 2) in visible,
            'all_current_documents_found': complete,
            'latest_answer': choose(current)[0]}


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--n', type=int, default=4)
    p.add_argument('--out', default='app3_results.json')
    args = p.parse_args()
    rows = [run(i) for i in range(args.n)]
    lexical_correct = sum(r['lexical_answer'] == r['gold'] for r in rows)
    positives = [r for r in rows if r['gold'] != 'NONE']
    guarded_answered = [r for r in rows if r['guarded_answer'] != 'UNKNOWN']
    print('cases=', len(rows), 'positive=', len(positives))
    print('lexical_top6: answer_correct=', lexical_correct,
          'gold_current_found=', sum(r['gold_current_document_found'] for r in positives), '/', len(positives),
          'all_current_found=', sum(r['all_current_documents_found'] for r in rows),
          'old_docs=', sum(d['version'] == 1 for r in rows for d in r['lexical_docs']), '/', 6 * len(rows),
          'cited_old=', sum(r['lexical_answer_version'] == 1 for r in rows),
          'answers=', dict(sorted(Counter(r['lexical_answer'] for r in rows).items())))
    print('guarded_top6: answered_correct=', sum(r['guarded_answer'] == r['gold'] for r in guarded_answered),
          'answered_wrong=', sum(r['guarded_answer'] != r['gold'] for r in guarded_answered),
          'unknown=', len(rows) - len(guarded_answered))
    print('latest_by_id: answer_correct=', sum(r['latest_answer'] == r['gold'] for r in rows),
          'all_current_found=', len(rows), '(same current records define gold)')
    Path(args.out).write_text(json.dumps(rows, indent=2))


if __name__ == '__main__':
    main()
```

Run `python app3.py --n 40 --out app3_results.json`. Output from the local run:

```text
cases= 40 positive= 30
lexical_top6: answer_correct= 29 gold_current_found= 30 / 30 all_current_found= 0 old_docs= 129 / 240 cited_old= 15 answers= {'A': 8, 'B': 5, 'C': 5, 'D': 9, 'E': 3, 'F': 5, 'NONE': 5}
guarded_top6: answered_correct= 0 answered_wrong= 0 unknown= 40
latest_by_id: answer_correct= 40 all_current_found= 40 (same current records define gold)
```

The current products and reference labels were checked against the saved cases from Part 1; each generated collection was checked to contain one record per product and version. Because latest-by-ID also constructs the reference, agreement with that reference is expected. The checks do not validate the simulated historical changes against a real data source.

## Limits and the next step

The corpus has only six products and two versions per product, with invented updates and a fixed tie-breaking rule. The trusted manifest is assumed, not inferred; the keyword scorer is deliberately simple; the guard demands full coverage even where a more selective authoritative query could establish the answer. The same 40 cases were used throughout, with no held-out set, and the pilot is included. This is not a comparison of BM25, vector search, rerankers or deployed systems, and it measures no retrieval latency or model accuracy. A different corpus, ranking, authority rule or query can produce different results.

Retrieval adds access to information. It does not remove the need to identify the right source, resolve versions and establish that the evidence is sufficient. The next part examines what happens when an application calls a tool to obtain or act on information, including errors, permissions and the difference between a successful call and a successful task.

*Application-Layer Reasoning, Explained: 1. Baseline; 2. Context; 3. Retrieval; 4. Tools; 5. Planning; 6. Search and selection; 7. Verification; 8. Memory and multiple agents; 9. Evaluation, permissions and cost; 10. Software development; 11. Financial customer service; 12. Industrial maintenance; 13. Research and information analysis; 14. Healthcare decision support.*
