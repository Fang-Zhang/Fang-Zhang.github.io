---
title: "Feature Engineering, Explained (2/5): Transforming Numerical and Categorical Data"
date: 2027-04-28 05:55:01 +1200
categories: [Tech, AI/ML]
tags: [feature engineering, preprocessing, missing data, encoding, machine learning]
description: "Explore missing values, scaling, outliers, and categorical encoding with a reproducible preprocessing example."
---

Raw data does not always arrive in a form a model can use directly. A distance may be missing, a numerical feature may have an extreme value, and a pickup zone may be represented as text. Transformations turn these inputs into a consistent representation, but every transformation also makes choices about information.

This article uses a small, fabricated fare-prediction example to show median imputation, numerical scaling, and one-hot encoding. The code fits its transformations on training data only and applies them unchanged to a held-out record. It demonstrates preprocessing, not model accuracy.

## A small set of raw records

As in the first article, suppose the task is to predict final fare at request time. For this example, estimated distance and pickup zone are assumed to be available at that moment. The records below are invented; no target values or model predictions are needed to demonstrate the transformations.

```text
training record   estimated distance (km)   pickup zone
1                           1                  north
2                           2                  south
3                        missing               north
4                         100                  south

held-out record             3                   east
```

The `100 km` value is deliberately extreme relative to the other training distances. The held-out zone `east` does not appear among the training zones. Neither fact by itself tells us whether a value is an error or whether a model will perform well on it.

## Missing does not mean zero

A missing value may indicate an unavailable measurement, a collection failure, or another process. Replacing it with `0` asserts a numerical value that may have a different meaning from "unknown."

One option is **median imputation**: calculate the median from observed training values and use it to fill gaps. The observed training distances are `1`, `2`, and `100`, so their median is `2`. After filling the gap:

```text
before: [1, 2, missing, 100]
after:  [1, 2,       2, 100]
```

The filled `2` is a substitute, not a recovered measurement. A separate binary indicator can preserve which entry was originally missing:

```text
missing indicator: [0, 0, 1, 0]
```

![Median imputation and a missingness indicator](/assets/pic/feature-imputation-and-indicator.png)
_The median is fitted on the observed training distances. The indicator is illustrated separately; it is not included in the example's transformed feature matrix._

Other choices include mean or constant imputation, more elaborate methods, dropping records, or using a model that supports missing values directly. Each has trade-offs. A missingness indicator can be informative, but it does not explain why a value is missing and may itself depend on how data is collected. The [scikit-learn imputation guide](https://scikit-learn.org/stable/modules/impute.html) describes several approaches.

## Scaling numerical values

Features can have different units and ranges. Some methods, including distance-based models and regularized linear models, can be sensitive to those scales. Scaling is not automatically beneficial for every model or task.

**Standardization** subtracts a fitted mean and divides by a fitted standard deviation:

```text
standardized value = (value - training mean) / training standard deviation
```

In this example, the scaler is fitted *after* median imputation, on `[1, 2, 2, 100]`. The mean is `26.25`; scikit-learn's population standard deviation is approximately `42.582`. For the held-out distance `3`:

```text
(3 - 26.25) / 42.582 = -0.546, approximately
```

The held-out value is transformed using the training mean and standard deviation. It is not included when calculating them. Standardization centers and rescales values; it does not make an arbitrary distribution normally distributed.

Another option, **min-max scaling**, subtracts the training minimum and divides by the training range. Using this example's minimum `1` and maximum `100`, the held-out value `3` becomes approximately `0.0202`. A new value outside the training range can transform outside `[0, 1]`; the range is not automatically a guarantee for future data.

## Extreme values and robust scaling

The `100 km` value pulls the mean away from most observations. It may be a valid long trip, a unit error, or a measurement error. Investigate before deleting or clipping it: automatically discarding unusual values can remove important cases.

A [robust scaler](https://scikit-learn.org/stable/modules/generated/sklearn.preprocessing.RobustScaler.html) uses the median and an interquartile range (IQR) instead of the mean and standard deviation. On the same imputed training values, the fitted median is `2` and the IQR is `24.75` under the implementation's percentile calculation:

```text
robust value for 100 km = (100 - 2) / 24.75 = 3.960, approximately
```

![Standard and robust scaling of the same training distances](/assets/pic/feature-scaler-outlier.png)
_Both transformations are fitted on `[1, 2, 2, 100]`. The panels use different horizontal scales; the two 2 km entries occupy one plotted position in each panel._

Using the median and IQR makes the *fitted statistics* less sensitive to extreme observations in many cases. It does not remove outliers or guarantee better predictions. With only four training values, even the quartiles are heavily dependent on the sample. A logarithmic transform, clipping at justified thresholds, retaining the original value, or investigating data quality may be more appropriate depending on the task. Select the approach using training and validation data, without using the final test set to choose it.

## Categorical values and one-hot encoding

A pickup zone is a category, not a measured quantity. Assigning `north = 0` and `south = 1` can introduce a numerical ordering or distance that the categories do not necessarily possess.

One-hot encoding creates a separate binary column for each known category. The training data contains `north` and `south`:

```text
zone       north column   south column
north           1              0
south           0              1
```

The fitted encoder in the script uses `handle_unknown="ignore"`. The held-out category `east` was not seen during fitting, so it becomes `[0, 0]`; no new column is added at transform time.

![One-hot encoding for known and unseen zones](/assets/pic/feature-one-hot-unknown.png)
_The encoder retains both known-category columns. With these settings, an unseen category produces zeros in both._

This allows the transformation to run; it does not teach the model what `east` means. If a category column is dropped, an all-zero encoding for an unknown can also be indistinguishable from the dropped category. Unknown-category policies should be chosen deliberately. See the [OneHotEncoder documentation](https://scikit-learn.org/stable/modules/generated/sklearn.preprocessing.OneHotEncoder.html) for available settings.

## When there are many categories

A feature with thousands of distinct values can create many one-hot columns. Sparse storage can reduce the cost of representing mostly zero entries, but high cardinality can still affect memory, training, and handling of rare or unseen values.

Possible alternatives include grouping rare categories, feature hashing, target-based encodings, embeddings, or a model with native categorical handling. They do not have identical trade-offs:

- Grouping rare categories reduces columns but combines distinctions that may matter.
- Hashing limits dimensionality but different categories can map to the same position.
- Target encoding uses information from labels and needs careful training-fold or out-of-fold construction to avoid leakage.
- Learned embeddings can represent categories compactly but require an appropriate model and enough data to learn useful representations.

The right choice depends on the data, model, and deployment conditions. A compact encoding is not automatically a better one.

## Fit once, transform consistently

The example's preprocessing has two branches:

1. Fit a median imputer on training distances; use it to fill training gaps.
2. Fit a standard scaler on those imputed training distances.
3. Learn the zone categories from training records and one-hot encode them.
4. Apply the fitted imputer, scaler, and encoder to the held-out record without refitting.

![Fitting preprocessing on training data and reusing its state](/assets/pic/feature-train-test-transform.png)
_The same fitted state transforms both the training rows and later rows. During cross-validation, each training fold needs its own fitted preprocessing._

A [scikit-learn pipeline](https://scikit-learn.org/stable/modules/compose.html) helps bind these operations together. In cross-validation, place learned preprocessing inside the pipeline so it is fitted separately on each training fold. Fit the full pipeline on the full training set only after selecting the procedure; keep the final test set untouched until evaluation. The same fitted transformations must be used at inference time.

## Run the transformations

The following script uses scikit-learn. The `ColumnTransformer` fits the imputer, standard scaler, and encoder on four training rows, then transforms one held-out row. `RobustScaler` is fitted separately for comparison; it is not used in the displayed feature matrix. The missingness flags are printed separately and are not passed into the pipeline.

```python
import numpy as np
import sklearn
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, RobustScaler, StandardScaler

# Fabricated examples: estimated distance and pickup zone at request time.
train = np.array([[1.0, "north"], [2.0, "south"],
                  [np.nan, "north"], [100.0, "south"]], dtype=object)
test = np.array([[3.0, "east"]], dtype=object)

numeric = Pipeline([("impute", SimpleImputer(strategy="median")),
                    ("scale", StandardScaler())])
preprocess = ColumnTransformer([
    ("distance", numeric, [0]),
    ("zone", OneHotEncoder(handle_unknown="ignore", sparse_output=False), [1]),
])
train_encoded = preprocess.fit_transform(train)
test_encoded = preprocess.transform(test)

fitted_numeric = preprocess.named_transformers_["distance"]
imputer = fitted_numeric.named_steps["impute"]
scaler = fitted_numeric.named_steps["scale"]
encoder = preprocess.named_transformers_["zone"]
imputed_train = imputer.transform(train[:, [0]])
robust = RobustScaler().fit(imputed_train)

np.set_printoptions(precision=3, suppress=True)
print(f"scikit-learn {sklearn.__version__}; NumPy {np.__version__}")
print("training median:", imputer.statistics_)
print("imputed distances:", imputed_train.ravel())
print("training mean:", scaler.mean_, "population std:", scaler.scale_)
print("robust median:", robust.center_, "IQR:", robust.scale_)
print("robust transformed:", robust.transform(imputed_train).ravel())
print("learned zones:", encoder.categories_[0].tolist())
print("output columns:", preprocess.get_feature_names_out().tolist())
print("transformed training rows:\n", train_encoded, sep="")
print("transformed test row:\n", test_encoded, sep="")
print("training missing flags:", np.isnan(train[:, 0].astype(float)).astype(int))
```

Actual output:

```text
scikit-learn 1.9.1; NumPy 2.5.4
training median: [2.]
imputed distances: [  1.   2.   2. 100.]
training mean: [26.25] population std: [42.582]
robust median: [2.] IQR: [24.75]
robust transformed: [-0.04  0.    0.    3.96]
learned zones: ['north', 'south']
output columns: ['distance__x0', 'zone__x1_north', 'zone__x1_south']
transformed training rows:
[[-0.593  1.     0.   ]
 [-0.569  0.     1.   ]
 [-0.569  1.     0.   ]
 [ 1.732  0.     1.   ]]
transformed test row:
[[-0.546  0.     0.   ]]
training missing flags: [0 0 1 0]
```

The transformed columns are, in order, standardized distance, `north`, and `south`. The test distance is scaled with the training statistics; its unseen `east` category produces two zeros. The script does not fit a fare model, so these numbers do not establish which preprocessing choice yields better predictions.

## Transformation is a decision

Imputation chooses a substitute for missing information. Scaling changes the numerical representation. Encoding translates categories into inputs a model can process. Each can help or hurt depending on the problem; none repairs bad data automatically.

Start with the task and what is available at prediction time. Learn preprocessing from training data, preserve the fitted state, and evaluate the complete procedure on data that was not used to fit it.
