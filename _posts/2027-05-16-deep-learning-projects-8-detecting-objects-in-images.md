---
title: 'Deep Learning Projects (8/13): Detecting Objects in Images'
date: 2027-05-16 05:55:00 +1200
categories: [AI]
tags: [Deep Learning, Computer Vision, Convolutional Neural Networks, Machine Learning Projects]
---

**Scope:** This scratch-trained educational localizer finds one of two fixed photo crops pasted into synthetic scenes. It is not a general object detector. Both crops repeat across training and test; every image contains exactly one patch. The original plan was to use a pretrained detector on natural photos; this different task does not demonstrate that capability.

## Start with two real photographs

![Source photographs and manual crop rectangles](/assets/pic/deep-learning-projects/part-08-sources.png)

[Figure attribution and license notice](/assets/pic/deep-learning-projects/part-08-sources.png.license.txt).

*Real photos, not generated images: Chelsea the cat by Stefan van der Walt, and coffee by Rachel Michetti, courtesy Pikolo Espresso Bar. The scikit-image 0.25.2 data metadata marks both CC0. Red rectangles are manual crops; both include some of the original photo's background. Cropped, resized and annotated. See `SOURCES.md` in the project ZIP for hashes and provenance.*

The cat photo is 451×300; its crop `(0, 0, 405, 299)` captures much of a face, not a complete cat. The 600×400 coffee image supplies `(172, 18, 409, 309)`, a cup-focused rectangle including surrounding photo pixels. These are ordinary rectangular crops, not carefully cut-out objects. They are resized independently in width and height and pasted onto a procedurally generated 64×64 background, exactly one per scene. Random fields and lines make background patterns, and the paste position and size vary. The label is the pasted rectangle itself: not a bounding box manually fitted to an animal or cup, and not a segmentation mask.

<video controls preload="metadata" width="960"><source src="/assets/video/deep-learning-projects/part-08-localizer-replay.mp4" type="video/mp4">Your browser does not support video.</video>

[Download the 10-second replay](/assets/video/deep-learning-projects/part-08-localizer-replay.mp4) · [Video attribution and license notice](/assets/video/deep-learning-projects/part-08-localizer-replay.mp4.license.txt). This is a program-rendered replay of the first eight test inputs and saved predictions in test-ID order (0000–0007), **not live inference or a screen recording**, and not selected for performance. Green is the saved reference pasted rectangle; red is the saved model rectangle. Each 64×64 synthetic background contains one resized real-photo crop; the same two crops recur across all splits. Frames are enlarged, annotated and encoded in lossy H.264.

## What the network learns

The model starts with random weights: three convolution/ReLU layers followed by a small dense head, 413,846 parameters in all. It outputs four normalized corner coordinates and two class logits. Sorting the two corners makes the predicted rectangle valid. The loss is five times Smooth L1 box error plus cross-entropy for the class. There are no negative images and the model always emits exactly one box and one label. It cannot say “nothing here,” separate several objects, or generalize merely because we call it a detector.

Training uses 1,536 synthetic scenes, validation 256 and test 256. Each split has independent composition seeds, but every split uses the **same two source images and same crop templates**. Thus, the split evaluates new backgrounds, placements and sizes around familiar patches; it does not hold out photographs, objects or visual identities. Each class occurs equally often. The initialization/shuffle seed is 41. The one-epoch pilot on 384 training and 128 validation compositions took 1.51 seconds; the final 12-epoch CPU training including data generation took 4.96 seconds in this environment. Timing depends on hardware. We selected epoch 10 using minimum combined validation loss, before evaluating the held-out compositions.

The pilot and validation results informed the development process; earlier project work also informed the choice of task. The held-out test was not used for model selection or subsequent tuning in this recorded run. This account is not proof against unrecorded experimentation, and one training seed cannot measure variation from initialization or training randomness.

## A baseline is a useful reality check

Predict the box covering the middle half of each axis — `(0.25, 0.25, 0.75, 0.75)` — and always say “cat.” Compare that with the trained model on the 256 held-out compositions:

| Metric | Tiny CNN | Fixed centre + cat |
|---|---:|---:|
| Mean intersection-over-union | 0.6522 | 0.3881 |
| Fraction with IoU ≥ 0.5 | 0.8594 | 0.2422 |
| Class accuracy | 1.0000 | 0.5000 |

![Model versus baseline on held-out compositions](/assets/pic/deep-learning-projects/part-08-metrics.png)

[Figure attribution and license notice](/assets/pic/deep-learning-projects/part-08-metrics.png.license.txt).

*The boxes are scored independently of class, so IoU and class accuracy are separate measures. The perfect class score applies only to these 256 synthetic compositions from the same two image crops; it is not evidence of general cat or coffee recognition.*

Intersection-over-union divides intersection area by union area. Here it compares the predicted rectangle with a pasted-patch rectangle, so the task has a precise generated answer even when that rectangle is not a tight object box. A simple percentile bootstrap over these 256 compositions (2,000 resamples, seed 77) gives a conditional 95% interval of roughly 0.635–0.670 for CNN mean IoU and 0.369–0.407 for the baseline. The bootstrap also varies the class mix; it is not stratified despite balanced fixed test quotas. This quantifies only resampling of compositions from this setup, not uncertainty from new photos, new object identities, changing the generator or retraining with new seeds.

![First four test scenes and recorded predictions](/assets/pic/deep-learning-projects/part-08-examples.png)

[Figure attribution and license notice](/assets/pic/deep-learning-projects/part-08-examples.png.license.txt).

*First four test IDs, not cherry-picked: left is the synthetic input, middle the trained model, right the fixed baseline. Green marks the true pasted rectangle and red the predicted rectangle. Original photo pixels are real; backgrounds and scene composition are synthetic. Photos: Stefan van der Walt and Rachel Michetti / Pikolo Espresso Bar, CC0 via scikit-image 0.25.2; cropped, resized and annotated.*

The chart shows an improvement over a deliberately simple baseline in this narrow environment. Repeated source crops, sharp rectangular patch edges and differing photo textures may supply shortcuts. Real photographs do not usually place a rectangular crop with sharp edges over random fields. The results say nothing about detecting unfamiliar cats or coffee cups, or about performance on other objects, clutter, occlusion, multiple instances, no-object images or real-world safety.

## Inspect and reproduce

The [project ZIP](/assets/projects/deep-learning-projects/part-08-patch-localizer.zip) includes the two input PNGs, code, seeds, sample-level test predictions, model weights, training and pilot logs, comparisons and actual figures. Run `python -m unittest discover -s tests -v` to recompute the 256 model outputs and verify them against the archived run; `python infer.py outputs/test-0000-input.png` applies the actual saved checkpoint to a real generated input PNG. The tests also check source hashes, crop boundaries, exact pasted pixels and seed separation. The model was trained on CPU; its local environment and commands are documented in the project README. No result here demonstrates natural-photo detection, and the original source photos are not independent tests.


The source photos are [Chelsea by Stefan van der Walt](https://scikit-image.org/docs/stable/api/skimage.data.html#skimage.data.chelsea) and [coffee by Rachel Michetti, courtesy Pikolo Espresso Bar](https://scikit-image.org/docs/stable/api/skimage.data.html#skimage.data.coffee). The scikit-image 0.25.2 package metadata says CC0 without specifying a version; the linked [CC0 legal text](https://creativecommons.org/publicdomain/zero/1.0/legalcode) is version 1.0. Any visible 1.0 credit on the historical figures and replay refers to that linked legal text, not a version asserted by the package. Photos were cropped, resized and annotated. Coordinates above are left/top inclusive and right/bottom exclusive. Source notices and hashes are included in the ZIP. Original photo pages were not independently checked.

The ZIP was tested in the existing compatible CPU environment, not a clean install. Reproduction re-scores the same test split, and numerical results can vary across platforms. FFmpeg is needed to regenerate the replay. The recorded training loss is the mean of online batch losses while weights change, not loss measured with the final epoch weights.
