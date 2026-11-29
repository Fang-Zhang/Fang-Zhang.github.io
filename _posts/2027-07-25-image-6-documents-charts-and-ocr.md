---
title: "Image Models, Explained (6/7): A Text Reader That Scored 1.0 Percent Character Error on Clean Lines Scored 95 Percent on Blurred Ones Until Its Training Data Included Blur"
date: 2027-07-25 06:00:00 +1300
categories: [Tech, AI/ML]
tags: [image models, OCR, document understanding, charts, robustness, series]
description: "Part 6 of 7. Document, chart and text-reading models, what the benchmarks measure, and a small CPU test of font diversity, image degradation and chart styles."
---

## Reading is where image models meet daily work

The earlier parts built the pieces: patches ([Part 1](/posts/image-1-pixels-patches-and-vit/)), tokens ([Part 2](/posts/image-2-image-tokenizers/)), text alignment ([Part 3](/posts/image-3-clip-contrastive-learning/)), generation ([Part 4](/posts/image-4-diffusion-and-flow-matching/)) and the connection to a language model ([Part 5](/posts/image-5-vision-language-models/)). A large share of practical image work is none of the above. It is reading: invoices, forms, scanned pages, screenshots, charts. This part covers how those systems are built and evaluated, then tests the failure that matters most in practice, which is a reader that works on clean input and breaks on the next kind of input.

![Reading experiments on rendered text lines and bar charts](/assets/pic/image-6-document-experiments.png)
_Measured with 3 seeds; error bars are one standard deviation. (a) Character error rate on clean lines in fonts the model never saw, against the number of fonts in training. (b) The same measure under five degradations, for a model trained on clean lines and one trained with degradations mixed in. (c) Error of a chart reader across four chart styles._

## What the sources say

- **TrOCR.** [TrOCR](https://arxiv.org/abs/2109.10282) is "an end-to-end text recognition approach with pre-trained image Transformer and text Transformer models", which "can be pre-trained with large-scale synthetic data and fine-tuned with human-labeled datasets". The authors report that it "outperforms the current state-of-the-art models on the printed, handwritten and scene text recognition tasks".
- **Donut.** [OCR-free Document Understanding Transformer](https://arxiv.org/abs/2111.15664) lists three problems of pipelines built on an OCR engine: "using OCR as a pre-processing method is expensive", the off-the-shelf OCR methods "rarely have flexibility dealing with different languages or domain changes", and "OCR errors would propagate to the VDU system". Its answer is a single image-to-text Transformer (a Swin Transformer encoder) pre-trained on synthetic documents produced by a generator the authors call SynthDoG.
- **DocVQA.** [DocVQA](https://arxiv.org/abs/2007.00398) has "50,000 questions defined on 12,000+ document images". The paper finds "a large performance gap compared to human performance (94.36% accuracy)" and says the models "need to improve specifically on questions where understanding structure of the document is crucial". Its Table 1 gives an "OCR substring UB" of 87.00% on the test set: the share of questions whose answer appears as a text span in the OCR output, which caps any model that only copies spans from OCR.
- **ChartQA.** [ChartQA](https://arxiv.org/abs/2203.10244) has "9.6K human-written questions as well as 23.1K questions generated from human-written chart summaries". Its analysis finds that "the vast majority of questions (76.33% in total) are either compositional or both visual and compositional", and the exact-match agreement between two crowd workers who answered the same question was 61.04%.

## Experiment: how far does a reader stretch beyond its training conditions

**Question.** Three conditions decide whether a reader keeps working in new settings: how many styles of text it saw, whether degraded images were part of training, and, for charts, whether other chart styles were. Each is varied below.

**Text reader.** Lines of 5 to 12 random characters (letters, digits and spaces, 63 symbols in all) are rendered as 32 x 256 grayscale images from the TrueType fonts on the machine: 46 font files, split by position in a sorted list into 34 for training and 12 held out. The reader is a small CRNN, four convolution blocks with batch normalisation followed by a bidirectional GRU, trained with the CTC loss and 498,464 parameters. It trains for 1,500 steps (batch 48, AdamW, cosine schedule). The metric is character error rate (edit distance divided by the reference length), on 500 lines per cell.

Test lines are clean or degraded in one of five ways: Gaussian blur with radius 1.5; downscaling by 3 and scaling back up; rotation by 3 degrees; low contrast (pixel values squeezed into 0.55 to 0.90); Gaussian noise with a standard deviation of 0.3. The augmented model sees each of these five with probability 0.3 per line during training, at random strengths (for example blur 0.5 to 1.8, downscale 1.5 to 3.5 times, rotation up to 4 degrees, noise 0.05 to 0.35), so the test strengths mostly lie inside the training range.

**(a) Font diversity.** Character error rate on clean lines in held-out fonts:

| Training fonts | Clean lines only | With augmentation |
|---|---|---|
| 1 | 51.4 ± 2.3 | 23.1 ± 0.5 |
| 4 | 23.7 ± 0.4 | 10.5 ± 0.8 |
| 34 | 1.0 ± 0.3 | 1.3 ± 0.1 |

A single font is not enough for a reader to generalise to other fonts, and 34 fonts brought clean error down to about 1%. With 34 fonts, training fonts are read with 0.1% error and held-out fonts with 1.0%.

**(b) Degradation, 34 fonts, held-out fonts:**

| Test condition | Trained on clean lines | Trained with augmentation |
|---|---|---|
| Clean | 1.0 ± 0.3 | 1.3 ± 0.1 |
| Blur | 94.9 ± 1.7 | 2.6 ± 0.2 |
| Low resolution (3x) | 96.3 ± 1.3 | 5.2 ± 0.2 |
| Rotated 3 degrees | 66.6 ± 1.5 | 3.3 ± 0.3 |
| Low contrast | 98.1 ± 2.0 | 1.2 ± 0.2 |
| Noise | 174.9 ± 48.3 | 3.5 ± 0.2 |

The model trained on clean lines is almost perfect on clean input and unusable on every degraded input, and its error on noise exceeds 100% because it inserts characters. Adding the degradations to training cost about a third of a point on clean input (1.0 to 1.3) and removed nearly all of the failures.

**Chart reader.** A small CNN (548,228 parameters) reads four bar values from a 64 x 64 image and is scored by the mean absolute error on a 0 to 100 scale, with 500 test charts per style. Style A is plain vertical bars. B has dark background and gridlines, C is horizontal bars, D is thin bars with noise. A model that always answered 50 would score about 20.

**(c) Chart styles:**

| Test style | Trained on A only | Trained on A to D |
|---|---|---|
| A (plain) | 0.5 ± 0.0 | 0.5 ± 0.0 |
| B (grid, dark) | 33.4 ± 3.2 | 0.5 ± 0.0 |
| C (horizontal) | 31.0 ± 0.8 | 0.5 ± 0.0 |
| D (thin, noisy) | 19.1 ± 4.4 | 0.6 ± 0.0 |

The single-style reader reads its own style to within half a unit and fails on the others: on B and C it is worse than answering 50 every time. The reader trained on all four styles handles all four, but it was tested on those same four, so the table says nothing about a fifth style.

## Engineering reading

1. **A clean score does not describe a degraded input.** One reader had 1.0% error on clean lines and 95% on blurred ones. Evaluate on the conditions the documents will actually have: scans, photos, compression, small type.
2. **Variety in training moved the error more than anything else here.** Going from 1 to 34 fonts reduced the clean error on new fonts from 51% to 1%, and adding degradations reduced the degraded error from tens of percent to a few. This is the logic of the synthetic generators in the TrOCR and Donut papers, which vary fonts, layouts and backgrounds on purpose.
3. **Chart readers fail on style, not on difficulty.** The same bars, redrawn with gridlines or turned sideways, took the single-style model from 0.5 to above 30. Test on styles that were not in training before relying on the reader.
4. **Reading is only the first half of the task.** DocVQA's analysis points to questions about document structure, and ChartQA finds that most questions need compositional reasoning. A perfect reader of characters does not answer a question that needs layout or arithmetic.

## What a small team can reproduce

All 24 runs used a 32-core CPU with no GPU; the text readers took about 40 minutes each while 8 ran at once. Training on real scanned documents at the scale of the cited papers is out of range. A practical test fits on one machine: render or collect text in the styles that matter, degrade it in controlled steps, and report error per condition as above.

## Limits

- Synthetic data: random character strings rendered from system fonts, and four hand-drawn bar chart styles. No real scans, handwriting, tables, layouts or languages other than Latin characters.
- The held-out fonts are every fourth file in a sorted list, so bold and italic variants of a training family can be among them. They are held out as files, not as families.
- The augmented model saw degradations of the same kinds as those tested, and mostly of the same strengths. The test measures coverage by training, not robustness to a kind of degradation never seen.
- The chart reader trained on all styles was evaluated on the same four styles. A fifth style was not tested.
- The chart task is regression of four bar heights with no labels or text; real chart question answering also needs reading axes, legends and reasoning, as the ChartQA paper describes.
- The reader trains 1,500 steps; a longer schedule would lower the clean-input errors, especially for 1 and 4 fonts.
- No comparison with a released OCR engine or document model was made.

Next part: evaluation, risks and what a small team can reproduce, including FID, CLIP score and provenance.

## Code and output

Reader and chart code (`doclib.py`): fonts, line rendering, degradations, the CRNN with CTC decoding, edit distance and the chart renderer.

```python
import glob, os, math, random, numpy as np, torch, torch.nn as nn, torch.nn.functional as F
from PIL import Image, ImageDraw, ImageFont, ImageFilter
CH = "abcdefghijklmnopqrstuvwxyz0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ "; C2I = {c: i + 1 for i, c in enumerate(CH)}   # 0 = CTC blank
FILES = sorted(f for d in ("dejavu", "freefont", "liberation", "ubuntu") for f in glob.glob(f"/usr/share/fonts/truetype/{d}/*.ttf") if "[" not in f)
TEST_FONTS = [f for i, f in enumerate(FILES) if i % 4 == 0]; TRAIN_FONTS = [f for i, f in enumerate(FILES) if i % 4 != 0]
_FC = {}
def font(path, size):
    k = (path, size)
    if k not in _FC: _FC[k] = ImageFont.truetype(path, size)
    return _FC[k]
def rand_text(rng):
    n = rng.randint(5, 12); s = "".join(rng.choice(CH[:-1]) for _ in range(n))
    if n > 6 and rng.random() < 0.5: p = rng.randint(2, n - 3); s = s[:p] + " " + s[p + 1:]
    return s
def render(text, path, rng, size=22):
    im = Image.new("L", (256, 32), 255); d = ImageDraw.Draw(im); f = font(path, size); d.text((4, 16), text, fill=0, font=f, anchor="lm"); return im
def degrade(im, kind, rng):
    if kind == "clean": return im
    if kind == "blur": return im.filter(ImageFilter.GaussianBlur(1.5))
    if kind == "lowres": w, h = im.size; return im.resize((w // 3, h // 3), Image.BILINEAR).resize((w, h), Image.BILINEAR)
    if kind == "rotate": return im.rotate(3, resample=Image.BILINEAR, fillcolor=255)
    if kind == "lowcontrast": a = np.asarray(im, dtype=np.float32) / 255; return Image.fromarray(((0.55 + 0.35 * a) * 255).astype(np.uint8))
    if kind == "noise": a = np.asarray(im, dtype=np.float32) / 255; a = a + np.random.default_rng(rng.randint(0, 10 ** 9)).normal(0, 0.3, a.shape); return Image.fromarray((a.clip(0, 1) * 255).astype(np.uint8))
def augment(im, rng):   # training-time mix: each degradation applied with probability 0.3, random strength
    a = np.asarray(im, dtype=np.float32) / 255
    if rng.random() < 0.3: im = Image.fromarray((a * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(rng.uniform(0.5, 1.8))); a = np.asarray(im, dtype=np.float32) / 255
    if rng.random() < 0.3: k = rng.uniform(1.5, 3.5); w, h = im.size; im = im.resize((int(w / k), int(h / k)), Image.BILINEAR).resize((w, h), Image.BILINEAR); a = np.asarray(im, dtype=np.float32) / 255
    if rng.random() < 0.3: im = Image.fromarray((a * 255).astype(np.uint8)).rotate(rng.uniform(-4, 4), resample=Image.BILINEAR, fillcolor=255); a = np.asarray(im, dtype=np.float32) / 255
    if rng.random() < 0.3: lo = rng.uniform(0.2, 0.6); hi = rng.uniform(0.8, 1.0); a = lo + (hi - lo) * a
    if rng.random() < 0.3: a = a + np.random.default_rng(rng.randint(0, 10 ** 9)).normal(0, rng.uniform(0.05, 0.35), a.shape)
    return a.clip(0, 1)
def batch(n, fonts, rng, aug, kind="clean"):
    xs, ts = [], []
    for _ in range(n):
        t = rand_text(rng); im = render(t, rng.choice(fonts), rng)
        a = augment(im, rng) if aug else np.asarray(degrade(im, kind, rng), dtype=np.float32) / 255
        xs.append(a); ts.append(t)
    return torch.tensor(np.stack(xs))[:, None].float(), ts
class CRNN(nn.Module):
    def __init__(s):
        super().__init__()
        def blk(i, o, p): return nn.Sequential(nn.Conv2d(i, o, 3, padding=1), nn.BatchNorm2d(o), nn.ReLU(), nn.MaxPool2d(p))
        s.cnn = nn.Sequential(blk(1, 32, (2, 2)), blk(32, 64, (2, 2)), blk(64, 96, (2, 1)), blk(96, 128, (2, 1)))   # 32x256 -> 2x64
        s.rnn = nn.GRU(256, 128, bidirectional=True, batch_first=True); s.out = nn.Linear(256, len(CH) + 1)
    def forward(s, x): h = s.cnn(x); B, C, H, W = h.shape; h = h.permute(0, 3, 1, 2).reshape(B, W, C * H); return s.out(s.rnn(h)[0])
def decode(lo):
    out = []
    for seq in lo.argmax(-1).tolist():
        s, prev = [], 0
        for k in seq:
            if k != prev and k != 0: s.append(CH[k - 1])
            prev = k
        out.append("".join(s))
    return out
def edit(a, b):
    d = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        p, d[0] = d[0], i
        for j, cb in enumerate(b, 1): p, d[j] = d[j], min(d[j] + 1, d[j - 1] + 1, p + (ca != cb))
    return d[-1]
def cer(pred, ref): return 100 * sum(edit(p, r) for p, r in zip(pred, ref)) / sum(len(r) for r in ref)
# ---- charts: 4 bars with values in [10, 90]; styles differ
def chart(vals, style):
    S = 64; bg, fg, grid = {"A": (255, 40, None), "B": (30, 230, 110), "C": (255, 40, None), "D": (255, 0, None)}[style]; im = Image.new("L", (S, S), bg); d = ImageDraw.Draw(im)
    if style == "B":
        for g in (25, 50, 75): y = S - 4 - int(g * 0.56); d.line([(4, y), (S - 4, y)], fill=grid)
    for i, v in enumerate(vals):
        L = int(v * 0.56)
        if style == "C": y0 = 6 + i * 14; d.rectangle([4, y0, 4 + L, y0 + 9], fill=fg)
        else:
            w = 5 if style == "D" else 10; x0 = 6 + i * 14; d.rectangle([x0, S - 4 - L, x0 + w, S - 4], fill=fg)
    a = np.asarray(im, dtype=np.float32) / 255
    if style == "D": a = a + np.random.default_rng(int(sum(vals) * 100)).normal(0, 0.1, a.shape)
    return a.clip(0, 1)
class ChartNet(nn.Module):
    def __init__(s):
        super().__init__(); s.net = nn.Sequential(nn.Conv2d(1, 16, 3, padding=1), nn.ReLU(), nn.MaxPool2d(2), nn.Conv2d(16, 32, 3, padding=1), nn.ReLU(), nn.MaxPool2d(2), nn.Conv2d(32, 64, 3, padding=1), nn.ReLU(), nn.MaxPool2d(2), nn.Flatten(), nn.Linear(64 * 64, 128), nn.ReLU(), nn.Linear(128, 4))
    def forward(s, x): return s.net(x)
```

Aggregated results from `agg7.py`. The "seen" rows are the training-font pool of 34, so they are meaningful for the 34-font setting only:

```text
24 jobs
== OCR: character error rate (%), 500 lines per cell, 3 seeds; params 498464
1font (1 fonts) aug=0 n=3 train_s(concurrent) 2330
   seen    clean 53.7±0.9  blur 98.9±2.0  lowres 99.1±1.5  rotate 87.8±1.3  lowcontrast 99.0±1.8  noise 130.7±40.3
   unseen  clean 51.4±2.3  blur 98.8±2.1  lowres 99.1±1.6  rotate 87.3±1.3  lowcontrast 99.0±1.8  noise 130.2±40.6
1font (1 fonts) aug=1 n=3 train_s(concurrent) 2385
   seen    clean 29.6±0.9  blur 32.3±1.0  lowres 36.2±0.7  rotate 30.6±1.0  lowcontrast 30.0±0.7  noise 31.1±0.7
   unseen  clean 23.1±0.5  blur 25.4±0.6  lowres 30.2±0.7  rotate 24.8±0.7  lowcontrast 23.8±0.3  noise 25.5±0.2
4fonts (4 fonts) aug=0 n=3 train_s(concurrent) 2335
   seen    clean 25.6±0.9  blur 95.7±1.9  lowres 96.6±2.3  rotate 80.8±0.2  lowcontrast 96.0±2.3  noise 152.7±50.4
   unseen  clean 23.7±0.4  blur 95.7±2.1  lowres 96.7±2.3  rotate 80.6±0.4  lowcontrast 95.7±2.5  noise 149.4±48.0
4fonts (4 fonts) aug=1 n=3 train_s(concurrent) 2382
   seen    clean 13.0±0.4  blur 14.7±0.4  lowres 19.6±0.4  rotate 15.2±1.0  lowcontrast 13.1±1.0  noise 15.1±0.5
   unseen  clean 10.5±0.8  blur 12.1±0.6  lowres 16.4±0.7  rotate 14.3±0.6  lowcontrast 10.5±0.7  noise 13.1±0.3
allfonts (34 fonts) aug=0 n=3 train_s(concurrent) 2388
   seen    clean 0.1±0.0  blur 95.0±1.8  lowres 96.7±1.3  rotate 67.4±1.0  lowcontrast 97.9±2.2  noise 177.1±48.4
   unseen  clean 1.0±0.3  blur 94.9±1.7  lowres 96.3±1.3  rotate 66.6±1.5  lowcontrast 98.1±2.0  noise 174.9±48.3
allfonts (34 fonts) aug=1 n=3 train_s(concurrent) 2440
   seen    clean 0.8±0.1  blur 2.1±0.2  lowres 5.7±0.3  rotate 2.6±0.1  lowcontrast 1.1±0.1  noise 3.0±0.3
   unseen  clean 1.3±0.1  blur 2.6±0.2  lowres 5.2±0.2  rotate 3.3±0.3  lowcontrast 1.2±0.2  noise 3.5±0.2
== Charts: mean absolute error (units of 0-100 scale), 500 charts per style
trained on A n=3 params 548228: style A 0.5±0.0  style B 33.4±3.2  style C 31.0±0.8  style D 19.1±4.4
trained on mix n=3 params 548228: style A 0.5±0.0  style B 0.5±0.0  style C 0.5±0.0  style D 0.6±0.0
```
