---
title: "Loss Functions, Explained (3/3): From Language Modeling to Post-Training"
date: 2027-04-25 05:55:01 +1200
categories: [Tech, AI/ML]
tags: [loss functions, language models, fine-tuning, preference optimization, reinforcement learning]
description: "Trace token cross-entropy, DPO, policy gradients, and PPO with small numerical examples."
---

A language model learns from text, but not every training stage gives it the same kind of signal. Pretraining can ask it to predict the next token in a document. Supervised fine-tuning can ask it to reproduce a desired answer. Preference optimization can compare two answers. Reinforcement learning can use rewards from generated behavior.

The stages can be combined in different ways; they are not a mandatory sequence. This article follows the losses behind them using small, invented numbers. The examples are arithmetic demonstrations, not measurements of trained models.

## Next-token prediction: cross-entropy

A causal language model assigns a probability to each possible next token given the preceding context. For a particular correct token, the cross-entropy contribution is:

```text
loss = -ln(probability of the correct token)
```

Suppose three eligible target tokens have probabilities `0.1`, `0.8`, and `0.25`. Their mean negative log-likelihood is `1.304008`. Each probability is conditional on the tokens before its target. The first target shown has an earlier context or start token; it is not being predicted without context.

In causal language-model pretraining, this calculation is commonly averaged over eligible next-token targets in training text. Padding and other excluded positions do not contribute. The exact tokenization, data, and reduction determine the result. In [PyTorch's CrossEntropyLoss](https://docs.pytorch.org/docs/stable/generated/torch.nn.CrossEntropyLoss.html), the model normally supplies logits rather than the probabilities used for this explanation.

## SFT: the same token loss, different targets

Supervised fine-tuning, or SFT, trains on examples of desired behavior, such as a prompt paired with a response. It commonly uses next-token cross-entropy too. The difference is the training data and, depending on the setup, **which token targets contribute**.

![Target positions included for pretraining and completion-only supervised fine-tuning](/assets/pic/loss-language-token-mask.png)
_One illustrative prompt target has prior context. The same probabilities are reused to show the effect of masking, not to compare trained models._

For completion-only SFT, exclude the prompt target from the loss and average the two response targets:

```text
completion-only mean = [-ln(0.8) - ln(0.25)] / 2
                     = 0.804719
```

The prompt is still available as context for generating the response. Masking a target means its own prediction loss is excluded; it does not mean the model cannot read that token.

Not all SFT uses completion-only masking. Some setups calculate loss across the whole sequence; others select assistant responses. The [TRL SFT documentation](https://huggingface.co/docs/trl/en/sft_trainer) describes these options and the one-token shift. A model's loss on two differently selected sets of tokens is not a fair comparison of model quality.

## DPO: learn from a preference pair

Suppose a prompt has two possible completions: a chosen response and a rejected response. Direct Preference Optimization, or DPO, is a method for training on such comparisons. The original [DPO paper](https://arxiv.org/abs/2305.18290) formulates a preference objective using the trainable policy and a reference model, without a separate reward-model training and reinforcement-learning loop during DPO fine-tuning.

For one pair, define the preference logit and loss as:

```text
z = beta * [ln(policy_chosen / reference_chosen)
            - ln(policy_rejected / reference_rejected)]

DPO loss = -ln(sigmoid(z))
```

Each probability is for the **entire specified completion**, conditional on the same prompt. `sigmoid(z) = 1 / (1 + exp(-z))`. The coefficient `beta` controls the scale in this objective; changing it changes the loss and training behavior.

![Chosen and rejected response probabilities under policy and reference models](/assets/pic/loss-dpo-preference.png)
_The two completions do not exhaust the possible answers. The displayed probabilities and preference label are illustrative._

With policy probabilities `0.6` and `0.2`, reference probabilities `0.3` and `0.3`, and `beta = 0.5`, the logit is `0.549306`, the sigmoid value is `0.633975`, and the loss is `0.455746`. The policy favors the chosen response relative to the rejected one more than the reference does. The sigmoid value is the preference model's output for this pair, not a verified probability that the answer is correct.

DPO uses relative preference information; SFT imitates selected target tokens. Neither guarantees that the preference label is correct or that all other outputs improve. Preference data can contain noise or conflicting judgments.

## Policy gradients: use a reward signal

In reinforcement learning, a *policy* gives probabilities of actions. For a language model, an action can be choosing a token; for another agent, it could be moving in a game. A reward scores some aspect of behavior. A return can aggregate rewards over time; an **advantage estimate** expresses how favorable an action was relative to a baseline in that context. Advantage is not simply another name for immediate reward.

One sampled policy-gradient contribution to a minimization loss is:

```text
policy loss = -ln(probability of sampled action) * advantage
```

If the sampled action has probability `0.25` and its fixed advantage estimate is `2`, this contribution is `2.772589`. During differentiation the sampled action and advantage estimate are treated as fixed. Minimizing this term encourages a higher probability for that positive-advantage action; a negative advantage reverses the direction. A batch or trajectory combines many contributions, often with additional details.

The scalar loss itself is not a reward or a direct measure of task performance. [OpenAI's policy-gradient notes](https://spinningup.openai.com/en/latest/spinningup/rl_intro3.html) explain the sample-based gradient and advantage baseline in more detail.

## PPO-Clip: limit one incentive in the objective

Proximal Policy Optimization, or PPO, is a family of reinforcement-learning methods. Its clipped variant compares the probability of a sampled action under the current policy with its probability under the **old policy that collected the data**:

```text
ratio = current action probability / old action probability
clipped_ratio = clip(ratio, 1 - epsilon, 1 + epsilon)
objective = min(ratio * advantage, clipped_ratio * advantage)
policy loss = -objective
```

For one sample with `epsilon = 0.2`, `ratio = 1.5`, and advantage `+2`, the unclipped term is `3.0`, the clipped term is `2.4`, and the objective is `2.4`. Its negative, `-2.4`, is the policy-loss contribution to minimize.

With a different sample whose ratio is `0.5` and advantage is `-2`, the unclipped term is `-1.0`, the clipped term is `-1.6`, and the objective is `-1.6`. The policy-loss contribution is `+1.6`.

![Clipped and unclipped PPO objectives for positive and negative advantage](/assets/pic/loss-ppo-clipping.png)
_The shaded interval is `[0.8, 1.2]`. Orange points mark the two examples. The dotted line marks ratio 1._

The `min` matters for both signs. Clipping removes the incentive for this sample's objective to improve further in one direction; it does **not** impose a hard bound on the actual policy ratio or guarantee a small overall update. The [PPO paper](https://arxiv.org/abs/1707.06347) presents this clipped surrogate objective and also describes value-function and entropy terms that may be combined with it. The two numbers above are single-sample policy terms, not complete PPO training losses.

PPO's old policy in the ratio is not the same role as DPO's reference model. Some language-model RL systems additionally use a separate reference policy or KL-related penalty, but that is not part of the clipped ratio shown here.

## Run the calculations

This standalone Python script uses only the standard library. The output is from an actual run. It calculates illustrative loss terms; it does not train a language model or an RL agent.

`loss_examples_3.py`:

```python
import math

# Correct-token probabilities; the prompt label is ignored in completion-only SFT.
p_prompt, p_first, p_second = 0.1, 0.8, 0.25
pretrain = sum(-math.log(p) for p in (p_prompt, p_first, p_second)) / 3
sft = sum(-math.log(p) for p in (p_first, p_second)) / 2
print(f"token CE: pretraining mean={pretrain:.6f}; "
      f"completion-only SFT mean={sft:.6f}")

# Full completion probabilities, conditioned on the same prompt.
policy_chosen, policy_rejected = 0.6, 0.2
ref_chosen, ref_rejected = 0.3, 0.3
beta = 0.5
score = beta * (math.log(policy_chosen / ref_chosen)
                - math.log(policy_rejected / ref_rejected))
preference_prob = 1 / (1 + math.exp(-score))
dpo_loss = -math.log(preference_prob)
print(f"DPO: preference logit={score:.6f}; "
      f"preference probability={preference_prob:.6f}; loss={dpo_loss:.6f}")

# Sampled action probability and a fixed advantage estimate.
action_prob, advantage = 0.25, 2.0
pg_loss = -math.log(action_prob) * advantage
print(f"policy gradient: p_action={action_prob:.2f}; "
      f"advantage={advantage:.1f}; loss={pg_loss:.6f}")

# PPO-Clip: two separate single-sample examples.
epsilon = 0.2
for ratio, advantage in [(1.5, 2.0), (0.5, -2.0)]:
    clipped = max(1 - epsilon, min(1 + epsilon, ratio))
    objective = min(ratio * advantage, clipped * advantage)
    print(f"PPO: ratio={ratio:.1f}; advantage={advantage:+.1f}; "
          f"clipped_ratio={clipped:.1f}; objective={objective:+.6f}; "
          f"policy_loss={-objective:+.6f}")
```

Output:

```text
token CE: pretraining mean=1.304008; completion-only SFT mean=0.804719
DPO: preference logit=0.549306; preference probability=0.633975; loss=0.455746
policy gradient: p_action=0.25; advantage=2.0; loss=2.772589
PPO: ratio=1.5; advantage=+2.0; clipped_ratio=1.2; objective=+2.400000; policy_loss=-2.400000
PPO: ratio=0.5; advantage=-2.0; clipped_ratio=0.8; objective=-1.600000; policy_loss=+1.600000
```

## What the signal is asking for

- **Pretraining:** make observed next tokens more probable in their contexts.
- **SFT:** make selected demonstration tokens more probable; masking determines which targets count.
- **DPO:** favor a chosen completion relative to a rejected completion, compared with a reference.
- **Policy gradient:** use estimated advantage to weight a sampled action's log-probability.
- **PPO-Clip:** optimize a clipped surrogate using actions collected by an old policy.

Cross-entropy, a DPO preference loss, and a PPO policy surrogate have different meanings and scales. A lower number in one cannot be compared directly with a number from another. DPO and PPO are training methods with specific objectives and implementation choices, not optimizers like Adam. In each case, backpropagation computes gradients and an optimizer applies parameter updates.
