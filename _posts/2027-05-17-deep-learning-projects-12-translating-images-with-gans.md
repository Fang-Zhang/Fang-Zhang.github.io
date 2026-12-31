---
title: 'Deep Learning Projects (12/13): Translating Images with GANs'
date: 2027-05-17 05:55:01 +1200
categories: [AI]
tags: [Deep Learning, Generative Adversarial Networks, Computer Vision, Machine Learning Projects]
---

A generated image can look plausible while adding or omitting details. That matters if someone later mistakes those details for evidence. In this experiment we can see the problem without pretending to solve it: we generate paired scenes with known ground truth, train a small conditional GAN, and compare every output with both the target and a simple baseline.

**Scope:** these are synthetic 32×32 geometric drawings, not real photographs. Both models here are learned from scratch; no pretrained image-translation checkpoint or external image dataset was used. This is a bounded substitute for the intended pretrained, licensed natural-image demonstration, not a demonstration of photographic style transfer.

![One actual synthetic test pair, lookup result and saved GAN prediction](/assets/projects/deep-learning-projects/part-12/replay.png)

[Eight-case program-rendered replay of actual saved results](/assets/projects/deep-learning-projects/part-12/replay.gif). The first four examples have the highest test MAE for seed 11, and the final four the lowest; three of those four low-error examples are shifted variants of the same scene group. This post-evaluation selection is not representative and is not a live inference recording. Each panel shows the grayscale input, paired RGB target, training-fitted lookup output, and actual GAN output.

## Build pairs before training

Each scene contains two independently specified primitive objects: circles, rectangles or triangles. We render the same object geometry twice: once with one grayscale value per type, and once with a fixed RGB color per type on a dark background. Thus the intended relationship is deliberately easy: a pixel's grayscale value largely tells us its target color. The two images are genuinely paired because both are drawn from the same scene specification; neither image is a photograph.

We assign groups before drawing or shifting any scene. Group IDs 0–119 are training, 120–143 validation, and 144–167 test. Each group yields three neighboring translations, giving **360 / 72 / 72 pairs**, or 120 / 24 / 24 underlying groups. None of the exact input or target PNG hashes repeats across splits. However, the primitive vocabulary is shared and some individual object specifications happen to coincide: two between training and validation, two between training and test, and one between validation and test. Group separation therefore should not be sold as a test of entirely new object shapes. The three shifted views of each group are correlated; 72 images are not 72 independent scene families.

The full manifest contains IDs, group, variant, geometry and hashes; all inputs and targets are included in the bundle. This is a deliberately constrained mapping with no ambiguity about the correct color under the generator's rules. Real image-to-image translation can be ambiguous, and target images may not exhaust the set of valid outputs.

## A conditional adversary and a deliberately strong baseline

The generator is a small encoder–decoder with skip connections. It maps one grayscale channel to three RGB channels. The discriminator sees the input together with either its real target or the generated output and learns to tell those pairs apart. We alternate discriminator and generator updates. The generator's objective is

```text
BCE(discriminator(input, generated), real) + 20 × mean_absolute_error(generated, target)
```

The adversarial term rewards output pairs that the learned discriminator considers plausible; the L1 term explicitly rewards agreement with the paired target. The discriminator has its own binary classification loss, averaged over real and generated pairs. Training-loss history reports online batch averages taken as the weights change. It is not a fixed-model epoch-end training evaluation.

For the baseline, collect all **training** pixels of each source grayscale value, and assign that value the mean RGB of its paired training targets. At test time, perform a table lookup. Since the generator always renders each input value as the same target color, and every test value was seen during training, this simple supervised baseline can solve this synthetic task exactly. That is a feature of the exercise, not evidence that lookups generally beat GANs.

Both models use the same held-out pairs. We trained the GAN for 20 epochs twice, with random seeds 11 and 29. Each seed's checkpoint is selected independently by minimum validation MAE, with earliest epoch breaking ties. We did not choose a checkpoint by test score. The selected epochs were 20 and 18, respectively.

## What the actual test set says

Scores below average per-case pixel metrics across the 72 test images. MAE is normalized to [0,1] and test scores use rounded 8-bit saved outputs; validation MAE instead uses floating-point outputs. Higher PSNR is better. The baseline's perfect reconstructions have mathematically infinite PSNR, not a finite number. Two seeds vary initialization and training order across two runs, not uncertainty over new domains.

| Method | Selected epoch | Mean MAE ↓ | Mean PSNR ↑ | Exact cases |
|---|---:|---:|---:|---:|
| Train-fitted pixel lookup | — | 0.00000 | Infinite | 72/72 |
| Conditional GAN, seed 11 | 20 | 0.01503 | 28.95 dB | 0/72 |
| Conditional GAN, seed 29 | 18 | 0.01737 | 27.42 dB | 0/72 |

Averages include large uniform backgrounds, so they can hide localized errors. We additionally threshold the largest RGB-channel difference from the known background at 45/255, then compare that predicted foreground mask with the input's known foreground mask. Across the 72 images, seed 11 has **412 false-foreground pixels** and **7 omitted-foreground pixels**; seed 29 has **910** and **0**, respectively. These are thresholded pixels, not counts of hallucinated or omitted objects, and shifts of the same scene are counted separately. Small color errors at boundaries can cross the threshold. In particular, seed 11's worst-MAE case `test-165-1` has seven false-foreground pixels and three omitted-foreground pixels under this rule. Inspect the paired images rather than inferring a missing object from those counts.

The lookup's perfect score reveals that our color encoding hands it the answer. The GAN's inexact boundaries and colors reveal a real failure on this controlled task, but cannot establish how a larger GAN would behave on natural photos. In a real application even a visually convincing extra feature is synthesized content, not evidence that the feature existed in the scene.

## Reproduce and inspect the artifacts

The [project bundle](/assets/projects/deep-learning-projects/part-12/part12-synthetic-translation.zip) includes source, exact requirements, test pairs, both generator checkpoints, histories, per-case outputs, scores and the replay. The checkpoint stores the generator, seed and selected epoch, not discriminator/optimizer state for exact training resumption. An earlier version of the bundle passed manifest checks, 12 tests, both archived audits and replay rendering after extraction. The later bundle has only been checked for safe extraction, CRC and byte identity with the project files: its full extracted checks were blocked and have not been performed. Fresh retraining and a clean installation have not been tested. The observed environment used Python 3.11.15, NumPy 2.4.3, Pillow 12.3.0 and PyTorch 2.12.1+cu130 on CPU.

The audit checks expected count and ordering, group and image metadata, every image's bytes, finite numeric values, checkpoint selection, regenerated outputs and metrics. The tests exercise the actual audit and renderer with truncated, duplicated and reordered records, missing images, NaN, changed metadata and nonselected history. They also decode the replay and compare its image panels to the saved source files. Archived history and metadata hashes are pinned separately in the audit code; in fresh mode those old pins are deliberately not applied, so a coherent but falsified nonselected history cannot be authenticated. Nor can checksums prove chronology or prevent someone from changing both artifacts and verifier.

The first training launch failed before any optimization step because a skip connection had incompatible dimensions; it was corrected before the two completed runs. The split, seeds, training recipe, baseline and selection criterion preceded the completed evaluation. Test results were inspected for reporting and for the replay's best/worst choices; later changes were confined to validation, rendering, tests and documentation. These statements do not come with a trusted external timestamp or complete command transcript, and hashes alone do not prove their order.

## Sources and permissions

The images, outputs and project code were created for this experiment. The bundle and media currently contain an MIT notice, but authority to grant that license has not been independently established. The original [media notice](/assets/projects/deep-learning-projects/part-12/NOTICE.txt) is preserved unchanged; its relative references point to files in the original project and bundled project, not to files alongside this notice on the site. There are no third-party photographs or pretrained weights. The local dependency notices distinguish PyTorch, NumPy and Pillow licensing from any project license.

We checked the [code license file of the PyTorch CycleGAN/pix2pix implementation](https://raw.githubusercontent.com/junyanz/pytorch-CycleGAN-and-pix2pix/master/LICENSE) and the [original pix2pix repository README](https://raw.githubusercontent.com/phillipi/pix2pix/master/README.md), each once over verified TLS. These checks did not independently establish a grant for particular pretrained weights or for a specific external paired image dataset. That is an evidence gap, not a finding that those resources are unlicensed. Rather than silently assume permission or call synthetic drawings photographs, we restricted the implemented experiment accordingly.
