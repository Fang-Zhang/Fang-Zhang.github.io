---
title: "How Deep Learning Works: From Prediction to Updated Weights"
date: 2027-08-22 06:00:00 +1200
categories: [Tech, AI/ML]
tags: [deep learning, neural networks, backpropagation, machine learning, AI]
description: "Follow a neural network through prediction, loss, backpropagation and weight updates, then see how the same loop applies to language models."
---

A neural network starts with numbers, produces a prediction, and gets a measure of how far that prediction is from a training target. It then uses that feedback to adjust the numbers inside the network. Repeat this process across many examples, and the network can learn to make useful predictions on data it has not seen before.

This is the basic training loop behind many deep learning systems. The diagram below follows one example through two layers. Real networks can have many more layers, different kinds of operations and millions or billions of parameters, but the same distinction remains: **the forward pass makes a prediction; the backward pass helps determine how to change the parameters.**

![A neural network training loop, from input and prediction to gradients and weight updates](/assets/pic/deep-learning-training-loop.png)
_An illustrative training loop. The backward pass uses the loss and information from the forward computation to calculate gradients; the optimizer uses those gradients to update the weights for a later step._

## The forward pass: turning input into a prediction

In the diagram, `X` is an input and `Y` is a target. For an image classifier, `X` could be an image and `Y` could indicate whether it contains a cat. For a numerical prediction task, `X` could contain measurements and `Y` could be a number the model is trying to predict.

The network applies a sequence of transformations to the input. Each layer takes information from the preceding layer and produces a new representation. The transformations depend on **parameters**: numerical values that training can change. These include weights and often biases; the diagram highlights weights for simplicity.

A simple layer can combine its inputs using weights, add a bias and apply a nonlinear activation. Nonlinearity matters: stacking only linear transformations would still produce a linear transformation. Nonlinear operations allow a network to represent more complex relationships.

The output of the last layer is a prediction, sometimes written as `Y'` or `ŷ`. At the start of training, the parameters are usually initialized rather than already fitted to the task, so the prediction may be poor. The forward pass itself does not correct it; it only computes the result using the current parameters.

## The loss: measuring the prediction against a target

A **loss function** turns the prediction and the training target into a numerical score. The training process aims to reduce this score, though an individual update does not guarantee that the loss will fall.

The right loss depends on the task. For numerical predictions, a squared-error loss penalizes differences between predicted and target values. For classification, cross-entropy can penalize a model for assigning a low probability to the correct class. The [PyTorch optimization tutorial](https://docs.pytorch.org/tutorials/beginner/basics/optimization_tutorial.html) shows how a loss function fits into a training loop.

The loss is feedback about the objective chosen for training. It is not a complete measure of usefulness. A model can reduce training loss while performing poorly on new examples, or optimize a target that does not fully capture what an application needs.

## Backpropagation: finding each parameter's influence

The diagram has an arrow from loss toward an optimizer. One important step sits between them: **backpropagation**.

A single loss value says how the current prediction scored. It does not, by itself, specify how to change every weight. Backpropagation uses the chain rule from calculus, together with the operations and relevant intermediate values from the forward pass, to calculate the gradient of the loss with respect to the parameters.

A gradient describes how the loss would change locally if a parameter changed slightly. Its sign indicates the local direction of change; its magnitude indicates the local sensitivity. For example, a positive gradient for a weight means that, locally, increasing that weight would increase the loss, all else being equal. A simple gradient-descent update moves the weight in the opposite direction.

The calculation travels backward through the network: the effect of a later layer is used to calculate the effect of an earlier layer. Backpropagation computes gradients; it does not itself decide the full update rule or change the weights. [PyTorch's autograd guide](https://docs.pytorch.org/tutorials/beginner/basics/autogradqs_tutorial.html) illustrates this separation in code.

## The optimizer: using gradients to change weights

An **optimizer** applies an update rule to the parameters. The simplest rule, gradient descent, subtracts the gradient multiplied by a learning rate:

```text
new weight = current weight - learning rate × gradient
```

The learning rate controls the size of the step. A step that is too large can overshoot or make training unstable; one that is too small can make progress slow. Other optimizers use additional information, such as a history of past gradients, when choosing updates.

Once the weights change, the next forward pass uses the updated values. Training usually processes examples in **batches**: a batch produces a loss and gradients, and the optimizer updates the parameters. An epoch is one pass through the training dataset. The loop can run for many batches and epochs, depending on the task.

## One update, with actual numbers

The following is a deliberately small arithmetic example, not a trained model or a performance experiment. It uses one input, two scalar weights and a target of `1`:

```text
input x = 1        target y = 1
weight w1 = 2      weight w2 = 1.5
learning rate = 0.1

hidden value = ReLU(w1 × x)
prediction   = w2 × hidden value
loss         = 0.5 × (prediction - y)²
```

`ReLU` returns its input when it is positive and zero otherwise. The initial input to ReLU is positive, so the hidden value is `2`. The prediction is `1.5 × 2 = 3`, and the loss is `0.5 × (3 - 1)² = 2`.

Backpropagation applies the chain rule to the same forward computation. At these parameter values, the gradients are:

```text
gradient for w1 = (prediction - y) × w2 × x = 3
gradient for w2 = (prediction - y) × hidden value = 4
```

Both gradients are calculated using the original weights. Applying the learning rate to both gives:

```text
new w1 = 2   - 0.1 × 3 = 1.7
new w2 = 1.5 - 0.1 × 4 = 1.1
```

With those new weights, the same input produces a prediction of `1.87` and a loss of `0.37845`. The loss fell for this example and this update. That does not establish that the model will generalize, or that every update in a real training run will improve every example.

## Training is not the same as using the model

During **training**, the system calculates a loss, computes gradients and updates parameters. During ordinary **inference**, the trained network takes an input and produces an output using its existing parameters; it does not normally calculate a training loss or update those parameters.

A useful evaluation needs data beyond the examples used to adjust the weights:

- **Training data** supplies the examples used for parameter updates.
- **Validation data** helps compare choices and monitor performance during development, without being used for those training updates.
- **Test data** provides a separate assessment after the relevant choices have been made.

A low training loss does not guarantee a good result on new data. A network may fit details of the training set that do not carry over, a problem known as [overfitting](https://developers.google.com/machine-learning/crash-course/overfitting/overfitting). Even a good test result applies to the test data and measurement chosen; it is not proof that the model will work equally well in every setting.

## The same loop in a language model

The target in the diagram does not always have to be a label supplied by a person. In self-supervised language-model pretraining, the training text itself can provide the target: given earlier tokens, the model learns to predict the next token. A token is a unit of text, which may be a word, part of a word or another symbol.

Consider the sequence:

```text
The cat sat on the mat.
```

One training example might use the preceding tokens as context and the next token as the target. The model predicts a probability distribution over possible next tokens, a loss scores that distribution against the actual next token, and backpropagation and an optimizer update the parameters. The exact token boundaries depend on the tokenizer.

A modern language model has a far more elaborate architecture than the two-layer diagram. Transformer models use attention among their components, as described in the original [Transformer paper](https://arxiv.org/abs/1706.03762). The large-scale language model described in the [GPT-3 paper](https://arxiv.org/abs/2005.14165) is an autoregressive example. Their complexity changes the computation, but not the basic separation between making predictions, calculating a training loss and updating parameters.

Pretraining is not the only stage used to develop an assistant. Additional training, evaluation and application-level controls can shape its behavior. During a normal conversation, generating a response uses the trained parameters; it does not automatically rewrite them after each message.

## What the loop explains—and what it does not

The training loop explains how feedback can change a network: predictions are evaluated against an objective, gradients assign local responsibility to parameters, and an optimizer applies updates. Repeated over data, those updates can produce representations and behavior that generalize beyond individual training examples.

It does not, on its own, guarantee truth, fairness or reliability. Those depend on the data, objective, model, evaluation and the system in which the model is used. A neural network learns to optimize the signal it receives; whether that signal produces the behavior needed in the world is a separate question.
