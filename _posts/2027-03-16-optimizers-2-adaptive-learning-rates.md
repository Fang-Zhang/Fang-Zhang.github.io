---
title: "Optimizers, Explained (2/3): Adaptive Learning Rates"
date: 2027-03-16 05:55:01 +1300
categories: [Tech, AI/ML]
tags: [optimizers, adagrad, rmsprop, adam, adamw, machine learning]
description: "Explore AdaGrad, RMSprop, Adam, and AdamW with checked numerical updates and weight-decay examples."
---

A single learning rate does not mean every parameter must take the same-sized step. Adaptive optimizers use gradient history to scale updates, often separately for each parameter. They still have a learning rate and other settings to choose.

This article examines AdaGrad, RMSprop, Adam, and AdamW. The examples feed the same two invented gradients to each method, so the arithmetic can be compared. They are not training runs or evidence that one optimizer performs better on a task.

## A shared example

Each method starts with one parameter `w = 1`, learning rate `0.1`, and epsilon `1e-8`. The supplied gradients are `2.0` and then `0.5`. All accumulators and moment estimates start at zero.

These are externally supplied gradients, not gradients recomputed from one loss at each optimizer's different parameter value. This controlled input shows what each update rule does with the same gradient history; it does not simulate model training.

For the simple scalar examples below, `sqrt` means square root. In a neural network, these operations are typically applied element by element to parameter tensors. Epsilon is added **after** the square root in the versions used here.

## AdaGrad: accumulate squared gradients

[AdaGrad](https://jmlr.org/papers/v12/duchi11a.html) keeps a sum of past squared gradients for each parameter:

```text
sum_squares = sum_squares + gradient^2
w = w - learning_rate * gradient / (sqrt(sum_squares) + epsilon)
```

With the first gradient `2`, the accumulator becomes `4`; the first update is approximately `0.1`, so `w` becomes `0.900000`. With the second gradient `0.5`, the accumulator becomes `4.25`, giving `w = 0.875746` after the second update.

![Squared-gradient histories for AdaGrad and RMSprop](/assets/pic/optimizer-adaptive-history.png)
_The gradients are `2.0` and `0.5`, and both statistics start at zero. RMSprop uses `alpha = 0.9`. The two panels have different vertical scales._

The sum never decreases. With a fixed base learning rate, the per-parameter multiplier `learning_rate / (sqrt(sum_squares) + epsilon)` can therefore shrink as squared gradients accumulate. The method can be useful when different parameters have different gradient histories, including sparse features, but an indefinitely growing accumulator can make later steps very small. The example uses zero initial accumulator and no learning-rate decay or weight decay.

## RMSprop: use a moving average

RMSprop replaces the cumulative sum with an exponentially weighted average. For the uncentered, zero-momentum version used here:

```text
square_avg = alpha * square_avg + (1 - alpha) * gradient^2
w = w - learning_rate * gradient / (sqrt(square_avg) + epsilon)
```

With `alpha = 0.9`, the two stored averages are `0.4` and then `0.385`. Unlike AdaGrad's sum, the moving average can decrease when recent squared gradients are smaller. Starting from `w = 1`, the two updates produce `w = 0.683772` and then `w = 0.603190`.

RMSprop gives older gradients progressively less weight. Its behavior depends on `alpha`, epsilon, and implementation details: [PyTorch's documentation](https://docs.pytorch.org/docs/stable/generated/torch.optim.RMSprop.html) notes that the placement of epsilon differs from some other implementations. The first step here is relatively large because the moving average starts at zero; it should not be read as a general performance claim.

## Adam: track two moments

[Adam](https://arxiv.org/abs/1412.6980) tracks an exponential average of gradients and another of squared gradients. It applies bias correction to both estimates, which matters particularly near their zero initialization:

```text
m = beta1 * m + (1 - beta1) * gradient
v = beta2 * v + (1 - beta2) * gradient^2
m_hat = m / (1 - beta1^step)
v_hat = v / (1 - beta2^step)
w = w - learning_rate * m_hat / (sqrt(v_hat) + epsilon)
```

Use `beta1 = 0.9`, `beta2 = 0.99`, and no weight decay. On the first gradient `2`, `m = 0.2` and `v = 0.04`. Bias correction gives `m_hat = 2` and `v_hat = 4`, producing `w = 0.900000` to six decimals.

After the second gradient `0.5`, the estimates are `m = 0.23` and `v = 0.0421`. The bias-corrected values are approximately `1.210526` and `2.115578`; the next parameter is `w = 0.816774`.

The first moment retains information about gradient direction, while the second tracks squared magnitude. Adam's adaptive denominator does not eliminate the need to select a learning rate or validate the result. The beta values here are demonstration settings, not recommended defaults for every problem.

## AdamW: separate weight decay from the moments

An L2 penalty and decoupled weight decay are not the same operation inside Adam. If a loss includes the penalty `0.5 * decay * w^2`, its gradient adds `decay * w` to the data gradient. In the coupled Adam calculation below, that combined gradient enters both moment estimates.

AdamW instead computes its moments from the data gradient and applies weight decay separately to the parameter. [PyTorch's AdamW documentation](https://docs.pytorch.org/docs/stable/generated/torch.optim.AdamW.html) describes this separation.

![Comparison of coupled L2 and decoupled AdamW weight decay](/assets/pic/optimizer-decoupled-decay.png)
_The two rows are separate update paths. In AdamW, the current parameter supplies the separate decay term; it is not passed through the moment estimates._

With `w = 1`, data gradient `2`, learning rate `0.1`, and decay `0.1`:

- **Adam with coupled L2:** the gradient entering the moments is `2 + 0.1 * 1 = 2.1`. After the first update, `w = 0.900000` to six decimals.
- **AdamW:** the data-gradient moments use `2`. Separately, decay changes the parameter by `0.1 * 0.1 * 1 = 0.01`; the adaptive update subtracts approximately `0.1`, leaving `w = 0.890000`.

Both use the same beta values and epsilon as the Adam example. After the second supplied data gradient, their values are `0.815193` for coupled Adam and `0.797874` for AdamW. These numbers illustrate different update rules, not which regularization choice is best for a model. Setting weight decay to zero removes this particular difference.

## What the optimizer remembers

![Parameter-shaped optimizer state for the example settings](/assets/pic/optimizer-state-memory.png)
_The counts are per parameter tensor for the versions in this article. They exclude parameters, gradients, step counters, temporary buffers, and differences in numeric precision._

AdaGrad stores a sum of squared gradients. Uncentered RMSprop without momentum stores one moving average. Standard Adam and AdamW store two moment tensors. Centered RMSprop, momentum, AMSGrad, and other variants can require additional state.

For a large model, these buffers matter, but the chart is not a complete memory estimate. Parameter and state precision, gradients, activations, temporary allocations, and implementation choices also affect actual memory use.

## Run the calculations

This standalone script uses the Python standard library. The output is from an actual run. Each of the two updates for all five configurations was independently checked against PyTorch `2.15.0+cpu` in float64 using matching settings. The gradients are supplied directly rather than computed from a loss.

`adaptive_examples.py`:

```python
import math

LR, EPS = 0.1, 1e-8
BETA1, BETA2, ALPHA, DECAY = 0.9, 0.99, 0.9, 0.1
GRADIENTS = [2.0, 0.5]  # externally supplied, not model training


def run(kind):
    w = 1.0
    square_sum = square_avg = first = second = 0.0
    result = []
    for t, raw_g in enumerate(GRADIENTS, start=1):
        g = raw_g + DECAY*w if kind == "Adam+L2" else raw_g
        if kind == "AdaGrad":
            square_sum += g*g
            w -= LR*g/(math.sqrt(square_sum) + EPS)
        elif kind == "RMSprop":
            square_avg = ALPHA*square_avg + (1-ALPHA)*g*g
            w -= LR*g/(math.sqrt(square_avg) + EPS)
        else:
            first = BETA1*first + (1-BETA1)*g
            second = BETA2*second + (1-BETA2)*g*g
            first_hat = first/(1-BETA1**t)
            second_hat = second/(1-BETA2**t)
            if kind == "AdamW":
                w *= 1-LR*DECAY
            w -= LR*first_hat/(math.sqrt(second_hat) + EPS)
        result.append(w)
    return result


if __name__ == "__main__":
    print(f"w0=1.0; gradients={GRADIENTS}; lr={LR}; eps={EPS}")
    print("AdaGrad accumulator=0; RMSprop alpha=0.9, square_avg=0")
    print("Adam betas=(0.9, 0.99), moments=0; L2/AdamW decay=0.1")
    for method in ("AdaGrad", "RMSprop", "Adam", "Adam+L2", "AdamW"):
        one, two = run(method)
        print(f"{method:8s} w1={one:.6f} w2={two:.6f}")
```

Output:

```text
w0=1.0; gradients=[2.0, 0.5]; lr=0.1; eps=1e-08
AdaGrad accumulator=0; RMSprop alpha=0.9, square_avg=0
Adam betas=(0.9, 0.99), moments=0; L2/AdamW decay=0.1
AdaGrad  w1=0.900000 w2=0.875746
RMSprop  w1=0.683772 w2=0.603190
Adam     w1=0.900000 w2=0.816774
Adam+L2  w1=0.900000 w2=0.815193
AdamW    w1=0.890000 w2=0.797874
```

## Choosing an adaptive method

- **AdaGrad:** accumulates squared gradients; its per-parameter multiplier can keep shrinking.
- **RMSprop:** uses a moving average of squared gradients; the statistic can decrease as older gradients fade.
- **Adam:** combines a gradient average with a squared-gradient average and bias correction.
- **AdamW:** uses Adam-style moments with weight decay applied separately.

These are examples, not a complete list of optimizers or an adoption ranking. Adaptive scaling does not make tuning, validation, or a suitable training objective unnecessary. The next article compares optimizer choices and related techniques such as schedules, warmup, and gradient clipping.
