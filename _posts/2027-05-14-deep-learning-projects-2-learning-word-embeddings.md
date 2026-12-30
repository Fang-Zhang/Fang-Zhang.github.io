---
title: 'Deep Learning Projects (2/13): Learning Word Embeddings'
date: 2027-05-14 05:55:00 +1200
categories: [AI]
tags: [Deep Learning, PyTorch, Natural Language Processing, Word Embeddings, Machine Learning Projects]
---

**Where this sits: 2/13** - This project turns words into vectors learned from actual text. We will build a count-based reference and a small neural model, inspect their neighbors, and test a narrowly defined prediction on later chapters of the same book.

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

![Conceptual series map showing word embeddings as project two of thirteen](/assets/pic/deep-learning-projects/part-02-series-position.png)

*Series map: a conceptual illustration, not an experimental result.*

## The question: can a word's surroundings give it a useful representation?

A one-hot word vector identifies a word but gives us no obvious way to say that two different words occur in similar situations. An embedding instead assigns each vocabulary word a vector of numbers. We can learn the numbers from text, then compare their directions with cosine similarity. Similar direction is a description of a representation, not a guarantee of shared meaning.

Our text is one real book, Lewis Carroll's *Alice's Adventures in Wonderland*. We will compare **positive pointwise mutual information (PPMI)**, a direct transformation of word-context counts, with **skip-gram with negative sampling (SGNS)**, a small neural model. Both see the same training word-context pairs. Their representations have different sizes and are learned differently, so the comparison is an experiment, not a controlled measurement of neural networks alone.

The executable files are [embeddings.py](/assets/projects/deep-learning-projects/part-02/embeddings.py), [test_embeddings.py](/assets/projects/deep-learning-projects/part-02/test_embeddings.py), [config.json](/assets/projects/deep-learning-projects/part-02/config.json), and [requirements-observed.txt](/assets/projects/deep-learning-projects/part-02/requirements-observed.txt). The code excerpts below are from `embeddings.py`. The book is obtained directly from its original source, not included in these downloads; reproduction instructions are at the end.

## 1. Start with a real passage

The source is Project Gutenberg eBook #11, specifically the [complete UTF-8 text](https://www.gutenberg.org/cache/epub/11/pg11.txt). The locally used edition was retrieved on 30 December 2026; its complete original file is 174,311 bytes and has SHA-256 `01b38ea4c710a84bc18d0bd41271a5a1a92b94e97b2812f4dece97d4a694725e`. The edition credits Arthur DiBianca and David Widger. Project Gutenberg identifies the work as public domain in the United States; readers outside the US should check the laws of their own jurisdiction before use. The original file includes the full Project Gutenberg license; keep it complete when downloading and check the [full terms](https://www.gutenberg.org/policy/license.html) before reuse.

![The actual first chapter title and opening paragraph, their tokens, and four context pairs around alice](/assets/pic/deep-learning-projects/part-02-input.png)

*Actual source passage and code-derived tokens and pairs, reconstructed after the run. The vertical bar marks the title/paragraph boundary; it is not a token. The window crosses that boundary.*

**Source and notice for this excerpt:** Lewis Carroll, *Alice's Adventures in Wonderland*, Project Gutenberg eBook #11: [complete original text](https://www.gutenberg.org/cache/epub/11/pg11.txt) and [full Project Gutenberg license](https://www.gutenberg.org/policy/license.html). The full license is also attached as text metadata to the input illustration.

> This eBook is for the use of anyone anywhere in the United States and most other parts of the world at no cost and with almost no restrictions whatsoever. You may copy it, give it away or re-use it under the terms of the [Project Gutenberg™ License](https://www.gutenberg.org/policy/license.html) included with this eBook or online at www.gutenberg.org. If you are not located in the United States, you will have to check the laws of the country where you are located before using this eBook.

The sequence starts `down the rabbit hole | alice was beginning ...`. With a window of two positions on either side, the first paragraph's `alice` has contexts `rabbit`, `hole`, `was`, and `beginning`. These are **directed** examples such as `(alice, rabbit)`: the first item is the center, the second is a context. The book's chapter title contributes the two preceding words; a reader looking only at the paragraph would miss them.

The program extracts the twelve chapter bodies between the Gutenberg start and end markers. It omits the header, contents and license from training while retaining chapter titles. The extraction also includes the closing `THE END` in chapter XII, so those two tokens are part of the held-out input. It lowercases, changes curly apostrophes to straight ones, and extracts ASCII letters with an optional internal apostrophe; hyphens, digits, accents and other punctuation act as separators. For example, `rabbit-hole` becomes `rabbit`, `hole`, while `don't` stays one token. This deliberately simple tokenizer is not a general-purpose language tokenizer.

Here are the actual tokenization and pair-building functions:

```python
def tokenize(text):
    # Deliberately simple ASCII English tokenizer: curly apostrophes normalized;
    # hyphens, digits, punctuation, formatting markers and accents are separators.
    return re.findall(r"[a-z]+(?:'[a-z]+)?", text.lower().replace('’', "'"))
```

```python
def make_pairs(chapters, vocab, window):
    # Unknown tokens remain positions (-1), never joined across a gap.
    pairs = []
    for chapter in chapters:
        ids = [vocab.get(w, -1) for w in chapter]
        for i, center in enumerate(ids):
            if center < 0: continue
            for j in range(max(0,i-window), min(len(ids),i+window+1)):
                if j != i and ids[j] >= 0: pairs.append((center, ids[j]))
    return np.asarray(pairs, dtype=np.int64).reshape(-1, 2)
```

Windows may cross sentence, paragraph and title boundaries but never chapter boundaries. Unknown words retain their positions, and a pair is emitted only when both words are known. With window two, `known unknown known` can still yield a pair at distance two; the unknown is not removed to make its neighbors artificially adjacent. Unknown words have no vectors and cannot be queried.

## 2. Split the book before learning a vocabulary

Chapters I-IX supply the training vocabulary, token frequencies, noise distribution and training pairs. Chapter X is validation: it selects a checkpoint. Chapters XI-XII are the held-out test. The vocabulary contains training words appearing at least five times, sorted by descending frequency with alphabetical tie breaks. Its configured maximum is 800, but only **579** words meet the threshold. Neither validation nor test words add entries.

| Split | Chapters | Tokens | Known tokens (coverage) | All directed window pairs | Eligible pairs (coverage) | Pairs used |
|---|---|---:|---:|---:|---:|---:|
| Train | I-IX | 20,570 | 17,776 (86.42%) | 82,226 | 61,464 (74.75%) | 61,464 |
| Validation | X | 2,055 | 1,640 (79.81%) | 8,214 | 5,276 (64.23%) | 5,000 |
| Test | XI-XII | 4,040 | 3,253 (80.52%) | 16,148 | 10,354 (64.12%) | 5,000 |

An eligible pair has two known words at original positions within the window. The validation and test caps select up to 5,000 eligible pairs uniformly without replacement, using a fixed seed; the 80,000 training cap does not bind here. Thus the held-out score does **not** cover the roughly 35.88% of possible test pairs containing an unknown word. It describes selected eligible pairs from later chapters of this one book, not unseen books or the whole English language.

The recorded protocol says the split, seed 1729, model settings and eight neighbor queries were set before test scoring. Preparation does read and count the test chapters and generate their pairs and candidates before fitting; the recorded test metrics were computed after checkpoint selection. The project record says an earlier fit was repeated after an input-illustration change; the selected tensors and later reproduction match. However, the original code snapshot and a final-fit log were not preserved, so the exact chronology and nature of the code change cannot be independently established from these artifacts alone. The chapter split prevents windows crossing partitions, but characters, style and story continue across them, so the partitions are not independent books.

## 3. Baseline: transform co-occurrence counts into PPMI

Let `count(i,j)` count how often training center `i` and context `j` form an eligible directed pair. Let `row_i` and `column_j` be their respective marginal counts, and `total` the number of training pairs. A positive PMI entry is

```text
PPMI(i, j) = max(0, ln[count(i, j) × total / (row_i × column_j)])
```

The logarithm compares observed co-occurrence with what the two marginals would predict under independence. Unobserved cells and negative PMI values become zero. Each row describes a word through its 579 context coordinates; two words can be compared by the cosine of their rows. This preserves a word-by-context representation, but the dense matrix is larger per word than our neural vector and the coordinates have a direct context-word interpretation.

The actual implementation uses those same 61,464 training pairs:

```python
def ppmi(pairs, size):
    counts = np.zeros((size, size), dtype=np.float64)
    np.add.at(counts, (pairs[:,0], pairs[:,1]), 1)
    row = counts.sum(axis=1); col = counts.sum(axis=0); total = counts.sum()
    r, c = np.nonzero(counts)
    result = np.zeros_like(counts, dtype=np.float32)
    result[r,c] = np.maximum(0, np.log(counts[r,c] * total / (row[r] * col[c])))
    return result
```

## 4. Learn a second representation with SGNS

SGNS stores separate **input** vectors for center words and **output** vectors for contexts. For each positive pair, it increases the compatibility of the observed center and context while pushing against five sampled noise contexts. The per-pair loss is the negative log-sigmoid of the positive input-output dot product plus the negative log-sigmoids of the negated noise dot products. The batch loss is their mean.

```python
class SGNS(nn.Module):
    def __init__(self, size, dim):
        super().__init__(); self.input=nn.Embedding(size,dim); self.output=nn.Embedding(size,dim)
        nn.init.uniform_(self.input.weight, -0.5/dim, 0.5/dim); nn.init.zeros_(self.output.weight)
    def forward(self, center, context, negatives):
        inp=self.input(center)
        pos=(inp*self.output(context)).sum(dim=1)
        neg=torch.bmm(self.output(negatives), inp.unsqueeze(2)).squeeze(2)
        return (-F.logsigmoid(pos)-F.logsigmoid(-neg).sum(dim=1)).mean()
```

Each input and output vector has 48 coordinates. Negative words are drawn independently with replacement from training token frequencies raised to the power 0.75 and normalized. A noise word can equal the true context, the center, another draw, or a plausible context: the code does not filter such collisions. Training uses Adam, learning rate 0.015, batches of 2,048 and 16 epochs, on CPU. This is a deliberately small teaching implementation, not a full word2vec system: it does not use subsampling of frequent words or dynamic windows.

Training and validation use different negatives: training draws new ones, while validation candidates are fixed. The training loss for an epoch also averages batches while the weights are changing. Compare the curves as trends; do not treat their absolute heights as though evaluated on identical examples at one fixed model state.

![Measured SGNS training and validation losses across sixteen epochs, with selected epoch five marked](/assets/pic/deep-learning-projects/part-02-training.png)

*Post-run plot of saved measurements, not live training footage. Chapter X is validation, not the held-out test. Its fixed-negative loss selects epoch 5, although training continued to epoch 16.*

At epoch 5 the validation loss was 2.447703 and the accumulated training loss was 2.429877. By epoch 16 the training loss had fallen to 2.078269 while validation loss rose to 2.673161. That divergence is consistent with the model fitting the training objective more closely without improving this validation objective. We use the **epoch 5** checkpoint, the minimum-validation-loss choice across all 16 epochs, not the last one. PPMI has no checkpoint to select.

Word-context prediction and negative sampling are described in [Mikolov et al. (2013)](https://arxiv.org/abs/1310.4546) and [Goldberg and Levy's explanation](https://arxiv.org/html/1402.3722). The connection between count-based methods and negative sampling does not make this 48-dimensional SGNS input table identical to our unshifted 579-dimensional PPMI rows, or make their cosine scores equivalent to the SGNS training objective.

## 5. Inspect all eight configured queries

For each word, normalize the representation rows and rank every other training-vocabulary word by cosine similarity, excluding the query itself. These are descriptive outputs from the selected training-derived representations, not an independent semantic benchmark. All eight queries happened to be in the vocabulary; the program reports an out-of-vocabulary query rather than inventing a vector.

![All eight configured words and their five nearest neighbors under PPMI and SGNS](/assets/pic/deep-learning-projects/part-02-neighbors.png)

*Table reconstructed from the saved model outputs. Both columns use cosine within their own spaces; they have different dimensions and their scores should not be read as calibrated probabilities.*

| Query | PPMI top five | SGNS input-vector top five |
|---|---|---|
| alice | she, but, mouse, said, it | politely, indeed, english, caterpillar, hatter |
| rabbit | beginning, she, queen's, tree, suddenly | footman, whole, turtle, puppy, lory |
| queen | soldiers, away, the, with, hearts | duchess, king, executioner, window, footman |
| king | looked, went, hearts, sat, game | duchess, queen, gryphon, executioner, dodo |
| cat | best, forgotten, always, sitting, as | hatter, young, dodo, mouse, youth |
| turtle | mock, turned, soup, we, said | mock, angrily, rabbit, soup, cook |
| duchess | others, footman, not, ask, rather | dodo, king, queen, caterpillar, youth |
| hatter | history, he, aloud, dormouse, gryphon | dodo, caterpillar, cat, pigeon, duchess |

Some SGNS neighbors of `queen` are characters, but `window` is also in the list. Both methods place `mock` near `turtle`, a frequent local pairing in this book; that is an association, not a synonym. The `cat` lists show how uneven the outputs can be. Function words such as `the` and `she` appear in PPMI results, and SGNS returns some surprisingly high similarities among words that are not interchangeable. This small, single-book corpus and our preprocessing can produce topical and contextual associations as well as misleading neighbors.

## 6. Test a limited question on later chapters

The held-out probe asks: for a known center word and an observed known context, is the cosine similarity to that context greater than the cosine similarity to a sampled noise word? We take 5,000 eligible test pairs and draw five noise words per pair from the same training-frequency distribution used for negatives. **Both models receive exactly the same pairs and candidate draws.** For SGNS, the comparison uses center and context **input vectors**; for PPMI it uses the corresponding **rows**. These input-input cosine comparisons are deliberately different from SGNS's training-time input-output dot products, and the proxy is not either model's training objective.

A strict win gets one point; a tie gets half. Thus the score is `(wins + 0.5 × ties) / comparisons`:

```python
def ranking(matrix, pairs, negatives):
    # A common, explicitly non-native context-vs-noise cosine ranking probe.
    x=normalized(matrix); centers=x[pairs[:,0]]
    positive=(centers*x[pairs[:,1]]).sum(axis=1)
    negative=(centers[:,None,:]*x[negatives]).sum(axis=2)
    wins=(positive[:,None]>negative).sum(); ties=(positive[:,None]==negative).sum()
    return {'pairs':len(pairs), 'comparisons':int(negative.size), 'wins':int(wins), 'ties':int(ties), 'win_rate_with_half_ties':float((wins+0.5*ties)/negative.size)}
```

![Bar chart comparing held-out context-versus-noise cosine win rates for PPMI and SGNS](/assets/pic/deep-learning-projects/part-02-holdout.png)

*Post-run plot of measured results on the same held-out pairs and candidates. The dashed 0.5 line is a reference, not a learned baseline; the 25,000 comparisons are dependent.*

| Representation | Strict wins | Ties | Comparisons | Win rate, half credit for ties |
|---|---:|---:|---:|---:|
| PPMI rows | 15,582 | 215 | 25,000 | 0.62758 |
| SGNS input vectors | 14,315 | 215 | 25,000 | 0.57690 |

On this particular proxy, PPMI is higher by 0.05068. That is not evidence that PPMI is generally better, nor a language-model likelihood, synonym accuracy, or a significance test. Five comparisons share each positive pair; pairs themselves can overlap, and noise draws can collide with positives, centers, each other, or valid contexts. The model may win by favoring frequent contexts. The test is restricted to known words and later chapters of the training book, and there is no confidence interval, external dataset, or independent seed here. Different dimensions, training objectives and representation choices also prevent attributing the difference to one factor.

## 7. Run the project

Save the four linked project files in the same new working directory, retaining their filenames. In a shell in that directory, create `data/` and download the complete original book directly from Gutenberg. Do not remove its header or license:

```bash
mkdir -p data
curl --fail --location --output data/pg11.txt https://www.gutenberg.org/cache/epub/11/pg11.txt
sha256sum data/pg11.txt
```

The expected SHA-256 is `01b38ea4c710a84bc18d0bd41271a5a1a92b94e97b2812f4dece97d4a694725e`. The program verifies this digest and stops if the current Gutenberg download differs; a later edition cannot be assumed byte-identical. The code itself makes no network requests.

The observed environment was Linux x86_64, Python 3.14.7, PyTorch 2.15.0+cpu, NumPy 2.5.4 and Matplotlib 3.11.2. The [observed requirements](/assets/projects/deep-learning-projects/part-02/requirements-observed.txt) record top-level versions, not a complete lockfile. A fresh installation was **not** tested, and availability of the exact CPU wheel depends on the package source. Use a compatible Python environment with those packages installed; `python -m pip install -r requirements-observed.txt` is an installation attempt, not a verified clean-install recipe. Other systems or library versions may produce different results.

```bash
python -m unittest -v test_embeddings
python -u embeddings.py fit --pilot --out my-pilot  # optional one-epoch timing only
python -u embeddings.py fit --out my-run
python -u embeddings.py evaluate --out my-run
```

`fit` requires a new output directory and saves each epoch, the validation-selected checkpoint and prepared arrays. A pilot cannot be evaluated. `evaluate` must follow a completed full fit; it writes results and four figures and creates a marker *before* scoring so an accidental second evaluation in that directory is refused. If evaluation fails after the marker is created, investigate and start with a fresh output directory rather than deleting the marker. This is an operational guard, not a security guarantee. A new run scores the same public test chapters again; reproduction is not a fresh independent test.

In the existing environment, the project reports ten passing unit tests, including tests for the actual source, boundaries, unknown-token positions, PPMI, SGNS loss and tie handling. An independent local audit recomputed the PPMI entries, held-out wins and ties, and checkpoint selection. A separate local reproduction matched the saved results, arrays and figures in that environment; no clean install was tested.

## What this project does and does not show

A window can convert a real passage into supervised-looking word-context pairs without manually labeling every pair. A count matrix and a learned embedding can then give each known word a representation. The experiment also shows why the evaluation question matters: a cosine context-versus-noise probe is not the objective used to train SGNS, and a plausible neighbor is not proof of meaning. The next step in the series moves from representing individual words toward building a question-answering system; it will require its own data, evaluation and limits.
