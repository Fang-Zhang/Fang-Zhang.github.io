---
title: 'Deep Learning Projects (13/13): Training a Deep Reinforcement Learning Agent'
date: 2027-05-17 05:55:02 +1200
categories: [AI]
tags: [Deep Learning, Reinforcement Learning, Machine Learning Projects]
---

*This article uses an original, synthetic grid simulator and locally saved experiment artifacts. It is not a benchmark result or a comparison with a person playing a game.*

Can a neural network learn to move toward a goal from trial and error? Here we build a small Deep Q-Network (DQN) in NumPy, train it in a 5 × 5 grid, and inspect its saved evaluation alongside a random-action baseline. The environment is intentionally simple: it makes the moving parts visible, but it does not stand in for the difficulty of a commercial game.

![Program-rendered synthetic replay of the random policy and three DQN policies on one shared grid episode.]({{ '/assets/part13-deep-rl/replay.gif' | relative_url }})

*One synthetic simulation replay—not a recording of live gameplay or a person, and not live inference. The renderer re-simulates saved actions for the fixed episode seed 50000, checks the resulting positions and other transition fields against the saved records, and draws four policies sharing the initial state. A circle is the agent; the gold square is its goal. The renderer holds each agent at its last position after its episode ends. The example was fixed by the renderer; it is not claimed to be representative or independently preregistered. [First frame]({{ '/assets/part13-deep-rl/replay-start.png' | relative_url }}) · [Last frame]({{ '/assets/part13-deep-rl/replay-finish.png' | relative_url }}).*

## The task: find the gold square

At the beginning of each episode, a seeded generator samples the agent's position and a distinct goal cell. The observation contains six `float32` values: agent x and y, goal x and y, and the x and y differences from agent to goal, each divided by four. Actions `0`, `1`, `2`, and `3` mean up, right, down, and left. At a wall, movement is clipped, so an action may leave the agent in place.

Reaching the goal ends the episode with a reward of +1. Every other action gives −0.02. If the goal has not been reached by action 20, the episode is truncated; reaching it on action 20 is a termination, not a truncation. An episode's reported return is the *undiscounted* sum of its rewards. Penalizing each non-goal move gives the agent a reason to take shorter routes, but it does not guarantee that the learned route is shortest.

This is generated data, not a split of a collected game dataset. The training and evaluation *episode seeds* do not overlap. Because there are only finitely many starting positions and goals, the same state and goal can nevertheless occur in both. Held-out seeds therefore do not mean held-out states, environments, or games.

## What the network learns

The Q-network maps the six-value observation to four action values. Our network has two 32-unit ReLU hidden layers: **6 → 32 → 32 → 4**. At a state, a greedy agent chooses the index of the largest output. If values tie, NumPy's `argmax` chooses the first index. A higher Q-value is the network's estimate of greater discounted future reward, not a probability of success.

During training, epsilon-greedy exploration sometimes chooses a random action instead. Epsilon decreases linearly from 1 to 0.05 over the first 80% of the episodes, and stays at 0.05 thereafter. Evaluation is greedy, without this exploration.

The implementation is in the project file [`rl.py`]({{ '/assets/part13-deep-rl/rl.py' | relative_url }}). The core training loop, abbreviated here but retaining the actual operations, looks like this:

```python
a = int(rng.integers(4)) if rng.random() < eps else int(
    np.argmax(online.forward(obs[None, :])[0])
)
nxt, r, term, trunc = env.step(a)
memory.add(obs, a, r, nxt, term, trunc)

# Once replay is sufficiently populated, at the configured interval:
s, act, rew, ns, t, tc = memory.sample(rng, 32)
y = targets(rew, t, target.forward(ns))
losses.append(online.update(s, act, y))
```

This is an explanatory excerpt, not a complete standalone program: the source supplies the loop, conditions, and variables. Replay stores copies of the observations and keeps termination and truncation separate. Its circular buffer holds up to 5,000 transitions. Once it contains at least 256, training samples 32 distinct stored transitions every four environment steps. The separate target network is copied from the online network every 200 environment steps; it is not optimized by backpropagation.

### The target and the time limit

For each sampled transition, the target is:

```text
target = reward + 0.95 × (1 − terminated) × max Q_target(next_observation, action)
```

A true goal termination sets the continuation term to zero. A time-limit truncation does **not**: the target bootstraps from the next observation. This models the limit as an external cutoff of an underlying continuing task. Remaining time is not included in the observation, so this is not an exact finite-horizon value-function formulation. The distinction matters: treating every timeout as a terminal state would train against a different target.

The online network compares its value for the *chosen* action with that target using mean Huber loss. The NumPy implementation calculates gradients by hand and applies Adam with learning rate 0.001. Huber loss is quadratic for errors of magnitude at most one and linear beyond that, limiting the influence of large errors relative to a squared loss. The target-network output is used as a fixed target for the update, not differentiated through.

The `train-*.json` histories record episode success and the mean of online-update Huber losses made during each episode; a loss can be `null` when no updates happened. These losses come from changing replay samples and a changing policy. They are **not** fixed-dataset, epoch-end losses and should not be read as a direct evaluation score.

## How the saved experiment was evaluated

The saved configuration specifies three training seeds, 11, 22, and 33, with 1,600 episodes per seed. Training episode seeds follow `1000000 + training_seed * 100000 + episode_index`, where the index runs from 0 to 1599. The implementation saves the final online checkpoint and specifies no validation-based checkpoint selection. The files and code alone do not establish training chronology or rule out earlier experimentation or other selection outside what is recorded.

Each saved DQN and the random-action baseline was evaluated on the same 100 episode seeds, 50000–50099. For a given seed the policies start with the same agent and goal positions; evaluation performs no learning or replay insertion. The random baseline samples uniformly using its own generator seeded with `900000 + episode_seed`. Every episode allows at most 20 actions.

These shared cases make the displayed policy comparison paired by initial seed, not a collection of independent policy-by-episode observations. Repeated start/goal configurations are possible. The three training seeds are separate configured runs, but the available artifacts do not independently establish checkpoint independence.

| Policy | Goal reached / 100 | Mean return | Mean steps | Time-limit truncations |
|---|---:|---:|---:|---:|
| Random actions | 30 | −0.0202 | 16.31 | 70 |
| DQN, training seed 11 | 100 | 0.9540 | 3.30 | 0 |
| DQN, training seed 22 | 89 | 0.8032 | 5.23 | 11 |
| DQN, training seed 33 | 99 | 0.9406 | 3.46 | 1 |

*Source: the original saved [`summary.json`]({{ '/assets/part13-deep-rl/summary.json' | relative_url }}). Mean return and mean steps are per-policy averages over that policy's 100 evaluation cases, not across-agent statistics.*

On these cases, each saved DQN reached the goal more often than the deliberately weak random baseline. The outcomes also varied substantially by training seed: seed 22 timed out on 11 of the 100 cases, while seed 11 reached every goal in this evaluation. That is a useful result *and* a warning against presenting a single successful run as the whole story. The 20-action budget can favor short routes, and no rule-based shortest-path baseline was run. Three configured runs and 100 shared test seeds on this tiny simulator do not establish performance on other games or broad generalization.

## Reading the existing artifacts

The [project bundle]({{ '/assets/part13-deep-rl/part13-deep-rl-final.zip' | relative_url }}) includes the code, original saved model/evaluation and histories, tests, and newly rendered replay. Training and evaluation commands can overwrite output; use a new directory, not the historical `run/` directory. The renderer uses the included DejaVu Sans font with its accompanying copyright and permission notice.

To check the archived evaluation in an existing environment with NumPy and Pillow, run:

```sh
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python -m unittest -v test_rl test_integrity
python rl.py validate --archived --out run
python render.py --archived --out run --dest replay-output
```

In the existing local Python 3.11.15 / NumPy 2.4.3 / Pillow 12.3.0 environment, the repaired suite passed 16 tests, and the archived audit checked 400 ordered evaluation episodes against the checkpoints and simulator, with both per-policy summaries matching. The audit requires exact booleans and finite numerical fields. It validates history and configuration schemas, and compares archived configuration, three histories and CSV with hashes from the prior local snapshot. In fresh mode (`--fresh`) those five byte pins are not applied, so semantically plausible nonselected history changes are not authenticated. The model, evaluation and JSON summary are checked for consistency rather than historical byte identity by the audit.

These hashes detect changes against the recorded baseline; they do not prove training chronology, selection, independence, or resist joint replacement of code and hashes. The separate blocked analysis was not reproduced; see the guard notice in the bundle. No clean install or independent full retraining was performed. Dependencies are not bundled, matching packages may not be available offline, and results need not be bit-identical across environments. Respect Python, NumPy, Pillow and the font's separate terms; no project license grant is asserted here.

## Takeaway

This experiment makes the DQN loop concrete: observe a small state, choose an action, save the transition, sample replay, and update toward a target produced by a periodically copied network. Its saved agents beat random on this particular shared set of synthetic starting cases, but their different outcomes and the small, repetitive state space put clear limits on what that success means.
