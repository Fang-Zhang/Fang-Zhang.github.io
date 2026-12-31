---
title: 'Deep Learning Projects (11/13): Estimating 3D Pose from 2D'
date: 2027-05-17 05:55:00 +1200
categories: [AI]
tags: [Deep Learning, Computer Vision, Machine Learning Projects]
---


A stick figure on a flat page can represent many different 3D arrangements. To see the limitation instead of hiding it, we will train a small network on synthetic skeletons with known joint coordinates, then reflect an actual held-out example through the image plane. The original and reflected poses produce exactly the same input. A deterministic network must give the same answer to both, even though their depths differ.

This is a coordinate-lifting experiment, **not an image-based pose detector**. Its inputs are noiseless ordered 2D joint locations created by code; there are no photographs, real people or motion-capture recordings. Its units are arbitrary synthetic lengths, not millimetres. It cannot establish accuracy for human activity, health, sport or clinical use.

## Build the world before learning it

Each generated pose has 15 joints rooted at the pelvis, with bones connecting the spine, head, arms and legs. For each bone, the generator samples a 3D direction from a Gaussian centred on a hand-written direction, normalizes it, then multiplies by a fixed length. Children are positioned relative to their parent. Some hand-written means contain nonzero depth components; that deliberate asymmetry is a useful prior, but it is not a model of real human motion.

We keep the root at `(0, 0, 0)` with no per-pose scale normalization. The orthographic camera keeps `(x, y)` and drops `z`; its origin and scale are known. Four views of each pose rotate around the depth axis, changing image-plane orientation but not the depth axis. There is no perspective, camera azimuth diversity, occlusion, detector noise, joint detection or reconstruction of unknown position and scale. The displayed pictures are rendered from coordinates: the 1400 × 600 figure resolution is not an input resolution.

We generate separate latent groups before their views: 800 for training, 160 for validation and 160 for test, with four views per group. Distinct seeds and exact latent comparisons check for identical 3D poses across splits. They do not prove that samples are dissimilar: fixed bone lengths and a shared generator mean all splits come from the same artificial world.

## Predict depth, and compare with a flat guess

The model takes the 30 XY coordinates, passes them through two 128-unit ReLU layers, and predicts the depth of each non-root joint. It copies XY from the input and sets root depth to zero. We train from scratch on CPU for 80 epochs, with Adam and depth mean-squared error. We choose the checkpoint with the lowest **validation** mean per-joint position error, using the fixed validation score in the recorded training script; the artifacts alone cannot establish the history of earlier experiments or test access.

The baseline also copies XY, but sets every depth to zero. For both approaches, XY projection error is exactly zero **by construction**; it is not evidence that the depth is right. Mean per-joint position error (MPJPE) is the Euclidean 3D distance between matching root-relative joints, averaged across all 15 joints—including the zero root—and all test views. It is measured in synthetic units; there is no alignment or rescaling at scoring time.

| Fixed test set: 640 views | Root-relative MPJPE | 2D projection error |
|---|---:|---:|
| Zero-depth baseline | 0.2675846815 | 0 |
| Post-hoc train-only mean-depth baseline | 0.14497907 | 0 |
| Trained MLP | 0.1220622286 | 0 |

The stronger mean-depth baseline was added **after inspecting test results**: it copies XY and uses the per-joint depth mean from the 3,200 training views. The MLP beats it in 117 of the 160 latent test groups, averaging four dependent views per group. This is a sample-dependent, non-preregistered comparison, not an uncertainty estimate. The surviving artifacts do not establish whether earlier experiments or test inspection occurred.

The minimum validation MPJPE was 0.1286198497 at epoch 61. This one-seed comparison shows that the network exploits information and regularities in this particular synthetic generator. It does not show generalization to natural images or human poses. The four views from each group are dependent; no multi-seed uncertainty estimate was run.

![Synthetic 2D joint coordinates beside true 3D pose, predicted 3D pose and flat baseline](/assets/pic/deep-learning-projects/part-11-pose-comparison.png)

*The panels are rendered from generated coordinates, not photographs. The example is `test-0000-view0` and its saved inference; the 3D panels use a display rotation to reveal depth, not the orthographic input.*

![Fixed validation MPJPE by training epoch](/assets/pic/deep-learning-projects/part-11-validation-curve.png)

*The curve plots fixed validation MPJPE, not online training loss.*

## Same input, two incompatible answers

Take that same held-out true pose and change every root-relative `z` to `-z`. The 2D XY coordinates are exactly unchanged, as are bone lengths; each corresponding joint may nevertheless move in 3D. For the selected example, the original and reflected poses differ by a mean 0.6057710052 and maximum 1.7261071205 synthetic units per matching joint. The two identical inputs produce exactly identical single-item predictions in this run. The saved batch prediction has MPJPE 0.1099237949 against the original and 0.5101910233 against the reflection. The construction is an alternative consistent with the image-plane coordinates, not another captured person.

No deterministic model supplied only that 2D input can be correct for both possible 3D poses. Our asymmetric generator makes some depths more probable than others, so estimating the more probable depth can improve average error on its test distribution. It does not turn a prior into certainty about an individual pose. Predicted bones are not constrained to retain their known generator lengths either.

![Original and reflected synthetic poses with identical 2D input](/assets/pic/deep-learning-projects/part-11-ambiguity.png)

*The accompanying `ambiguity.json` in the project bundle lists all 15 joints and pointwise differences.*

<video controls preload="metadata" width="800">
  <source src="/assets/video/deep-learning-projects/part-11-rendered-replay.mp4" type="video/mp4">
  Your browser does not support embedded video. <a href="/assets/video/deep-learning-projects/part-11-rendered-replay.mp4">Download the replay</a>.
</video>

*This silent, program-rendered replay rotates the display of one stationary synthetic test pose and its predictions. It is not motion capture, real-world video, or a screen recording.*

[Download the replay](/assets/video/deep-learning-projects/part-11-rendered-replay.mp4).

## Reproduce and inspect

The [project ZIP](/assets/projects/deep-learning-projects/part-11-synthetic-pose.zip) contains an updated `README.md`, which gives commands and records the existing CPU environment; a clean installation has not been tested. The bundle contains seeds, group and view records, the generated arrays, validation history, checkpoint, all 640 ordered predictions and baseline outputs, training log, tests and renderer. The tests cover deterministic regeneration, group/latent separation, bone lengths, reflection ambiguity, metric arithmetic, checkpoint selection and record corruption; the audit recomputes predictions and scores. The project is self-generated and requires no dataset or model download in an existing compatible environment. Its renderer uses the locally installed DejaVu Sans font and FFmpeg; the font notice accompanies the project.


[Media provenance and notices](/assets/projects/deep-learning-projects/part-11-media-notice.txt). The ZIP preserves the DejaVu font notice and adds local dependency-license notices; dependency packages and FFmpeg are not bundled. The source does not specify a separate license for the project code, checkpoint or generated media, so no additional permission is asserted.
