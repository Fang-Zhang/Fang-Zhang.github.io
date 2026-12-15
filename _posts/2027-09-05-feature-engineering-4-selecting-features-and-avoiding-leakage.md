---
title: "Feature Engineering, Explained (4/5): Selecting Features and Avoiding Leakage"
date: 2027-09-05 06:00:00 +1200
categories: [Tech, AI/ML]
tags: [feature engineering, feature selection, data leakage, machine learning]
description: "Explore feature selection, permutation importance, correlated inputs, and leakage using reproducible examples."
---

A dataset may contain hundreds or thousands of possible inputs. Some are useful, some repeat information available elsewhere, and some should never be available to the model at prediction time. Selecting features is not merely finding the highest score: it is choosing a representation that can be built consistently and evaluated honestly.

This article examines feature selection, permutation importance, correlated inputs, and leakage. Two small synthetic experiments show how the evaluation procedure can change a result. They are demonstrations, not estimates of performance on a real task.

## Start with the prediction time

Suppose a model predicts a trip's final fare when the trip is requested. Estimated distance and request hour can be candidate inputs if they are available then. The final fare is the target; actual trip duration arrives later.

![Feature roles for request-time fare prediction](/assets/pic/feature-selection-target-leakage.png)
_The availability assumptions belong to this example. Another prediction time or system could have different valid inputs._

Including actual duration in this request-time model would give it information from after the decision. A feature can also leak indirectly: a status, aggregate, or updated record may contain information about an outcome that was unavailable when the prediction was supposed to happen. A high score cannot make such an input valid.

## Ways to select features

There are several families of methods:

- **Filter methods** score inputs using a rule or statistical test, often one feature at a time. For example, `SelectKBest(f_regression, k=1)` keeps the highest-scoring feature under a univariate regression test. A feature can be weak on its own but useful through an interaction.
- **Wrapper methods** evaluate candidate subsets using a model, such as selecting features sequentially. They can capture some interactions but may require many fits.
- **Embedded methods** use a model's training procedure to select or shrink inputs, such as an L1-penalized linear model. The selected set depends on the model and its settings.

These methods answer different questions; none guarantees the best subset. Cost, availability, interpretability, stability, privacy, and performance can all affect the decision. The [scikit-learn feature-selection guide](https://scikit-learn.org/stable/modules/feature_selection.html) describes several implementations.

The selection procedure itself learns from data. If a selector examines validation or test labels before evaluation, the resulting score is no longer an independent test of the procedure.

## A leakage experiment with random noise

Create `200` synthetic rows with `10,000` independently generated noise features and an independently generated noise target. Split them into `140` training rows and `60` test rows. Because the data is random, some features can correlate with the target by chance.

Compare two procedures using the same split and one selected feature:

1. **Train-only:** fit an imputer, selector, and linear model on the training rows, then score the held-out rows.
2. **Deliberately leaky:** fit the selector on all `200` rows, including the test targets. Fit the linear model on training rows, then score the same `60` test rows.

The code below produces:

```text
selected feature: train only = 2758 ; full data (leaky) = 9818
train-only selection test R2 = -0.179
leaky selection contaminated test R2 = -0.012
```

![A valid train-only score and an invalid contaminated score](/assets/pic/feature-selection-leak-score.png)
_One synthetic run with a fixed seed. The red score is contaminated because the selector used the test labels; it is not an independent test result._

The contaminated score is higher in this run, even though the target was generated independently of the features. Both scores are negative: under the usual test-set R-squared definition, each is worse than predicting that test set's own mean. The test-set mean is used here as the metric's reference, not as a deployable forecast.

Leakage does not have to produce a higher score in every run to be a problem. The issue is that test information influenced the selected feature. The score cannot be trusted as an independent estimate, regardless of its direction. In a real experiment, once test labels have influenced selection, a genuinely untouched evaluation set is needed for a fresh final assessment.

## What permutation importance measures

After fitting a model, permutation importance asks how its score changes when a feature's values are shuffled across evaluation rows. Shuffling breaks that feature's original alignment with the target and the other inputs. Repeating the shuffle shows how much the result varies across permutations.

For mean squared error (MSE), one way to express the result is:

```text
importance = MSE after shuffling - baseline MSE
```

A larger positive increase means the fitted model's error rose more when that feature was shuffled on that particular dataset. It does **not** prove the feature caused the outcome, nor that it would be important to a different model. A negative value can occur when shuffling happens to improve the score. The [scikit-learn permutation-importance guide](https://scikit-learn.org/stable/modules/permutation_importance.html) recommends assessing model quality before interpreting importances.

Permutation importance is an inspection tool, not automatically a selection rule. If importance results on the final test set are used repeatedly to change features, that test set has become part of the development process. Use training and validation data for those decisions and preserve a separate final evaluation set.

## Correlated features can share reliance

The second synthetic experiment creates a random signal, an **exact duplicate** of that signal, and an independent noise column. Its target is `2 * signal` plus small random noise. A linear model is fitted on `140` rows and evaluated on `60` held-out rows.

The fitted coefficients for the two duplicate columns are each approximately `1.006`. Because the columns are identical, individual coefficients are not uniquely determined by the data; this is the solution returned by the fitted implementation. The model's held-out baseline MSE is `0.008` when rounded to three decimal places.

After `20` shuffles, the measured mean increases in held-out MSE are:

```text
first signal column:      1.957
its duplicate:            1.957
noise column:             0.000
both duplicates together: 7.690
```

![Individual and grouped permutation effects for duplicate features](/assets/pic/feature-permutation-correlated.png)
_The two signal columns are identical. Individual importances use scikit-learn; the grouped shuffle is implemented separately and uses a different random sequence. Values are rounded._

Shuffling either signal column leaves the other aligned with the target. Shuffling both together removes that shared alignment in this particular fitted model. The grouped effect is larger here; there is no universal ratio between individual and grouped importances. Shuffling can also produce combinations that do not resemble real data, especially when features are correlated, so interpret the result in context. The scikit-learn [example on correlated features](https://scikit-learn.org/stable/auto_examples/inspection/plot_permutation_importance_multicollinear.html) illustrates another consequence: individual importances can appear small even when a model predicts well.

The result does not say the noise column has exactly zero effect; its reported value is rounded. Nor does it establish that one duplicate is intrinsically more valuable than the other.

## Put selection inside cross-validation

The duplicate-column experiment also uses a pipeline containing median imputation, univariate selection of one feature, and linear regression. Five-fold cross-validation is performed **inside the 140 training rows**:

- Each round fits the imputer, selector, and model on `112` rows.
- The remaining `28` rows are used for that round's validation.
- After cross-validation, the pipeline is fitted on all `140` training rows.
- The separate `60` rows are used for the displayed held-out calculations, not for fitting the pipeline.

![Five-fold selection and validation inside the training set](/assets/pic/feature-selection-cross-validation.png)
_The test rows remain outside the cross-validation folds. The pipeline is refitted separately within each fold._

The mean validation MSE in this constructed example is `0.011`. After fitting on the full training split, the selector keeps column index `1`, one of the identical signal columns; the selected model's held-out MSE is `0.008`. The tiny synthetic dataset and repeated use of the held-out rows for illustration do not establish general performance.

For a real workflow, choose preprocessing, features, and hyperparameters using training and validation data. Then refit the chosen procedure on the training data and evaluate once on an untouched test set. The split must match the intended use: random folds may be inappropriate for time-ordered records, repeated users, or related entities. Scikit-learn's [cross-validation documentation](https://scikit-learn.org/stable/modules/cross_validation.html) discusses different splitting strategies.

## Run the experiments

The code uses scikit-learn and NumPy. Both datasets are synthetic. The first deliberately demonstrates an invalid use of test labels; the second demonstrates permutation importance and fold-local selection. Neither is a real-world benchmark.

```python
import numpy as np
import sklearn
from sklearn.feature_selection import SelectKBest, f_regression
from sklearn.impute import SimpleImputer
from sklearn.inspection import permutation_importance
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error
from sklearn.model_selection import KFold, cross_val_score, train_test_split
from sklearn.pipeline import make_pipeline

print(f"scikit-learn {sklearn.__version__}; NumPy {np.__version__}")

# Example 1: independent noise features and independent noise targets.
rng = np.random.RandomState(23)
X = rng.normal(size=(200, 10000))
y = rng.normal(size=200)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=7)

safe = make_pipeline(SimpleImputer(strategy="median"),
                     SelectKBest(f_regression, k=1), LinearRegression())
safe.fit(X_train, y_train)
safe_r2 = safe.score(X_test, y_test)

# Deliberately wrong: selection has access to the test targets.
leaky_selector = SelectKBest(f_regression, k=1).fit(X, y)
leaky_model = LinearRegression().fit(leaky_selector.transform(X_train), y_train)
leaky_r2 = leaky_model.score(leaky_selector.transform(X_test), y_test)
print("noise example: 140 train, 60 test, 10000 features")
print("selected feature: train only =", safe[1].get_support(indices=True)[0],
      "; full data (leaky) =", leaky_selector.get_support(indices=True)[0])
print(f"train-only selection test R2 = {safe_r2:.3f}")
print(f"leaky selection contaminated test R2 = {leaky_r2:.3f}")

# Example 2: two exactly duplicated predictive columns and one noise column.
rng = np.random.RandomState(3)
signal = rng.normal(size=200)
Z = np.column_stack((signal, signal, rng.normal(size=200)))
target = 2*signal + 0.1*rng.normal(size=200)
Z_train, Z_test, t_train, t_test = train_test_split(
    Z, target, test_size=0.3, random_state=11)
model = LinearRegression().fit(Z_train, t_train)
baseline = mean_squared_error(t_test, model.predict(Z_test))
importance = permutation_importance(model, Z_test, t_test,
    scoring="neg_mean_squared_error", n_repeats=20, random_state=19)

# Joint shuffle keeps the two duplicate columns paired with each other.
rng = np.random.RandomState(19)
changes = []
for _ in range(20):
    order = rng.permutation(len(Z_test))
    shuffled = Z_test.copy()
    shuffled[:, :2] = Z_test[order, :2]
    changes.append(mean_squared_error(t_test, model.predict(shuffled)) - baseline)
print("duplicate example: 140 train, 60 test, 20 shuffles")
print("model coefficients:", np.round(model.coef_, 3).tolist())
print(f"baseline held-out MSE = {baseline:.3f}")
print("individual mean MSE increases:", np.round(importance.importances_mean, 3).tolist())
print(f"joint duplicate-column mean MSE increase = {np.mean(changes):.3f}")

# Selection and imputation are refitted inside each training fold.
selector_pipeline = make_pipeline(SimpleImputer(strategy="median"),
                                 SelectKBest(f_regression, k=1), LinearRegression())
folds = KFold(n_splits=5, shuffle=True, random_state=4)
cv_mse = -cross_val_score(selector_pipeline, Z_train, t_train, cv=folds,
                          scoring="neg_mean_squared_error")
selector_pipeline.fit(Z_train, t_train)
print(f"five-fold training CV mean MSE = {cv_mse.mean():.3f}")
print("feature selected after fitting training set:",
      selector_pipeline[1].get_support(indices=True)[0])
print(f"selected model held-out MSE = "
      f"{mean_squared_error(t_test, selector_pipeline.predict(Z_test)):.3f}")
```

Actual output:

```text
scikit-learn 1.9.1; NumPy 2.5.4
noise example: 140 train, 60 test, 10000 features
selected feature: train only = 2758 ; full data (leaky) = 9818
train-only selection test R2 = -0.179
leaky selection contaminated test R2 = -0.012
duplicate example: 140 train, 60 test, 20 shuffles
model coefficients: [1.006, 1.006, 0.003]
baseline held-out MSE = 0.008
individual mean MSE increases: [1.957, 1.957, 0.0]
joint duplicate-column mean MSE increase = 7.690
five-fold training CV mean MSE = 0.011
feature selected after fitting training set: 1
selected model held-out MSE = 0.008
```

## Select for use, not just for a score

Feature selection is part of the model-building process, so it belongs inside the evaluation procedure. A feature's usefulness depends on the task, other inputs, model, and data. A feature's availability depends on the prediction time.

A good selection process keeps those questions separate: first exclude information unavailable in use, then compare valid representations without allowing evaluation data to guide the choices being evaluated.
