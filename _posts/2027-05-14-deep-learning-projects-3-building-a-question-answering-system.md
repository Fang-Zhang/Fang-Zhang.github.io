---
title: 'Deep Learning Projects (3/13): Building a Question-Answering System'
date: 2027-05-14 05:55:01 +1200
categories: [AI]
tags: [Deep Learning, Natural Language Processing, Information Retrieval, Question Answering, Machine Learning Projects]
---

**Where this sits: 3/13** - Part 2 learned word vectors from a book. Here we use those vectors, alongside two non-neural baselines, to search the book for paragraphs that might answer a question. The important word is *might*: retrieval finds candidate evidence; it does not establish that the evidence answers the question.

1. Predicting with a Neural Network
2. Learning Word Embeddings
3. Building a Question-Answering System
4. From Sequence to Sequence
5. Generating Text with a Language Model
6. Recognizing Speech
7. Recognizing Handwritten Digits
8. Detecting Objects in Images
9. Learning Image Similarity
10. Generating Image Captions
11. Estimating 3D Pose from 2D
12. Translating Images with GANs
13. Training a Deep Reinforcement Learning Agent

![Conceptual series map from word vectors to retrieval and checking evidence](/assets/pic/deep-learning-projects/part-03-series-position.png)

*Original conceptual series map, not an experiment or model output. The fourth project is a future direction, not a result of this experiment.*

## The question: can a passage retriever know when it has found an answer?

A question-answering interface can appear convincing even when it points to the wrong text. We will build a deliberately small **closed-corpus** system to make that failure visible. Given a question, it ranks paragraphs from Lewis Carroll's *Alice's Adventures in Wonderland*. We compare distinct keyword overlap, TF-IDF cosine similarity and cosine similarity between averaged neural word vectors. All three use the same paragraph boundaries, tokenizer, top-three limit and zero threshold.

This is **extractive passage retrieval**, not an LLM: the program returns up to three complete source paragraphs, with chapter and source-file line numbers. It neither generates an answer nor extracts a short answer span. A returned paragraph is a candidate citation, not proof. A score greater than zero causes a return; the scores are **not calibrated probabilities of answerability**.

The [project bundle](/assets/projects/deep-learning-projects/part-03-qa-bundle.zip) contains the actual retrieval code, configuration, questions, vocabulary and selected input-vector matrix. It deliberately omits the book; the run instructions below obtain the original separately. The experiment is small and author-labelled, not a benchmark of general question answering.

## 1. Turn a book into citable passages

The source is Project Gutenberg eBook #11, *Alice's Adventures in Wonderland*, credited in this text edition to Arthur DiBianca and David Widger: [book page](https://www.gutenberg.org/ebooks/11), [complete text](https://www.gutenberg.org/cache/epub/11/pg11.txt). The exact local file, retrieved on 30 December 2026, has 174,311 bytes and SHA-256 `01b38ea4c710a84bc18d0bd41271a5a1a92b94e97b2812f4dece97d4a694725e`. Line citations below refer to that exact file, with 1-based inclusive line numbers, not to an online URL fragment.

Gutenberg identifies the work as public domain in the United States. That does not establish its status everywhere: outside the US, check local law. The original file includes the full [Project Gutenberg License](https://www.gutenberg.org/license); check its notice, trademark and distribution-format conditions for your intended reuse. The license is also included in the bundle and embedded in the result figures' metadata. The book itself is not in the bundle. This is not legal advice.

We strip the surrounding Gutenberg material, chapter headings and immediately following titles, decorative star-only sections and standalone `THE END`. Each remaining nonempty paragraph becomes a separate passage; internal line breaks become spaces. No passage crosses a paragraph boundary. This produces **789 passages across 12 chapters**. A long paragraph can contain several events, and a short one can be unintelligible without its neighbors: paragraph boundaries are convenient, not a guarantee of self-contained evidence.

**Project Gutenberg notice** (from the retained original, section 1.E.1):

> This eBook is for the use of anyone anywhere in the United States and most other parts of the world at no cost and with almost no restrictions whatsoever. You may copy it, give it away or re-use it under the terms of the Project Gutenberg™ License included with this eBook or online at www.gutenberg.org. If you are not located in the United States, you will have to check the laws of the country where you are located before using this eBook.

[Full Project Gutenberg License](https://www.gutenberg.org/license) · [Original book text, including its full license](https://www.gutenberg.org/cache/epub/11/pg11.txt) · [Book page](https://www.gutenberg.org/ebooks/11). The full retained license is also attached to the downloadable bundle.

Here is the actual rank-one passage for a question from our set:

> The Fish-Footman began by producing from under his arm a great letter, nearly as large as himself, and this he handed over to the other, saying, in a solemn tone, “For the Duchess. An invitation from the Queen to play croquet.” The Frog-Footman repeated, in the same solemn tone, only changing the order of the words a little, “From the Queen. An invitation for the Duchess to play croquet.”

*Source: Lewis Carroll, Project Gutenberg eBook #11, Chapter VI, lines 1269–1274 of the exact text linked above. The paragraph is reproduced verbatim with original line breaks joined by spaces; see the full [Project Gutenberg License](https://www.gutenberg.org/license).*

For “What game did the Queen invite the Duchess to play?”, this passage supports **croquet**. Our program does not write that one-word answer: a person reads it in the returned passage. This distinction matters when the top passage is irrelevant.

## 2. Three ways to rank the same passages

The tokenizer lowercases, normalizes curly apostrophes, extracts ASCII words with optional internal apostrophes, and removes the fixed stopword list in `config.json`. Hyphens and digits split tokens; this is intentionally simple English-specific preprocessing. The TF-IDF index has **2,575 terms**. Each method ranks descending by its own score; ties preserve source order. The top three candidates must individually score strictly above zero, otherwise fewer are returned or the system abstains.

**Keyword coverage.** Take the distinct query tokens and count the fraction appearing at least once in a paragraph. Repeating a query word does not increase its weight; unknown query words still contribute to the denominator. The croquet question becomes `game`, `queen`, `invite`, `duchess`, `play`. The first paragraph has `queen`, `duchess` and `play`, so its score is **3/5 = 0.6**. It contains `invitation`, not the exact token `invite`. A second paragraph has the same 0.6 score; the earlier one wins the tie. Keyword matching is interpretable, but it does not understand paraphrases.

**TF-IDF cosine.** Fit a vocabulary and inverse document frequency on all 789 searchable paragraphs, without using question labels. The implementation uses raw term counts and smoothed IDF:

```text
idf(term) = ln((1 + number of passages) / (1 + passages containing term)) + 1
```

Multiply each term count by its IDF and L2-normalize the resulting vector. Build a query in the same fitted space and compute its cosine with each paragraph. Repeated words affect counts, unlike distinct keyword coverage; terms absent from the fitted vocabulary contribute nothing. A zero query vector leads to abstention. TF-IDF gives rarer shared words more weight, but it is still lexical matching, not evidence verification.

**Mean SGNS vectors.** Reuse Part 2's selected 48-dimensional skip-gram negative-sampling **input embedding table**, with 579 vocabulary words. Average the vectors of all in-vocabulary tokens in each passage or query, including repeated tokens, and L2-normalize the mean. The dot product of the normalized vectors is cosine similarity. Unknown words are omitted, not assigned invented vectors. If no token is known, the vector is zero. This is not a trained sentence encoder: averaging loses word order and can blur the few words that carry the answer.

The core of the mean calculation is copied from `qa.py`:

```python
def normalized_mean(tokens, ids, vectors):
    selected = [vectors[ids[t]] for t in tokens if t in ids]
    if not selected:
        return np.zeros(vectors.shape[1], dtype=np.float64)
    v = np.mean(selected, axis=0, dtype=np.float64)
    norm = np.linalg.norm(v)
    return v / norm if norm else np.zeros_like(v)
```

A dot product is useful only after checking what was represented. The query “What was written on the jar Alice picked up while falling?” loses `written`, `jar`, `picked` and `falling` to the SGNS vocabulary; the remaining known words cannot reliably distinguish the jar from other events. Cosine can be high nevertheless.

These representations have different scales and behavior. The same positive-score rule is a simple predeclared operational choice, not a fair calibration of each method's answerability. Negative SGNS cosines do not pass it; a positive cosine is not a confidence score.

## 3. Make the test question explicit

The author read the book and wrote **20 convenience questions**: 14 judged answerable and six judged unanswerable or nonsensical. Each positive has one designated answer-bearing paragraph and a checked source quote; each negative is an author judgment, not an independently exhaustive proof of absence. Five negatives ask for anachronistic or absent information, and one is nonsense. The cases are neither random nor independently adjudicated.

For answerable questions, **designated hit@1** means the first returned passage is exactly the one designated in the label; **hit@3** means it appears among the returned top three. For negatives, count abstentions and incorrect returns separately. Neither hit measure checks the short answer, whether another passage supports it, nor whether a returned passage is genuinely useful.

The protocol records the code, configuration, questions and corpus-derived index before aggregate scoring. There is an important qualification: the author had already read the book, and functional tests before scoring queried `orange marmalade` and the nonsense negative `xylophone quasar blockchain`. The latter was therefore a pre-score fixture, not a blind test. An initial test run failed because of a wrong vocabulary assumption and a NumPy scalar conversion in a test; those tests were corrected before aggregate scoring, while retrieval code and thresholds remained unchanged. Local manifest and one-shot marker files are accident guards, not tamper-proof proof of chronology. Repeating these known cases is not a fresh independent test.

Part 2's embeddings were trained on Chapters I–IX **of this same book**, with epoch 5 selected on Chapter X; this project searches all chapters. The model was not fine-tuned to these questions, but its source text and the questions are not independent of the corpus. The retained vector matrix matches the retained checkpoint's input table in the original project test. The original Part 2 source snapshot and final fit log were not preserved, so the historical fit chronology cannot be independently established from those artifacts. Nothing here demonstrates generalization to unseen answer text, another book or open-domain questions.

## 4. What actually happened

![Actual designated-passage hits and unanswerable-case abstentions for the three retrievers](/assets/pic/deep-learning-projects/part-03-evaluation.png)

*Reconstructed from the saved local evaluation, not a screenshot of a running interface. Counts use one designated reference per positive. The appended panel displays the Project Gutenberg notice and full-license URL; the full license is in the PNG metadata.*

| Method | Designated hit@1, of 14 | Designated hit@3, of 14 | Positive abstentions, of 14 | Negative abstentions, of 6 | Negative incorrect returns, of 6 |
|---|---:|---:|---:|---:|---:|
| Keyword coverage | 8 | 9 | 0 | 1 | 5 |
| TF-IDF cosine | 6 | 8 | 0 | 1 | 5 |
| Mean SGNS cosine | 1 | 2 | 0 | 1 | 5 |

Keyword coverage finds the designated paragraph most often **on this set**. It does not follow that keyword retrieval is generally superior, or that all other hits are correct answers. There are only 14 positive examples, one vector model, one set of author labels, and no confidence intervals or independent corpus. Each method returned something for five of six questions that the author considered unanswerable. The positive-score rule is particularly poor as a general abstention policy here.

![Five actual input questions with returned excerpts, scores and source references](/assets/pic/deep-learning-projects/part-03-query-examples.png)

*Reconstructed from the 60 saved question-method records. Displayed passages are shortened excerpts, not generated answers. Source: Lewis Carroll, Project Gutenberg eBook #11; [original text](https://www.gutenberg.org/cache/epub/11/pg11.txt) and [full license](https://www.gutenberg.org/license). The appended panel displays the notice and full-license URL; the full license is also in the PNG metadata.*

Four examples explain more than a leaderboard:

- **An alternate correct passage counted as a miss.** For “What kind of animal is Dinah?”, keyword's first result is Chapter I, `L0134-0148`, containing “Dinah was the cat.” The single designated paragraph is `L0667-0670`. The metric records a miss even though the returned passage supports the answer. A stronger annotation scheme would permit multiple supporting passages and have people independently assess them.
- **A high cosine with no answer.** For the jar question, mean SGNS ranks Chapter X, `L2848-2850`, first at cosine **0.908886**. It begins “What trial is it?” and describes Alice and the Gryphon running; it does not state the jar label. The designated jar paragraph is `L0094-0104`. High vector similarity is not evidence that the question is answered.
- **An unanswerable question receives a paragraph.** TF-IDF returns Chapter IV, `L0866-0867`, at **0.251972** for “What is the White Rabbit's email address?” The returned passage concerns burning a house, not an email address. Shared book vocabulary can defeat a positive-score abstention rule.
- **A real abstention, but not a general answerability detector.** For “Xylophone quasar blockchain?”, all three methods abstain. For SGNS, all three query words are out of vocabulary, yielding a zero vector. This same nonsense question was a pre-score unit-test fixture, so the outcome is especially unsuitable as independent evidence of performance.

A practical follow-up would collect independently written questions and multiple human-checked supporting paragraphs from separate books, reserve a development set to choose an answerability threshold, and evaluate once on a separate test set. Even then, a retriever would return evidence to inspect; reliable answerability needs its own validation. We did **not** run that follow-up here.

## 5. Run the exact project

Extract the [bundle](/assets/projects/deep-learning-projects/part-03-qa-bundle.zip) into a new directory and work in that directory. It contains `qa.py`, `config.json`, `cases.json`, `data/vocab.json`, `data/sgns_input.npy`, the historical manifest, license and instructions. It contains neither the book nor the large training checkpoint or original result records. It performs inference and repeats the known evaluation; it does not train new word vectors.

Download the complete original file directly, retaining its notice and license:

```bash
mkdir -p data
curl --fail --location --output data/pg11.txt https://www.gutenberg.org/cache/epub/11/pg11.txt
sha256sum data/pg11.txt
```

The expected SHA-256 is `01b38ea4c710a84bc18d0bd41271a5a1a92b94e97b2812f4dece97d4a694725e`. The builder verifies it and rejects a different download; a later Gutenberg edition may have changed. The retrieval program makes no network requests.

The observed environment was Linux x86_64, Python 3.14.7, NumPy 2.5.4, SciPy 1.18.1 and scikit-learn 1.9.1. These are **observed versions**, not a verified installation recipe or a complete dependency lockfile; a clean install was not tested. Use an existing compatible environment. Different versions or numerical libraries can change results.

```bash
python qa.py build --index my-index
python qa.py ask --index my-index --method keyword 'What game did the Queen invite the Duchess to play?'
python qa.py ask --index my-index --method tfidf "What is the White Rabbit's email address?"
python qa.py ask --index my-index --method sgns 'Xylophone quasar blockchain?'
python qa.py evaluate --index my-index --output my-evaluation
```

Use new output names: `build` and `evaluate` refuse existing directories. Build creates the directory before verifying the source hash, so choose a fresh name after correcting a failed download. Evaluation creates its marker before scoring; a failure can leave an incomplete output, so use a fresh name rather than removing the marker. It hashes the bundled historical manifest but **does not verify its entries**; the bundle intentionally omits many files listed in it. The marker is neither an audit nor proof of a new or independent test.

The build reports the following measured totals (chapter counts omitted here):

```json
{"passages": 789, "tfidf_terms": 2575, "embedding_vocab": 579}
```

For the keyword query, the JSON output reports `abstained: false`, `rank: 1`, `score: 0.6`, `id: "L1269-1274"`, `chapter: "VI"`, and the complete Fish-Footman paragraph quoted above. The actual command also returns lower-ranked passages and token lists; the display here is a labelled excerpt, not the complete JSON. For the last query, the complete result is:

```json
{
  "question": "Xylophone quasar blockchain?",
  "method": "sgns",
  "tokens": ["xylophone", "quasar", "blockchain"],
  "sgns_known_tokens": [],
  "sgns_oov_tokens": ["xylophone", "quasar", "blockchain"],
  "abstained": true,
  "results": []
}
```

In a separate private extraction of the bundle, with the original already-held source copied in and verified by hash, all five commands ran in the existing environment. The rebuilt index had 789 passages, and all 60 repeated question-method records and the aggregate metrics matched the saved original records exactly. That is a local reproduction with the same known cases, not a clean installation, new download test, independent annotation or fresh evaluation.

## What the project does and does not show

A useful QA system needs more than a plausible nearest paragraph. Keyword and TF-IDF provide readable baselines; mean word vectors offer a compact neural representation but can discard the very words that distinguish a question. This run also shows two opposite evaluation problems: a single gold paragraph can penalize a valid alternative, while a positive similarity can return irrelevant text for an unanswerable question. Start by returning citations, inspect their actual contents, and treat abstention as a separately measured problem—not a consequence of having a vector score.

## Sources and further reading

- Lewis Carroll, *Alice's Adventures in Wonderland*, Project Gutenberg eBook #11: [edition](https://www.gutenberg.org/ebooks/11), [exact text URL](https://www.gutenberg.org/cache/epub/11/pg11.txt), [full Project Gutenberg License](https://www.gutenberg.org/license). Check jurisdiction and intended distribution conditions.
- The bundled `qa.py`, `config.json`, `cases.json` and vector files define this experiment. The historical manifest records the original project's local pre-score inventory; the bundle alone cannot audit the omitted evidence.
- [scikit-learn `TfidfVectorizer` documentation](https://scikit-learn.org/stable/modules/generated/sklearn.feature_extraction.text.TfidfVectorizer.html), for the TF-IDF implementation and normalization options.
- Mikolov et al., [Distributed Representations of Words and Phrases and their Compositionality](https://arxiv.org/abs/1310.4546), for the negative-sampling word-vector approach used in Part 2. Our paragraph average is a simple downstream use, not a sentence encoder from that paper.
