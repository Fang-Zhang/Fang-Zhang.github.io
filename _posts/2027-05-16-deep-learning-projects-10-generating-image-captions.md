---
title: 'Deep Learning Projects (10/13): Generating Image Captions'
date: 2027-05-16 05:55:02 +1200
categories: [AI]
tags: [Deep Learning, Computer Vision, Natural Language Processing, Machine Learning Projects]
---

A captioner has to connect an image to a sequence of words. The intended project was a pretrained model for natural photographs. This is **not that model**: it is a fallback CNN–GRU trained from scratch on a tiny, controlled synthetic task. It cannot be presented as a general natural-image captioner.

Each generated scene contains a **whole, resized real photograph as a 27 × 27 rectangular tile**, placed on a program-generated colored background. There are only two source photographs, and both training and test use those same photos and all 12 combinations of photo, side and background color. “Coffee” and “clock” identify those source photos, not independently annotated objects. Test scenes use different rendering seeds, but neither an object nor a category is held out. The experiment asks whether this model can learn a small visual-to-language mapping—not whether it can describe unfamiliar photographs.

## Build a captioning problem

The generator makes a 64 × 64 scene. It resizes the entire coffee or clock image without segmentation, puts the tile on the left or right, and slightly jitters its position and the RGB values of a red, green or blue background. Its own parameters define the reference, for example:

```text
a coffee photo on the left with red background
```

This sentence is a generated label, not a human-written description. Two photos × two positions × three color families make 12 combinations. The 480 training scenes have 40 examples of each combination; the 120 final test scenes have ten each. Their rendering seeds do not overlap. The saved pixel-hash check found 480 unique training renders and 120 unique final renders, with no exact cross-split duplicate. Different pixels do not make different photographs: the two original photo tiles are reused throughout. Under a coarse grayscale threshold (arithmetic RGB channel mean ≥ 128 on the 0–255 scale), 104/120 test scenes have a matching thresholded training scene with the same photo, position and color attributes. This threshold is lossy and does not prove pixel identity; memorization remains possible.

The coffee photograph is by **Rachel Michetti**, courtesy of **Pikolo Espresso Bar**; the local scikit-image wheel describes it as CC0 by the photographer without specifying a version. The motion-blurred clock photograph is by **Stefan van der Walt**, released into the public domain by the photographer according to that wheel. Both are resized and composited here; see the [image source and license notice](/assets/pic/deep-learning-projects/part-10-caption-replay.png.license.txt) for provenance and the font notice.

## From pixels to the next word

The encoder is a small convolutional network that sees the **whole scene**, not separate detected regions. Three convolution/ReLU stages feed a 96-dimensional representation through a linear layer, layer normalization and `tanh`. The decoder has 32-dimensional word embeddings and a 96-unit GRU. The visual representation initializes the GRU's hidden state and is concatenated with the word embedding at **every decoding step**. A linear layer maps the GRU state to scores for 16 vocabulary entries, including padding, beginning-of-sequence and end-of-sequence tokens. The model has 382,080 trainable parameters and starts from random weights.

During training, **teacher forcing** supplies the true previous words to predict the next ones: the input begins with `<bos>`, while the targets are shifted one position and end with `<eos>`. Cross-entropy compares the predicted distribution with the reference at each step. The known prefix can be supplied as one sequence, although the GRU still processes it recurrently; at generation time the correct previous word is unavailable.

For inference, the model starts with `<bos>`, chooses the highest-scoring next token, feeds that token back, and repeats until `<eos>` or 14 steps. This is greedy autoregressive generation, not a lookup of a saved caption. A wrong early token can influence later choices; the program does not sample alternative sentences or search a beam.

The final run used CPU, one thread, Adam at 0.001, batches of 32 and 24 epochs, with one model/shuffle seed. Its saved training history contains online sample-weighted mean batch losses while weights were changing—not a fixed-model evaluation at the end of each epoch. No validation-based checkpoint selection is implemented; the code saves the last epoch. Only one seed was tried for each model, so this is not a robustness study.

## A pilot that always said the same thing

The first pilot used a different CNN–GRU arrangement, 18 epochs and learning rate 0.003. Its visual features initialized the recurrent state, but were not concatenated at every word as in the final model. On its 120 pilot-test scenes, it generated the same sentence every time. That sentence happened to match 10 references, giving 10/120 exact matches, but the apparent successes did not mean it was reading each scene.

For pilot seed **20000**, the reference was `a coffee photo on the left with red background`; its actual output was `a clock photo on the left with blue background`. Both the photo identity and the background color were wrong. For seed **20009**, the same output happened to be correct.

The pilot test was inspected and informed the architectural revision, including repeated visual input and layer normalization. The final set uses separate seeds, and the saved experiment account says those seeds were not used for checkpoint selection; I cannot independently verify that chronology or rule out unrecorded evaluation or selection history from the files. Both test sets share the same two images and tightly controlled combinations, and the final run is exploratory rather than a preregistered broad evaluation.

## What the saved final run got

The fixed baseline emits `a photo` for every scene. Exact match requires the entire generated caption to equal the generator's reference. The other metric sums case-sensitive whitespace-token multiset overlap across all examples; it ignores word order and gives credit for common words.

| Final test, 120 scenes | CNN–GRU | Fixed `a photo` baseline |
|---|---:|---:|
| Exact matches | 120/120 | 0/120 |
| Overlap / predicted tokens | 1080/1080 | 240/240 |
| Overlap / reference tokens | 1080/1080 | 240/1080 |
| Token precision / recall / F1 | 1 / 1 / 1 | 1 / 0.2222 / 0.3636 |

The baseline's precision of 1 is uninformative: both of its words occur in every reference, yet it supplies none of the variable details. The trained model matched all 120 final references in the saved results. For seed **30000**, both reference and output were `a coffee photo on the left with red background`. There were no final-set errors to display; this does not prove that the model cannot fail on another render, and it is not an independent hallucination audit. The pilot failure is real, but belongs to the earlier model.

![Six selected synthetic scenes, their generated targets and saved CNN–GRU captions, including one pilot failure](/assets/pic/deep-learning-projects/part-10-caption-replay.png)

[Contact-sheet source and license notice](/assets/pic/deep-learning-projects/part-10-caption-replay.png.license.txt). The full captions and source credits are also visible in the larger video frames below.

<video controls preload="metadata" width="960"><source src="/assets/video/deep-learning-projects/part-10-caption-replay.mp4" type="video/mp4">Your browser does not support video.</video>

[Download the replay](/assets/video/deep-learning-projects/part-10-caption-replay.mp4) · [Replay source and license notice](/assets/video/deep-learning-projects/part-10-caption-replay.mp4.license.txt)

*These examples were selected after scoring. The video is a program-rendered replay of saved outputs and regenerated synthetic scenes, not a screen recording or live inference. The pilot panels use pilot predictions; the other panels use final predictions.*

## Try the saved checkpoints

[Download the project ZIP](/assets/projects/deep-learning-projects/part-10-scratch-captioner.zip). It contains both historical runs, code, photo inputs, manifests, saved checkpoints and predictions, tests, and the replay renderer. The README documents the original environment and commands. With the dependencies already installed, you can verify checksums, run the tests and replay both checkpoints:

```bash
sha256sum -c SHA256SUMS
python -m unittest -v test_captioner test_replay_integrity
python captioner.py evaluate --out reproduced-results
python pilot/captioner.py evaluate --out reproduced-pilot
python render_replay.py --final reproduced-results/predictions.json --pilot reproduced-pilot/predictions.json --out reproduced-playback
```

The tests check implementation consistency, including generated labels, pixel placement and inference from the saved final checkpoint; they do not supply independent semantic judgments. Evaluation recreates the scenes using the included input photos. Copy the project before optional retraining: training overwrites the checkpoint and history. Numerical and library differences may affect reproduction; a clean installation was not tested. See the README for the original versions and the FFmpeg commands used to make and decode the video.

## The boundary of the result

This model learned a useful teaching example of conditioning a sequence on an image. It did so in a world with two repeated source photos, a fixed sentence pattern, only 12 combinations, a generator that supplies the labels, and one model seed. The 120/120 score measures matching that world, not understanding arbitrary scenes, unseen photo identities or categories, robustness, or real-world caption quality. A natural-photo captioner would need different data, an appropriate evaluation and its own analysis of failures and rights.
