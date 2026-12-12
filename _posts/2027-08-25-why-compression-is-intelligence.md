---
title: "Why Compression Is Intelligence"
date: 2027-08-25 06:00:00 +1200
categories: [Tech, AI/ML]
tags: [information theory, compression, intelligence, machine learning, language models]
description: "Explore how finding patterns connects compression, prediction and learning, and where the idea reaches its limits."
---

A list of a million numbers can sometimes be described by a sentence. A language model can predict a missing word. A scientist can replace a collection of observations with a mathematical law.

These activities are different, but they share an idea: **a useful pattern can summarize many observations in a compact description.** That is the intuition behind the provocative claim that compression is intelligence.

The claim is not a theorem that defines intelligence. There is, however, a precise mathematical connection between prediction and lossless compression, and a useful connection between compression and learning. Understanding both explains why a theory developed for communicating information became relevant to modern AI.

## A pattern is shorter than a list

Consider a sequence:

```text
2, 4, 6, 8, 10, 12, ...
```

If it continues in the same way, it can be described as: "Start at 2, add 2 each time, and stop after the specified number of values." Given that rule and the number of values, a receiver can reconstruct the whole sequence.

The saving comes from describing the relationship between the numbers rather than recording every number separately. That same relationship also suggests a prediction: if the pattern continues, the next number after 12 is 14.

Now suppose one value breaks the pattern. A lossless description must specify the exception as well. This gives a simple way to think about a compressed explanation:

```text
Total description = description of the model
                  + description of the data using that model
```

A model with many exceptions leaves more work for the second part. A model that simply lists every observation may fit perfectly, but the model itself is then expensive to describe. The [minimum description length principle](https://arxiv.org/abs/math/0406077) develops this idea as an approach to model selection: trade the cost of the explanation against the cost of what it fails to explain. The two-part description above is an intuition for one version of that principle, not the whole theory.

![A diagram connecting data, a model, prediction and encoding](/assets/pic/compression-pattern-prediction.png)
_A pattern can support both prediction and encoding. Neither a successful prediction nor a shorter total description is guaranteed; model and exception costs matter._

## Same letters, different structure

A small experiment makes the distinction between frequency and structure visible. Both sequences below contain 5,000 `A` bytes and 5,000 `B` bytes. One alternates; the other is a seeded shuffle of the same bytes. Each is compressed with Python's `zlib` library and then decompressed to verify that the original is recovered exactly.

```python
import random
import sys
import zlib

ordered = bytearray(b"AB" * 5000)
shuffled = bytearray(ordered)
random.Random(42).shuffle(shuffled)

print(f"Python {sys.version.split()[0]}, zlib {zlib.ZLIB_RUNTIME_VERSION}")
for name, data in [("alternating", ordered), ("shuffled", shuffled)]:
    packed = zlib.compress(bytes(data), level=9)
    assert zlib.decompress(packed) == bytes(data)
    same_next = sum(a == b for a, b in zip(data, data[1:]))
    print(f"{name}: {len(data)} bytes, "
          f"A={data.count(b'A')}, B={data.count(b'B')}, "
          f"same-next={same_next}/{len(data)-1}, "
          f"compressed={len(packed)} bytes, round-trip=OK")
```

Output from the run:

```text
Python 3.14.7, zlib 1.3.2
alternating: 10000 bytes, A=5000, B=5000, same-next=0/9999, compressed=34 bytes, round-trip=OK
shuffled: 10000 bytes, A=5000, B=5000, same-next=5046/9999, compressed=1698 bytes, round-trip=OK
```

![Compressed size of an alternating sequence and a shuffled sequence](/assets/pic/compression-sequences.png)
_Actual compressed sizes from the code above. Both inputs contain the same number of `A` and `B` bytes; their ordering differs._

The alternating sequence occupies 34 bytes after compression; the shuffled sequence occupies 1,698 bytes. Both started as 10,000 ASCII bytes. `same-next` counts adjacent pairs containing the same symbol. The individual letter frequencies are the same, but their ordering is not: after an `A` in the alternating sequence, the next symbol is always `B`, and vice versa.

The shuffled sequence is still compressible from its byte representation partly because it uses only two ASCII characters. A more compact fixed representation could store each character in one bit rather than one byte. The result above is a measurement of one general-purpose compressor on one constructed example, not a proof of an optimal code or a test of intelligence. The shuffle and exact compressed sizes can depend on the software version; the run's versions are printed in the output.

The point is that **information can live in relationships, not just in individual values**. Discovering a relationship can help describe a sequence more economically.

## Why prediction becomes compression

Suppose a model estimates the probability of the next symbol. If an outcome is highly likely, observing it says less that was unexpected. If an outcome is unlikely, identifying it carries more surprise.

Information theory expresses the ideal code length for an outcome with model probability `p` as:

```text
ideal information cost = -log₂(p) bits
```

For example, an outcome assigned probability 0.9 has an ideal cost of about 0.152 bits; an outcome assigned probability 0.1 costs about 3.322 bits. A bit is indivisible as a physical binary digit, so these fractional values describe ideal information costs or averages, not separate fractional-bit files.

Suppose the outcomes actually occur with probabilities 0.9 and 0.1, and the encoder's model assigns those same probabilities. Across a long sequence, the ideal average is about **0.469 bits per outcome**. An arithmetic coder can encode a sequence as a whole and approach the probability model's total information cost, subject to finite coding overhead.

The encoder still needs the actual outcome; predicting `A` does not reveal whether the actual next symbol was `A` or `B`. The decoder must also use the same probability model, or receive enough information to reproduce it. Given those conditions, a good predictor can help produce a short, exactly recoverable description.

This is the precise part of the connection: **probabilistic prediction can be converted into lossless compression**, and lossless codes can also be related to predictive models. The research paper [Language Modeling Is Compression](https://arxiv.org/abs/2309.10668) develops and tests this connection using language models and arithmetic coding.

## What a language model is learning

A language model receives context and assigns probabilities to possible next **tokens**. A token can be a word, part of a word or another unit of text.

Consider:

```text
The capital of France is ...
```

A model that assigns high probability to the actual continuation has a lower prediction cost than one that assigns it a very low probability. During training, cross-entropy measures this kind of negative log probability across examples. Logarithms in base 2 express the ideal cost in bits; implementations may use natural logarithms and report the loss in another unit.

Accurate prediction across a varied corpus can benefit from many kinds of regularity: spelling, grammar, facts, mathematical relationships and the structure of explanations. For some text, it may also help to represent something about the situation being described. A useful model does not need a separate hand-written rule for every sentence; its parameters participate in many predictions.

That does **not** mean ordinary language-model training literally produces a lossless compressed copy of its training set. Training adjusts the model's parameters to predict tokens. To use the resulting predictor as a lossless compressor, a separate coding method and a matching decoder are needed. The model's own size matters if it must be transmitted or stored for that purpose. The *Language Modeling Is Compression* paper makes this distinction when discussing results that do and do not account for model size.

## When is a compressed explanation understanding?

A compact rule is valuable when it does more than restate what has already been seen. If a model captures a relationship that persists, it can make useful predictions about new examples. A physical theory, for instance, can summarize measurements and make testable predictions beyond them.

That is the strongest intuition behind "compression is intelligence": finding structure can turn many observations into knowledge that can be reused. It connects memory of the past to expectations about the future.

But compression alone does not establish understanding:

- A simple compressor can encode a long string of repeated characters without understanding language.
- A model can describe its training data compactly and still fail when the pattern changes.
- A likely continuation is not necessarily a true statement. Language-model predictions can be fluent and wrong.
- Actions, goals, experimentation and adaptation raise questions that a compressed file size alone does not answer.

There is also a difference between **lossless** and **lossy** compression. Lossless compression preserves enough information to reconstruct the original exactly. Lossy compression deliberately discards information according to some criterion: a smaller image may look similar while no longer matching the original pixels. Which details are safe to discard depends on the task. A detail irrelevant to recognizing a bird might matter when identifying an individual bird.

## A useful connection, not a complete definition

The mathematical bridge is real: probabilities can be used to assign code lengths, and better predictions of the data can yield shorter lossless encodings when the model and coding costs are properly accounted for. The broader idea is that learning useful regularities can make a complicated world easier to describe and navigate.

"Compression is intelligence" is therefore a productive lens rather than a complete definition. It invites a better question: **what structure has a system captured, what can it predict or do with that structure, and where does the pattern stop working?**
