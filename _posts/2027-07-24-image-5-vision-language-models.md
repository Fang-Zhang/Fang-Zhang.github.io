---
title: "Image Models, Explained (5/7): A Small Vision-Language Model Reached Its Encoder's Ceiling of 88.5 Percent Per Item With 16 Image Tokens, Fell to 39 Percent With 1, and Did Not Learn to Count"
date: 2027-07-24 06:00:00 +1300
categories: [Tech, AI/ML]
tags: [image models, vision-language models, LLaVA, adapters, multimodal, series]
description: "Part 5 of 7. How a vision encoder is connected to a language model, and what a small CPU experiment shows about image tokens, connectors and training stages."
---

## From image features to a language model's input

[Part 3](/posts/image-3-clip-contrastive-learning/) aligned an image encoder with a text encoder. A vision-language model (VLM) goes one step further: the image becomes a sequence of tokens placed in front of a language model's text, and the language model answers questions about it. The piece that makes this possible is small. A vision encoder produces features, a connector maps them into the language model's embedding space, and the language model treats them like extra words. This part covers that design and measures which of its choices matter at small scale.

![Vision-language experiments on 2 x 2 Fashion-MNIST grids](/assets/pic/image-5-vlm-experiments.png)
_Measured on 2 x 2 grids of Fashion-MNIST items, 3 seeds, 2,000 test grids, error bars and dots show seeds. (a) Items named correctly against the number of image tokens, for two connector types. (b) The same measure with parts of the training recipe removed. (c) Accuracy on counting questions._

## What the sources say

- **LLaVA.** [Visual Instruction Tuning](https://arxiv.org/abs/2304.08485) uses "the pre-trained CLIP visual encoder ViT-L/14", whose grid features are converted by "a trainable projection matrix W" into "language embedding tokens Hv, which have the same dimensionality as the word embedding space in the language model", so that a simple linear layer connects the two. Training has two stages. In Stage 1, "we keep both the visual encoder and LLM weights frozen" and train the projection only on 595K filtered image-text pairs, which "can be understood as training a compatible visual tokenizer for the frozen LLM". In Stage 2, "we always keep the visual encoder weights frozen, and continue to update both the pre-trained weights of the projection layer and LLM". The instruction data came from language-only GPT-4: "158K unique language-image instruction-following samples", of which 58K are conversations, 23K detailed descriptions and 77K complex reasoning. The question types it asked GPT-4 to cover include "counting the objects", "object locations" and "relative positions between objects".
- **LLaVA-1.5.** [Improved Baselines with Visual Instruction Tuning](https://arxiv.org/abs/2310.03744) reports that "the fully-connected vision-language connector in LLaVA is surprisingly powerful and data-efficient", changes it to "an MLP projection" on a higher-resolution CLIP encoder, and adds academic VQA data with response-format prompts. The 13B model "uses merely 1.2M publicly available data, and finishes full training in ∼1 day on a single 8-A100 node". The paper also lists "scaling to higher resolution inputs, compositional capabilities, and model hallucination" as open problems.

## Experiment: what a connector needs in order to carry an image

**Question.** Four design choices appear in these papers: how many image tokens the language model sees, what the connector is (linear or MLP), whether an alignment stage with a frozen language model comes first, and whether the language model is pretrained on text. Each is varied here at small scale.

**Task.** Four random Fashion-MNIST items are tiled into a 56 x 56 grid. The model answers three kinds of question in a 30-word vocabulary:

- *describe*: name the four items, top left to bottom right.
- *position*: what is at the top left (or top right, bottom left, bottom right)?
- *count*: how many of a named class are in the grid? The answer is a number word from zero to four.

**Model.** The vision encoder is frozen: the first three convolution layers of the CNN from Part 1 (trained on single 28 x 28 images), giving a 14 x 14 map of 128 channels, average-pooled to g x g cells, so the language model receives g x g image tokens. A connector, either one linear layer (16,512 parameters) or a two-layer MLP (33,024), maps each 128-dimensional token to the language model's 128 dimensions. The language model is a 4-layer decoder-only transformer with 805,376 parameters. The image tokens come first, then the question, then the answer, and the loss covers the answer only.

**Training recipe, following the two stages above.**
1. *Text-only pretraining* (2,000 steps): the language model sees the question and answer format with random class names and no image, so it learns the format and nothing about any image.
2. *Alignment stage* (1,500 steps): the connector alone is trained on *describe* with the language model frozen.
3. *Instruction stage* (4,000 steps): connector and language model are trained together on all three question types.

All stages use batch 64, AdamW and a cosine schedule, and the encoder stays frozen throughout. Answers are decoded greedily, and "describe" is scored per item and as an exact match of all four.

**Reference ceilings.** The encoder itself limits the task. Running the CNN on each quadrant separately gives 88.5% per item, 61.3% for all four items together, and 87.5% on the count questions answered from its own labels. A model with no image gets about 10% per item, and 51.6% on counting by always answering the common answer.

**(a) Image tokens and connector.** After the instruction stage, mean of 3 seeds:

| Image tokens | Connector | Per item | All four | Position | Count |
|---|---|---|---|---|---|
| 1 | linear | 39.1% | 5.6% | 40.9% | 68.4% |
| 1 | MLP | 39.5% | 5.3% | 41.5% | 68.5% |
| 4 | linear | 85.1% | 51.6% | 85.1% | 64.9% |
| 4 | MLP | 84.8% | 51.2% | 84.6% | 65.0% |
| 16 | linear | 88.5% | 61.3% | 88.6% | 66.9% |
| 16 | MLP | 88.3% | 60.3% | 88.0% | 71.1% |
| 49 | linear | 88.9% | 62.1% | 88.9% | 60.9% |
| 49 | MLP | 88.7% | 61.5% | 88.7% | 72.0% |

One token cannot say where things are, so a single pooled feature identifies only part of the grid (39%). With 4 tokens, each token covers one quadrant, and accuracy is 85%. With 16 or more tokens the model matches the encoder's ceiling of 88.5% per item and 61.3% for all four. The linear and MLP connectors differ by less than the spread between seeds.

**(b) Which part of the recipe matters** (MLP connector, 16 tokens, per item):

| Variant | Per item |
|---|---|
| Full recipe | 88.3% |
| No alignment stage | 88.5% |
| No text pretraining | 88.3% |
| Language model frozen during the instruction stage | 30.6% |
| Random, untrained encoder | 52.9% (seeds: 28%, 68%, 63%) |
| No image | 9.8% |

Removing the alignment stage or the text pretraining changed nothing measurable. The alignment stage alone, with the language model frozen, reached only 23.2% per item at 16 tokens, so the frozen small language model could not read the connector's output. Training the language model together with the connector is what closed the gap. A random encoder is unreliable, with one seed at 28% and two near 65%.

**(c) Counting.** None of the settings learned to count: accuracy ranged from 61% to 72% against 51.6% for no image and 87.5% for the encoder's own labels, and it varied by up to 12 points between seeds of one setting. A single token reached 68%, which suggests that most of the gain over the no-image prior comes from knowing which classes are present and not from counting; this was not tested directly. Position questions need one cell to be read; counting needs all four cells compared against a named class, and 4,000 steps were not enough for that at this size.

## Engineering reading

1. **The token count sets what can be asked.** A question about where something is needs tokens that keep the layout. Pooling to one vector discarded exactly that, and the connector type could not recover it.
2. **The encoder is the ceiling.** Once the language model had 16 tokens, per-item accuracy equalled the encoder's own accuracy. Improving the answers further means improving the encoder or its resolution, in line with the high-resolution work the LLaVA-1.5 paper lists as an open problem.
3. **A simple connector is enough here.** The linear and MLP connectors tied in every setting of (a), as the LLaVA-1.5 paper's "surprisingly powerful" description of a fully-connected connector would suggest, although this test was too small to separate them.
4. **Compositional questions are the weak spot.** Counting fell far below perception in this experiment, which matches the paper's mention of compositional capabilities as open.

## What a small team can reproduce

All 39 runs used a 32-core CPU with no GPU, 13 runs at a time with 2 threads each. A 13B model trained on 1.2M examples in a day on eight A100 GPUs is out of range, as are real photographs. What fits is a frozen released encoder and a small trainable connector on a small language model, measured with questions whose answers can be checked automatically, as above.

## Limits

- Synthetic 2 x 2 grids of 28 x 28 grayscale items, a 30-word vocabulary, and a language model trained from scratch. The conclusions about frozen language models do not carry over to a large pretrained language model, which already reads text well.
- The "text pretraining" here teaches answer format only, with random classes. It is not comparable to pretraining on the web.
- The alignment stage used 1,500 steps and the instruction stage 4,000; longer training might change the finding that the alignment stage added nothing, and might let counting be learned.
- The encoder is a CNN trained on classification, not a contrastive image-text model as in LLaVA.
- Position ceiling (88.5%) is the per-item figure for the encoder, as the position question was not measured separately on the encoder alone.
- Seeds vary a lot on counting and for the random encoder; three seeds cannot rank settings whose means lie within the error bars.

Next part: documents, charts and OCR, where vision-language models are used in practice.

## Code and output

Model code (`vlmlib.py`): vocabulary, question and answer construction, the language model, the connector and the vision-language model with greedy decoding.

```python
import math, numpy as np, torch, torch.nn as nn, torch.nn.functional as F
from vitlib import load, CNN
CLS = ["tshirt", "trouser", "pullover", "dress", "coat", "sandal", "shirt", "sneaker", "bag", "boot"]
NUM = ["zero", "one", "two", "three", "four"]; POS = ["top left", "top right", "bottom left", "bottom right"]
WORDS = ["<pad>", "<sep>", "<eos>", "describe", "what", "is", "at", "the", "top", "bottom", "left", "right", "how", "many", "?"] + CLS + NUM
V = {w: i for i, w in enumerate(WORDS)}; PADI, SEP, EOS = 0, 1, 2
def tok(s): return [V[w] for w in s.split()]
def make_batch(y, kind, g):   # y: (B,4) class ids of the 2x2 grid (tl, tr, bl, br). Returns question ids, answer ids (lists)
    qs, ans = [], []
    for row in y.tolist():
        k = kind if kind != "mix" else ["desc", "pos", "count"][g.integers(3)]
        if k == "desc": qs.append(tok("describe")); ans.append([V[CLS[c]] for c in row])
        elif k == "pos": p = g.integers(4); qs.append(tok("what is at the " + POS[p] + " ?")); ans.append([V[CLS[row[p]]]])
        else: c = row[g.integers(4)] if g.random() < 0.5 else g.integers(10); qs.append(tok("how many " + CLS[c] + " ?")); ans.append([V[NUM[row.count(c)]]])
    return qs, ans
def pad(seqs, L): return torch.tensor([s + [PADI] * (L - len(s)) for s in seqs])
class LM(nn.Module):
    def __init__(s, d=128, L=4, maxlen=64):
        super().__init__(); s.d = d; s.emb = nn.Embedding(len(WORDS), d); s.pos = nn.Embedding(maxlen, d)
        s.tr = nn.TransformerEncoder(nn.TransformerEncoderLayer(d, 4, 4 * d, 0.0, batch_first=True, norm_first=True, activation="gelu"), L); s.ln = nn.LayerNorm(d)
    def forward(s, e):   # e: (B,T,d) input embeddings
        T = e.shape[1]; h = e + s.pos(torch.arange(T))[None]; m = torch.triu(torch.full((T, T), float("-inf")), 1)
        return F.linear(s.ln(s.tr(h, mask=m)), s.emb.weight)
class Enc(nn.Module):     # frozen conv encoder: 56x56 grid -> g*g tokens of 128 dims
    def __init__(s, clf, g):
        super().__init__(); s.f = nn.Sequential(*list(clf.net[:8])); s.g = g
        for p in s.parameters(): p.requires_grad = False
    def forward(s, x): return F.adaptive_avg_pool2d(s.f(x), s.g).flatten(2).transpose(1, 2)
class VLM(nn.Module):
    def __init__(s, clf, g, conn, d=128):
        super().__init__(); s.enc = Enc(clf, g); s.g = g; s.lm = LM(d)
        s.adapter = None if g == 0 else (nn.Linear(128, d) if conn == "linear" else nn.Sequential(nn.Linear(128, d), nn.GELU(), nn.Linear(d, d)))
    def build(s, x, q, a):
        B = len(q); parts = []
        if s.g and x is not None: parts.append(s.adapter(s.enc(x)))
        nv = parts[0].shape[1] if parts else 0; qa = [qq + [SEP] + aa + [EOS] for qq, aa in zip(q, a)]; L = max(map(len, qa)); ids = pad(qa, L); parts.append(s.lm.emb(ids))
        return torch.cat(parts, 1), ids, nv, [len(qq) + 1 for qq in q]
    def loss(s, x, q, a):
        e, ids, nv, qlen = s.build(x, q, a); lo = s.lm(e)[:, :-1]; tgt = torch.full((len(q), e.shape[1]), -100); tgt[:, nv:] = torch.where(ids == PADI, -100, ids)
        for i, ql in enumerate(qlen): tgt[i, nv:nv + ql] = -100
        return F.cross_entropy(lo.reshape(-1, lo.shape[-1]), tgt[:, 1:].reshape(-1), ignore_index=-100)
    @torch.no_grad()
    def generate(s, x, q, n):
        B = len(q); parts = []
        if s.g: parts.append(s.adapter(s.enc(x)))
        L = max(map(len, q)) + 1; ids = pad([qq + [SEP] for qq in q], L)   # right-pad: handle by per-row positions
        out = []; cur = [qq + [SEP] for qq in q]
        for _ in range(n):
            ml = max(map(len, cur)); e = torch.cat(parts + [s.lm.emb(pad(cur, ml))], 1); lo = s.lm(e)
            nv = parts[0].shape[1] if s.g else 0; last = torch.tensor([nv + len(c) - 1 for c in cur]); nxt = lo[torch.arange(B), last].argmax(-1).tolist()
            out.append(nxt); cur = [c + [t] for c, t in zip(cur, nxt)]
        return [[out[j][i] for j in range(n)] for i in range(B)]
def tile(x, idx):   # x: (N,1,28,28); idx: (B,4) -> (B,1,56,56)
    t = x[idx]; return torch.cat([torch.cat([t[:, 0], t[:, 1]], 3), torch.cat([t[:, 2], t[:, 3]], 3)], 2)
```

Aggregated results from `agg6.py` (the `frozenlm` row repeats the alignment-stage columns of `mlp_g4`, since both share the same first two stages):

```text
39 jobs
ceiling (per-cell CNN on each quadrant): {'cell': 88.5, 'all4': 61.3, 'count': 87.5}
linear_g1    n=3 lm 805376 adapter 16512 | stage1 cell 8.8±0.7 desc 0.0±0.0 | stage2 cell 39.1±6.9 desc 5.6±2.9 pos 40.9±7.0 count 68.4±2.8 | 3948s
linear_g2    n=3 lm 805376 adapter 16512 | stage1 cell 9.9±0.7 desc 0.0±0.0 | stage2 cell 85.1±0.5 desc 51.6±1.4 pos 85.1±0.6 count 64.9±12.2 | 4323s
linear_g4    n=3 lm 805376 adapter 16512 | stage1 cell 17.6±3.5 desc 0.0±0.1 | stage2 cell 88.5±0.2 desc 61.3±0.7 pos 88.6±0.1 count 66.9±4.5 | 4991s
linear_g7    n=3 lm 805376 adapter 16512 | stage1 cell 22.1±0.5 desc 0.1±0.1 | stage2 cell 88.9±0.3 desc 62.1±0.6 pos 88.9±0.5 count 60.9±11.1 | 5762s
mlp_g1       n=3 lm 805376 adapter 33024 | stage1 cell 10.3±1.5 desc 0.0±0.0 | stage2 cell 39.5±1.2 desc 5.3±0.4 pos 41.5±1.0 count 68.5±1.4 | 4337s
mlp_g2       n=3 lm 805376 adapter 33024 | stage1 cell 10.9±4.5 desc 0.0±0.0 | stage2 cell 84.8±0.7 desc 51.2±1.7 pos 84.6±1.1 count 65.0±0.3 | 4323s
mlp_g4       n=3 lm 805376 adapter 33024 | stage1 cell 23.2±2.2 desc 0.2±0.1 | stage2 cell 88.3±0.2 desc 60.3±0.5 pos 88.0±0.4 count 71.1±8.9 | 5016s
mlp_g7       n=3 lm 805376 adapter 33024 | stage1 cell 26.8±1.0 desc 0.2±0.1 | stage2 cell 88.7±0.2 desc 61.5±0.5 pos 88.7±0.3 count 72.0±4.5 | 5786s
nostage1     n=3 lm 805376 adapter 33024 | stage2 cell 88.5±0.2 desc 61.1±0.8 pos 87.9±0.3 count 62.2±5.1 | 4628s
nopretrain   n=3 lm 805376 adapter 33024 | stage2 cell 88.3±0.1 desc 60.3±0.3 pos 88.1±0.1 count 69.4±5.7 | 4364s
frozenlm     n=3 lm 805376 adapter 33024 | stage1 cell 23.2±2.2 desc 0.2±0.1 | stage2 cell 30.6±4.1 desc 0.4±0.3 pos 27.7±2.6 count 50.5±1.5 | 4744s
randenc      n=3 lm 805376 adapter 33024 | stage1 cell 10.1±0.4 desc 0.0±0.0 | stage2 cell 52.9±21.9 desc 12.3±10.4 pos 47.9±27.8 count 53.1±2.2 | 5027s
noimage      n=3 lm 805376 adapter 0 | stage2 cell 9.8±0.4 desc 0.0±0.0 pos 9.4±0.5 count 51.6±0.0 | 1927s
```
