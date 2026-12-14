---
title: "Optimizers, Explained (3/3): Choosing an Optimizer"
date: 2027-08-31 06:00:00 +1200
categories: [Tech, AI/ML]
tags: [optimizers, sgd, adamw, adafactor, lbfgs, machine learning]
description: "Compare optimizer choices, memory requirements, learning-rate schedules, and gradient clipping with reproducible examples."
---

An optimizer is more than a name in a training script. Its update rule determines how gradients and their history become parameter changes. Its state consumes memory. Its learning-rate settings, regularization, and training schedule influence the result.

This final article compares SGD with momentum, AdamW, Adafactor, and L-BFGS. The examples below show how the methods work; they do not establish which one trains a model best. Choosing an optimizer requires measurements on the actual task.

## Start with the problem, not a leaderboard

- **SGD with momentum:** a useful baseline when a simple update and relatively modest optimizer state are desirable. It uses a momentum buffer per parameter when momentum is enabled. Its learning-rate schedule still matters.
- **AdamW:** a practical starting point for many neural-network experiments when per-parameter adaptation and decoupled weight decay are wanted. Its first and second moments normally require two full-sized state tensors per parameter tensor.
- **Adafactor:** worth investigating when optimizer-state memory is a constraint, particularly for large matrices. Its factored second-moment representation saves state but approximates the full matrix. Settings and behavior differ across implementations.
- **L-BFGS:** a contrasting quasi-Newton method that uses recent parameter and gradient changes to approximate curvature information. It can be useful on smaller, smooth, reasonably deterministic objectives, but repeated loss evaluations, history storage, and noisy mini-batches can make it awkward for large stochastic training jobs.

These are starting points, not rules. A memory bottleneck may make Adafactor attractive; a proven training recipe may favor another choice. For example, the [GPT-3 paper](https://arxiv.org/abs/2005.14165) describes Adam, gradient-norm clipping, learning-rate warmup, and decay in its training setup. That is one documented recipe, not evidence that the same settings are optimal elsewhere.

## The same gradient, two different first steps

Consider `loss = (w - 3)^2` at `w = 1`. The gradient is `-4`. Start each method from this same parameter and use learning rate `0.1`:

- **SGD with momentum 0.9:** the initial momentum buffer contains the first gradient. The first update is `w = 1 - 0.1 * (-4) = 1.4`.
- **AdamW:** with `betas = (0.9, 0.99)`, `epsilon = 1e-8`, and `weight_decay = 0.1`, the bias-corrected first moment is `-4` and second moment is `16`. The adaptive term increases `w` by approximately `0.1`; decoupled decay decreases it by `0.1 * 0.1 * 1 = 0.01`. The result is approximately `1.09`.

The first step is not a performance comparison. Later gradients depend on the parameters each method reaches, and the best learning rate and decay can differ across methods. Momentum affects SGD's subsequent steps, not the size of its first step from an empty buffer in this example. AdamW's decoupled decay is not the same as adding an L2 gradient into Adam's moment estimates, as shown in [part 2](/posts/optimizers-2-adaptive-learning-rates/).

## Adafactor: approximate a large second moment

AdamW keeps a second-moment value for every parameter. For a matrix, [Adafactor](https://arxiv.org/abs/1804.04235) can instead keep one running value per row and one per column, then reconstruct an approximation. It still uses adaptive updates, but stores less second-moment state for large matrices.

Take a `2 x 2` matrix initially filled with ones and supply this gradient directly:

```text
G   = [[1, 2],   G squared = [[1,  4],
       [3, 4]]                [9, 16]]
```

In the first step of the PyTorch configuration used below, the row means of squared gradients are `[2.5, 12.5]`, and the column means are `[5, 10]`. Their reconstruction is:

```text
estimated_second_moment[i, j] = row_mean[i] * column_mean[j] / mean(row_mean)

mean(row_mean) = 7.5
estimated_second_moment = [[ 1.666667,  3.333333],
                           [ 8.333333, 16.666667]]
```

![Squared-gradient factors and reconstructed second moment](/assets/pic/optimizer-adafactor-factors.png)
_The reconstructed matrix is an approximation, not the original squared-gradient matrix. This illustration uses the first step of the specific configuration in the code._

The normalized update is `G / sqrt(estimated_second_moment)` here. Its root-mean-square value is approximately `0.979796`, below the configured update-clipping threshold `d = 1`, so that internal clipping does not change it. With initial parameter RMS `1`, relative step size `0.01`, and no weight decay, the resulting matrix is approximately:

```text
[[0.992254, 0.989046],
 [0.989608, 0.990202]]
```

The exact procedure depends on the implementation. In [PyTorch's Adafactor](https://docs.pytorch.org/docs/2.15/generated/torch.optim.Adafactor.html), `lr` caps the relative step size and also affects weight decay; it is not simply the fixed multiplier used by ordinary SGD. The documentation also describes differences from the original paper in the placement of epsilon. Here `beta2_decay = -0.8`, `eps = (1e-30, 1e-3)`, and `weight_decay = 0`; the tiny stability term has no visible effect on the displayed rounded values. The gradients are supplied, not produced by model training.

## Count the state, not just the parameters

For one `4,096 x 4,096` matrix:

- A full matrix has `16,777,216` elements.
- AdamW's first and second moments together hold `33,554,432` elements.
- One full second moment has `16,777,216` elements.
- Adafactor's row and column factors hold `4,096 + 4,096 = 8,192` elements for its factored second moment.

![Optimizer moment element counts for a large matrix](/assets/pic/optimizer-state-size-comparison.png)
_The horizontal axis is logarithmic. The chart counts the named state components, not total training memory._

At four bytes per state element, AdamW's two moments for that matrix occupy `128 MiB`; the two factored arrays occupy `32 KiB`. This compares particular state components, not complete optimizers or total device memory. Parameters, gradients, activations, temporary buffers, other tensors, optional optimizer state, precision, and implementation details also matter. Vectors are not large matrices and need their own handling; some Adafactor variants can also use first-moment state.

For the tiny `2 x 2` illustration, the two row and two column values use four elements: no saving over a four-element full second moment. The advantage emerges with larger matrix dimensions.

## L-BFGS: remember changes, not just averages

L-BFGS uses a limited history of parameter differences and gradient differences to build an implicit approximation to inverse curvature. It does not construct a full Hessian. This is different from momentum's average direction and AdamW's per-parameter moment estimates.

For the smooth scalar objective `loss = 0.5 * (w - 3)^2`, initialize `w = 1`. The code uses PyTorch L-BFGS with `lr = 1`, `max_iter = 1`, `history_size = 5`, and no line search. Two separate calls produce:

```text
step 1: w = 2, loss = 0.5
step 2: w = 3, loss = 0
```

At the second call, the change in parameter is `1` and the change in gradient is also `1`, which supplies curvature information for this one-dimensional quadratic. This particularly simple result does not imply two-step convergence on general objectives.

PyTorch's [L-BFGS documentation](https://docs.pytorch.org/docs/2.15/generated/torch.optim.LBFGS.html) notes the memory cost of its history. Its `step` takes a **closure** that clears gradients, recomputes the loss, runs backpropagation, and returns the loss. Depending on settings, an optimizer step may call that closure multiple times. A closure should evaluate the same deterministic objective when the method requires repeated evaluations; advancing a data loader or changing random state inside it can change what is being optimized between evaluations.

## Learning rate, warmup, and clipping are separate controls

The optimizer chooses how to turn gradient information into an update. A learning-rate schedule changes a rate over training; warmup is an initial increase. Gradient clipping modifies gradients before the optimizer uses them. None is itself an optimizer.

For a simple linear schedule with a peak of `0.1`, rise over four steps and then fall over four:

```text
step:  0      1      2      3      4      5      6      7      8
rate:  0    .025    .05   .075     .1   .075    .05   .025      0
```

This is an illustrative schedule, not a recommended set of hyperparameters. Warmup can help avoid an aggressive initial rate in some settings; it is not mandatory or a guarantee of stable training. Learning-rate decay is likewise a design choice, not a universal law. The [large-batch ImageNet study](https://arxiv.org/abs/1706.02677) documents warmup in one specific training setting.

For global norm clipping, suppose the combined gradient vector is `(3, 4)`. Its norm is `5`. With a maximum norm of `2`, both components are scaled by approximately `2 / 5`, giving `(1.2, 1.6)`. If the norm is already below the threshold, clipping does not enlarge it. The example uses PyTorch's [`clip_grad_norm_`](https://docs.pytorch.org/docs/stable/generated/torch.nn.utils.clip_grad_norm_.html), which adds a small numerical safeguard, so the printed result is rounded.

![A learning-rate schedule and global gradient clipping](/assets/pic/optimizer-schedule-clipping.png)
_The schedule changes the rate over time; clipping scales the gradient vector when its norm exceeds the threshold._

Clipping the gradient does not necessarily bound the final parameter update by `learning_rate * threshold`: momentum, adaptive scaling, weight decay, and other optimizer details also affect the update. Adafactor's internal **update** clipping in the previous example is a different operation from clipping the raw gradient before `step()`.

## A comparison that can answer a question

A useful optimizer experiment starts with a fixed model, dataset split, evaluation metric, and training objective. Then:

1. Specify the resource budget: training steps or tokens, wall-clock time, memory, or a combination. Different budgets answer different questions.
2. Tune a reasonable learning rate and relevant settings for each candidate. Forcing identical hyperparameters can favor one method for the wrong reason. Report the tuning budget as well as the final settings.
3. Record the schedule, batch size, clipping, regularization, precision, and implementation. When changing more than the optimizer, make those differences explicit.
4. Compare validation quality and training behavior, not just training loss. Include time and peak memory if those are decision criteria.
5. Repeat with multiple independent seeds where resources permit; report the individual results or spread. One training run is not a reliability estimate.

The question may be "best validation score within a fixed compute budget" or "lowest memory that reaches a target quality." Those are different tests and may select different methods.

## Run the examples

The following script uses the actual PyTorch implementations on CPU. It runs the scalar objective, one externally supplied Adafactor gradient, the deterministic L-BFGS objective, a toy schedule, norm clipping, and state-element arithmetic. It does not train a neural network.

```python
import torch

print(f"PyTorch {torch.__version__}; float64; CPU")

# One shared objective and initialization, two first-step update rules.
for name in ("SGD", "AdamW"):
    w = torch.nn.Parameter(torch.tensor(1.0, dtype=torch.float64))
    if name == "SGD":
        opt = torch.optim.SGD([w], lr=0.1, momentum=0.9, weight_decay=0)
    else:
        opt = torch.optim.AdamW([w], lr=0.1, betas=(0.9, 0.99),
                                eps=1e-8, weight_decay=0.1)
    opt.zero_grad()
    ((w - 3)**2).backward()
    grad = w.grad.item()
    opt.step()
    print(f"{name}: w0=1.000000 grad={grad:+.6f} w1={w.item():.6f}")

# Factored update on a 2x2 matrix with an explicitly supplied gradient.
w = torch.nn.Parameter(torch.ones((2, 2), dtype=torch.float64))
opt = torch.optim.Adafactor([w], lr=0.01, beta2_decay=-0.8,
                            eps=(1e-30, 1e-3), d=1.0, weight_decay=0)
w.grad = torch.tensor([[1., 2.], [3., 4.]], dtype=torch.float64)
opt.step()
state = opt.state[w]
row = [round(x, 6) for x in state['row_var'].flatten().tolist()]
col = [round(x, 6) for x in state['col_var'].flatten().tolist()]
print(f"Adafactor: row={row} column={col}")
print("Adafactor w1=" + str([[round(x, 6) for x in line]
                             for line in w.detach().tolist()]))

# A deterministic quadratic and two separate L-BFGS calls.
x = torch.nn.Parameter(torch.tensor(1.0, dtype=torch.float64))
opt = torch.optim.LBFGS([x], lr=1.0, max_iter=1, history_size=5,
                        line_search_fn=None)
def closure():
    opt.zero_grad()
    loss = 0.5*(x - 3)**2
    loss.backward()
    return loss
for step in (1, 2):
    opt.step(closure)
    print(f"L-BFGS: step={step} w={x.item():.6f} "
          f"loss={0.5*(x.item()-3)**2:.6f}")

# A warmup-then-decay schedule and global norm clipping.
schedule = [0.1 * (step/4 if step <= 4 else (8-step)/4)
            for step in range(9)]
print("schedule=" + str([round(x, 3) for x in schedule]))
p = torch.nn.Parameter(torch.zeros(2, dtype=torch.float64))
p.grad = torch.tensor([3.0, 4.0], dtype=torch.float64)
norm = torch.nn.utils.clip_grad_norm_([p], max_norm=2.0)
print(f"clipping: old_norm={norm.item():.6f}; "
      f"gradient={[round(x, 6) for x in p.grad.tolist()]}")

# Optimizer-state element counts for one matrix, not total memory.
rows = cols = 4096
print(f"matrix {rows}x{cols}: full_second_moment={rows*cols}; "
      f"factored_second_moment={rows+cols}; "
      f"adam_two_moments={2*rows*cols}")
```

Output from PyTorch `2.15.0+cpu`:

```text
PyTorch 2.15.0+cpu; float64; CPU
SGD: w0=1.000000 grad=-4.000000 w1=1.400000
AdamW: w0=1.000000 grad=-4.000000 w1=1.090000
Adafactor: row=[2.5, 12.5] column=[5.0, 10.0]
Adafactor w1=[[0.992254, 0.989046], [0.989608, 0.990202]]
L-BFGS: step=1 w=2.000000 loss=0.500000
L-BFGS: step=2 w=3.000000 loss=0.000000
schedule=[0.0, 0.025, 0.05, 0.075, 0.1, 0.075, 0.05, 0.025, 0.0]
clipping: old_norm=5.000000; gradient=[1.2, 1.6]
matrix 4096x4096: full_second_moment=16777216; factored_second_moment=8192; adam_two_moments=33554432
```

## Choosing means testing

SGD with momentum, AdamW, Adafactor, and L-BFGS solve related but different practical problems. Their update rules explain what information they retain; they do not determine the winner on a new model and dataset.

Start with a defensible baseline, identify the limiting resource, tune each candidate fairly, and measure the outcome that actually matters. An optimizer is one part of a training system, not a substitute for testing the system.
