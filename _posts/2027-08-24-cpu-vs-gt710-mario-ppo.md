---
title: "CPU vs. GT 710: Training Super Mario with PPO"
date: 2027-08-24 06:00:00 +1200
categories: [Tech, AI/ML]
tags: [reinforcement learning, PPO, Super Mario, GPU, benchmarking]
description: "A measured comparison of CPU-only and CPU-plus-GT 710 PPO training, from the device split to the final game evaluations."
---

A GPU can perform matrix multiplication. That does not automatically make a training run faster.

To test the difference, this experiment trained two reinforcement learning agents to play the first level of Super Mario Bros. One used a CPU-only training pipeline. The other used the same pipeline with selected matrix multiplications sent to an NVIDIA GeForce GT 710. Both trained for 3,000,320 agent decisions.

The CPU-only run took **3 hours 29 minutes**. The CPU-plus-GPU run took **3 hours 51 minutes**: about **10.6% longer**. After training, each policy cleared the level in **17 out of 20** sampled evaluation episodes.

That result belongs to a particular implementation, not to GPUs in general. The GPU handled only part of the neural network, and each offloaded operation involved transfers between CPU and GPU memory. The experiment is useful because it makes those boundaries visible.

## What the agents learned

The game environment presents an image and accepts one of seven actions: doing nothing, moving right, moving right with jump or run, combining both, jumping in place, or moving left. Frames are converted to 84-by-84 grayscale images, and the policy receives a stack of four processed observations. Each chosen action is repeated for up to four game frames, so an agent decision is not the same thing as an emulator frame.

The reward favors progress to the right, with a small time penalty, a penalty for losing a life and a bonus for clearing the level. Episodes also end on a time limit. This reward is a designed training signal; clearing the level is measured separately.

Both agents used the same convolutional neural network policy and [Proximal Policy Optimization (PPO)](https://arxiv.org/abs/1707.06347). PPO alternates between collecting experience from an environment and updating a policy from that experience. Here, 16 emulator environments ran in subprocesses. Each rollout collected 128 decisions per environment, and PPO trained on minibatches of 256 for four epochs per rollout. The learning rate was 0.00025, the discount factor was 0.99, the entropy coefficient was 0.01 and the PPO clip range was 0.1.

The policy had 1,688,232 parameters. Each run started from scratch with training seed 0. A hash of the initialized policy parameters was checked before the hybrid run, confirming the same initial weights. The two runs used the same game environment, settings and target number of decisions, and ran sequentially rather than at the same time. Matching the seed and initial weights does not guarantee identical game trajectories or final weights.

## Where the computation ran

The host was an AMD Ryzen 9 5950X system with 16 physical cores and 32 logical CPUs, running Linux under WSL. The GPU was a GeForce GT 710 with 2,048 MiB of memory. Both runs used CPU PyTorch 2.15.0 and Stable-Baselines3 2.9.2. PyTorch and BLAS were configured for one CPU thread; each of the 16 emulator environments ran in its own subprocess.

![CPU and GPU responsibilities in the hybrid Mario training pipeline](/assets/pic/mario-compute-path.png)
_The hybrid pipeline keeps the game, convolutional layers, tensors and optimizer on the CPU. Selected linear-layer matrix multiplications run on the GT 710, with data copied to and from GPU memory._

This was not standard PyTorch CUDA training. A custom bridge called the CUDA 10.2 cuBLAS library from CPU PyTorch's automatic differentiation machinery. Three linear layers used GPU matrix multiplication: the feature extractor's final linear layer, the action head and the value head. The bridge handled the matrix multiplications needed for both forward and backward passes. Bias addition and the rest of the model remained on the CPU.

For each GPU matrix multiplication, the bridge allocated device memory, copied inputs to the GPU, ran the operation, synchronized, copied the output back and freed the device buffers. The experiment therefore includes the cost of this particular transfer and allocation strategy. A different implementation could behave differently.

Before the full runs, a check using game observations compared CPU and GPU-offloaded policy outputs, a test loss and all 12 parameter gradients within numerical tolerances. The hybrid training run logged 706,130 offloaded forward matrix multiplications and 281,280 backward matrix multiplications. These checks support that the bridge performed the intended computation; they do not prove that the two training trajectories must match.

The software configuration also matters. NVIDIA's [CUDA 11.4 WSL guide](https://docs.nvidia.com/cuda/archive/11.4.4/wsl-user-guide/index.html) lists official GPU support for Pascal and later architectures. This GT 710 is from the older Kepler generation. The working bridge is an experiment outside that stated WSL support range, not a recommendation to install old drivers or libraries on a production system.

## The prediction

Before the full comparison, a shorter 20,480-decision pilot measured 87.874 seconds on CPU and 101.434 seconds with GPU offload. The prediction recorded before the full run was that the CPU would remain faster for this implementation. The pilot was a speed check, not evidence about the final agent's ability to clear the game.

## Training results

![Training time, throughput and sampled evaluation clears for the two Mario PPO runs](/assets/pic/mario-comparison-results.png)
_One full training run per configuration. Evaluation uses the final model from each run and 20 sampled episodes per model._

- **CPU only:** 12,555.6 seconds, or 3 hours 29 minutes 16 seconds; **239.0 agent decisions per second**.
- **CPU plus GT 710:** 13,886.9 seconds, or 3 hours 51 minutes 27 seconds; **216.1 decisions per second**.

The GPU-assisted run took about **1,331 seconds longer**. Relative to the CPU run, its elapsed time increased by **10.6%**; its throughput was **9.6% lower**. These percentages use different denominators: time per equal amount of work versus decisions per second.

The clock covered the `learn` call, including rollout collection, policy updates, the bridge's GPU work and transfers, and periodic checkpoint saves. It excluded initial environment and model construction, the final model save and the separate evaluation runs. Both runs saved checkpoints on the same schedule and completed from scratch without resuming.

## Did the trained agents play differently?

After training, both saved policies were evaluated on the CPU using the same procedure: 20 episodes per model, with actions sampled from the policy and the evaluation random-number generators initialized with seed 2026. A clear was recorded when the environment detected a level change.

- **CPU-trained policy:** 17 clears in 20 episodes; mean furthest horizontal position **2,937.6**.
- **GPU-assisted policy:** 17 clears in 20 episodes; mean furthest horizontal position **3,032.25**.

The two models did not clear or fail the same individual episodes. The matching 17/20 counts show an observed tie on this small evaluation, not that the policies are identical or equally reliable in general. The seed controlled the evaluation code's PyTorch and NumPy generators; it did not establish identical emulator randomness for every episode.

As a separate illustration, each model was also evaluated once by always choosing its highest-probability action instead of sampling. Neither of those two individual runs cleared the level. This is not a 20-episode deterministic comparison, and one trajectory per model cannot establish a deterministic clear rate.

## Why might the GPU run be slower?

The measured end-to-end result is clear for this run; the exact breakdown is not. The experiment did not profile the time spent in the emulator, convolution, transfers, allocation and GPU kernels separately.

Several features of the pipeline could matter:

- **Only part of the network moved.** Emulator work, image processing, convolution and optimization stayed on the CPU.
- **The bridge moved data repeatedly.** Each offloaded matrix multiplication copied data to and from the GPU and synchronized before returning.
- **The workload was not one large GPU job.** Training alternated between collecting experience and updating the network, so the usefulness of GPU computation depended on the actual matrix sizes and the surrounding work.
- **The bridge was experimental.** It allocated and freed device buffers for each multiplication rather than keeping the entire model and its state resident on the GPU.

These are explanations worth investigating, not measured shares of the 10.6% difference. [NVIDIA's CUDA best-practices guide](https://docs.nvidia.com/cuda/cuda-c-best-practices-guide/index.html#data-transfer-between-host-and-device) recommends minimizing host-device transfers, but it does not measure their cost in this experiment. A profiler and additional controlled runs would be needed to separate their contributions here.

## What this comparison establishes

The question was not whether a GPU can ever accelerate reinforcement learning. It was whether this CPU-plus-GT 710 pipeline would accelerate this Mario training job. In the measured runs, it did not: the hybrid pipeline used more wall-clock time, while both final agents cleared 17 of 20 sampled evaluation episodes.

The comparison has limits. There was one training run per configuration, both with the same initial seed, and the CPU run always came first. Background load, run order and the randomness of reinforcement learning could affect a repeat. Twenty sampled episodes give a useful observation but not a precise estimate of long-run success. Neither more seeds nor alternative GPU implementations were tested in this full comparison. The custom experiment scripts and game ROM are not included in this article, so reproducing the setup also requires those components and a compatible software stack.

The practical lesson is to measure the full path, not just the operation placed on an accelerator. A faster matrix multiplication is valuable only if the work around it—including data movement and the parts left on the CPU—allows the complete task to finish sooner.
