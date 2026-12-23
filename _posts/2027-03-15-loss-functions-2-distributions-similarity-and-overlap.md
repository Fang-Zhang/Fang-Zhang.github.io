---
title: "Loss Functions, Explained (2/3): Distributions, Similarity, and Overlap"
date: 2027-03-15 05:55:01 +1300
categories: [Tech, AI/ML]
tags: [loss functions, machine learning, representation learning, segmentation, deep learning]
description: "Explore KL divergence, contrastive and triplet losses, InfoNCE, and Dice loss through worked examples."
---

Not every model is learning to predict a number or choose a class. A student model may learn to imitate a teacher's probability distribution. A search system may learn which images and descriptions belong together. A segmentation model may learn which pixels form an object.

These tasks ask different questions. Their losses compare **distributions**, **relationships**, or **overlap**. The examples below use small, invented inputs so the calculations can be checked; they are not results from trained models.

## KL divergence: compare two probability distributions

Suppose a teacher model and a student model assign probabilities to two classes:

```text
                  Class A   Class B
Teacher P           0.8       0.2
Student Q           0.5       0.5
```

The teacher is more confident in class A. One way to measure how the student distribution differs from the teacher is Kullback-Leibler divergence, using natural logarithms:

```text
KL(P || Q) = sum over classes of P * ln(P / Q)
```

For these values, `KL(P || Q)` is approximately `0.192745` nats. If the arguments are reversed, `KL(Q || P)` is approximately `0.223144` nats.

![Teacher and student probability distributions with KL divergence in both directions](/assets/pic/loss-kl-direction.png)
_The same two distributions give different results when their order is reversed. The bars are probabilities; the annotations are divergences._

KL divergence is **directional**: it is not generally a symmetric distance. Its value is zero when the distributions match, but individual terms in the sum can be negative. When `P` assigns positive probability where `Q` assigns zero, `KL(P || Q)` is infinite. The example uses positive probabilities throughout.

In distillation, the teacher's distribution can serve as `P` and the student's as `Q`. The [PyTorch KL loss](https://docs.pytorch.org/docs/stable/generated/torch.nn.KLDivLoss.html) expects the model input in log-probability space and the target distribution separately. For a batch of distributions, `reduction="batchmean"` divides the summed divergence by batch size; the default `"mean"` also divides over elements and does not give the same mathematical KL value.

## Pairwise contrastive loss: bring similar items together

An *embedding* is a vector representing an item. A representation-learning model can be trained so related items are close and unrelated items are farther apart. For example, two photos of the same object might form a positive pair; photos of different objects might form a negative pair.

One [pairwise contrastive loss](https://doi.org/10.1109/CVPR.2006.100) uses Euclidean distance `d` and margin `m`:

```text
positive pair:  0.5 * d^2
negative pair:  0.5 * max(0, m - d)^2
```

With `m = 1`, a positive pair at distance `0.4` has loss `0.08`. A negative pair at the same distance has loss `0.18`. A negative pair at distance `1.2` has loss `0`: it is already beyond the margin.

These are separate pairs that happen to have the same distance. Their labels determine whether closeness is rewarded or penalized. Other contrastive formulations use different labels, distances, scaling, and margins, so the exact formula matters.

## InfoNCE: identify a positive among candidates

Instead of scoring one pair in isolation, a contrastive objective can compare one positive against several candidates. Suppose an image and its matching caption are the positive pair; two unrelated captions are negatives. A model assigns similarity scores `2`, `1`, and `0`, respectively.

With temperature `1`, exponentiate the scores and normalize across all three candidates:

```text
p_positive = exp(2) / [exp(2) + exp(1) + exp(0)]
InfoNCE loss = -ln(p_positive)
```

![A positive and two negative candidates with probabilities calculated from similarity scores](/assets/pic/loss-infonce-example.png)
_This example has one positive, two negatives, and temperature 1. The positive is included in the denominator._

The positive receives probability `0.665241`, giving a loss of `0.407606`. This is a softmax cross-entropy over candidates, not a probability that the caption is universally correct. Changing the negative candidates or temperature changes the result. A supposed negative that is actually a valid match can provide a misleading training signal.

[Contrastive Predictive Coding](https://arxiv.org/abs/1807.03748) uses a probabilistic contrastive loss and negative samples to learn representations. The numbers here illustrate one InfoNCE-style calculation; they are not results from that paper.

## Triplet loss: require a margin between relationships

A triplet contains an **anchor**, a **positive** related to the anchor, and a **negative** that is not. Instead of measuring each pair separately, triplet loss compares their distances:

```text
triplet loss = max(0, d(anchor, positive)
                      - d(anchor, negative) + margin)
```

![Anchor, positive, and negative positions on a line with their distances](/assets/pic/loss-triplet-example.png)
_The negative is farther away, but not by the full margin. Distances are ordinary Euclidean distances in this one-dimensional example._

Here the positive distance is `0.4`, the negative distance is `0.6`, and the margin is `0.5`. The loss is `max(0, 0.4 - 0.6 + 0.5) = 0.3`. The negative is farther away, but only by `0.2`, short of the desired margin.

If the negative distance were at least `0.9`, the loss for this triplet would be zero. This does not mean the whole model is perfect: other triplets may still fail. [PyTorch's TripletMarginLoss](https://docs.pytorch.org/docs/stable/generated/torch.nn.TripletMarginLoss.html) specifies the norm, margin and a numerical-stability constant; implementations can use different distances or squared distances.

## Dice loss: measure overlap

In segmentation, the prediction and target describe regions. Dice compares the overlap of a predicted region with the sizes of both regions:

```text
Dice score = 2 * overlap / (predicted size + target size)
Dice loss  = 1 - Dice score
```

![Two aligned binary masks showing target and prediction with their Dice score](/assets/pic/loss-dice-example.png)
_There are two shared positive positions, three predicted positives, and four target positives. This hard-mask example has no smoothing._

The score is `2 * 2 / (3 + 4) = 4/7`, or approximately `0.571429`. The loss is `3/7`, or approximately `0.428571`. The score captures both missing target positions and extra predicted positions; it does not count matching background positions as overlap.

If both masks are empty, this unsmoothed formula is `0/0`, so an implementation must define how to handle that case. For gradient-based training, Dice-style losses often use continuous predictions and may add smoothing; formulas and reduction across images or classes vary. A [V-Net paper](https://arxiv.org/abs/1606.04797) describes a Dice-based objective for segmentation, but the simple hard-mask arithmetic above is an illustration, not its exact training formula.

## Run the calculations

This standalone script uses Python's standard library. The output is from an actual run. The two distances in the triplet example are specified directly; the Dice example uses binary masks with a nonzero denominator.

`loss_examples_2.py`:

```python
import math

p, q = [0.8, 0.2], [0.5, 0.5]
def kl(a, b):
    return sum(x * math.log(x / y) for x, y in zip(a, b))
print(f"KL(P||Q)={kl(p,q):.6f}; KL(Q||P)={kl(q,p):.6f} nats")

margin = 1.0
for kind, d in [("positive", 0.4), ("negative", 0.4), ("negative", 1.2)]:
    loss = 0.5 * (d*d if kind == "positive" else max(0, margin-d)**2)
    print(f"pair={kind:8s} distance={d:.1f} loss={loss:.6f}")

scores = [2.0, 1.0, 0.0]  # positive first, then two negatives
weights = [math.exp(s) for s in scores]  # temperature=1
prob = weights[0] / sum(weights)
print(f"InfoNCE: p_positive={prob:.6f}; loss={-math.log(prob):.6f}")

positive_distance, negative_distance, triplet_margin = 0.4, 0.6, 0.5
triplet = max(0.0, positive_distance-negative_distance+triplet_margin)
print(f"triplet: d_positive={positive_distance:.1f}; "
      f"d_negative={negative_distance:.1f}; margin={triplet_margin:.1f}; "
      f"loss={triplet:.6f}")

pred = [1, 1, 0, 0, 1, 0]
truth = [1, 1, 1, 1, 0, 0]
intersection = sum(a*b for a,b in zip(pred,truth))
dice = 2*intersection/(sum(pred)+sum(truth))
print(f"Dice: overlap={intersection}; predicted={sum(pred)}; "
      f"target={sum(truth)}; score={dice:.6f}; loss={1-dice:.6f}")
```

Output:

```text
KL(P||Q)=0.192745; KL(Q||P)=0.223144 nats
pair=positive distance=0.4 loss=0.080000
pair=negative distance=0.4 loss=0.180000
pair=negative distance=1.2 loss=0.000000
InfoNCE: p_positive=0.665241; loss=0.407606
triplet: d_positive=0.4; d_negative=0.6; margin=0.5; loss=0.300000
Dice: overlap=2; predicted=3; target=4; score=0.571429; loss=0.428571
```

## Different comparisons, different questions

- **KL divergence:** how does one probability distribution differ from another, in a specified direction?
- **Pairwise contrastive loss:** are related items close and unrelated items sufficiently far apart?
- **InfoNCE:** does a positive score highly relative to a particular candidate set?
- **Triplet loss:** is a positive closer to an anchor than a negative by the required margin?
- **Dice loss:** how much do predicted and target regions overlap?

These values have different definitions and scales; comparing their raw numbers does not rank model quality. Data selection, false negatives, distance definitions, smoothing, and reduction all affect the result. The examples are arithmetic illustrations, not evidence that a trained system works.

The next part connects loss functions to language modeling, supervised fine-tuning, preference optimization, and reinforcement learning.
