---
title: "Image Models, Explained (4/7): Flow Matching Reached a Fréchet Distance of 7.4 in 8 Steps Where DDPM Sampling Needed 32, and Guidance Weight 2 Pushed Class Agreement Above That of Real Images"
date: 2027-07-23 06:00:00 +1300
categories: [Tech, AI/ML]
tags: [image models, diffusion, flow matching, latent diffusion, classifier-free guidance, series]
description: "Part 4 of 7. How diffusion, flow matching, latent space and classifier-free guidance generate images, with a measured comparison on Fashion-MNIST."
---

## Generating images by removing noise

[Part 2](/posts/image-2-image-tokenizers/) compressed images into tokens, and [Part 3](/posts/image-3-clip-contrastive-learning/) aligned images with text. Most current image generators combine the two ideas with a third: a network that turns random noise into an image over a number of steps, steered by a condition such as a class or a caption. This part covers the four building blocks and measures each on a small dataset.

![Generation experiments on Fashion-MNIST](/assets/pic/image-4-diffusion-metrics.png)
_Measured on Fashion-MNIST, 3 seeds, error bars are one standard deviation, 1,000 generated images per point. (a) Quality against the number of sampling steps. (b) Quality against diversity as the guidance weight w rises from 0 to 4. (c) Class agreement against w. (d) Cost of pixel space against latent space; in (d) the light bar is one training step and the dark bar is sampling. DDPM at 2 steps (590) and the other models at 2 steps (42 and 31) are not plotted._

## What the sources say

- **Denoising diffusion.** [Denoising Diffusion Probabilistic Models](https://arxiv.org/abs/2006.11239) train on "a weighted variational bound designed according to a novel connection between diffusion probabilistic models and denoising score matching with Langevin dynamics". The setup is "T = 1000 for all experiments", with forward-process variances "increasing linearly from β1 = 10^-4 to βT = 0.02", and the network learns to predict the noise that was added. The reported result is a "state-of-the-art FID score of 3.17" on unconditional CIFAR10.
- **Flow matching.** [Flow Matching for Generative Modeling](https://arxiv.org/abs/2210.02747) trains a continuous flow by "regressing vector fields of fixed conditional probability paths", which it calls "a simulation-free approach". Its Gaussian paths "subsume existing diffusion paths as specific instances", and it adds an optimal-transport path: "conditional OT paths are simpler than diffusion paths, forming straight line trajectories whereas diffusion paths result in curved paths". The authors report that flow matching "allows us to use fewer evaluations for sampling while retaining similar numerical error and sample quality".
- **Latent diffusion.** [High-Resolution Image Synthesis with Latent Diffusion Models](https://arxiv.org/abs/2112.10752) splits learning into "a perceptual compression stage which removes high-frequency details but still learns little semantic variation" and a second stage where "the actual generative model learns the semantic and conceptual composition of the data". An autoencoder (the Part 2 idea, with a KL or vector-quantisation regulariser) does the first stage and the diffusion model runs in its latent space. The paper finds that "LDM-{4-16} strike a good balance between efficiency and perceptually faithful results", and that "by introducing cross-attention layers into the model architecture" the model takes inputs such as text.
- **Classifier-free guidance.** [Classifier-Free Diffusion Guidance](https://arxiv.org/abs/2207.12598) trains one network with the condition randomly dropped: "we jointly train a conditional and an unconditional diffusion model, and we combine the resulting conditional and unconditional score estimates to attain a trade-off between sample quality and diversity". Its sampler uses the guided estimate (1 + w) times the conditional output minus w times the unconditional output. The paper finds "the best FID results with a small amount of guidance (w = 0.1 or w = 0.3, depending on the dataset) and the best IS result with strong guidance (w ≥ 4)".

## Experiment: how many steps, how much guidance, and what a latent space saves

**Question.** Three common choices decide how an image generator behaves: the training target and sampler (DDPM against flow matching), the guidance weight, and the space (pixels against latents). Each is measured here with a network of about 470,000 parameters.

**Data and models.** Fashion-MNIST, class-conditional. The network is a small U-Net with residual blocks, group normalisation, a sinusoidal time embedding and a class embedding, with one extra class meaning "no condition" used for 10% of training examples. Every model trains for 3,000 steps (Adam, learning rate 1e-3, cosine decay, batch 128).

- **DDPM:** the paper's setting, T = 1,000 and a linear noise schedule, with the network predicting the noise. Sampling uses the deterministic DDIM sampler with S steps spread over the 1,000.
- **Flow matching:** a straight path from noise (t = 0) to the image (t = 1), with the network predicting the velocity (image minus noise) and Euler sampling with S steps.
- **Latent flow matching:** an autoencoder with a 4-channel 7 x 7 latent (f = 4, no quantiser; test MSE 0.0032, and a frozen classifier reads 87.7% of its reconstructions correctly against 88.6% for real test images), then flow matching on the latents with a network of 484,916 parameters against 471,529 for the pixel one.
- **Guidance:** the (1 + w) form from the paper, w from 0 to 4 at 16 steps.

**Measures.** The Part 1 CNN, a frozen classifier, supplies a 128-dimensional feature for each image. The Fréchet distance between generated and real test features, as in FID but with this classifier in place of the Inception network, measures how close the generated set is to the real one. Class agreement is the share of generated images the classifier assigns to the requested class. Diversity is the mean distance between pairs of generated images of the same class divided by the same quantity for real images. One thousand images are generated per model, 100 per class. As a floor, 1,000 real training images against the test features give a Fréchet distance of 0.33, 90.1% class agreement and a diversity of 0.99.

**(a) Steps.** Fréchet distance at w = 0, lower is better:

| Sampling steps | DDPM (DDIM) | Flow matching | Latent flow matching |
|---|---|---|---|
| 2 | 589.7 | 42.0 | 30.6 |
| 4 | 39.9 ± 7.7 | 17.5 ± 1.2 | 17.5 ± 0.5 |
| 8 | 15.1 ± 1.1 | 7.4 ± 0.6 | 11.4 ± 0.4 |
| 16 | 7.7 ± 0.9 | 3.8 ± 0.3 | 8.3 ± 0.4 |
| 32 | 5.8 ± 0.5 | 2.5 ± 0.3 | 6.8 ± 0.3 |
| 64 | 5.5 ± 0.2 | 2.1 ± 0.3 | 6.0 ± 0.3 |

Flow matching is about twice as close to the real set at every step count from 4 to 64, and its 8-step result (7.4) is reached by DDPM with the DDIM sampler only at 32 steps. At 2 steps the DDPM samples are not images. Neither model reaches the real-image floor of 0.33 in 64 steps.

**(b) Guidance, 16 steps.** Fréchet distance, class agreement and diversity per weight:

| Model | w = 0 | w = 1 | w = 2 | w = 4 |
|---|---|---|---|---|
| DDPM | 7.7 / 79.9% / 0.93 | 3.6 / 95.6% / 0.84 | 7.4 / 98.5% / 0.80 | 14.9 / 99.6% / 0.76 |
| Flow matching | 3.8 / 88.0% / 0.86 | 4.4 / 97.9% / 0.77 | 8.2 / 99.5% / 0.74 | 14.4 / 99.7% / 0.71 |
| Latent flow matching | 8.3 / 82.4% / 0.84 | 8.4 / 95.6% / 0.73 | 12.2 / 98.6% / 0.67 | 17.6 / 99.6% / 0.61 |

Class agreement rises steeply with w and passes the 90.1% of real images by w = 1 to 2, while diversity falls steadily. The distance is lowest at w = 1 for DDPM and at w = 0 for flow matching, then rises. Samples that the classifier finds easier than real images are samples that are more alike each other and more typical of their class.

![Samples from DDPM and flow matching](/assets/pic/image-4-diffusion-samples.png)
_One sample per class (the ten Fashion-MNIST classes left to right), generated from the same noise (separately trained seed-0 models for this figure). Rows from the top: DDPM with 4 steps, DDPM with 16 steps, flow matching with 2 steps, flow matching with 4 steps, flow matching with 16 steps, flow matching with 16 steps and w = 4._

**(c) Cost of the latent space.** Measured on an idle machine at 8 threads:

| | Pixels (28 x 28) | Latents (4 x 7 x 7) |
|---|---|---|
| Parameters | 471,529 | 484,916 |
| One training step, batch 128 | 348 ms | 51 ms |
| One network call, batch 128 | 139.5 ms | 9.6 ms |
| 16 sampling steps for 128 images | 2,232 ms | 192 ms, with the decoder (38.7 ms) |

The latent model trains about 7 times faster per step and samples about 11.6 times faster, and pays for it in quality: a Fréchet distance of 8.3 against 3.8 at 16 steps, and 82.4% class agreement against 88.0%. The autoencoder alone loses detail (reconstruction MSE 0.0032), and the diffusion model cannot add detail the decoder is unable to draw, which is the Part 2 ceiling.

## Engineering reading

1. **Compare samplers at equal steps.** A generator's quality depends strongly on how many network calls it is given. Here flow matching at 8 steps matched DDPM at 32, and DDPM at 2 steps failed entirely. A single "quality" number without the step count says little.
2. **Guidance is a dial with a cost.** Class agreement went above that of real images at w = 2 while diversity fell by 14% to 20%. A sweep of w needs a measure of fit and a measure of diversity, and the best value depended on the model.
3. **Latents buy speed and cap quality.** A 7 to 12 times cheaper sampler is worth the loss when the budget is the limit, and the loss is set by the autoencoder as much as by the diffusion model.

## What a small team can reproduce

The nine runs (3,000 training steps and 1,000 samples per setting, all nine running at once on a 32-core CPU with no GPU) took about 2.7 hours each for the pixel models and 25 minutes for the latent ones. Training a text-conditional generator on high-resolution photographs is beyond this setup. The practical route is to use a released model and run the step-count and guidance sweeps above on it, scoring with a feature extractor that suits the target images.

## Limits

- Fashion-MNIST, 28 x 28 grayscale, 3,000 training steps. Nothing here carries over to photographs.
- The Fréchet distance uses a 128-dimensional feature from a Fashion-MNIST classifier, not Inception features, and 1,000 samples per point, so it is biased upward and only comparable with the floor stated above.
- DDPM against flow matching differs in loss, path and sampler together (DDIM against Euler), so the gap cannot be assigned to the path alone. One schedule and one sampler were tried for each.
- The latent comparison fixes the parameter count, not the compute. The convolutions at 7 x 7 give the latent network fewer operations per call; the cost table is measured, not derived. The autoencoder's own Fréchet distance was not measured separately.
- Class agreement uses the classifier that also defines the Fréchet features.
- Training times logged during the 9 concurrent runs are not comparable, so costs come from the separate idle-machine timing.
- The sample figure uses separately trained seed-0 models and is illustrative; all tables use the 9 recorded runs.

Next part: vision-language models, which connect image tokens to a language model.

## Code and output

Generator code (`diflib.py`): U-Net, DDPM and flow-matching losses, samplers with guidance, features and Fréchet distance.

```python
import math, time, numpy as np, torch, torch.nn as nn, torch.nn.functional as F
from vitlib import load, CNN
from vqlib import VQAE, to01
def temb(t, d):                                              # sinusoidal embedding of a scalar in [0, 1]
    f = torch.exp(-math.log(1000) * torch.arange(d // 2) / (d // 2)); a = t[:, None] * 1000 * f[None]; return torch.cat([a.sin(), a.cos()], 1)
class Block(nn.Module):
    def __init__(s, cin, cout, ed):
        super().__init__(); s.n1 = nn.GroupNorm(8, cin); s.c1 = nn.Conv2d(cin, cout, 3, padding=1); s.e = nn.Linear(ed, cout); s.n2 = nn.GroupNorm(8, cout); s.c2 = nn.Conv2d(cout, cout, 3, padding=1)
        s.sk = nn.Conv2d(cin, cout, 1) if cin != cout else nn.Identity()
    def forward(s, x, e):
        h = s.c1(F.silu(s.n1(x))) + s.e(e)[:, :, None, None]; return s.sk(x) + s.c2(F.silu(s.n2(h)))
class UNet(nn.Module):                                       # class-conditional; `downs` = number of 2x downsamplings (2 for 28x28 pixels, 0 for 7x7 latents)
    def __init__(s, cin=1, ch=32, downs=2, ed=64):
        super().__init__(); s.ed = ed; s.downs = downs; s.cls = nn.Embedding(11, ed); s.t = nn.Sequential(nn.Linear(ed, ed), nn.SiLU(), nn.Linear(ed, ed))   # class 10 = "no condition"
        s.inp = nn.Conv2d(cin, ch, 3, padding=1); s.dn = nn.ModuleList([Block(ch * 2 ** i, ch * 2 ** (i + 1), ed) for i in range(downs)])
        s.mid = Block(ch * 2 ** downs, ch * 2 ** downs, ed); s.up = nn.ModuleList([Block(ch * 2 ** (i + 1) + ch * 2 ** i, ch * 2 ** i, ed) for i in reversed(range(downs))])
        s.out = nn.Sequential(nn.GroupNorm(8, ch), nn.SiLU(), nn.Conv2d(ch, cin, 3, padding=1)); s.b0 = Block(ch, ch, ed) if downs == 0 else None
    def forward(s, x, t, c):
        e = s.t(temb(t, s.ed)) + s.cls(c); h = s.inp(x); sk = []
        for b in s.dn: sk.append(h); h = F.avg_pool2d(b(h, e), 2)
        h = s.mid(h, e)
        for b in s.up: h = F.interpolate(h, scale_factor=2); h = b(torch.cat([h, sk.pop()], 1), e)
        if s.b0 is not None: h = s.b0(h, e)
        return s.out(h)
BETAS = torch.linspace(1e-4, 0.02, 1000); ABAR = torch.cumprod(1 - BETAS, 0)
def loss_fn(net, kind, x, c, pdrop=0.1):
    B = len(x); c = torch.where(torch.rand(B) < pdrop, torch.full_like(c, 10), c); eps = torch.randn_like(x)
    if kind == "ddpm":
        t = torch.randint(1000, (B,)); a = ABAR[t][:, None, None, None]; xt = a.sqrt() * x + (1 - a).sqrt() * eps; return F.mse_loss(net(xt, t.float() / 1000, c), eps)
    t = torch.rand(B); tt = t[:, None, None, None]; xt = (1 - tt) * eps + tt * x; return F.mse_loss(net(xt, t, c), x - eps)    # flow matching, straight path from noise (t=0) to data (t=1)
@torch.no_grad()
def sample(net, kind, c, shape, steps, w=0.0, seed=0):
    g = torch.Generator().manual_seed(seed); x = torch.randn((len(c),) + shape, generator=g); cu = torch.full_like(c, 10)
    def guided(xx, t):
        o = net(xx, t, c)
        return o if w == 0 else (1 + w) * o - w * net(xx, t, cu)         # classifier-free guidance, (1 + w) form
    if kind == "fm":
        for i in range(steps): t = torch.full((len(c),), i / steps); x = x + guided(x, t) / steps
        return x
    ts = torch.linspace(999, 0, steps).round().long()                    # DDIM (eta = 0) on the epsilon-prediction model
    for j, tc in enumerate(ts):
        a = ABAR[tc]; ap = ABAR[ts[j + 1]] if j + 1 < len(ts) else torch.tensor(1.0); e = guided(x, torch.full((len(c),), tc.item() / 1000))
        x0 = ((x - (1 - a).sqrt() * e) / a.sqrt()).clamp(-3, 3); x = ap.sqrt() * x0 + (1 - ap).sqrt() * e
    return x
def feat(clf, x01):                                                      # 128-d feature of the frozen classifier: mean of the last conv map
    h = (x01 - 0.286) / 0.353
    for l in clf.net[:9]: h = l(h)
    return h.mean((2, 3))
def fd(a, b):                                                            # Frechet distance between two feature sets
    ma, mb = a.mean(0), b.mean(0); ca, cb = np.cov(a, rowvar=False), np.cov(b, rowvar=False); ev = np.linalg.eigvals(ca @ cb).real.clip(0)
    return float(((ma - mb) ** 2).sum() + np.trace(ca) + np.trace(cb) - 2 * np.sqrt(ev).sum())
@torch.no_grad()
def metrics(clf, x01, c, ref_feat, real01, realy):
    f = feat(clf, x01); pred = clf(((x01 - 0.286) / 0.353)).argmax(1); div = []; rdiv = []
    for k in range(10):
        a = x01[c == k].flatten(1)[:100]; r = real01[realy == k].flatten(1)[:100]; div.append(torch.pdist(a).mean().item()); rdiv.append(torch.pdist(r).mean().item())
    return dict(fd=fd(f.numpy(), ref_feat), class_acc=100 * (pred == c).float().mean().item(), div_ratio=float(np.mean(div) / np.mean(rdiv)))
```

Aggregated results from `agg5.py` and timing from `dif_timing.py` (ddpm, fm and lfm are DDPM, flow matching and latent flow matching):

```text
9 jobs
ddpm n=3 params 471529 train_s(median, concurrent) 9744 final_loss 0.0367±0.0083 
   steps  2 w 0  fd 589.7±19.4  class_acc 24.4±2.7  div_ratio 1.73±0.02
   steps  4 w 0  fd 39.9±7.7  class_acc 80.2±1.2  div_ratio 0.72±0.04
   steps  8 w 0  fd 15.1±1.1  class_acc 79.9±1.1  div_ratio 0.83±0.01
   steps 16 w 0  fd 7.7±0.9  class_acc 79.9±1.7  div_ratio 0.93±0.01
   steps 16 w 1  fd 3.6±0.2  class_acc 95.6±0.7  div_ratio 0.84±0.01
   steps 16 w 2  fd 7.4±0.5  class_acc 98.5±0.8  div_ratio 0.80±0.01
   steps 16 w 4  fd 14.9±0.6  class_acc 99.6±0.4  div_ratio 0.76±0.01
   steps 32 w 0  fd 5.8±0.5  class_acc 80.5±1.6  div_ratio 0.97±0.01
   steps 64 w 0  fd 5.5±0.2  class_acc 80.2±1.8  div_ratio 0.99±0.01
fm n=3 params 471529 train_s(median, concurrent) 9774 final_loss 0.2351±0.0049 
   steps  2 w 0  fd 42.0±1.2  class_acc 85.4±2.0  div_ratio 0.40±0.00
   steps  4 w 0  fd 17.5±1.2  class_acc 89.2±1.2  div_ratio 0.63±0.00
   steps  8 w 0  fd 7.4±0.6  class_acc 88.7±1.7  div_ratio 0.79±0.00
   steps 16 w 0  fd 3.8±0.3  class_acc 88.0±1.0  div_ratio 0.86±0.01
   steps 16 w 1  fd 4.4±0.4  class_acc 97.9±0.5  div_ratio 0.77±0.00
   steps 16 w 2  fd 8.2±0.4  class_acc 99.5±0.3  div_ratio 0.74±0.00
   steps 16 w 4  fd 14.4±0.4  class_acc 99.7±0.1  div_ratio 0.71±0.01
   steps 32 w 0  fd 2.5±0.3  class_acc 87.4±1.1  div_ratio 0.90±0.01
   steps 64 w 0  fd 2.1±0.3  class_acc 86.9±1.2  div_ratio 0.93±0.01
lfm n=3 params 484916 train_s(median, concurrent) 1496 final_loss 0.3502±0.0297 ae_mse 0.0032±0.0001 ae_class_acc 87.7±0.2
   steps  2 w 0  fd 30.6±1.3  class_acc 82.2±0.5  div_ratio 0.47±0.01
   steps  4 w 0  fd 17.5±0.5  class_acc 83.3±1.0  div_ratio 0.68±0.00
   steps  8 w 0  fd 11.4±0.4  class_acc 83.0±1.2  div_ratio 0.78±0.00
   steps 16 w 0  fd 8.3±0.4  class_acc 82.4±1.1  div_ratio 0.84±0.00
   steps 16 w 1  fd 8.4±0.3  class_acc 95.6±1.1  div_ratio 0.73±0.01
   steps 16 w 2  fd 12.2±0.8  class_acc 98.6±0.8  div_ratio 0.67±0.01
   steps 16 w 4  fd 17.6±2.3  class_acc 99.6±0.6  div_ratio 0.61±0.01
   steps 32 w 0  fd 6.8±0.3  class_acc 82.2±1.0  div_ratio 0.87±0.00
   steps 64 w 0  fd 6.0±0.3  class_acc 81.8±0.8  div_ratio 0.89±0.00

real train 1000 (100/class) vs test: {'fd': 0.413, 'class_acc': 89.4, 'div_ratio': 0.991}
real train 1000 (100/class) vs test: {'fd': 0.319, 'class_acc': 89.5, 'div_ratio': 0.996}
real train 1000 (100/class) vs test: {'fd': 0.26, 'class_acc': 91.3, 'div_ratio': 0.992}
pixel train ms/step 348.0  forward ms/batch(128) 139.5
latent train ms/step 51.2  forward ms/batch(128) 9.6
decoder ms/batch(128) 38.7
```
