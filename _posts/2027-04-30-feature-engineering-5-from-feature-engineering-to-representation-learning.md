---
title: "Feature Engineering, Explained (5/5): From Feature Engineering to Representation Learning"
date: 2027-04-30 05:55:00 +1200
categories: [Tech, AI/ML]
tags: [feature engineering, representation learning, tf-idf, embeddings, machine learning]
description: "Compare word counts and TF-IDF on held-out documents, and explore how learned embeddings change the representation."
---

A model cannot use a piece of text until that text has been turned into numbers. The same document can be represented as word counts, weighted counts, or vectors produced by a trained neural network. Each representation exposes different information to the model.

This final article follows that transition. It works through a small TF-IDF example, compares two text representations on a real held-out dataset, and explains how learned embeddings fit into the picture. The experiment tests word counts and TF-IDF; it does not train or evaluate an embedding model.

## From text to a vector

Suppose the task is to predict whether a new message belongs to a baseball or space newsgroup, using its text when it is classified. A word-count representation can assign one coordinate to each word in a training vocabulary. Each document then becomes a vector of counts in that fixed order.

For two invented documents:

```text
apple apple pear
apple plum
```

Using the vocabulary `[apple, pear, plum]`, the count vectors are `[2, 1, 0]` and `[1, 0, 1]`. They retain word frequencies but not word order: `apple pear` and `pear apple` produce the same counts. With a large vocabulary, a document usually uses only a small fraction of its coordinates, so the resulting matrix can be stored sparsely.

![Word counts and TF-IDF for two invented documents](/assets/pic/representation-counts-tfidf.png)
_The same text is represented by counts on the left and normalized TF-IDF on the right. Each panel uses its own color scale._

## What TF-IDF changes

A common term can occur in many documents without distinguishing them. TF-IDF multiplies a term's frequency in a document by an inverse document frequency (IDF), giving lower weights to terms that appear in more documents. This is a weighting rule, not a guarantee that a rare word is useful.

The [scikit-learn implementation](https://scikit-learn.org/stable/modules/feature_extraction.html#tfidf-term-weighting) uses the following smoothed IDF by default, where `n` is the number of training documents and `df(t)` is the number of training documents containing term `t`:

```text
idf(t) = log((1 + n) / (1 + df(t))) + 1
```

The logarithm is natural. In the two-document example, `apple` occurs in both documents, while `pear` and `plum` each occur in one. Their IDF weights are approximately `[1.000, 1.405, 1.405]`.

By default, scikit-learn multiplies raw term counts by those weights, then normalizes each nonzero document vector to L2 length 1. Thus the first document starts as `[2.000, 1.405, 0.000]` and becomes approximately `[0.818, 0.575, 0.000]`. The second becomes `[0.580, 0.000, 0.815]`.

Both the vocabulary and IDF values are fitted from training text. At evaluation and inference, the same fitted vocabulary and weights are reused. Words absent from the fitted vocabulary contribute nothing. A document with no recognized tokens is a zero vector, not a unit vector.

## A comparison on held-out documents

The following experiment uses two categories from [20 Newsgroups](https://scikit-learn.org/stable/datasets/real_world.html#the-20-newsgroups-text-dataset): `rec.sport.baseball` and `sci.space`. The dataset provides separate training and test subsets based on a date boundary. This experiment uses those subsets rather than creating a new random split.

Both pipelines use the same logistic regression settings and tokenization defaults: lowercase text and word tokens of at least two Unicode word characters, including letters, digits, and underscores. Each vectorizer learns a vocabulary from training documents only; `min_df=3` keeps tokens appearing in at least three training documents. The TF-IDF pipeline also learns IDF from those training documents. Both then transform the held-out test text without refitting.

The code removes headers, footers, and quoted text using the dataset loader's options, reducing some obvious shortcuts. This removal is heuristic and does not guarantee that all identifying information is gone. Empty documents after removal are kept and counted.

The experiment was run with Python 3.14.7, NumPy 2.5.4, SciPy 1.18.1, and scikit-learn 1.9.1. The first run downloads and caches the dataset. Results:

```text
Python 3.14.7
NumPy 2.5.4 SciPy 1.18.1 scikit-learn 1.9.1

Toy documents: ['apple apple pear', 'apple plum']
Vocabulary: ['apple', 'pear', 'plum']
Counts: [[2, 1, 0], [1, 0, 1]]
Smoothed IDF: [1.0, 1.405, 1.405]
L2-normalized TF-IDF: [[0.818, 0.575, 0.0], [0.58, 0.0, 0.815]]

20 Newsgroups classes: ['rec.sport.baseball', 'sci.space']
Training documents: 1190 class counts: [597, 593]
Test documents: 791 class counts: [397, 394]
Empty documents after removal: 38 train, 30 test
counts: vocabulary=5848; correct=693/791; accuracy=0.8761
counts confusion matrix (rows=true, columns=predicted): [[348, 49], [49, 345]]
tfidf: vocabulary=5848; correct=719/791; accuracy=0.9090
tfidf confusion matrix (rows=true, columns=predicted): [[360, 37], [35, 359]]
```

![Held-out accuracy for word counts and TF-IDF](/assets/pic/representation-newsgroups-comparison.png)
_One comparison on the original test subset. The TF-IDF configuration includes L2 document normalization; the word-count configuration uses unnormalized counts._

The rows of each confusion matrix are true classes and the columns are predicted classes, in the printed order: baseball, then space. In this run, TF-IDF correctly classified 719 of 791 test documents, compared with 693 for counts: 26 more documents, or about 3.29 percentage points of accuracy.

That observation is specific to these two configurations, categories, and the supplied test set. It does not show that TF-IDF is generally better than counts, or better than embeddings. The two inputs differ in both IDF weighting and document normalization, and the same regularization setting can affect them differently. The comparison does not isolate either effect. Other datasets, splits, tokenization rules, model settings, and metrics can change the outcome.

The dataset documentation also warns that classifiers can exploit artifacts in these messages and may not generalize outside their time window. A final test set should not be repeatedly used to choose features or tune settings: make those choices using training data and validation, then reserve the test set for a final evaluation.

## From designed features to learned representations

Counts and TF-IDF involve design choices: the tokenization rule, vocabulary filtering, weighting, and normalization. Their vocabulary and IDF are fitted from data, but the form of each coordinate is specified in advance: a coordinate corresponds to a particular term. The classifier then learns how to use those coordinates.

A learned embedding takes a different approach. An embedding represents an item with a vector whose values are learned during training. In a word embedding, words are assigned learned vectors; the training objective influences which relationships those vectors capture. The [word-representation paper](https://arxiv.org/abs/1301.3781) describes models for learning continuous word vectors from text and evaluates them on word-similarity tasks.

Some word embeddings assign one vector to a word regardless of its surrounding sentence. Contextual models can instead produce different representations for the same word in different contexts. For example, `bank` in `river bank` and `bank` in `bank account` occurs in different contexts. The [ELMo paper](https://aclanthology.org/N18-1202/) describes contextual word representations derived from a pretrained bidirectional language model. Different learned vectors do not by themselves guarantee a correct understanding of either phrase.

![Designed text features and a learned encoder](/assets/pic/representation-two-paths.png)
_These are illustrative paths, not a measured comparison. The lower path shows contextual token vectors; a document-level prediction also needs a way to combine or use them._

Learned representations do not eliminate feature engineering. The training data, model architecture, objective, tokenization, context length, and way a vector is used remain choices. A pretrained encoder can be frozen while a classifier is trained on its outputs, or its parameters can be updated for the downstream task. These choices affect cost and behavior.

Representations can be reused outside language too. Images, audio, tabular records, and graphs can all be mapped to learned numerical representations. A dense vector is not automatically interpretable, and a model can learn unwanted shortcuts as readily as useful patterns.

## Keep the boundary intact

![Training and inference use the same fitted transformation](/assets/pic/representation-train-inference.png)
_Fit the vocabulary, IDF when applicable, and classifier on training data; reuse the fitted steps on new data. In cross-validation, fit them separately within each training fold._

A representation is useful only if it can be constructed at the time the prediction is needed. A contextual text encoder, for example, must not receive text that arrives after the decision if that text would be unavailable in deployment. Pretraining data and pretrained models also need scrutiny: test examples or their labels may have appeared during pretraining, and a frozen encoder does not automatically make an evaluation independent.

Feature engineering and representation learning address the same practical question: how should information be presented to a model? The difference is not a clean split between human choice and machine learning. Even a learned representation is built inside a human-designed pipeline. The important test is whether the entire pipeline uses available information, is evaluated without leakage, and works for the task it is meant to serve.

## Reproduce the experiment

Install NumPy, SciPy, and scikit-learn, save the following as `representations.py`, and run `python representations.py`. The loader downloads the dataset on first use; set the `SKLEARN_DATA` environment variable to choose a cache directory. Different library versions can change details or results.

```python
import os
import platform
import numpy as np
import scipy
import sklearn
from sklearn.datasets import fetch_20newsgroups
from sklearn.feature_extraction.text import CountVectorizer, TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix
from sklearn.pipeline import make_pipeline

print('Python', platform.python_version())
print('NumPy', np.__version__, 'SciPy', scipy.__version__, 'scikit-learn', sklearn.__version__)

# A small, deliberately invented corpus makes every entry auditable.
docs = ['apple apple pear', 'apple plum']
counts = CountVectorizer().fit(docs)
tfidf = TfidfVectorizer().fit(docs)
print('\nToy documents:', docs)
print('Vocabulary:', counts.get_feature_names_out().tolist())
print('Counts:', counts.transform(docs).toarray().tolist())
print('Smoothed IDF:', np.round(tfidf.idf_, 3).tolist())
print('L2-normalized TF-IDF:', np.round(tfidf.transform(docs).toarray(), 3).tolist())

# Use the default scikit-learn data directory unless explicitly overridden.
# The downloaded dataset is cached locally after the first run.
data_home = os.environ.get('SKLEARN_DATA')
categories = ['rec.sport.baseball', 'sci.space']
options = dict(data_home=data_home, categories=categories,
               remove=('headers', 'footers', 'quotes'), shuffle=True,
               random_state=42)
train = fetch_20newsgroups(subset='train', **options)
test = fetch_20newsgroups(subset='test', **options)
assert train.target_names == test.target_names == categories
print('\n20 Newsgroups classes:', train.target_names)
print('Training documents:', len(train.data), 'class counts:', np.bincount(train.target).tolist())
print('Test documents:', len(test.data), 'class counts:', np.bincount(test.target).tolist())
print('Empty documents after removal:', sum(not x.strip() for x in train.data),
      'train,', sum(not x.strip() for x in test.data), 'test')
for name, vectorizer in [('counts', CountVectorizer(min_df=3)),
                         ('tfidf', TfidfVectorizer(min_df=3))]:
    model = make_pipeline(vectorizer, LogisticRegression(
        C=1.0, solver='liblinear', max_iter=1000, random_state=0))
    model.fit(train.data, train.target)
    predicted = model.predict(test.data)
    matrix = confusion_matrix(test.target, predicted, labels=[0, 1])
    print(f'{name}: vocabulary={len(vectorizer.vocabulary_)}; '
          f'correct={int((predicted == test.target).sum())}/{len(test.target)}; '
          f'accuracy={accuracy_score(test.target, predicted):.4f}')
    print(f'{name} confusion matrix (rows=true, columns=predicted): {matrix.tolist()}')
```
