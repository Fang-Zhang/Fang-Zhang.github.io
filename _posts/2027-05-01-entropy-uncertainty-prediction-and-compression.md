---
title: "Entropy: Uncertainty, Prediction, and Compression"
date: 2027-05-01 05:55:00 +1200
categories: [Tech, AI/ML]
tags: [information theory, entropy, compression, prediction, machine learning]
description: "Understand Shannon entropy through biased coins, surprising outcomes, conditional probabilities, and a reproducible compression experiment."
---

A fair coin lands heads. How much did that result reveal? What if the coin almost always lands heads, and it comes up tails instead?

Information theory gives these questions a precise form. An unlikely outcome carries more information than an expected one. **Entropy is the average information in an outcome, calculated before knowing which outcome will occur.**

That idea connects uncertainty, prediction, and compression. It also comes with an important limitation: information, in this technical sense, is not the same thing as meaning or usefulness.

## Surprise comes from probability

Suppose a coin has two possible outcomes, heads and tails. If both have probability 50%, either result resolves the same uncertainty: which of two equally likely outcomes occurred?

Information theory assigns a quantity called **self-information**, or surprise, to an outcome:

```text
surprise(x) = -log2 P(x)
```

Here `P(x)` is the probability of outcome `x`. The base-2 logarithm gives the answer in bits.

- An outcome with probability 50% carries **1 bit** of surprise.
- An outcome with probability 10% carries approximately **3.322 bits**.
- An outcome with probability 1% carries approximately **6.644 bits**.

An event that is certain carries zero bits: observing it resolves no uncertainty about whether it would happen. The formula applies to outcomes with positive probability. An outcome assigned probability zero has unbounded surprise under that assignment.

![A chart showing that less probable outcomes carry more self-information](/assets/pic/entropy-outcome-surprise.png)
_Self-information describes a particular outcome under a given probability assignment. A fractional value is an ideal information quantity, not necessarily the length of a standalone file._

Why use a logarithm? One useful property is that information adds for independent events. Two independent 50% outcomes occurring together have probability 25%, and their joint surprise is 2 bits: one bit for each outcome.

## Entropy is average surprise

The surprise of one observed outcome is not entropy. Entropy is the **probability-weighted average** of the surprise of all possible outcomes:

```text
H(X) = -sum over x of P(x) * log2 P(x)
```

`X` represents the random outcome, and the sum includes its possible values. Outcomes with zero probability contribute zero to the sum by convention.

For a fair coin:

```text
H(X) = -(0.5 * log2(0.5) + 0.5 * log2(0.5))
     = 1 bit per toss
```

Now consider a biased coin that lands heads 90% of the time and tails 10% of the time:

```text
H(X) = -(0.9 * log2(0.9) + 0.1 * log2(0.1))
     ≈ 0.469 bits per toss
```

A tails result from the biased coin is more surprising than either result from the fair coin. But tails is rare. Most tosses produce the expected result, so the **average** surprise is lower.

If heads has probability 99%, entropy falls to about 0.081 bits per toss. If heads is certain, entropy is zero: there is no uncertainty about the outcome.

![Binary entropy plotted against the probability of heads](/assets/pic/entropy-biased-coin.png)
_For a binary outcome, entropy is highest when both possibilities are equally likely. The curve describes a distribution, not the surprise of a particular toss._

Entropy therefore depends on the probability distribution, not just the number of possible outcomes. Two coins can have the same possible faces but different entropy.

## What the previous result tells us

A sequence can contain structure that is invisible when individual symbols are counted.

Consider a process that chooses its first symbol, `A` or `B`, with equal probability and then alternates forever:

```text
A B A B A B ...
```

Or, if it starts with `B`:

```text
B A B A B A ...
```

At any position, without knowing the starting symbol, `A` and `B` are equally likely. The entropy of the symbol at that position is 1 bit. But once the previous symbol is known, the next is certain: it must be the other one.

That remaining uncertainty is called **conditional entropy**:

```text
H(next symbol | previous symbol) = 0 bits
```

The first symbol still carries uncertainty. After that, the alternating rule determines every symbol. For this process, knowing the previous symbol removes all uncertainty about the next.

Context does not have to eliminate uncertainty to be useful. In ordinary language, the preceding words often make some next words more likely than others. The possible next word remains uncertain, but the context changes its probability distribution.

Conditional entropy measures the average uncertainty remaining after the conditioning information is known. It does not claim that a particular prediction will always be correct.

## Same counts, different order

A small experiment makes the distinction visible. It uses the same two kinds of sequence as the earlier compression example: 10,000 bytes alternating between `A` and `B`, and a seeded shuffle of those same bytes. Each contains exactly 5,000 `A` bytes and 5,000 `B` bytes.

The code calculates two **empirical** quantities from each finite sequence: the entropy of its symbol frequencies and the conditional entropy of adjacent symbols. It also compresses each sequence with Python's [`zlib`](https://docs.python.org/3/library/zlib.html) and checks that decompression returns the original bytes.

```python
import math
import random
import sys
import zlib
from collections import Counter


def entropy(counts):
    total = sum(counts)
    return max(0.0, -sum((n / total) * math.log2(n / total) for n in counts if n))


def empirical_conditional_entropy(data):
    pairs = Counter(zip(data, data[1:]))
    previous = Counter(data[:-1])
    total = len(data) - 1
    return max(0.0, -sum((n / total) * math.log2(n / previous[a])
                         for (a, _), n in pairs.items()))


print(f'Python {sys.version.split()[0]}, zlib {zlib.ZLIB_RUNTIME_VERSION}')
for p in (0.50, 0.90, 0.99, 1.00):
    print(f'coin P(heads)={p:.2f}: entropy={entropy([p, 1-p]):.6f} bits/toss')
for p in (0.50, 0.10, 0.01):
    print(f'outcome P={p:.2f}: surprise={-math.log2(p):.6f} bits')

# Same two byte values and counts, arranged differently.
ordered = bytearray(b'AB' * 5000)
shuffled = bytearray(ordered)
random.Random(42).shuffle(shuffled)
for name, data in [('alternating', ordered), ('shuffled', shuffled)]:
    packed = zlib.compress(bytes(data), level=9)
    assert zlib.decompress(packed) == bytes(data)
    counts = Counter(data)
    same_next = sum(a == b for a, b in zip(data, data[1:]))
    print(f'{name}: bytes={len(data)}, A={counts[65]}, B={counts[66]}, '
          f'same-next={same_next}/{len(data)-1}, '
          f'empirical H(symbol)={entropy(counts.values()):.6f}, '
          f'empirical H(next|previous)={empirical_conditional_entropy(data):.6f}, '
          f'zlib_bytes={len(packed)}, round-trip=OK')
```

Output from the run:

```text
Python 3.14.7, zlib 1.3.2
coin P(heads)=0.50: entropy=1.000000 bits/toss
coin P(heads)=0.90: entropy=0.468996 bits/toss
coin P(heads)=0.99: entropy=0.080793 bits/toss
coin P(heads)=1.00: entropy=0.000000 bits/toss
outcome P=0.50: surprise=1.000000 bits
outcome P=0.10: surprise=3.321928 bits
outcome P=0.01: surprise=6.643856 bits
alternating: bytes=10000, A=5000, B=5000, same-next=0/9999, empirical H(symbol)=1.000000, empirical H(next|previous)=0.000000, zlib_bytes=34, round-trip=OK
shuffled: bytes=10000, A=5000, B=5000, same-next=5046/9999, empirical H(symbol)=1.000000, empirical H(next|previous)=0.999938, zlib_bytes=1698, round-trip=OK
```

![Two sequences with equal symbol counts but different order, conditional entropy, and compressed sizes](/assets/pic/entropy-order-context-compression.png)
_The strips show only the first 40 symbols; the statistics and compressed sizes use the complete sequences._

Both samples have empirical symbol entropy of exactly 1 bit: half their bytes are `A`, and half are `B`. Their ordering is different.

In the alternating sample, every observed symbol changes to the other, so the empirical conditional entropy given the previous symbol is zero. In the shuffled sample, knowing only the previous symbol leaves nearly 1 bit of empirical uncertainty about the next.

The compressed files are also different: **34 bytes** for the alternating sample and **1,698 bytes** for this particular shuffle. Both round trips were verified. The shuffled data still compresses substantially because each original byte is restricted to only two possible values, rather than all 256 byte values.

These are observations about these two finite samples and this compressor, not universal compressed sizes. The conditional calculation considers only the immediately previous symbol; it does not rule out patterns involving longer contexts. The shuffle is generated with a fixed seed, so it is reproducible and is not a claim about a physically random source. The encoded sizes also include compressor overhead.

The experiment extends the earlier compression comparison: the symbol frequencies alone look identical, while the adjacent-symbol calculation exposes a difference in order.

## Why entropy matters for compression

If a source has patterns, a code can use them to describe common outcomes more efficiently than rare ones. For a biased coin, a long sequence contains many more heads than tails. A suitable encoder can exploit that imbalance.

For independent tosses with a 90% probability of heads, the entropy is about **0.469 bits per toss**. This does not mean each toss can be written as a separate, independently decodable codeword shorter than one bit. It means that, by encoding sufficiently long blocks of outcomes together, the average number of bits per toss can approach that value under the source model.

[Shannon's 1948 paper, *A Mathematical Theory of Communication*](https://people.math.harvard.edu/~ctm/home/text/others/shannon/entropy/entropy.pdf), formalized this connection between a source's entropy and the limits of lossless coding. The theorem concerns expected or average coding performance under its assumptions; it does not say that every individual message compresses to exactly its entropy. For sources with dependencies, the relevant long-run quantity is the **entropy rate**, which takes the sequence's structure into account.

A real compressor may not know the source distribution, may miss patterns, and has to store headers or other overhead. A shorter zlib result is evidence of what that compressor achieved on that input—not a direct measurement of the theoretical entropy rate.

## Prediction, language models, and cross-entropy

Prediction assigns probabilities before an outcome is known. If a model assigns a high probability to the outcome that actually occurs, its surprise under that model is low. If it assigns a low probability, the surprise is high.

Language models apply the same idea to sequences of tokens: given the preceding context, the model assigns a probability distribution to the next token. Training commonly minimizes the average negative log probability assigned to the observed next tokens, a quantity known as **cross-entropy loss**. For example, [PyTorch's cross-entropy loss](https://docs.pytorch.org/docs/stable/generated/torch.nn.CrossEntropyLoss.html) accepts logits and target classes. Unlike the base-2 calculations above, machine-learning implementations commonly use natural logarithms, giving loss in nats rather than bits.

Entropy and cross-entropy are related, but they are not interchangeable. Entropy describes average surprise under a specified source distribution. Cross-entropy evaluates outcomes drawn from a source using probabilities assigned by a model. A model can be poorly matched to the source, so its cross-entropy can be higher than the source's entropy. In practice, the true source distribution for language is not known exactly.

Better probability estimates can also support more efficient coding: outcomes the model expects can be assigned shorter ideal code lengths. This mathematical connection between prediction and compression does not mean that compression alone captures every aspect of intelligence.

## Uncertainty is not meaning

A sequence of independent fair coin tosses has high entropy per toss, but the resulting sequence need not convey a useful message. A sentence has statistical structure and is therefore more predictable than independent random characters, yet it can express a complex idea.

Shannon entropy measures uncertainty under a probability distribution. It does not measure whether a statement is true, whether a message matters, or whether someone understands it. Its usefulness is more specific: it provides a way to reason about how much remains unknown, how prediction uses context, and what patterns can make possible in lossless compression.

**A surprising event carries information; entropy is the average surprise before the event; context can reduce that average uncertainty.** Those three ideas form a bridge from a coin toss to a predictive model.
