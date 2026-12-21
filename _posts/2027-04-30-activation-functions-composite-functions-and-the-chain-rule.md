---
title: "Activation Functions, Composite Functions, and the Chain Rule"
date: 2027-04-30 05:55:01 +1200
categories: [Tech, AI/ML]
tags: [activation functions, neural networks, backpropagation, chain rule, mathematics]
description: "Follow a neural network from composed functions to gradients, using a worked ReLU example and runnable PyTorch code."
---

A neural network takes an input and produces an output through a sequence of operations. It multiplies by weights, adds biases, applies activation functions, and repeats. During training, the loss adds another operation to that sequence.

These operations form a **composite function**: the output of one function becomes the input of another. An activation function is one part of that composition. The **chain rule** explains how a change in a weight affects the final loss through the operations between them.

## A function inside a function

Start with a small example:

```text
f(x) = 2x + 1
g(u) = u^2
```

Applying `f` first and then `g` gives the composite function:

```text
g(f(x)) = (2x + 1)^2
```

A neural network works the same way, but with more operations and usually many inputs and outputs. A single neuron can be written as:

```text
z = wx + b
a = f(z)
```

Here `x` is an input, `w` is a weight, `b` is a bias, and `f` is an activation function. The output is `a = f(wx + b)`. With multiple inputs, the affine step becomes a weighted sum plus a bias; the same idea applies.

## Why add an activation function?

A sequence of affine transformations without nonlinear operations can be collapsed into one affine transformation. For example:

```text
first:  u = w1 * x + b1
second: v = w2 * u + b2

combined: v = (w2 * w1) * x + (w2 * b1 + b2)
```

This remains true for compatible matrices and vectors. Adding more affine layers alone does not make the overall input-output function nonlinear.

An activation function can change that. A common choice is ReLU, the rectified linear unit:

```text
ReLU(z) = max(0, z)
```

ReLU is linear on either side of zero, but it has a bend at zero and is not one affine function across its entire domain. Two hidden ReLU units and a linear output sum can even produce an absolute-value function:

```text
ReLU(x) + ReLU(-x) = |x|
```

![Affine transformations and a network with ReLU](/assets/pic/activation-affine-versus-relu.png)
_On the left, the first transformation is `2x + 1`; the second applies `0.5u - 1`, producing `x - 0.5`. On the right, two ReLU units form a non-affine function. The vertical scales differ._

Nonlinearity gives a network a richer family of functions to learn. It does not guarantee that training will find a useful function. Also, not all machine-learning models are neural networks or use activation functions: a decision tree works differently.

## Common activations

Different activations transform values and gradients differently:

- **ReLU** returns zero for negative inputs and the input itself for positive inputs. It is defined at zero, but its ordinary derivative is not.
- **Sigmoid** maps real-valued inputs to values between zero and one. For example, `sigmoid(0) = 0.5`. It can turn a binary-classification logit into a probability-like score, although a value in that range is not automatically well calibrated.
- **Tanh** maps real-valued inputs between minus one and one, with `tanh(0) = 0`.
- **GELU** is a smooth activation defined as `z * Phi(z)`, where `Phi` is the standard normal cumulative distribution function. The [GELU paper's abstract](https://arxiv.org/abs/1606.08415) describes this form.

![Activation functions and their derivatives](/assets/pic/activation-functions-values-and-derivatives.png)
_The right panel shows local derivatives, not a complete network gradient. ReLU has no ordinary derivative at zero; PyTorch uses zero there in its backward computation._

A model's output layer is a separate design choice. For example, when using PyTorch's [`BCEWithLogitsLoss`](https://docs.pytorch.org/docs/stable/generated/torch.nn.BCEWithLogitsLoss.html), pass raw logits to the loss rather than applying a separate sigmoid first: the loss already combines sigmoid and binary cross-entropy in a numerically stable operation.

## Where the chain rule enters

Suppose a single prediction is compared with a target `y` using squared error:

```text
z = wx + b
a = ReLU(z)
L = (a - y)^2
```

Together, these form:

```text
L = (ReLU(wx + b) - y)^2
```

Training asks how the loss changes with a weight. Away from the ReLU corner, the [chain rule](https://openstax.org/books/calculus-volume-1/pages/3-6-the-chain-rule) decomposes that change:

```text
dL/dw = (dL/da) * (da/dz) * (dz/dw)
```

Each factor is a local derivative:

- `dL/da` measures how the loss changes with the activation output.
- `da/dz` is the activation function's local derivative.
- `dz/dw` measures how the weighted input changes with the weight.

The chain rule combines them. The activation is not the chain rule; it is one operation whose derivative participates in the chain.

## A complete numerical example

Take one input and target:

```text
x = 3, w = 2, b = -1, y = 3
```

The forward pass is:

```text
z = wx + b = 2 * 3 - 1 = 5
a = ReLU(5) = 5
L = (5 - 3)^2 = 4
```

The backward pass starts at the loss and follows the dependencies in reverse:

```text
dL/da = 2 * (a - y) = 4
da/dz = 1                 # z > 0
dz/dw = x = 3

dL/dw = 4 * 1 * 3 = 12
```

![Forward values and backward gradients for one neuron](/assets/pic/activation-chain-forward-backward.png)
_The same single-example squared loss is used in both directions. The weight gradient is the product of the three local derivatives at the displayed forward values._

The positive gradient means that, locally, increasing `w` increases the loss. Backpropagation computes the gradient; an optimizer uses it to update parameters. The gradient itself is not a weight update.

## What if ReLU receives a negative value?

Keep `w = 2`, `b = -1`, and `y = 3`, but use `x = -3`:

```text
z = 2 * (-3) - 1 = -7
a = ReLU(-7) = 0
L = (0 - 3)^2 = 9
```

The loss is nonzero, but ReLU's local derivative is zero for negative `z`. In this example that makes `dL/dz` and `dL/dw` zero. This single path cannot adjust the weight through that example at the current values, even though its prediction is wrong. Other examples or paths may still contribute gradients. If a ReLU unit stays inactive for all relevant inputs over training, it may stop receiving useful gradients through those inputs; this is often called a dying ReLU.

At exactly zero, the ordinary derivative of ReLU is undefined because its left and right slopes differ. The composed loss can also be non-differentiable there. Automatic-differentiation systems need a convention for the backward computation. PyTorch uses `0` at that point, as the code below demonstrates; that implementation choice does not make the ordinary derivative exist. See the [PyTorch autograd notes](https://docs.pytorch.org/docs/stable/notes/autograd.html#gradients-for-non-differentiable-functions).

Sigmoid and tanh have a different issue: their local derivatives become small for inputs far into either saturated extreme. In a deep network, repeated multiplication by small local derivatives can contribute to vanishing gradients, although weights, connections, and the rest of the computation graph also matter.

## Beyond a single chain

A real network is generally a computation graph, not just one straight line. If a value feeds multiple operations, the contributions from those paths are **added** during backpropagation.

For example, let `a = wx` and `L = a^2 + 3a`. The two contributions to `dL/da` are `2a` and `3`, so:

```text
dL/dw = (2a + 3) * x
```

At `w = 1` and `x = 2`, `a = 2` and `dL/dw = (4 + 3) * 2 = 14`. The chain rule applies along each path; the contributions are then summed. For vector-valued layers, the same principle extends to partial derivatives and matrix operations.

## Check the calculations

The following program runs the positive, negative, and zero-input-to-ReLU cases, prints several activation values and local derivatives, and verifies the branching example with PyTorch's automatic differentiation. It uses double-precision tensors and one squared-error example at a time; it does not train a model or call an optimizer.

```python
import torch

print('PyTorch:', torch.__version__)

# One input, one weight, one bias, one squared-error loss.
for x_value in (3.0, -3.0, 0.5):
    x = torch.tensor(x_value, dtype=torch.float64)
    w = torch.tensor(2.0, dtype=torch.float64, requires_grad=True)
    b = torch.tensor(-1.0, dtype=torch.float64)
    target = torch.tensor(3.0, dtype=torch.float64)
    z = w * x + b
    a = torch.relu(z)
    loss = (a - target) ** 2
    z.retain_grad()
    a.retain_grad()
    loss.backward()
    print(f'x={x.item():.1f}: z={z.item():.1f}, a={a.item():.1f}, '
          f'loss={loss.item():.1f}, dL/da={a.grad.item():.1f}, '
          f'dL/dz={z.grad.item():.1f}, dL/dw={w.grad.item():.1f}')

# At zero, ReLU has no ordinary derivative. This is PyTorch's convention.
for name, fn in [('ReLU', torch.relu), ('sigmoid', torch.sigmoid), ('tanh', torch.tanh)]:
    z = torch.tensor([-2., 0., 2.], dtype=torch.float64, requires_grad=True)
    values = fn(z)
    values.sum().backward()
    rounded = lambda v: [round(float(n), 4) for n in v.detach()]
    print(f'{name}: values={rounded(values)}, local_derivatives={rounded(z.grad)}')

# A shared value contributes through two branches: gradients add.
w = torch.tensor(1.0, dtype=torch.float64, requires_grad=True)
x = torch.tensor(2.0, dtype=torch.float64)
a = w * x
loss = a**2 + 3*a
loss.backward()
print(f'branch example: a={a.item():.1f}, loss={loss.item():.1f}, dL/dw={w.grad.item():.1f}')
```

Output from the run:

```text
PyTorch: 2.15.0+cpu
x=3.0: z=5.0, a=5.0, loss=4.0, dL/da=4.0, dL/dz=4.0, dL/dw=12.0
x=-3.0: z=-7.0, a=0.0, loss=9.0, dL/da=-6.0, dL/dz=0.0, dL/dw=-0.0
x=0.5: z=0.0, a=0.0, loss=9.0, dL/da=-6.0, dL/dz=0.0, dL/dw=0.0
ReLU: values=[0.0, 0.0, 2.0], local_derivatives=[0.0, 0.0, 1.0]
sigmoid: values=[0.1192, 0.5, 0.8808], local_derivatives=[0.105, 0.25, 0.105]
tanh: values=[-0.964, 0.0, 0.964], local_derivatives=[0.0707, 1.0, 0.0707]
branch example: a=2.0, loss=10.0, dL/dw=14.0
```

A neural network is built by composing operations. Activations determine part of the function being composed and part of the local gradient used in its derivative. Backpropagation organizes those local derivatives across the graph; the optimizer then decides how to use the resulting parameter gradients.
