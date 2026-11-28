---
title: "Image Models, Explained (3/7): An Image-Text Contrastive Model Identified Unseen Classes 67 to 79 Percent of the Time Among Three Candidates but 9 to 15 Percent Among All Ten"
date: 2027-07-22 06:00:00 +1300
categories: [Tech, AI/ML]
tags: [image models, CLIP, contrastive learning, zero-shot, image-text, series]
description: "Part 3 of 7. How CLIP aligns images and text with a contrastive loss, and a small Fashion-MNIST test of batch size, temperature, unseen classes and input shifts."
---

## Learning image concepts from text

Parts 1 and 2 built image representations from pixels alone. The labels came from a fixed list of classes. [Learning Transferable Visual Models From Natural Language Supervision](https://arxiv.org/abs/2103.00020) (CLIP) asks a different question: "Could scalable pre-training methods which learn directly from web text result in a similar breakthrough in computer vision?" Its answer is a model that scores how well any piece of text describes any image, so that the list of classes can be written at test time instead of fixed at training time.

![Four CLIP-style experiments on Fashion-MNIST](/assets/pic/image-3-clip-experiments.png)
_Measured on Fashion-MNIST, 3 seeds per bar, error bars are one standard deviation. (a) Batch size at a fixed budget of 256,000 training samples. (b) Fixed and learned temperature; the vertical axis starts at 80%. (c) Three classes held out from training. (d) Accuracy under synthetic input shifts._

## What the paper says

- **The task.** The authors state that "the simple pre-training task of predicting which caption goes with which image is an efficient and scalable way to learn SOTA image representations from scratch on a dataset of 400 million (image, text) pairs collected from the internet."
- **The objective.** For a batch of N pairs, CLIP is trained "to maximize the cosine similarity of the image and text embeddings of the N real pairs in the batch while minimizing the cosine similarity of the embeddings of the N² - N incorrect pairings", with "a symmetric cross entropy loss over these similarity scores". The similarities are scaled by a temperature τ that is learned during training, initialised to 0.07, with the logit scale clipped at 100. The batch size is 32,768.
- **Why contrastive.** Predicting the exact caption words is hard, because the same image can come with many different descriptions. The paper compares three objectives on ImageNet: a Transformer that generates the caption "learns 3x slower than a baseline which predicts a bag-of-words (BoW) encoding of the text", and "swapping the prediction objective for the contrastive objective of CLIP further improves efficiency another 4x."
- **Zero-shot use.** Class names go through the text encoder, the image goes through the image encoder, and the nearest text wins. The paper describes the text encoder as "a hypernetwork" that "generates the weights of a linear classifier based on the text specifying the visual concepts that the classes represent", and observes that every pre-training step can be seen as a classification problem "which contains 1 example per class and has 32,768 total classes defined via natural language descriptions". The best model reaches 76.2% zero-shot ImageNet accuracy and "matches the performance of the original ResNet-50 despite using none of the 1.28 million crowd-labeled training examples". Wrapping the class name in a template such as "A photo of a {object}." improves ImageNet accuracy by 1.3%, and prompt engineering with ensembling adds "almost 5 points on average across 36 datasets".
- **Stated limits.** Zero-shot CLIP "is quite weak on several specialized, complex, or abstract tasks" such as satellite images, tumour detection, counting objects in synthetic scenes and traffic signs. On handwritten MNIST digits it "only achieves 88% accuracy", and "an embarrassingly simple baseline of logistic regression on raw pixels outperforms zero-shot CLIP", which the authors take to mean that "CLIP does little to address the underlying problem of brittle generalization of deep learning models." The paper also reports that zero-shot CLIP models "are much more robust than equivalent accuracy supervised ImageNet models" under natural distribution shifts.

## Experiment: a CLIP-style model at the scale of one CPU

**Question.** Which of the paper's design choices (batch size, temperature) matter at small scale, and how far does zero-shot transfer go when the data is a handful of descriptions instead of 400 million captions?

**Data.** Fashion-MNIST. The "captions" are one fixed description per class, written with a 19-word vocabulary, for example "long sleeve warm top for torso" for Pullover and "closed heavy warm shoe for feet" for Ankle boot. The class names themselves are never used, and descriptions share words (for example "warm", "top" and "torso"), which is the only route by which a held-out class can be described in terms of seen ones. This is far simpler than web text: ten distinct captions, so a batch contains many pairs that are real matches but are treated as negatives by the loss.

**Model.** The image encoder is the Part 1 CNN with a 64-dimensional output (125,504 parameters). The text encoder is a 2-layer Transformer (width 64, 72,832 parameters) with mean pooling. Both outputs are L2-normalised, the loss is the symmetric cross entropy from the paper, and the temperature is learned unless stated. Every run sees 256,000 training samples (AdamW, learning rate 1e-3, cosine decay), so a larger batch means fewer steps. The supervised baseline is the Part 1 CNN trained on the same number of samples. All results use 3 seeds.

**(a) Batch size.** Test accuracy when the ten class descriptions are the candidates:

| Batch size | Steps | Accuracy |
|---|---|---|
| 16 | 16,000 | 92.2 ± 0.3% |
| 64 | 4,000 | 91.9 ± 0.1% |
| 256 | 1,000 | 90.6 ± 0.2% |
| 1,024 | 250 | 87.0 ± 0.7% |
| Supervised CNN, same samples | 2,000 | 87.0 ± 0.4% |

At a fixed sample budget, smaller batches won, which is the opposite of the paper's choice of 32,768. The two effects are tangled: a smaller batch also gives more optimiser steps, and with ten distinct captions a large batch adds mostly duplicate pairs. This test cannot separate them, and it says nothing about web-scale data.

**(b) Temperature.** At batch 256, a fixed τ of 0.01, 0.07, 0.5 and 1.0 gave 89.1%, 90.5%, 89.1% and 85.5%. The learned temperature gave 90.6% and ended at τ of about 0.07, close to its starting value. Both extremes cost accuracy; a learned temperature matched the best fixed value without tuning, as the paper intends.

**(c) Classes never seen.** Two runs each hold out three classes, remove every image of them from training, and then classify them with their descriptions. Set 1 holds out Coat, Sneaker and Shirt; set 2 holds out Pullover, Sandal and Ankle boot.

| Held out | Held-out images, 3 candidate texts (chance 33%) | Held-out images, all 10 texts | Seen-class images, all 10 texts |
|---|---|---|---|
| Coat, Sneaker, Shirt | 78.8 ± 1.0% | 8.5 ± 3.9% | 96.1 ± 0.6% |
| Pullover, Sandal, Ankle boot | 66.7 ± 1.3% | 14.8 ± 5.2% | 85.3 ± 0.6% |

Held-out classes are recognised well above chance when only held-out descriptions are candidates. Once the seen descriptions are candidates too, the model sends most held-out images to a seen class, and accuracy falls to between 9% and 15%, around the 10% chance level for ten candidates. A model trained only on seen descriptions places every image near the descriptions it has trained on.

**(d) Input shifts.** The same models on shifted test images, batch 256:

| Test input | Image-text model | Supervised CNN |
|---|---|---|
| Clean | 90.6 ± 0.2% | 87.0 ± 0.4% |
| Dimmed to 40% | 79.7 ± 0.7% | 77.2 ± 0.4% |
| Shifted by 4 pixels | 38.1 ± 5.1% | 34.6 ± 9.6% |
| Gaussian noise | 34.1 ± 4.2% | 42.9 ± 0.5% |
| Inverted | 21.4 ± 4.7% | 21.5 ± 2.2% |

The text-trained model does not hold up better than the supervised one: it is lower on noise and equal within error elsewhere. The paper's robustness result concerns natural shifts such as sketches and renditions on ImageNet, at 400 million pairs; these synthetic corruptions on 60,000 images are a different test.

## Engineering reading

1. **A zero-shot score is only as wide as the candidate list.** Held-out classes were identified 79% of the time among three candidates and 9% among ten. A benchmark that reports zero-shot accuracy on a short list of unseen classes can look strong while the deployed model, with the full vocabulary, does not.
2. **Descriptions carry the transfer.** Held-out classes were recognised because their descriptions share words with seen ones ("long sleeve", "warm", "for feet"). Zero-shot transfer here is composition of seen words. A class with a description unlike anything seen would not be recognised, and this is a plausible reason for the paper's weak results on satellite images, tumours and traffic signs.
3. **Hyper-parameters tuned for large scale do not transfer down.** The temperature behaved as the paper describes. The batch size trend ran the other way, because the budget and the number of distinct captions are tiny. Settings should be checked at the scale they are used.

## What a small team can reproduce

All 33 runs (256,000 samples each, 8 at a time on a 32-core CPU with no GPU) took under an hour. Training CLIP on web-scale pairs does not fit this setup: the paper's batch of 32,768 and 400 million pairs are far beyond it. The practical route is to use the released [code and weights](https://github.com/OpenAI/CLIP) and to run the candidate-list and shift checks above on the target task.

## Limits

- One 28 x 28 grayscale dataset and ten captions. The result for unseen classes depends on how the 19-word descriptions were written, and no other wordings were tried.
- Batch sizes were compared at a fixed sample budget, so batch size and step count are confounded.
- "Zero-shot" in table (a) means classifying with text on classes seen in training. Only table (c) tests classes never seen, with two held-out sets of three.
- The input shifts are synthetic and mild; no natural distribution shift was tested, and the paper's robustness claim is untested here.
- No comparison with larger text encoders, other prompts or ensembling.
- Seed-to-seed variation is sizeable in several rows (for example the 4-pixel shift), and 3 seeds give only a rough estimate.
- Wall-clock times in the output below come from eight jobs sharing the machine and are not comparable between runs.

Next part: diffusion and flow matching for images.

## Code and output

Model and evaluation code (`cliplib.py`): descriptions, image and text encoders, contrastive training loop, zero-shot scoring and input shifts.

```python
import math, time, numpy as np, torch, torch.nn as nn, torch.nn.functional as F
from vitlib import load, CNN, train as train_sup, acc
NAMES = ["T-shirt", "Trouser", "Pullover", "Dress", "Coat", "Sandal", "Shirt", "Sneaker", "Bag", "Ankle boot"]
DESC = ["short sleeve light top for torso", "long pants for legs", "long sleeve warm top for torso", "long light dress for torso and legs", "long sleeve heavy warm top for torso",
        "open light shoe for feet", "long sleeve light top for torso", "closed light shoe for feet", "open bag for hand", "closed heavy warm shoe for feet"]
VOCAB = sorted({w for d in DESC for w in d.split()}); W2I = {w: i + 1 for i, w in enumerate(VOCAB)}; L = max(len(d.split()) for d in DESC)
TOK = torch.tensor([[W2I[w] for w in d.split()] + [0] * (L - len(d.split())) for d in DESC])   # (10, L), 0 = padding
HOLD = {"S1": [4, 7, 6], "S2": [2, 5, 9]}                                                       # held-out classes: Coat/Sneaker/Shirt and Pullover/Sandal/Ankle boot
class ImgEnc(nn.Module):
    def __init__(s, d=64):
        super().__init__(); s.net = nn.Sequential(nn.Conv2d(1, 32, 3, padding=1), nn.ReLU(), nn.MaxPool2d(2), nn.Conv2d(32, 64, 3, padding=1), nn.ReLU(), nn.MaxPool2d(2), nn.Conv2d(64, 128, 3, padding=1), nn.ReLU(), nn.AdaptiveAvgPool2d(2), nn.Flatten(), nn.Linear(512, d))
    def forward(s, x): return s.net(x)
class TxtEnc(nn.Module):
    def __init__(s, d=64):
        super().__init__(); s.emb = nn.Embedding(len(VOCAB) + 1, d, padding_idx=0); s.pos = nn.Parameter(torch.randn(1, L, d) * 0.02)
        s.tr = nn.TransformerEncoder(nn.TransformerEncoderLayer(d, 4, 2 * d, 0.0, "gelu", batch_first=True, norm_first=True), 2, enable_nested_tensor=False); s.out = nn.Linear(d, d)
    def forward(s, t):
        m = t == 0; h = s.tr(s.emb(t) + s.pos, src_key_padding_mask=m); h = h.masked_fill(m[..., None], 0).sum(1) / (~m).sum(1, keepdim=True); return s.out(h)
class Clip(nn.Module):
    def __init__(s, tau=None):
        super().__init__(); s.im, s.tx = ImgEnc(), TxtEnc(); s.learn = tau is None
        s.ls = nn.Parameter(torch.tensor(math.log(1 / 0.07 if tau is None else 1 / tau)), requires_grad=s.learn)
    def scale(s): return s.ls.exp().clamp(max=100)
    def embed_i(s, x): return F.normalize(s.im(x), dim=-1)
    def embed_t(s, t): return F.normalize(s.tx(t), dim=-1)
def train_clip(m, xs, ys, classes, steps, B, seed, lr=1e-3):
    g = torch.Generator().manual_seed(seed); opt = torch.optim.AdamW([p for p in m.parameters() if p.requires_grad], lr, weight_decay=0.05)
    sched = torch.optim.lr_scheduler.LambdaLR(opt, lambda t: min(1, (t + 1) / 100) * 0.5 * (1 + math.cos(math.pi * t / steps)))
    keep = torch.isin(ys, torch.tensor(classes)); xs, ys = xs[keep], ys[keep]
    for st in range(steps):
        m.train(); i = torch.randint(len(xs), (B,), generator=g); zi = m.embed_i(xs[i]); zt = m.embed_t(TOK[ys[i]])   # each image gets its class description; same-class pairs in a batch are false negatives, as with real captions of similar images
        lg = m.scale() * zi @ zt.t(); lab = torch.arange(B); loss = (F.cross_entropy(lg, lab) + F.cross_entropy(lg.t(), lab)) / 2
        opt.zero_grad(); loss.backward(); opt.step(); sched.step()
    return loss.item()
@torch.no_grad()
def zs_pred(m, x, cand):                                           # zero-shot: score the image against the descriptions of the candidate classes
    m.eval(); zt = m.embed_t(TOK[cand]); out = []
    for i in range(0, len(x), 1000): out.append((m.embed_i(x[i:i + 1000]) @ zt.t()).argmax(1))
    return torch.tensor(cand)[torch.cat(out)]
def zs_acc(m, x, y, cand, only=None):
    sel = torch.ones_like(y, dtype=torch.bool) if only is None else torch.isin(y, torch.tensor(only))
    return 100 * (zs_pred(m, x[sel], cand) == y[sel]).float().mean().item()
def shifts(x):                                                       # x is in the normalised space of vitlib; shifts are applied on the [0, 1] image
    z = (x * 0.353 + 0.286).clamp(0, 1); g = torch.Generator().manual_seed(0); f = lambda a: (a - 0.286) / 0.353
    return {"clean": x, "noise": f((z + 0.3 * torch.randn(z.shape, generator=g)).clamp(0, 1)), "invert": f(1 - z), "shift4": f(torch.roll(z, (4, 4), (2, 3))), "dim": f(0.4 * z)}
@torch.no_grad()
def sup_acc(m, x, y): return acc(m, x, y)
```

Aggregated results from `agg4.py` (each key reads tag, batch size, temperature, held-out set; A is batch size, B temperature, C held-out classes, D the supervised CNN):

```text
33 runs
('A', 1024, 'learn', 'none') n=3 clean 87.0±0.7 noise 33.5±2.9 invert 17.2±4.2 shift4 29.6±5.6 dim 73.7±1.8 scale 14.3 s 701
('A', 16, 'learn', 'none') n=3 clean 92.2±0.3 noise 21.2±5.2 invert 24.0±2.3 shift4 58.4±2.2 dim 84.4±0.7 scale 8.6 s 1117
('A', 256, 'learn', 'none') n=3 clean 90.6±0.2 noise 34.1±4.2 invert 21.4±4.7 shift4 38.1±5.1 dim 79.7±0.7 scale 13.6 s 557
('A', 64, 'learn', 'none') n=3 clean 91.9±0.1 noise 34.1±4.8 invert 22.3±0.9 shift4 49.9±8.1 dim 84.0±0.6 scale 11.1 s 665
('B', 256, '0.01', 'none') n=3 clean 89.1±0.3 noise 37.7±2.4 invert 20.4±7.1 shift4 35.2±10.3 dim 78.0±1.0 scale 100.0 s 687
('B', 256, '0.07', 'none') n=3 clean 90.5±0.1 noise 33.5±4.4 invert 21.3±4.2 shift4 39.0±5.4 dim 79.9±0.8 scale 14.3 s 699
('B', 256, '0.5', 'none') n=3 clean 89.1±0.1 noise 31.8±5.5 invert 17.8±1.7 shift4 46.1±1.8 dim 81.0±0.7 scale 2.0 s 690
('B', 256, '1.0', 'none') n=3 clean 85.5±0.7 noise 30.6±5.6 invert 15.6±1.1 shift4 40.6±5.8 dim 78.2±0.8 scale 1.0 s 700
('C', 256, 'learn', 'S1') n=3 unseen_among_unseen 78.8±1.0 unseen_among_all 8.5±3.9 seen_among_all 96.1±0.6 scale 13.5 s 270
('C', 256, 'learn', 'S2') n=3 unseen_among_unseen 66.7±1.3 unseen_among_all 14.8±5.2 seen_among_all 85.3±0.6 scale 13.5 s 553
('D', 0, 'sup', 'none') n=3 clean 87.0±0.4 noise 42.9±0.5 invert 21.5±2.2 shift4 34.6±9.6 dim 77.2±0.4 s 566
```
