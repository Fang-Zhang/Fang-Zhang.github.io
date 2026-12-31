---
title: 'Deep Learning Projects (7/13): Recognizing Handwritten Digits'
date: 2027-05-15 05:55:02 +1200
categories: [AI]
tags: [Deep Learning, Computer Vision, Convolutional Neural Networks, Machine Learning Projects]
---

*Part 7 of Deep Learning Projects. These results come from a real CPU run, not a pretrained model or a benchmark claim.*

Can a convolutional network read a handwritten number? We will train one from random weights and compare it with a much simpler classifier on the **same examples**. The interesting result is not a CNN victory: on this particular split the logistic baseline does better.

![Selected real test examples and predictions](/assets/pic/deep-learning-projects/part-07-examples.png)

[Standalone image attribution and license notice](/assets/pic/deep-learning-projects/part-07-examples.png.license.txt).

*These are actual 8×8 examples from the held-out split, enlarged for display. The first eight are the first CNN failures in test order, followed by four cases both models got right. They are deliberately selected examples, not a representative sample. Images: E. Alpaydin and C. Kaynak / UCI (1998), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); adapted by scaling and annotation.*

<video controls preload="metadata" width="960"><source src="/assets/video/deep-learning-projects/part-07-digits-replay.mp4" type="video/mp4">Your browser does not support video.</video>

The 12-second results replay is also [available to download](/assets/video/deep-learning-projects/part-07-digits-replay.mp4). It is a **program-rendered replay** of saved inputs and predictions, not a screen recording of training or live inference. The source images were rescaled and annotated, and the video was encoded as lossy H.264. The overlaid numbers come from the evaluated models; there is no generated handwriting. [Standalone video attribution and license notice](/assets/video/deep-learning-projects/part-07-digits-replay.mp4.license.txt).

## What the pictures really are

We use `sklearn.datasets.load_digits()`, the 1,797-image copy of the test portion of UCI's [Optical Recognition of Handwritten Digits](https://archive.ics.uci.edu/dataset/80/optical+recognition+of+handwritten+digits) dataset. UCI credits E. Alpaydin and C. Kaynak and states CC BY 4.0. Its description says NIST preprocessing software extracted normalized handwritten bitmaps from forms, which were reduced to counts in an 8×8 grid; it does **not** establish that the samples came from NIST Special Database 19. These are processed digit images, not full original scanned pages. Each value is an integer from 0 to 16. Both models receive the same image divided by 16, with no learned preprocessing.

UCI describes its *original* train and test files as coming from different writers. That does not make our new split writer-independent: scikit-learn gives us only the original test subset, without individual writer IDs. The same writer may appear in our train and test. We cannot measure performance on unseen writers, phones, full forms, or arbitrary handwriting with this experiment.

Exact image duplicates are grouped before splitting to prevent identical images crossing partitions. In this version, all 1,797 image arrays were distinct. Grouping does not catch near-duplicates or examples from the same person. We use a stratified, seeded 1,077/360/360 train/validation/test split. All labels were loaded and used for stratification before model selection, including those later assigned to the test set. The run records report that no test predictions or scores were examined during the two-epoch pilot or main fit. The original records report one final test evaluation; subsequent integrity checks and the documented reproduction read and score the same test split again. The logs and local pre-test manifest cannot independently prove whether earlier test scoring occurred or establish the timing of the pilot and selection relative to test access; hashes establish local consistency, not chronology.

## Two models and a bounded selection rule

The baseline is multinomial logistic regression on 64 pixels. We fit three regularization strengths, C = 0.1, 1, 10, and select the best validation accuracy. C = 10 won (0.9583 validation accuracy).

The CNN is implemented with NumPy, trained from scratch: one 3×3 convolution with eight channels, ReLU, 2×2 average pooling, and a 128-to-10 linear classifier. It has 1,370 trainable parameters. Cross-entropy and Adam use minibatches of 64, learning rate 0.003, and 30 epochs. A prior two-epoch pilot used only training and validation rows. From the 30 epochs, the earliest best validation checkpoint was epoch 20 (0.9528); no test scores were used to select it. This is a small illustrative model and a single seed, not a comprehensive search. The baseline and CNN do not have equivalent tuning budgets or capacity.

![Training and validation curves](/assets/pic/deep-learning-projects/part-07-training.png)

[Standalone figure attribution and license notice](/assets/pic/deep-learning-projects/part-07-training.png.license.txt).

*The dotted line is the selected checkpoint, not necessarily the final epoch. The training curve is the unweighted mean of the per-batch cross-entropies recorded online while weights change during each epoch. It is not the loss of the fixed epoch-end model over the whole training set. The plot is re-rendered from the original saved training log.*

```python
# A 3x3 convolution at each of the 64 padded locations.
patches = sliding_window_view(np.pad(images, ((0,0),(1,1),(1,1))),
                              (3,3), axis=(1,2)).reshape(-1, 64, 9)
activations = np.maximum(patches @ conv_weights + conv_bias, 0)
# Average each 2x2 neighborhood, then classify the 128 pooled features.
pooled = activations.reshape(-1, 4, 2, 4, 2, 8).mean(axis=(2,4))
logits = pooled.reshape(-1, 128) @ dense_weights + dense_bias
```

The full code includes the corresponding backpropagation, Adam updates, validation selection and separate held-out evaluation. A finite-difference test checks representative gradient entries; that is useful evidence, not a proof of every derivative.

## What happened on the held-out split?

| Model | Correct / 360 | Accuracy | Macro F1 |
|---|---:|---:|---:|
| Logistic regression | 344 / 360 | 95.56% | 0.9557 |
| CNN, epoch 20 | 333 / 360 | 92.50% | 0.9248 |

![Actual confusion matrices](/assets/pic/deep-learning-projects/part-07-confusion.png)

[Standalone figure attribution and license notice](/assets/pic/deep-learning-projects/part-07-confusion.png.license.txt).

*Rows are reference labels; columns are predictions. Counts cover all 360 held-out examples, not only the selected pictures.*

The CNN misclassified 27 examples, versus 16 for logistic regression. Nine were wrong for both; the CNN alone was correct on seven and logistic regression alone was correct on 18. Five CNN 8s were predicted as 1s; the baseline's most frequent error was four 9s predicted as 8s. For example, the held-out row 31 is labeled 9: CNN predicted 3 and logistic predicted 9. On row 547, labeled 9, both predicted 8. The image is coarse, and an ambiguous appearance does not establish that the dataset label is wrong.

This comparison tells us about these trained candidates and this one split—not that logistic regression is generally superior, or that convolution cannot work. There is no multi-seed uncertainty estimate, writer-independent test, distribution-shift study or camera-input pipeline. The comparison also reuses a validation split for model selection, so validation accuracy is not an independent final estimate.

## Reproduce the experiment

Download the [project ZIP](/assets/projects/deep-learning-projects/part-07-handwritten-digits.zip) and follow its `README.md`. The recorded environment was Python 3.14.7, NumPy 2.5.5, SciPy 1.18.1, scikit-learn 1.9.1, matplotlib 3.11.2 and joblib 1.6.0; CPU only. The dataset was already included in the installed scikit-learn package; no separate model or data download occurred. The 2-epoch pilot took about 0.025 seconds and the full training/model-selection stage about 0.42 seconds on the recorded machine; these are indicative only, not benchmarks. The extracted project was reproduced in the existing environment; a clean installation was not tested.

```bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python check_source.py
python -m unittest -v
python digits.py prepare --out my-run
python digits.py pilot --out my-run
python digits.py train --out my-run --epochs 30
python digits.py test --out my-run
python render.py --run my-run --out my-media
python audit.py --run my-run --media my-media
```

Before `prepare` or reproduction, run `python check_source.py` with the same interpreter. It checks the actual installed gzip against SHA-256 `09f66e6debdee2cd2b5ae59e0d6abbb73fc2b0e0185d2e1957e9ebb51e23aa22` and exits with an error on mismatch or absence. The resource location is verified for scikit-learn 1.9.1; other releases may differ. `test` verifies frozen files but does not recheck the currently installed source gzip. Do not proceed if the source check fails.

`prepare` refuses an existing output directory and `test` refuses to overwrite a saved evaluation. The archive retains the split, both selected models, full per-epoch and test logs, saved predictions, dataset checksum, and a pre-evaluation manifest. Joblib uses pickle: load `logistic.joblib` only from a trusted source. The loss of independent writer IDs is a data limitation, not something reproducibility can repair.

**Dataset citation:** Alpaydin, E. & Kaynak, C. (1998). *Optical Recognition of Handwritten Digits* [Dataset]. UCI Machine Learning Repository. [doi:10.24432/C50P49](https://doi.org/10.24432/C50P49). License: [CC BY 4.0 legal code](https://creativecommons.org/licenses/by/4.0/legalcode.en). UCI's terms apply to the dataset; the scikit-learn software license is a separate matter. The full license text is in the project package; the dataset and software documentation snapshots are not included.
