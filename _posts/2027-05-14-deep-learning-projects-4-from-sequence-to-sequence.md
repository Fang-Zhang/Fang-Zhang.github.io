---
title: 'Deep Learning Projects (4/13): From Sequence to Sequence'
date: 2027-05-14 05:55:02 +1200
categories: [AI]
tags: [Deep Learning, Natural Language Processing, Sequence to Sequence, GRU, Machine Learning Projects]
---

A model can learn to transform a sequence without learning a rule that reliably applies to longer sequences. This project makes the distinction visible: a small GRU encoder–decoder learns three operations on invented words, and a rule-based program operates on the same inputs using the task specification. No translation dataset or pretrained model is involved.

On held-out combinations of two to four words, the selected model got **231 of 234** exact matches; the rule got **234 of 234**. On a separate five-word stress set, the model got **79 of 240** and the rule **240 of 240**. These are results for one seed and a deliberately small synthetic task—not evidence about natural-language translation or sequence models in general.

![Validation accuracy over 30 epochs and exact-match counts for both test sets.](/assets/pic/deep-learning-projects/part-04-training-and-results.png)

*Figure 1. A plot reconstructed directly from the saved training log and evaluation counts. The dashed line marks the validation-selected epoch, not the last epoch. Test bars show exact matches / examples.*

The [project bundle](/assets/projects/deep-learning-projects/part-04-seq2seq-bundle.zip) contains the original source, generated dataset, one already-held selected checkpoint, run records, tests and figures. The listed dependency versions describe an observed environment, not a tested clean installation.

## The task: transform a list

There are five tokens: `amber`, `blue`, `coral`, `jade`, `plum`. A command chooses one of three operations:

```text
copy    jade amber blue  →  jade amber blue
reverse jade amber blue  →  blue amber jade
sort    jade amber blue  →  amber blue jade
```

Sorting uses Python's lexicographic order. Repetitions are permitted. These are synthetic lists, not naturally occurring sentences; the operation token and every word are in the training vocabulary. A target is correct only when the entire generated sequence exactly matches the reference. A missing word is as wrong as a substituted word.

The baseline is a complete task-aware program: copy the list, swap symmetric positions for reverse, and use insertion sort for sort. This is intentionally a strong, appropriate baseline, not a straw man. The reference generator uses separate Python operations for the same specification. Consequently, agreement with the rule is an oracle-like consistency check, **not an independent validation of the specification**.

## Split by the entire input list

Generate every list of length two, three, or four over the five tokens. Shuffle these 775 lists with seed 217, then allocate 620 lists to training, 77 to validation, and 78 to test. Apply all three commands to each list **after grouping**, giving 1,860, 231, and 234 examples. No exact word list crosses these three splits, regardless of command.

A separate seed shuffles all 3,125 possible length-five lists; 80 are selected and evaluated under all three commands, producing 240 stress examples. No five-word list can occur in training, though prefixes, individual words, repeated words, and operations overlap freely. Thus the split probes unseen full combinations and one longer length—not unseen vocabulary, independent natural-language sentences, or a broad distribution shift. The held-out 2–4 set contains only one two-word list (three command examples).

The generator stores every reference in `data.json` before training. The training command loads the full file, including test labels, but uses only its training and validation portions for updates and checkpoint selection. A unit test also evaluates an **untrained** random model on the first seven test rows to check metric denominators; it does not train or select the reported model. This is not a physically isolated blind test. Saved hashes and logs document files used; they do not prove chronology or prevent repeated scoring.

## A compact encoder–decoder

The model embeds tokens into 48-dimensional vectors. The encoder reads the command and words and passes its last hidden state to a separate decoder GRU. The decoder predicts an output token at each step. This implementation uses a single fixed-size encoder state and **no attention**.

During training, the decoder receives the previous *reference* token (teacher forcing); cross-entropy ignores padding. At evaluation it instead feeds back its own highest-scoring token, beginning with `<bos>` and stopping at `<eos>` or a cap of seven decoding steps. A missing end token is recorded as `<NO_EOS>` and cannot silently count as correct. The [PyTorch sequence-to-sequence tutorial](https://docs.pytorch.org/tutorials/intermediate/seq2seq_translation_tutorial.html) illustrates the same teacher-forcing distinction; the [GRU API documentation](https://docs.pytorch.org/docs/2.5/generated/torch.nn.GRU.html) describes the recurrent layer.

The central implementation, from the accompanying `seq2seq.py`, is:

```python
class Model(nn.Module):
    def __init__(self, size=48):
        super().__init__()
        self.embedding = nn.Embedding(len(VOCAB),size,padding_idx=P)
        self.encoder = nn.GRU(size,size,batch_first=True)
        self.decoder = nn.GRU(size,size,batch_first=True)
        self.out = nn.Linear(size,len(VOCAB))
    def encode(self,src,length):
        x=pack_padded_sequence(self.embedding(src),length.cpu(),batch_first=True,enforce_sorted=False)
        _,h=self.encoder(x); return h
    def forward(self,src,length,target):
        h=self.encode(src,length)
        x,h=self.decoder(self.embedding(target[:,:-1]),h)
        return self.out(x)
```

Packed inputs prevent padding from becoming the encoder's final state. The decoder's input sequence excludes the final reference token; its predictions are compared with the reference shifted one position left, including `<eos>`. See the accompanying complete source for batching, greedy decoding, the baseline, generation, and scoring.

## Run the experiment

The recorded run used CPU-only PyTorch `2.15.0+cpu`, Python `3.14.7`, Matplotlib `3.11.2`, NumPy `2.5.4`, and Pillow `13.0.0` in an existing environment on an AMD Ryzen 9 5950X under WSL2. It used one PyTorch thread, Adam with learning rate 0.003, batch size 64, gradient clipping at 1.0, 29,291 trainable parameters, and 30 epochs. A one-epoch training-only pilot measured roughly 0.14 seconds for one epoch and got 11/231 validation matches; the full run then started from the same seed and fresh weights. The 30-epoch training loop recorded roughly 3.30 seconds, excluding Python startup; timing is hardware- and load-specific.

With those dependencies already installed, run in the directory containing the complete accompanying files:

```bash
python seq2seq.py init
python -m unittest -v
python seq2seq.py train --epochs 30 --out run
python seq2seq.py score --out run
python audit.py
python visualize.py
```

`init` regenerates the data; `train` writes the training log, best checkpoint, and a hash manifest; `score` verifies those hashes before evaluating. These commands overwrite files in their output directories. Load checkpoint files only from a trusted source. Training selects the earliest epoch with maximum validation exact matches: epoch 24, with 231/231 validation matches. Epoch 30 was not the selected checkpoint. The loop completes all 30 epochs and retains the validation history.

Eight tests passed in the existing environment. They check deterministic data construction, group separation, known transformations and baseline agreement, packed padding, gradients, greedy end-token behavior and count denominators. A separate recount checks all saved records against the specification and recomputes reported counts. A fresh-directory rerun with the same installed dependencies reproduced the saved predictions, metrics, selected epoch, and exact checkpoint tensor values; this was not a clean dependency installation. PyTorch cautions that [complete reproducibility is not guaranteed across releases or platforms](https://docs.pytorch.org/docs/2.5/notes/randomness.html).

## What happened?

| Split / operation | Model exact | Rule exact |
|---|---:|---:|
| Held-out 2–4: copy | 76/78 | 78/78 |
| Held-out 2–4: reverse | 77/78 | 78/78 |
| Held-out 2–4: sort | 78/78 | 78/78 |
| Held-out 2–4: all | 231/234 | 234/234 |
| Length 5: copy | 19/80 | 80/80 |
| Length 5: reverse | 20/80 | 80/80 |
| Length 5: sort | 40/80 | 80/80 |
| Length 5: all | 79/240 | 240/240 |

Every length-five operation is applied to the same 80 selected lists, so the 240 rows are not 240 independent source lists. All three held-out 2–4 errors occurred on four-word inputs. Of the 161 five-word errors, 72 outputs had four words and 89 had five words; all outputs emitted an end token within the cap. A four-word output is one token shorter than its reference and may also contain substitutions or ordering errors. A five-word output can still contain a wrong token or ordering. This observation does not establish *why* the model failed; changing length also changes the input distribution.

![Actual saved model and rule predictions on four selected synthetic failure cases.](/assets/pic/deep-learning-projects/part-04-actual-output.png)

*Figure 2. First saved model failure in the ordinary test set, followed by the first saved five-word failure for each command. Text is rendered from actual saved predictions; this is a reconstruction of output, not a screen recording. The examples were selected to inspect errors, not to estimate their frequency.*

The rule works on all evaluated rows because the reference and baseline implement the same closed specification. For this task, an explicit rule is simpler and more dependable than training a model. The useful lesson is not that GRUs always fail at longer sequences: a different architecture, training distribution, seed, or decoding strategy may behave differently, and none was tested here.

## Try it

1. Inspect `run/predictions.json` rather than only the aggregate score. Find a correct five-word output and compare it with a failure for the same operation.
2. In a separate output directory, run another seed or training setup **only after recording a new protocol**. The script fixes the seed in source, and editing it invalidates the existing manifest; do not overwrite the original evidence.
3. Try a new list length and measure exact matches separately. That is a new exploratory evaluation, not the untouched test reported above.

## Limits and sources

This is one compact model, one seed, and one constructed distribution. There is no attention comparison, hyperparameter sweep, confidence interval, clean installation, natural-language corpus, or production deployment. The five tokens, examples, code, plots and reference labels were created for this experiment; no external dataset or third-party image is included. The two images depict saved run data, not a live desktop capture.

Further reading: [PyTorch's seq2seq tutorial](https://docs.pytorch.org/tutorials/intermediate/seq2seq_translation_tutorial.html), [GRU reference](https://docs.pytorch.org/docs/2.5/generated/torch.nn.GRU.html), and [reproducibility note](https://docs.pytorch.org/docs/2.5/notes/randomness.html).

Next: Generating Text with a Language Model.
