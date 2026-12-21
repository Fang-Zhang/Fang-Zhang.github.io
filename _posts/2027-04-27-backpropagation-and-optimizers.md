---
title: "Backpropagation and Optimizers: How They Work Together"
date: 2027-04-27 05:55:01 +1200
categories: [Tech, AI/ML]
tags: [backpropagation, optimizers, gradient descent, neural networks, deep learning]
description: "Follow gradients through a small neural network and see how optimizers turn those gradients into parameter updates."
---

A neural network makes a prediction, calculates a loss, and changes its parameters. Two distinct mechanisms connect the loss to that change: **backpropagation calculates gradients; an optimizer uses them to update parameters.**

They are often mentioned together, but they answer different questions. Backpropagation asks how the loss responds to each parameter. An optimizer decides how to use that information for the next update.

![A four-stage training loop showing forward pass, loss, backward pass, and optimizer update](/assets/pic/backprop-optimizer-loop.png)
_The arrows show the order of operations. Inside the backward stage, gradients flow back through the computational graph. Some optimizers also use stored state, such as momentum._

## Start with a two-parameter model

Consider a deliberately small model with two layers, each containing one weight. There are no biases or activation functions:

```text
Input:          x = 2
Target:         y = 3
Weights:        w1 = 1, w2 = 1

Hidden value:   h = w1 * x
Prediction:     p = w2 * h
Loss:           L = (p - y)^2
```

The forward pass produces `h = 2`, `p = 2`, and a loss of `1`. The prediction is below the target, but the model has two weights: how should each one change?

## Backpropagation: calculate the gradients

Backpropagation works backward through the computations. At each step, the chain rule combines the sensitivity of the loss to an output with the sensitivity of that output to an earlier value.

![A two-layer numerical example with forward values and backward gradients](/assets/pic/backprop-two-layer-chain.png)
_Blue arrows show the forward computation. Orange arrows show loss gradients flowing backward. Both weights start at 1; each has a gradient of -4._

Starting at the loss and using `p = 2`, `y = 3`, `h = 2`, `w2 = 1`, and `x = 2`:

```text
dL/dp  = 2 * (p - y) = -2
dL/dw2 = dL/dp * h   = -4
dL/dh  = dL/dp * w2  = -2
dL/dw1 = dL/dh * x   = -4
```

The gradient of `w1` is negative: with the other values fixed, a sufficiently small increase in `w1` would lower the loss locally. The same is true for `w2`. The gradient says **which way the loss changes locally**; it does not, by itself, specify how large an update should be.

Backpropagation computes these derivatives. It does not update the weights. In PyTorch, [`loss.backward()`](https://docs.pytorch.org/tutorials/beginner/basics/autogradqs_tutorial.html) performs the backward computation and stores gradients for the parameters.

## The optimizer: use the gradients

A simple gradient-descent update uses a learning rate to set the step size:

```text
new weight = old weight - learning rate * gradient
```

For this example, use a learning rate of `0.05`. With either weight at `1` and its gradient at `-4`, the update is:

```text
new weight = 1 - 0.05 * (-4) = 1.2
```

Both weights update to `1.2`. The next forward pass gives `p = 1.2 * (1.2 * 2) = 2.88`, and the loss falls from `1` to `0.0144`. Both changes are applied together; the new loss must be calculated using both updated weights.

In a typical PyTorch training loop, `optimizer.step()` performs the parameter update using the gradients already calculated by `backward()`. The [PyTorch optimization tutorial](https://docs.pytorch.org/tutorials/beginner/basics/optimization_tutorial.html) shows these operations as separate steps.

## Same gradient, different update

The choice of optimizer changes what happens after gradients are available. Plain SGD uses the current gradient; SGD with momentum also uses a buffer containing information from earlier gradients. Other optimizers, such as Adam, maintain different statistics.

The figure compares two runs of the same tiny model. Both start with the same weights and use the same learning rate. The momentum run uses a coefficient of `0.9`. Its buffer is created from the first gradient; dampening and weight decay are zero, matching the [PyTorch SGD implementation](https://docs.pytorch.org/docs/2.15/generated/torch.optim.SGD.html).

![Two charts comparing parameter values and losses for plain SGD and SGD with momentum over two updates](/assets/pic/backprop-optimizer-comparison.png)
_The lines coincide at steps 0 and 1. On step 2, the stored momentum changes the update. The graph shows one small, constructed example, not a general ranking of optimizers._

Both runs get gradients `(-4, -4)` initially and move to `(1.2, 1.2)`. At the start of step 2, they are still at the same parameters, so backpropagation gives both the same gradients: `(-0.576, -0.576)`.

For each weight, plain SGD uses `-0.576` directly. Momentum combines it with the previous buffer:

```text
momentum buffer = 0.9 * (-4) + (-0.576) = -4.176
new weight      = 1.2 - 0.05 * (-4.176) = 1.4088
```

In this example, momentum carries the weights past the low-loss region, and the loss increases on the second step. Momentum can be useful, but a gradient and a learning rate do not guarantee that every step lowers the loss.

## Run the example

The following script uses PyTorch and runs on a CPU. It starts each optimizer with fresh parameters and a fresh optimizer state. The code was run with PyTorch `2.15.0+cpu`; the numbers below are its output.

`backprop_optimizer.py`:

```python
import torch

torch.set_default_dtype(torch.float64)
x, target = 2.0, 3.0
print(f"PyTorch {torch.__version__}; x={x}, target={target}")

for name, momentum in [("SGD", 0.0), ("Momentum", 0.9)]:
    w1 = torch.nn.Parameter(torch.tensor(1.0))
    w2 = torch.nn.Parameter(torch.tensor(1.0))
    optimizer = torch.optim.SGD([w1, w2], lr=0.05,
                                momentum=momentum, dampening=0,
                                weight_decay=0)
    for step in (1, 2):
        optimizer.zero_grad()
        hidden = w1 * x
        prediction = w2 * hidden
        loss = (prediction - target) ** 2
        loss.backward()
        print(f"{name} step {step}: before={w1.item():.4f}, "
              f"grad=({w1.grad.item():.4f}, {w2.grad.item():.4f}), "
              f"loss={loss.item():.6f}")
        optimizer.step()
        with torch.no_grad():
            next_loss = (w2 * (w1 * x) - target) ** 2
            print(f"  after=({w1.item():.4f}, {w2.item():.4f}), "
                  f"new loss={next_loss.item():.6f}")
```

Output:

```text
PyTorch 2.15.0+cpu; x=2.0, target=3.0
SGD step 1: before=1.0000, grad=(-4.0000, -4.0000), loss=1.000000
  after=(1.2000, 1.2000), new loss=0.014400
SGD step 2: before=1.2000, grad=(-0.5760, -0.5760), loss=0.014400
  after=(1.2288, 1.2288), new loss=0.000396
Momentum step 1: before=1.0000, grad=(-4.0000, -4.0000), loss=1.000000
  after=(1.2000, 1.2000), new loss=0.014400
Momentum step 2: before=1.2000, grad=(-0.5760, -0.5760), loss=0.014400
  after=(1.4088, 1.4088), new loss=0.939804
```

The calls do different jobs:

- `optimizer.zero_grad()` clears the parameters' stored gradients before the next calculation. It does **not** reset the momentum buffer.
- `loss.backward()` calculates and stores gradients. It does **not** perform the optimizer update.
- `optimizer.step()` updates the parameters. It does **not** run the next forward pass.

Gradients can also be accumulated deliberately across multiple backward passes; clearing them on each step is the choice in this example. See the [PyTorch `zero_grad` documentation](https://docs.pytorch.org/docs/2.15/generated/torch.optim.Optimizer.zero_grad.html) for the distinction between clearing gradients and optimizer state.

## Limits

This model has two scalar parameters and one training example. Real networks contain many interconnected operations, train on batches, and may use different losses and optimizer settings. The two-step result explains a mechanism; it does not establish which optimizer is better for a real task. Likewise, lower training loss does not by itself establish better performance on unseen data.

The essential separation remains useful at any scale: **the loss defines what is measured, backpropagation calculates how parameters affect it, and the optimizer turns those gradients into updates.**
