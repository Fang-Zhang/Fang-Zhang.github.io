---
title: "Gradient Descent: The Mathematics Behind Learning"
date: 2027-08-23 06:00:00 +1200
categories: [Tech, AI/ML]
tags: [gradient descent, deep learning, optimization, neural networks, mathematics]
description: "Understand gradients, learning rates, stochastic updates and their role in neural network training through equations and animated examples."
---

A neural network can contain millions or billions of adjustable parameters. To train it, those parameters need to change in ways that make its predictions better according to a chosen loss function. But how can a training system decide what to change when there are so many numbers?

Gradient descent answers a local version of that question: calculate how the loss responds to small changes in the parameters, then take a step in the opposite direction. Repeating the process can move the parameters toward lower loss.

The word *local* matters. The gradient describes the landscape near the current parameters, not the location of the best possible solution. A step can overshoot, and a lower training loss does not guarantee a better result on unseen data.

The four animations in this article are calculated examples, not measurements from a trained neural network. They isolate one idea at a time.

## Start with one parameter

Suppose a model has just one parameter, `w`, and its loss is:

```text
L(w) = (w - 2)²
```

The smallest possible loss is zero, at `w = 2`. The derivative tells us how the loss changes as `w` changes:

```text
dL/dw = 2(w - 2)
```

If `w` is greater than `2`, the derivative is positive: increasing `w` locally increases the loss, so a small move left reduces it. If `w` is less than `2`, the derivative is negative: a small move right reduces the loss. At `w = 2`, the derivative is zero.

Gradient descent uses this derivative in an update rule:

```text
new w = current w - learning rate × derivative
```

The learning rate is a positive number that scales the step. Starting from `w = 5` with a learning rate of `0.2`:

```text
Step 0: w = 5.00  |  gradient = 6.00  |  loss = 9.0000
Step 1: w = 3.80  |  gradient = 3.60  |  loss = 3.2400
Step 2: w = 3.08  |  gradient = 2.16  |  loss = 1.1664
```

For the first update, `5 - 0.2 × 6 = 3.8`. The second update recomputes the gradient at `3.8`; it does not reuse the original gradient.

![Animation of gradient descent moving down a one-parameter loss curve](/assets/pic/gradient-descent-1d.gif)
_An illustrative quadratic, calculated from the equations above. The orange dashed line is the local tangent; the green arrow connects the current and next points on the loss curve. The markers crowd together near the minimum because the steps shrink._

## From a derivative to a gradient

A real model has many parameters. Collect them into a vector `θ`:

```text
θ = (θ₁, θ₂, ..., θₙ)
```

The **gradient** is the vector of partial derivatives of the loss with respect to those parameters:

```text
∇L(θ) = (∂L/∂θ₁, ∂L/∂θ₂, ..., ∂L/∂θₙ)
```

Each component describes how the loss changes locally when that parameter changes, with the others held fixed. Plain gradient descent applies the same idea to the whole vector:

```text
θ(next) = θ(current) - η ∇L(θ(current))
```

Here `η` is the learning rate. All components of the gradient are evaluated at the current parameter values before this update is applied.

Why subtract the gradient? For a differentiable loss and a sufficiently small parameter change `Δθ`, the first-order approximation is:

```text
L(θ + Δθ) ≈ L(θ) + ∇L(θ) · Δθ
```

The dot is a dot product. If the change is `Δθ = -η ∇L(θ)`, then:

```text
L(θ + Δθ) - L(θ) ≈ -η ||∇L(θ)||²
```

The squared norm is nonnegative, so the approximation predicts a decrease when the gradient is nonzero and `η` is positive. Among directions of equal Euclidean length, the negative gradient gives the greatest *local first-order* decrease. This is the steepest-descent interpretation described in the [Deep Learning book's numerical computation chapter](https://www.deeplearningbook.org/contents/numerical.html).

This is not a promise that an arbitrary finite step will lower the actual loss. The approximation becomes less reliable farther from the current point. If the gradient is zero, it also says nothing about whether that point is a minimum.

## The learning rate is a mathematical choice

For the quadratic above, the update can be rearranged to show exactly how the distance from the minimum changes:

```text
w(next) - 2 = (1 - 2η) × (w(current) - 2)
```

For a starting point away from the minimum, this particular function converges to `w = 2` when `0 < η < 1`. At `η = 1`, the position oscillates between two equally distant points. Above `1`, the oscillations grow. These bounds belong to this function, not to neural networks in general.

![Animation comparing three learning rates on the same quadratic loss](/assets/pic/gradient-descent-learning-rate.gif)
_The same quadratic and starting point are used for all three lines. The vertical loss axis is logarithmic: equal vertical distances represent multiplicative changes. In this example, `0.1` converges gradually, `0.6` converges faster while crossing the minimum, and `1.1` diverges._

A learning rate is not merely a speed setting. It affects whether the local approximation remains useful. In deep learning, the useful rate depends on the model, the scale of its parameters and gradients, the batch, and the optimizer. Training often changes the rate over time with a schedule; a rate that works for one setup is not automatically suitable for another.

## Two parameters reveal the shape of the problem

Now consider a loss with two parameters:

```text
L(x, y) = 0.5(x² + 8y²)
∇L      = (x, 8y)
```

Each ellipse in the animation below connects points with the same loss. The loss is more curved in the `y` direction than in the `x` direction: its second derivative is `8` in one direction and `1` in the other.

![Animation of gradient descent zigzagging through a two-parameter loss landscape](/assets/pic/gradient-descent-contours.gif)
_This is a calculated two-parameter quadratic, not a plot of a real neural network's entire loss landscape. Starting at `(3, 1.5)` with learning rate `0.2`, the updates alternate across the valley while approaching its minimum._

At the starting point, the gradient is `(3, 12)`. One update gives:

```text
x(next) = 3   - 0.2 × 3  =  2.4
y(next) = 1.5 - 0.2 × 12 = -0.9
```

The corresponding loss falls from `13.5` to `6.12`. The `y` value crosses the valley floor because that direction is steeper. For this function and rate, each update multiplies `x` by `0.8` and `y` by `-0.6`, producing the shrinking zigzag.

This illustrates **curvature**: a step size that is safe in one direction can be too large in another. Real neural-network objectives have far more dimensions and are generally nonconvex. They can contain flat regions, saddle points and uneven curvature, so a simple bowl is a teaching model rather than a map of the full terrain.

## Full-batch and stochastic gradients

For a dataset of `N` examples, a common training objective is the average of the per-example losses:

```text
L(θ) = (1/N) × Σ lossᵢ(θ)
```

**Full-batch gradient descent** calculates the gradient using every example before each update. That gives the exact gradient of this finite-dataset average, but processing the entire dataset for every step can be expensive.

**Stochastic gradient descent**, in its single-example form, uses one example to estimate the full gradient. **Mini-batch SGD** averages gradients over a subset of examples. When examples are sampled independently and uniformly from the dataset, with replacement, the expected mini-batch gradient at fixed parameters equals the full-dataset gradient. Individual estimates can still differ substantially from it.

The [large-scale optimization review by Bottou, Curtis and Nocedal](https://arxiv.org/abs/1606.04838) discusses why stochastic and mini-batch methods are useful for large machine-learning problems. The number of examples processed, memory use, parallel hardware and sampling method all matter when comparing approaches; one update is not necessarily equal computational work.

The next animation uses a concrete toy dataset. The model predicts one scalar `w` for every example, and the five targets are `-4`, `-2`, `0`, `2` and `4`. For each target `y`, the individual loss is `0.5 × (w - y)²`. The mean target is zero, so the full-dataset optimum is `w = 0`.

![Animation comparing full-batch and single-sample stochastic gradient descent](/assets/pic/gradient-descent-sgd.gif)
_Both paths start at `w = 3` and use learning rate `0.2`. The orange path samples one target per update using a fixed random sequence; the blue path uses all five targets. The vertical axis is the parameter, not the loss. This example illustrates noise, not a general performance ranking._

The first sampled target is `4`, so the single-example gradient at `w = 3` is `3 - 4 = -1`. That update moves `w` to `3.2`—away from the full-dataset optimum, even though it improves the loss for that sampled example. Later samples pull in other directions.

This is why a mini-batch step can increase the overall training loss even when its gradient is a useful estimate on average. Larger batches can reduce sampling variation under standard sampling assumptions, but they also change the cost and number of updates; they are not automatically better for every task.

## Where the gradients come from in a neural network

Gradient descent is the update rule, not the whole training process. In a neural network, the gradient has to be computed through a chain of operations:

1. **Forward pass:** use the current weights to turn inputs into predictions.
2. **Loss:** score those predictions against training targets.
3. **Backward pass:** apply the chain rule through the computation to calculate gradients with respect to the parameters.
4. **Optimizer step:** use those gradients to update the parameters.

The chain rule connects a parameter in an early layer to the final loss through the operations between them. Libraries such as [PyTorch](https://docs.pytorch.org/tutorials/beginner/basics/autogradqs_tutorial.html) record the relevant computation and use automatic differentiation to calculate these gradients. Backpropagation calculates the gradients; the optimizer applies an update rule.

In deep networks, gradients can become very small or very large as they propagate through many operations. Initialization, architecture, normalization and gradient clipping are among the techniques used to make training more manageable. Clipping limits an update's input gradient according to a chosen rule; it does not fix every cause of unstable training.

For a language model, the loss in pretraining commonly scores predictions of tokens against targets derived from text. Gradient-based updates then change the model's parameters to reduce that training objective. During ordinary inference, the model uses its trained parameters to generate predictions; it does not normally run this update loop for each user message.

## Beyond the plain update

The formula `θ - η∇L` is the foundation, but common optimizers modify how the gradient is used.

**Momentum** combines the current gradient with a running contribution from earlier gradients. One common form is:

```text
v(next) = β × v(current) + gradient
θ(next) = θ(current) - η × v(next)
```

The coefficient `β` controls how much of the previous contribution remains. Momentum can smooth some oscillations and build movement in a consistent direction, but it can also overshoot. Implementations and initialization conventions differ; [PyTorch's SGD documentation](https://docs.pytorch.org/docs/stable/generated/torch.optim.SGD.html) specifies its version.

**Adam** maintains separate moving averages of the gradient and its square, then uses bias-corrected estimates to scale updates per parameter. The original [Adam paper](https://arxiv.org/abs/1412.6980) describes the method; the [PyTorch Adam documentation](https://docs.pytorch.org/docs/stable/generated/torch.optim.Adam.html) shows an implementation. Adam still has a learning rate and other choices to tune. Its updates are not guaranteed to decrease the loss on every step, and Adam and plain SGD do not always follow the same direction.

These methods use gradient information, but they are not interchangeable. The optimizer, batch size, learning-rate schedule and model architecture together determine the training trajectory.

## What the gradient can and cannot tell us

A gradient is a local mathematical signal. It identifies how the current loss changes near the current parameters; it does not say whether the objective captures the real-world task, whether the data is representative, or whether the resulting model will generalize.

A zero gradient is not proof of a global minimum. In a nonconvex landscape, it can also occur at a local minimum, a maximum or a saddle point. Some neural-network operations are not differentiable at every point; automatic-differentiation systems use defined conventions for those cases rather than making the entire training problem differentiable.

The practical role of gradient descent is therefore precise but limited: **it turns a loss function into a sequence of parameter updates**. Backpropagation makes the gradients available throughout a deep network, and optimizers turn those gradients into steps. Whether the resulting model is useful depends on the objective, data, evaluation and deployment—not on the update rule alone.
