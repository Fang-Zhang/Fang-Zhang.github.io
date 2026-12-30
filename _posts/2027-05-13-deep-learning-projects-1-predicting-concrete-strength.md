---
title: 'Deep Learning Projects (1/13): Predicting Concrete Strength'
date: 2027-05-13 05:55:02 +1200
categories: [AI]
tags: [Deep Learning, PyTorch, Regression, Machine Learning Projects]
---

**Where this sits: 1/13** - This first project builds a complete tabular regression experiment: from real measurements and a leakage-aware split to a trained neural network, baselines, saved predictions, and an honest error analysis. Later projects move into language, vision, audio, and interactive environments.

1. Predicting with a Neural Network
2. Learning Word Embeddings
3. Building a Question-Answering System
4. From Sequence to Sequence
5. Generating Text with a Language Model
6. Recognizing Speech
7. Recognizing Handwritten Digits
8. Detecting Objects in Images
9. Learning Image Similarity
10. Generating Image Captions
11. Estimating 3D Pose from 2D
12. Translating Images with GANs
13. Training a Deep Reinforcement Learning Agent

![A conceptual map showing tabular regression as the first project in a 13-part deep learning series](/assets/pic/deep-learning-projects/part-01-series-position.png)

*Series map: an original conceptual illustration, not an experimental result.*

## The project: predict a number, then examine the misses

Given a concrete mixture and its age, can a small neural network predict its measured compressive strength? Here the input is eight numbers: seven ingredient quantities and age. The output is one number, strength in megapascals (MPa). We will compare a training-set mean, ordinary linear regression, and a multilayer perceptron (MLP) using the same split.

The project is educational. It is not a construction-design tool, and its predictions must not be used to approve concrete or structures. One dataset and one fixed grouped split cannot establish performance in a new laboratory, on a future production batch, or in a different setting.

[Download the complete project bundle](/assets/projects/deep-learning-projects/part-01-concrete-regression.zip). It contains the executable source, converted data, tests, and experiment evidence. The excerpts below are from `project.py`; the full implementation is in the bundle.

## 1. Start with measurements, not an invented dataset

The data is I-Cheng Yeh's [Concrete Compressive Strength dataset](https://archive.ics.uci.edu/dataset/165/concrete%2Bcompressive%2Bstrength), distributed by the UCI Machine Learning Repository. It contains 1,030 observations. Seven features describe cement, blast furnace slag, fly ash, water, superplasticizer, coarse aggregate, and fine aggregate in kg/m³; the eighth is age in days. The target is compressive strength in MPa.

**Attribution and changes:** I-Cheng Yeh (1998), *Concrete Compressive Strength* [Dataset], UCI Machine Learning Repository, [DOI: 10.24432/C5PK67](https://doi.org/10.24432/C5PK67), licensed under [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/). The project converts the original spreadsheet to `concrete.csv`, replaces its headers with concise column names, and serializes the numeric values as CSV; the original row order and all nine numeric columns are preserved. No measurements were filtered or modified. The dataset creator does not endorse this project.

The included conversion test compares every numeric cell with the original workbook. The original source ZIP has SHA-256 `dad85d14de8aee4e07479daa774e6b569a313715b71a3b92c95a07cf91c2c9a7`; the converted CSV has SHA-256 `008f7144dfe327fba27b04a483545f37c54f060efa74fe709e80f1dbc3661674`.

![Histograms of cement content and measured compressive strength in the training split](/assets/pic/deep-learning-projects/part-01-training-data.png)

*Actual training observations: cement content on the left and target strength on the right. These are separate distributions, not a plot of cement against strength.*

A practical caution appears immediately: age is an input, not a promise that a measurement of strength is available when the model would be used. The prediction question is conditional on knowing the stated mixture and age. If those quantities are not available at the intended decision time, this input specification is not suitable.

## 2. Split by recipe before fitting anything

A random row split can put the same mixture in both training and evaluation, perhaps at different ages. That would make the evaluation less informative about unseen recipes. Here, a **recipe group** is exact equality of the seven observed ingredient values; age is deliberately excluded. All rows in one group go to the same partition.

The dataset contains 428 exact recipe groups. Of these, 182 occur more than once, accounting for 784 observations. A seeded `GroupShuffleSplit` first holds out 20% of groups for test; a second holds out 25% of the remaining groups for validation. Group proportions do not guarantee exact row proportions:

| Partition | Observations | Exact recipe groups |
|---|---:|---:|
| Training | 622 | 256 |
| Validation | 214 | 86 |
| Test | 194 | 86 |

This is the actual split code, including the two seeds:

```python
def recipe_groups(x):
    # Exact observed seven-ingredient values; age deliberately excluded.
    return np.unique(x[:, :7], axis=0, return_inverse=True)[1]

def make_split(a):
    groups = recipe_groups(a[:, :8]); indices = np.arange(len(a))
    trainval, test = next(GroupShuffleSplit(n_splits=1, test_size=CONFIG['test_fraction'],
        random_state=CONFIG['seed']).split(indices, groups=groups))
    tr, va = next(GroupShuffleSplit(n_splits=1, test_size=CONFIG['validation_fraction_of_remainder'],
        random_state=CONFIG['seed'] + 1).split(trainval, groups=groups[trainval]))
    return {'train': sorted(trainval[tr].tolist()), 'validation': sorted(trainval[va].tolist()),
            'test': sorted(test.tolist())}
```

The configuration sets `seed=1729`, `test_fraction=0.20`, and `validation_fraction_of_remainder=0.25`. The project checks that all rows appear exactly once and that the recipe groups are disjoint, and saves the zero-based data-row IDs in `run/split.json`.

Exact grouping is a useful safeguard, not proof of independence. Rounding can put near-identical mixtures in different groups; shared batches, laboratories, or unrecorded dependencies may cross partitions. This is neither a chronological nor a geographic split, and it is not external validation.

## 3. Fit preprocessing on training rows only

The network benefits from bringing the input features and target onto comparable scales. The important detail is *where the means and standard deviations come from*: only the training subset. Validation and test rows are transformed using those training-derived statistics, not statistics fitted to themselves. The [scikit-learn guide to common pitfalls](https://scikit-learn.org/stable/common_pitfalls.html) discusses why fitting preprocessing before a split can leak information.

Here is the start of the actual fitting function:

```python
def fit(data):
    if (OUT/'freeze.json').exists() or (OUT/'pilot.json').exists():
        raise RuntimeError('pilot or frozen run exists; do not overwrite')
    setup(); a, s = checked_split(data)
    # Only training and validation rows are accessed for fitting and pilot evaluation.
    tr, va = a[s['train']], a[s['validation']]
    xs = StandardScaler().fit(tr[:, :8]); ys = StandardScaler().fit(tr[:, 8:9])
    xt = torch.tensor(xs.transform(tr[:, :8]), dtype=torch.float32)
    yt = torch.tensor(ys.transform(tr[:, 8:9]), dtype=torch.float32)
    xv = torch.tensor(xs.transform(va[:, :8]), dtype=torch.float32)
    net = model(); opt = torch.optim.Adam(net.parameters(), lr=CONFIG['learning_rate'])
    generator = torch.Generator().manual_seed(CONFIG['seed'])
    best = float('inf'); best_epoch = 0; stale = 0; history = []; pred_history = []
```

`xs` scales the eight inputs; `ys` scales the target. During validation, the model's output is transformed back into MPa for reporting. At evaluation, the implementation fits equivalent scalers again from the same training rows and loads the frozen checkpoint. The linear baseline is fitted on unscaled training inputs; it is ordinary least squares. The constant baseline predicts the training-target mean for every row.

The comment in the excerpt needs a qualification: `checked_split` loads the complete CSV, including test labels, into memory before returning. The pilot then selects only training and validation rows for fitting and calculating predictions and metrics; it does not calculate test predictions or test metrics.

## 4. Train a small network and select a checkpoint

The model is deliberately small:

```python
def model():
    return nn.Sequential(nn.Linear(8, 32), nn.ReLU(), nn.Linear(32, 16), nn.ReLU(), nn.Linear(16, 1))
```

It maps eight inputs through hidden layers of 32 and 16 units, with ReLU nonlinearities, to one scaled strength prediction. Training uses Adam at learning rate 0.01, a batch size of 64, at most 500 epochs, and CPU seed 1729. The loss is mean squared error (MSE) on the scaled target. In each batch, `zero_grad()` clears accumulated gradients, `backward()` computes gradients, and `step()` updates model parameters.

The following is the actual loop and checkpoint rule. Validation MSE must improve by more than `0.00001` on the scaled target to replace the saved checkpoint; 60 consecutive epochs without such an improvement end training.

```python
    for epoch in range(1, CONFIG['max_epochs'] + 1):
        net.train()
        for idx in torch.randperm(len(xt), generator=generator).split(CONFIG['batch_size']):
            opt.zero_grad(); loss = ((net(xt[idx])-yt[idx])**2).mean(); loss.backward(); opt.step()
        net.eval()
        with torch.no_grad():
            train_scaled_mse = ((net(xt)-yt)**2).mean().item()
            pv_scaled = net(xv).numpy().reshape(-1,1)
        pv = ys.inverse_transform(pv_scaled).ravel()
        vmse = float(np.mean((pv_scaled - ys.transform(va[:,8:9]))**2))
        history.append([epoch, train_scaled_mse, vmse]); pred_history.append(pv.copy())
        if vmse < best - CONFIG['improvement_min_mse_scaled']:
            best, best_epoch, stale = vmse, epoch, 0
            torch.save(net.state_dict(), OUT/'selected_model.pt')
        else:
            stale += 1
        if stale >= CONFIG['patience']:
            break
```

In the saved run, the selected checkpoint was **epoch 81**. Training continued through **epoch 141** while the patience counter ran out. The model evaluated on the test set is the saved epoch-81 checkpoint, not the last epoch. Only training and validation outcomes were used in the pilot; no test prediction or test metric was computed at that stage.

![Training and validation scaled mean squared error by epoch, with the selected checkpoint marked at epoch 81](/assets/pic/deep-learning-projects/part-01-learning-curves.png)

*Actual saved learning curves. MSE is in squared training-target standard deviations, not MPa²; the dashed line marks the selected checkpoint. Optimization continued to epoch 141.*

The training curve remains below the validation curve. That gap is a reason to inspect generalization rather than relying on training loss; it is not, on its own, a guarantee about performance elsewhere.

## 5. Watch the recorded validation predictions change

<video controls preload="metadata" width="900"><source src="/assets/video/deep-learning-projects/part-01-training-progression.mp4" type="video/mp4">Your browser does not support embedded video.</video>

*This 9.5-second animation plots actual validation predictions and validation losses saved after selected training epochs. It is a visualization assembled from recorded experiment data, not live footage or interpolated predictions. The dashed marker identifies the retrospectively selected epoch 81; the final frame is epoch 141, not the evaluated checkpoint. The diagonal marks perfect prediction.*

Each plotted point compares one validation observation with the model's prediction at that recorded epoch. The right panel traces validation loss up to that point. The animation uses 19 frames at two frames per second, including epochs 81 and 141. At epoch 1 the loss trace has only one point, so its connecting line is not yet visible.

## 6. Freeze first, then evaluate the held-out split

Before test inference, `freeze` records hashes of the data, source, split, configuration, pilot history, and selected model. Its saved phrase “before first test access” is imprecise: as noted above, the entire CSV was loaded earlier. The supported distinction is that no test predictions or metrics were computed in the pilot. The evaluation stage checks the record and creates an exclusive attempt marker **before** computing held-out predictions. A second ordinary invocation is refused; even a failed attempt consumes the marker. It is an accident-prevention guard, not a tamper-proof system or a way to make repeated experiments on the same public test set independent. The saved files document this run; they cannot prove that no other experiment ever used this public dataset.

The held-out results use mean absolute error (MAE), the average absolute prediction error in MPa, and root mean squared error (RMSE), which gives larger errors more weight. Lower is better for each metric on this particular split. The saved measurements are rounded to three decimal places here:

| Model | Validation MAE (MPa) | Validation RMSE (MPa) | Test MAE (MPa) | Test RMSE (MPa) |
|---|---:|---:|---:|---:|
| Training mean | 12.104 | 15.375 | 13.112 | 15.858 |
| Linear regression | 8.471 | 11.039 | 8.786 | 10.899 |
| MLP, selected epoch 81 | 4.138 | 5.633 | 5.381 | 7.946 |

On these 194 held-out observations, the MLP had lower MAE and RMSE than both baselines. This is an observed comparison on one fixed split, not a claim that neural networks are generally superior, a confidence interval, or statistical certainty about future mixtures. The validation outcomes select the MLP checkpoint; the test results are a separate final comparison, not another tuning target.

![Held-out observed versus predicted strength and residuals for the selected neural network](/assets/pic/deep-learning-projects/part-01-test-predictions.png)

*Actual held-out predictions from the epoch-81 model. Left: the dashed diagonal is perfect prediction. Right: residual means prediction minus observation; the dashed horizontal line is zero error.*

The scatter makes the averages less comforting. The largest absolute held-out error is about **41.1 MPa**: a zero-based CSV data row 828 with observed strength **74.987 MPa** was predicted at approximately **33.888 MPa**. It is a substantial underestimate, not evidence that every high-strength mixture will behave this way. Dense points overlap, so the picture should be read alongside the metrics and saved predictions.

A reasonable next experiment would use independently collected mixtures and more than one predeclared grouped split, with appropriate uncertainty analysis and scrutiny of measurement and batch provenance. It would be a new experiment, not an excuse to tune this model against the already observed test set.

## 7. Reproduce in a fresh directory

The original run used CPU with one thread: Python 3.14.7, PyTorch 2.15.0+cpu, NumPy 2.5.4, SciPy 1.18.1, scikit-learn 1.9.1, Matplotlib 3.11.2, and xlrd 2.0.2. Direct dependencies are pinned in `requirements.txt`; `environment-freeze.txt` lists the original environment's packages, while xlrd was installed separately. The pins are an observation of that environment, **not** a guarantee that compatible wheels are available for every operating system or Python installation. A clean-environment installation has not been verified here, and exact bitwise results can vary across environments.

Download the linked ZIP into the current working directory. The following assumes its files are at the archive root, that `python3.14` and `unzip` are available, and that your package source can supply the pinned dependencies. It extracts the bundle separately, then copies only the inputs into a fresh run directory, leaving any bundled `run/` evidence untouched. `mkdir` intentionally fails rather than overwrite an existing directory. Creating media additionally requires FFmpeg with `libx264` on `PATH`; pass `--ffmpeg /path/to/ffmpeg` to each media command if necessary.

```bash
mkdir concrete-bundle
unzip part-01-concrete-regression.zip -d concrete-bundle
mkdir concrete-reproduction
cp concrete-bundle/{project.py,convert.py,refine_media.py,test_project.py,requirements.txt,uci-concrete.zip,concrete.csv} concrete-reproduction/
cd concrete-reproduction
python3.14 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m unittest -v test_project
.venv/bin/python project.py prepare --data concrete.csv
.venv/bin/python project.py fit --data concrete.csv
.venv/bin/python project.py freeze --data concrete.csv
.venv/bin/python project.py check-inference --data concrete.csv
.venv/bin/python project.py evaluate --data concrete.csv
.venv/bin/python project.py media --data concrete.csv
.venv/bin/python refine_media.py --data concrete.csv
```

The included CSV is already converted; the workbook comparison test also needs the included original UCI ZIP and `xlrd`. If you want to re-create the CSV from that ZIP, run `.venv/bin/python convert.py --zip uci-concrete.zip --output concrete.csv` **before** `prepare`. The output path is overwritten by conversion, so do this only in your fresh copy. The project stages create `run/` evidence next to `project.py`; use a fresh directory rather than deleting an attempt marker. `check-inference` compares two validation inferences and checks the selected checkpoint against saved validation predictions. Reproducing the published result does not create an independent, previously unseen test set.

In the original environment, `tests.log` records **seven passing tests**: conversion and cell equality, deterministic recipe-disjoint splitting, age exclusion, model dimensions and metrics, exclusive reservation, and schema rejection. `deterministic-inference.log` records identical repeated validation inference and agreement with the saved selected-epoch predictions within `1e-5` MPa. These checks cover the tested properties; they do not prove that the data has no hidden dependencies or that the model is fit for engineering use.

## Takeaway

A small regression project is more than a network definition. The useful artifact is the chain: a licensed dataset and documented conversion, a split that respects a known relationship between rows, preprocessing fitted only on training data, clear baselines, a validation-selected checkpoint, a frozen evaluation, and saved predictions that expose failures. The result is a reproducible educational comparison with a serious outlier and important limits, not a model to deploy for construction decisions.

## References

- Yeh, I-Cheng. *Concrete Compressive Strength* [Dataset], UCI Machine Learning Repository, 1998. [Dataset page](https://archive.ics.uci.edu/dataset/165/concrete%2Bcompressive%2Bstrength); [DOI](https://doi.org/10.24432/C5PK67); [CC BY 4.0 license](https://creativecommons.org/licenses/by/4.0/).
- scikit-learn, [Common pitfalls and recommended practices](https://scikit-learn.org/stable/common_pitfalls.html), especially data leakage and preprocessing.
