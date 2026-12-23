---
title: "Loss Functions, Explained (1/3): Measuring Prediction Errors"
date: 2027-03-15 05:55:00 +1300
categories: [Tech, AI/ML]
tags: [loss functions, machine learning, regression, classification, deep learning]
description: "Compare common regression and classification losses with worked examples and visual explanations."
---

A model predicts a house price, labels an image, or assigns a probability to the next word. A loss function turns the model's output and a training target into a numerical signal for learning. **Different losses make different mistakes matter in different ways.**

This article examines three losses for numerical predictions and three for classification. Each example uses deliberately small, invented numbers so the calculation can be checked. There is no fixed number of possible loss functions: these are common choices, not a complete list.

## Loss is not the optimizer

Suppose a price model predicts `103` when the target is `100`. The prediction error is `3`. A loss function determines how that error contributes to the training objective. Backpropagation calculates gradients of the resulting loss; an optimizer such as SGD or Adam uses the gradients to update parameters.

A loss does not choose the parameter update by itself. Different losses can produce different gradients even when the prediction and target are the same.

## Three ways to measure numerical errors

Consider two predictions with errors of `1` and `3`. The formulas below calculate a loss for each error, then average the two values. An error is prediction minus target; its sign indicates direction, while its magnitude indicates size.

![Curves showing per-example squared error, absolute error, and Huber loss](/assets/pic/loss-regression-curves.png)
_These are contributions from one error, before averaging. Huber uses a threshold of 1. The curves have different scales, so their heights are not a leaderboard._

### Mean squared error: emphasize large errors

Mean squared error, or MSE, squares each error before averaging:

```text
errors: 1, 3
squared errors: 1, 9
MSE = (1 + 9) / 2 = 5
```

The larger error contributes nine times as much as the smaller one. MSE is useful when large deviations deserve extra emphasis, but it can be sensitive to extreme outliers. Its scale is in squared units: if the target is measured in dollars, MSE is in squared dollars.

### Mean absolute error: treat error size linearly

Mean absolute error, or MAE, averages the magnitude of each error:

```text
absolute errors: 1, 3
MAE = (1 + 3) / 2 = 2
```

The larger error now contributes three times as much as the smaller one. MAE remains in the target's units and is less sensitive to extreme errors than MSE. Its absolute-value curve has a sharp corner at zero; implementations handle that point using a subgradient convention.

### Huber loss: quadratic near zero, linear farther away

[Huber loss](https://docs.pytorch.org/docs/stable/generated/torch.nn.HuberLoss.html) combines a squared region with a linear region. With threshold `delta = 1`, the per-example loss is:

```text
0.5 * error^2              if |error| <= 1
|error| - 0.5              if |error| > 1
```

For the same errors, the contributions are `0.5` and `2.5`, giving a mean Huber loss of `1.5`. It is smooth near zero and grows linearly for large errors. The threshold is a setting, not a universal constant: it determines where the behavior changes and depends on the scale of the target.

The values `5`, `2`, and `1.5` are not directly comparable measures of model quality. Their formulas and scales differ. The relevant question is which behavior matches the task, followed by evaluation with metrics that matter for that task.

## Classification: score the probability of the right answer

For classification, the target can be a class rather than a number. Cross-entropy penalizes a model when it assigns a low probability to the correct class. These examples use natural logarithms and hard class labels.

### Binary cross-entropy

In binary classification, let `p` be the model's predicted probability of the positive class and `y` be the target, either `0` or `1`:

```text
BCE = -[y * ln(p) + (1 - y) * ln(1 - p)]
```

For a positive example (`y = 1`), a predicted probability of `0.8` gives a loss of approximately `0.223`; a probability of `0.1` gives approximately `2.303`. If the example is negative (`y = 0`) but the predicted positive probability is `0.9`, the loss is also approximately `2.303`. A confident wrong prediction receives a large penalty.

In PyTorch, [`BCEWithLogitsLoss`](https://docs.pytorch.org/docs/stable/generated/torch.nn.BCEWithLogitsLoss.html) expects **logits**, not probabilities. It combines sigmoid and binary cross-entropy in a numerically stable operation; do not apply sigmoid first when using it.

### Multiclass cross-entropy

Suppose an image classifier assigns probabilities of `0.8` to cat, `0.1` to dog, and `0.1` to bird. For a single correct class, cross-entropy is `-ln(p_true)`, where `p_true` is the probability assigned to that class.

![Two views of the same three-class prediction with different correct classes](/assets/pic/loss-multiclass-example.png)
_The green bar marks the true class. The probabilities are identical in both panels; only the target changes._

If the correct class is cat, the loss is approximately `0.223`. If the correct class is dog, it is approximately `2.303`. The model's prediction did not change; the target did.

For the usual hard-label case, PyTorch's [`CrossEntropyLoss`](https://docs.pytorch.org/docs/stable/generated/torch.nn.CrossEntropyLoss.html) takes class logits and the correct class index. It applies the necessary log-softmax calculation internally. The probability example above is for explaining the result, not a suggestion to pass probabilities as logits.

### Focal loss: reduce the weight of easy examples

In some detection tasks, easy background examples can greatly outnumber difficult examples. The [focal loss paper](https://arxiv.org/abs/1708.02002) proposes reducing the contribution of well-classified examples. One unweighted form is:

```text
focal loss = (1 - p_true)^gamma * [-ln(p_true)]
```

With `gamma = 2`, an example assigned probability `0.8` gets a multiplier of `0.04`; one assigned probability `0.1` gets a multiplier of `0.81`. Their focal losses are approximately `0.008926` and `1.865094`, respectively.

![Cross-entropy and focal loss plotted against the probability of the true class](/assets/pic/loss-focal-curve.png)
_The focal curve uses gamma = 2 and no additional class-weighting factor. The dotted markers show probabilities of 0.1 and 0.8._

This does not make hard examples intrinsically more important in every task: mislabeled or ambiguous examples can also be hard. Focal loss changes the relative weight of examples, and its settings should be evaluated for the problem at hand.

## Run the calculations

This standalone Python script uses only the standard library. The output is from an actual run; probability inputs are intentionally away from zero and one to keep the example simple.

`loss_examples.py`:

```python
import math

errors = [1.0, 3.0]
delta = 1.0
mae = sum(abs(e) for e in errors) / len(errors)
mse = sum(e * e for e in errors) / len(errors)
huber = lambda e: (0.5 * e * e if abs(e) <= delta
                   else delta * (abs(e) - 0.5 * delta))
print(f"errors={errors}; MAE={mae:.3f}; MSE={mse:.3f}; "
      f"Huber(delta=1)={sum(map(huber, errors))/len(errors):.3f}")

for p in (0.8, 0.1):
    binary = -math.log(p)  # target is 1
    focal = (1 - p) ** 2 * binary  # gamma=2; no alpha weight
    print(f"positive target, p={p:.1f}: BCE={binary:.6f}; "
          f"focal={focal:.6f}")

p_positive = 0.9
print(f"negative target, p_positive={p_positive:.1f}: "
      f"BCE={-math.log(1-p_positive):.6f}")
probs = [0.8, 0.1, 0.1]  # cat, dog, bird
assert abs(sum(probs) - 1) < 1e-12
for i, target in enumerate(("cat", "dog")):
    print(f"multiclass target={target}, probabilities={probs}: "
          f"CE={-math.log(probs[i]):.6f}")
```

Output:

```text
errors=[1.0, 3.0]; MAE=2.000; MSE=5.000; Huber(delta=1)=1.500
positive target, p=0.8: BCE=0.223144; focal=0.008926
positive target, p=0.1: BCE=2.302585; focal=1.865094
negative target, p_positive=0.9: BCE=2.302585
multiclass target=cat, probabilities=[0.8, 0.1, 0.1]: CE=0.223144
multiclass target=dog, probabilities=[0.8, 0.1, 0.1]: CE=2.302585
```

## Choosing what to measure

- **MSE:** emphasize large numerical errors; useful when those errors are especially costly.
- **MAE:** measure error magnitude in the target's units with linear growth.
- **Huber:** combine quadratic behavior near zero with linear growth for larger errors.
- **Binary cross-entropy:** train a binary probability prediction.
- **Multiclass cross-entropy:** train a prediction over mutually exclusive classes.
- **Focal loss:** down-weight easy examples when their number can dominate training.

These are starting points, not guarantees. A good training loss is not necessarily the metric used for evaluation, and lower training loss does not guarantee better performance on unseen data. Data quality, label noise, class balance, reduction method, and deployment costs all matter.

This article covered errors on numbers and class predictions. The next part examines losses for probability distributions, similarity, and overlap.
