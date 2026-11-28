---
title: "Image Models, Explained (2/7): A 1,024-Entry Codebook Used Only 81 Entries Until Dead Codes Were Restarted, After Which Reconstruction Error Fell 24 Percent"
date: 2027-07-21 06:00:00 +1300
categories: [Tech, AI/ML]
tags: [image models, VQ-VAE, VQGAN, image tokenizer, codebook, perceptual loss, series]
description: "Part 2 of 7. How VQ-VAE and VQGAN turn an image into discrete tokens, and a measured test of codebook size, codebook collapse, downsampling factor and reconstruction loss on Fashion-MNIST."
---

## Discrete tokens for images

[Part 1](/posts/image-1-pixels-patches-and-vit/) turned an image into a sequence of continuous vectors: each patch goes through one linear layer. Language models work on something different, a sequence of integers drawn from a fixed vocabulary. An image tokenizer closes that gap. It maps each region of an image to an index in a learned codebook, so that an image becomes a short sequence of integers that a language-model-style network can read and write, and a decoder turns the integers back into pixels.

The tokenizer sets a ceiling for everything built on it. A generator that models these tokens can never produce detail that the decoder cannot reconstruct, and the sequence length it must model is the number of tokens the tokenizer emits.

![Three tokenizer experiments on Fashion-MNIST](/assets/pic/image-2-vq-metrics.png)
_Measured on Fashion-MNIST, 3 seeds per point. (a) Share of codebook entries used on the test set, and reconstruction error (dashed), with and without dead-code restarts. (b) Fidelity and class retention against the downsampling factor. (c) Reconstruction error against sharpness for three training losses; one adversarial run diverged and is not plotted._

## What the sources say

- **VQ-VAE.** [Neural Discrete Representation Learning](https://arxiv.org/abs/1711.00937) differs from a VAE "in two key ways: the encoder network outputs discrete, rather than continuous, codes; and the prior is learnt rather than static." The encoder output is replaced by its nearest entry in a codebook of K vectors, "a nearest neighbour look-up", and because that step has no gradient, the authors "approximate the gradient similar to the straight-through estimator [3] and just copy gradients from decoder input zq(x) to encoder output ze(x)". The loss has three terms: reconstruction, a term that moves codebook entries toward encoder outputs, and a commitment term, with "β = 0.25 in all our experiments". The paper says the method "avoids the 'posterior collapse' issue ... often caused by latents being ignored". Its ImageNet example compresses 128 x 128 x 3 images into a 32 x 32 x 1 grid of discrete codes with K=512, "a reduction of ... ≈42.6 in bits", and notes that reconstructions "look only slightly blurrier than the originals". It leaves a "more perceptual loss function than MSE over pixels here (e.g., a GAN)" as future work.
- **VQGAN.** [Taming Transformers for High-Resolution Image Synthesis](https://arxiv.org/abs/2012.09841) takes that future work. It describes "a variant of the original VQVAE" that uses "a discriminator and perceptual loss to keep good perceptual quality at increased compression rate", replacing "the L2 loss used in [VQ-VAE] for Lrec by a perceptual loss" and adding "an adversarial training procedure with a patch-based discriminator". The adversarial term is weighted by an adaptive λ, the ratio of the reconstruction-loss gradient to the adversarial-loss gradient at the last decoder layer. Its figure caption states the result: "With the same compression factor and codebook size, VQGANs produce more realistic reconstructions compared to blurry reconstructions of VQVAEs."
- **The downsampling factor is a trade.** The VQGAN paper finds that "large factors are crucial for our approach, since they enable the transformer to model long-range interactions efficiently", but that "since larger f correspond to larger compression rates, the reconstruction quality of the VQGAN starts to decrease after a certain point". Its main setting is f = 16 on 256 x 256 images, a 16 x 16 grid of 256 tokens, with codebook sizes of 1,024 and 16,384.

## Experiment: what limits a small image tokenizer?

**Question.** Four choices decide a tokenizer's quality: codebook size K, how many of its entries are actually used, the downsampling factor f, and the loss. The sources state the design; this test measures each choice on a small dataset.

**Data and models.** Fashion-MNIST (28 x 28 grayscale, 60,000 training images, 10,000 test images). The model is a convolutional encoder, a vector-quantisation layer (code dimension 32, nearest-neighbour lookup, straight-through gradient, codebook and commitment terms with β = 0.25) and a convolutional decoder with a sigmoid output. Every run trains for 3,000 steps with Adam (learning rate 1e-3, cosine decay, batch 128), on 3 seeds. The default is f = 4, which gives a 7 x 7 grid of 49 tokens, and K = 256, which costs 49 x log2(256) = 392 bits per image against 6,272 bits for the raw 28 x 28 x 8-bit image, a 16-fold reduction.

**Dead-code restart.** Not part of either paper; it is included as a comparison arm. Every 100 steps, codebook entries that no input used in that window are re-seeded from recent encoder outputs. It stops after 70% of training.

**Measures.** Test MSE on pixels scaled to [0, 1]. PSNR. The number of codebook entries used across the test set. A sharpness ratio: the mean absolute difference between neighbouring pixels in the reconstruction divided by the same quantity in the original, so that 1.0 means as much edge energy as the original. Class retention: the accuracy of the Part 1 CNN, a frozen classifier that scores 88.63% on the real test images, when it reads the reconstructions.

**(a) Codebook size and collapse.** f = 4, plain L2 loss:

| K | Bits per image | Used, no restart | MSE x 1000, no restart | Used, with restart | MSE x 1000, with restart |
|---|---|---|---|---|---|
| 16 | 196 | 16 | 9.35 | 16 | 9.24 |
| 64 | 294 | 57 | 7.23 | 64 | 6.98 |
| 256 | 392 | 72 | 7.26 | 256 | 6.13 |
| 1,024 | 490 | 81 | 6.96 | 1,023 | 5.30 |

Without restarts, the codebook collapses: at K = 1,024 only 81 entries (69 to 90 across seeds) carry any image, so K = 64, 256 and 1,024 reach nearly the same error. With restarts, K = 256 and K = 1,024 use essentially every entry, and error then falls steadily with codebook size: 15.6% lower at K = 256 and 23.9% lower at K = 1,024. Class retention follows: at K = 1,024, 85.8% with restarts against 84.1% without.

**(b) Downsampling factor.** K = 256 with restarts, plain L2 loss:

| f | Grid | Tokens | Bits per image | Reduction | PSNR | Class retention |
|---|---|---|---|---|---|---|
| 2 | 14 x 14 | 196 | 1,568 | 4x | 27.54 dB | 87.8% |
| 4 | 7 x 7 | 49 | 392 | 16x | 22.98 dB | 85.2% |
| 7 | 4 x 4 | 16 | 128 | 49x | 20.27 dB | 77.9% |

A coarser grid means a shorter sequence for whatever model comes next and a lower ceiling on fidelity. At f = 7 the classifier loses 10.7 points of accuracy against real images.

**(c) Loss: L2, perceptual, adversarial.** A miniature of VQGAN at f = 4, K = 256, with restarts. The perceptual loss compares activations of the frozen Part 1 CNN after each ReLU, with weight 0.5. The adversarial loss uses a small patch discriminator from step 1,000, weighted by the adaptive λ rule described above.

| Loss | Seeds | MSE x 1000 | Sharpness ratio | Class retention |
|---|---|---|---|---|
| L2 | 3 | 6.13 | 0.750 | 85.2% |
| L2 + perceptual | 3 | 9.96 | 0.905 | 86.0% |
| L2 + perceptual + adversarial | 2 of 3 | 15.37 | 0.936 | 84.0% |

The perceptual loss raised error by 63% and edge energy from 0.75 to 0.91 of the original. The adversarial loss gave the highest edge energy and the highest error. One of its three seeds diverged to a constant output (MSE 0.633, classifier at chance, 10.0%), so the adversarial row averages the two seeds that trained. In the reconstructions below, the f = 2 row recovers the lettering on the second sweater and none of the f = 4 rows does.

![Reconstructions from each setting](/assets/pic/image-2-vq-recons.png)
_Twelve test images (seed 0). From the top: original, f = 7, f = 4 with L2, f = 4 with perceptual loss, f = 4 with perceptual and adversarial loss, f = 2._

## Engineering reading

1. **Check codebook usage before reading anything else.** A codebook of 1,024 entries behaved like one of 80 until dead entries were re-seeded. The bit count printed on a model card (490 bits here) says nothing about the information the tokens actually carry; the used-entry count and the perplexity of the code distribution (50 against 635 at K = 1,024) do.
2. **Token count and fidelity trade directly.** Part 1 showed that sequence length drives the cost of a Transformer. A tokenizer fixes that length: 196 tokens bought 27.5 dB here, 16 tokens bought 20.3 dB. The VQGAN paper chooses a short sequence for the transformer and spends its effort on making each token more informative, which is the purpose of the perceptual and adversarial terms.
3. **Reconstruction error rewards blur.** Lower MSE came with lower sharpness in all three tables. The pixel-wise loss rewards the average of plausible details, which is a blurry image. A tokenizer judged on MSE alone looks better than the one a viewer would prefer, and one judged on edge energy alone would reward hallucinated texture. Part 7 returns to this disagreement between measures.

## What a small team can reproduce

The 36 tokenizer runs (3,000 steps each, 8 running at a time) took under three hours on a 32-core CPU with no GPU, because the images are 28 x 28 and the networks are small. Tokenizers for 256 x 256 images, with codebooks of 1,024 to 16,384 entries and a GPU-sized discriminator, are beyond this setup. The practical route is to use a released tokenizer and run the usage and sharpness checks above on it.

## Limits

- One small dataset (28 x 28 grayscale), a code dimension fixed at 32 and a codebook of at most 1,024 entries. None of the numbers carry over to photographs.
- The perceptual loss uses the same frozen CNN that measures class retention, so the class-retention gain in table (c) is not independent evidence of quality.
- The sharpness ratio is crude: it counts edge energy, and invented texture raises it as well as real detail. No FID or LPIPS was computed.
- One setting each for the perceptual weight (0.5) and the discriminator start step (1,000), with no tuning. The adversarial loss was unstable here: one seed of three diverged, so its row is an average of two runs and should be read as indicative.
- The dead-code restart is an addition made for this test, not a method from the cited papers, and its schedule (every 100 steps, until 70% of training) was not tuned.
- The decoder uses nearest-neighbour upsampling with convolutions, not the exact architectures of the papers. No prior over the tokens was trained, so nothing here measures generation.
- Wall-clock times in the output below come from eight jobs sharing the machine and are not comparable between runs.

Next part: contrastive learning and CLIP, which aligns images with text.

## Code and output

Tokenizer code (`vqlib.py`): quantiser, autoencoder, discriminator, training loop with dead-code restart, and the measures.

```python
import os, time, math, numpy as np, torch, torch.nn as nn, torch.nn.functional as F
from vitlib import load, CNN, train as train_clf_fn, acc as clf_acc
MEAN, STD = 0.286, 0.353
def to01(x): return (x * STD + MEAN).clamp(0, 1)          # vitlib normalises; the autoencoder works on [0, 1]
def to_norm(x): return (x - MEAN) / STD
class VQ(nn.Module):
    def __init__(s, K, D, beta=0.25):
        super().__init__(); s.K, s.beta = K, beta; s.emb = nn.Embedding(K, D); s.emb.weight.data.uniform_(-1 / K, 1 / K)
    def forward(s, z):                                          # z: (B, D, H, W)
        B, D, H, W = z.shape; zf = z.permute(0, 2, 3, 1).reshape(-1, D)
        d = (zf ** 2).sum(1, keepdim=True) - 2 * zf @ s.emb.weight.t() + (s.emb.weight ** 2).sum(1)[None]
        idx = d.argmin(1); zq = s.emb(idx)
        loss = F.mse_loss(zq, zf.detach()) + s.beta * F.mse_loss(zf, zq.detach())   # codebook term + commitment term
        zq = zf + (zq - zf).detach()                            # straight-through estimator
        return zq.reshape(B, H, W, D).permute(0, 3, 1, 2), loss, idx.reshape(B, H, W), zf.detach()
class VQAE(nn.Module):
    def __init__(s, f=4, K=256, D=32):
        super().__init__(); sizes = {2: [14], 4: [14, 7], 7: [14, 7, 4]}[f]; chs = [32, 64, 64]; enc = []; cin = 1
        for i in range(len(sizes)): enc += [nn.Conv2d(cin, chs[i], 4, 2, 1) if i < 2 else nn.Conv2d(cin, chs[i], 3, 2, 1), nn.ReLU()]; cin = chs[i]
        s.enc = nn.Sequential(*enc, nn.Conv2d(cin, D, 1)); s.vq = VQ(K, D); s.f, s.grid = f, sizes[-1]
        dec = [nn.Conv2d(D, 64, 3, 1, 1), nn.ReLU()]; c = 64
        for t, c2 in zip(sizes[-2::-1] + [28], [64, 64, 32]): dec += [nn.Upsample(size=(t, t)), nn.Conv2d(c, c2, 3, 1, 1), nn.ReLU()]; c = c2
        s.dec = nn.Sequential(*dec); s.last = nn.Conv2d(c, 1, 3, 1, 1)
    def decode(s, zq): return torch.sigmoid(s.last(s.dec(zq)))
    def forward(s, x):
        zq, vql, idx, zf = s.vq(s.enc(x)); return s.decode(zq), vql, idx, zf
class Disc(nn.Module):
    def __init__(s):
        super().__init__(); s.net = nn.Sequential(nn.Conv2d(1, 32, 4, 2, 1), nn.LeakyReLU(0.2), nn.Conv2d(32, 64, 4, 2, 1), nn.LeakyReLU(0.2), nn.Conv2d(64, 1, 3, 1, 1))
    def forward(s, x): return s.net(x)
def feats(clf, x):                                              # activations of the frozen classifier after each ReLU
    h, out = to_norm(x), []
    for i, l in enumerate(clf.net):
        h = l(h)
        if isinstance(l, nn.ReLU): out.append(h)
    return out
def sharp(x): return ((x[..., 1:, :] - x[..., :-1, :]).abs().mean() + (x[..., :, 1:] - x[..., :, :-1]).abs().mean()).item() / 2
@torch.no_grad()
def evaluate(m, clf, x01, y):
    m.eval(); rec, idxs = [], []
    for i in range(0, len(x01), 1000): r, _, idx, _ = m(x01[i:i + 1000]); rec.append(r); idxs.append(idx.flatten())
    rec = torch.cat(rec); idx = torch.cat(idxs); mse_i = ((rec - x01) ** 2).flatten(1).mean(1)
    cnt = torch.bincount(idx, minlength=m.vq.K).float(); p = cnt / cnt.sum(); ppl = torch.exp(-(p[p > 0] * p[p > 0].log()).sum()).item()
    pred = torch.cat([clf(to_norm(rec[i:i + 1000])).argmax(1) for i in range(0, len(rec), 1000)])
    return dict(mse=mse_i.mean().item(), psnr=(10 * torch.log10(1 / mse_i)).mean().item(), used=int((cnt > 0).sum()), perplexity=ppl,
                class_acc=100 * (pred == y).float().mean().item(), sharp_ratio=sharp(rec) / sharp(x01), bits=m.grid ** 2 * math.log2(m.vq.K)), rec
def train_vq(m, clf, x01, steps, seed, loss="l2", restart=False, bs=128, lr=1e-3, gan_start=1000, lam_perc=0.5):
    g = torch.Generator().manual_seed(seed); opt = torch.optim.Adam(m.parameters(), lr); sched = torch.optim.lr_scheduler.LambdaLR(opt, lambda t: 0.5 * (1 + math.cos(math.pi * t / steps)))
    if loss == "gan": D = Disc(); dopt = torch.optim.Adam(D.parameters(), lr, betas=(0.5, 0.9))
    counts = torch.zeros(m.vq.K); zlast = None
    for st in range(steps):
        m.train(); i = torch.randint(len(x01), (bs,), generator=g); x = x01[i]; r, vql, idx, zf = m(x)
        lrec = F.mse_loss(r, x)
        if loss in ("perc", "gan"):
            with torch.no_grad(): fx = feats(clf, x)
            lrec = lrec + lam_perc * sum(F.mse_loss(a, b) for a, b in zip(feats(clf, r), fx)) / len(fx)
        total = lrec + vql
        if loss == "gan" and st >= gan_start:
            lg = F.softplus(-D(r)).mean()
            gr = torch.autograd.grad(lrec, m.last.weight, retain_graph=True)[0]; gg = torch.autograd.grad(lg, m.last.weight, retain_graph=True)[0]
            lam = (gr.norm() / (gg.norm() + 1e-6)).clamp(0, 1e4).detach(); total = total + lam * lg
        opt.zero_grad(); total.backward(); opt.step(); sched.step()
        if loss == "gan" and st >= gan_start:
            dl = F.softplus(-D(x)).mean() + F.softplus(D(r.detach())).mean(); dopt.zero_grad(); dl.backward(); dopt.step()
        counts += torch.bincount(idx.flatten(), minlength=m.vq.K).float(); zlast = zf
        if restart and (st + 1) % 100 == 0 and st < 0.7 * steps:  # re-seed codes unused in the last 100 steps from recent encoder outputs
            dead = counts == 0
            if dead.any(): m.vq.emb.weight.data[dead] = zlast[torch.randint(len(zlast), (int(dead.sum()),), generator=g)]
            counts.zero_()
    return m
```

Aggregated results from `agg2.py` (3 seeds per row; the second column is f, the third K, the fourth restart on/off), and per-seed lines for the adversarial and the K = 256 and 1,024 runs from `agg3.py`:

```text
36 runs
('A', 4, 1024, 0, 'l2') n=3 mse 0.007±0.000 psnr 22.32 used 81/1024 ppl 50.4 cls 84.1±0.2 sharp 0.737±0.007 bits 490 s 1799
('A', 4, 1024, 1, 'l2') n=3 mse 0.005±0.000 psnr 23.64 used 1023/1024 ppl 634.7 cls 85.8±0.3 sharp 0.775±0.006 bits 490 s 1803
('A', 4, 16, 0, 'l2') n=3 mse 0.009±0.000 psnr 20.83 used 16/16 ppl 11.2 cls 82.2±0.4 sharp 0.702±0.007 bits 196 s 1624
('A', 4, 16, 1, 'l2') n=3 mse 0.009±0.000 psnr 20.91 used 16/16 ppl 12.4 cls 82.6±0.2 sharp 0.700±0.001 bits 196 s 1614
('A', 4, 256, 0, 'l2') n=3 mse 0.007±0.000 psnr 22.03 used 72/256 ppl 38.1 cls 84.4±0.0 sharp 0.743±0.003 bits 392 s 1662
('A', 4, 256, 1, 'l2') n=3 mse 0.006±0.000 psnr 22.98 used 256/256 ppl 181.3 cls 85.2±0.4 sharp 0.750±0.016 bits 392 s 1649
('A', 4, 64, 0, 'l2') n=3 mse 0.007±0.000 psnr 22.12 used 57/64 ppl 36.3 cls 84.0±0.4 sharp 0.730±0.005 bits 294 s 1623
('A', 4, 64, 1, 'l2') n=3 mse 0.007±0.000 psnr 22.32 used 64/64 ppl 50.6 cls 84.2±0.2 sharp 0.731±0.002 bits 294 s 1613
('B', 2, 256, 1, 'l2') n=3 mse 0.002±0.000 psnr 27.54 used 256/256 ppl 54.7 cls 87.8±0.2 sharp 0.900±0.004 bits 1568 s 1812
('B', 7, 256, 1, 'l2') n=3 mse 0.011±0.000 psnr 20.27 used 256/256 ppl 221.9 cls 77.9±0.9 sharp 0.647±0.007 bits 128 s 1426
('C', 4, 256, 1, 'gan') n=3 mse 0.221±0.356 psnr 13.12 used 254/256 ppl 166.0 cls 59.3±42.7 sharp 0.624±0.540 bits 392 s 2688
('C', 4, 256, 1, 'perc') n=3 mse 0.010±0.002 psnr 20.70 used 256/256 ppl 171.8 cls 86.0±0.5 sharp 0.905±0.003 bits 392 s 2037

A 4 256 0 l2 0 mse 0.00713 psnr 22.11 used 80 ppl 40.8 cls 84.40 sharp 0.745
A 4 256 0 l2 1 mse 0.00723 psnr 22.04 used 66 ppl 33.3 cls 84.40 sharp 0.744
A 4 256 0 l2 2 mse 0.00741 psnr 21.95 used 70 ppl 40.1 cls 84.34 sharp 0.739
A 4 256 1 l2 0 mse 0.00626 psnr 22.92 used 255 ppl 172.9 cls 85.17 sharp 0.743
A 4 256 1 l2 1 mse 0.00588 psnr 23.08 used 256 ppl 173.7 cls 85.64 sharp 0.767
A 4 256 1 l2 2 mse 0.00626 psnr 22.95 used 256 ppl 197.3 cls 84.81 sharp 0.739
A 4 1024 0 l2 0 mse 0.00684 psnr 22.41 used 84 ppl 57.9 cls 84.32 sharp 0.736
A 4 1024 0 l2 1 mse 0.00678 psnr 22.42 used 90 ppl 53.1 cls 84.24 sharp 0.745
A 4 1024 0 l2 2 mse 0.00726 psnr 22.13 used 69 ppl 40.1 cls 83.88 sharp 0.732
A 4 1024 1 l2 0 mse 0.00538 psnr 23.58 used 1024 ppl 635.9 cls 85.93 sharp 0.773
A 4 1024 1 l2 1 mse 0.00515 psnr 23.75 used 1024 ppl 634.1 cls 85.99 sharp 0.782
A 4 1024 1 l2 2 mse 0.00536 psnr 23.59 used 1020 ppl 634.0 cls 85.43 sharp 0.771
C 4 256 1 gan 0 mse 0.01391 psnr 19.07 used 255 ppl 176.1 cls 84.88 sharp 0.939
C 4 256 1 gan 1 mse 0.01683 psnr 18.20 used 256 ppl 153.8 cls 83.14 sharp 0.933
C 4 256 1 gan 2 mse 0.63280 psnr 2.11 used 251 ppl 168.0 cls 10.00 sharp 0.000
C 4 256 1 perc 0 mse 0.00943 psnr 20.91 used 256 ppl 170.2 cls 86.24 sharp 0.902
C 4 256 1 perc 1 mse 0.01191 psnr 19.81 used 255 ppl 165.7 cls 85.42 sharp 0.907
C 4 256 1 perc 2 mse 0.00856 psnr 21.37 used 256 ppl 179.6 cls 86.42 sharp 0.907
```
