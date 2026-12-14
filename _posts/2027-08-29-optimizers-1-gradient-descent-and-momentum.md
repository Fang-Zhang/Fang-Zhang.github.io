---
title: "Optimizers, Explained (1/3): Gradient Descent and Momentum"
date: 2027-08-29 06:00:00 +1200
categories: [Tech, AI/ML]
tags: [optimizers, gradient descent, momentum, machine learning, deep learning]
description: "Compare batch choices, SGD, momentum, and Nesterov momentum through worked parameter updates."
---

A loss function says what a model is trying to minimize. An optimizer decides how to change the model's parameters using gradients. Two training runs can use the same model and loss but follow different paths because they use different update rules or data batches.

This article starts with gradient descent, then adds momentum and Nesterov momentum. The numbers are small, constructed examples; their trajectories illustrate mechanics, not a ranking of methods.

## Gradient descent: use the slope

For one parameter `w`, a basic gradient-descent update is:

```text
w_new = w - learning_rate * gradient
```

The gradient is the derivative of the loss with respect to `w` at the current value. The learning rate controls the step size. Backpropagation computes gradients for a neural network; an optimizer applies an update. Neither the gradient nor the optimizer guarantees that the next step improves performance on unseen data.

For example, minimize `L(w) = w^2`, starting at `w = 2`. The gradient is `2w = 4`. With learning rate `0.1`, the next value is `2 - 0.1 * 4 = 1.6`. The loss falls from `4` to `2.56` for this particular step.

## Full batch, one example, or mini-batch?

A training objective is often an average over examples. The gradient can be calculated using the whole dataset or estimated using a subset:

- **Full batch:** use all training examples for each update.
- **Single-example stochastic gradient:** use one sampled example per update.
- **Mini-batch:** use a subset of examples for each update.

These are choices about **which data contribute to a gradient**, not three distinct optimizer update rules. In practice, the name SGD is often used for mini-batch updates too. PyTorch's `SGD` optimizer applies its update to whichever gradients have been computed; the data loader determines the batch.

Consider a model that predicts `w` for every example. Its four targets are `0`, `2`, `4`, and `6`. At `w = 1`, define each selected batch's loss as the mean of `(w - target)^2`. With learning rate `0.1` and no momentum:

![Gradients from the whole dataset, one example, and a two-example mini-batch](/assets/pic/optimizer-batch-gradients.png)
_The full dataset is `[0, 2, 4, 6]`; the prediction is `w = 1`. Each bar is the gradient of mean squared error over the selected targets._

The full-batch gradient is `-4`, giving `w_new = 1.4`. The single example with target `0` gives gradient `+2` and `w_new = 0.8`. The two-example batch with targets `0` and `4` gives gradient `-2` and `w_new = 1.2`.

The single-example update goes in the opposite direction from the full-batch update. That does not make the example wrong: it measures a different subset. Sampling can make individual updates noisy. Batch size also affects computation and memory; a larger batch is not automatically better for every task.

## Momentum: keep a running buffer

Momentum uses the current gradient and a buffer built from earlier gradients. In the convention used by the script below, with no dampening or weight decay:

```text
buffer = momentum * buffer + gradient
w_new  = w - learning_rate * buffer
```

Return to `L(w) = w^2`, starting at `w = 2`, with learning rate `0.1`, momentum `0.9`, and initial buffer `0`:

```text
step 1: gradient = 4.0
        buffer   = 0.9 * 0 + 4.0 = 4.0
        w        = 2.0 - 0.1 * 4.0 = 1.6

step 2: gradient = 3.2
        buffer   = 0.9 * 4.0 + 3.2 = 6.8
        w        = 1.6 - 0.1 * 6.8 = 0.92
```

The second update reflects both the current gradient and the previous buffer. Consistent gradients can accumulate; changing directions can counteract some previous contributions. Momentum can also carry a parameter past a minimum, so a lower loss at every step is not guaranteed.

## Nesterov momentum: a modified direction

There are several conventions for Nesterov momentum. For the [PyTorch SGD implementation](https://docs.pytorch.org/docs/stable/generated/torch.optim.SGD.html), with momentum `0.9`, zero dampening and zero weight decay, the script calculates the gradient at the current parameter, updates the buffer as above, and then uses:

```text
direction = gradient + momentum * buffer
w_new     = w - learning_rate * direction
```

On the first step of the same quadratic, the gradient and buffer are both `4`. The direction is `4 + 0.9 * 4 = 7.6`, so `w` moves from `2` to `1.24`. On the second step, the gradient is `2.48`, the buffer is `6.08`, and the direction is `7.952`, giving `w = 0.4448`.

Nesterov momentum is often explained through a look-ahead intuition. The equations above specify the implementation actually used here; they do not instruct the script to evaluate a second gradient at a separate look-ahead point. Frameworks can use different parameterizations or first-step conventions. PyTorch initializes its momentum buffer to the first gradient; with zero dampening this matches the zero-buffer recurrence shown here.

## Compare the paths

The next figure uses the same deterministic gradient `2w` for each rule. It starts all three at `w = 2`, with learning rate `0.1`; momentum and Nesterov use `0.9`, zero dampening, and no weight decay. Plain SGD has no momentum. Here `SGD` names the plain update rule; this particular quadratic uses the full deterministic gradient and has no sampling noise.

![Parameter trajectories for plain SGD, momentum, and Nesterov on a quadratic](/assets/pic/optimizer-quadratic-paths.png)
_The objective is `L(w) = w^2`, whose minimum is `w = 0`. The plotted values are parameter values after each update, not loss values._

Momentum and Nesterov cross the minimum in this example. Their different early steps do not prove one is better in general: change the function, learning rate, momentum, batch, or evaluation point and the comparison can change. Momentum also requires an additional buffer for each optimized parameter.

## Learning rate changes the trajectory too

Even with the same plain update rule, the learning rate changes the behavior. For `L(w) = w^2`, the update simplifies to `w_new = (1 - 2 * learning_rate) * w`.

![Gradient descent trajectories on one quadratic at three learning rates](/assets/pic/optimizer-learning-rate-paths.png)
_All three runs start at `w = 2` on `L(w) = w^2` and use full gradients without momentum. At even steps, the `0.1` and `0.9` curves coincide._

At `0.1`, the parameter approaches zero without crossing. At `0.9`, it alternates sides while approaching zero. At `1.1`, the magnitude grows instead. These thresholds belong to this particular quadratic and should not be carried over unchanged to another model.

## Run the examples

This standalone Python script uses only the standard library. The output is from an actual run. Its ten-step trajectories were checked against PyTorch `2.15.0+cpu` with matching settings; the printed output shows the first three updates.

`optimizers_example.py`:

```python
# optimizers_example.py -- Python standard library only

targets = [0.0, 2.0, 4.0, 6.0]
w, lr = 1.0, 0.1

def gradient_for(indices):
    return sum(2 * (w - targets[i]) for i in indices) / len(indices)

print("Sampling examples at w=1.0 (loss: mean squared error)")
for name, indices in (("full batch", [0, 1, 2, 3]),
                      ("one example", [0]),
                      ("mini-batch", [0, 2])):
    g = gradient_for(indices)
    print(f"{name:12s} gradient={g:+.3f}, next w={w-lr*g:.3f}")


def trajectory(kind, steps=10, lr=0.1, momentum=0.9):
    # Full-batch quadratic loss L(w)=w*w; w starts at 2.
    w, buffer = 2.0, 0.0
    rows = [(0, w, w*w)]
    for step in range(1, steps + 1):
        g = 2 * w
        if kind == "SGD":
            direction = g
        else:
            buffer = momentum * buffer + g
            direction = g + momentum * buffer if kind == "Nesterov" else buffer
        w -= lr * direction
        rows.append((step, w, w*w))
    return rows

print("\nQuadratic L(w)=w^2, lr=0.1, momentum=0.9")
for kind in ("SGD", "Momentum", "Nesterov"):
    rows = trajectory(kind)
    print(f"{kind:9s} " + " ".join(
        f"w{step}={value:+.6f}" for step, value, loss in rows[:4]))
```

Output:

```text
Sampling examples at w=1.0 (loss: mean squared error)
full batch   gradient=-4.000, next w=1.400
one example  gradient=+2.000, next w=0.800
mini-batch   gradient=-2.000, next w=1.200

Quadratic L(w)=w^2, lr=0.1, momentum=0.9
SGD       w0=+2.000000 w1=+1.600000 w2=+1.280000 w3=+1.024000
Momentum  w0=+2.000000 w1=+1.600000 w2=+0.920000 w3=+0.124000
Nesterov  w0=+2.000000 w1=+1.240000 w2=+0.444800 w3=-0.216704
```

## What the examples do and do not show

- **Batch choice** changes which examples supply the gradient; it is separate from the update rule.
- **Plain SGD** follows the supplied gradient, scaled by a learning rate.
- **Momentum** carries a buffer of previous gradients into the next update.
- **Nesterov momentum** modifies the direction using the current gradient and momentum buffer; conventions vary.

These tiny, one-parameter examples do not test training speed, generalization, memory use on a real model, or performance across datasets. Learning rate and momentum need to be chosen for the problem. The next article examines methods that adapt updates using a history of gradient magnitudes.
