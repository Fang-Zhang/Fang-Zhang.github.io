---
title: "Feature Engineering, Explained (1/5): From Raw Data to Features"
date: 2027-09-02 06:00:00 +1200
categories: [Tech, AI/ML]
tags: [feature engineering, machine learning, data, preprocessing]
description: "Follow raw records into a feature matrix and see how a representation changes a model's predictions."
---

A model cannot use an idea that never reaches it in some form. It receives a representation of the available data: numbers, categories, tokens, pixels, or other inputs. Feature engineering is the work of choosing and transforming that information into a representation useful for a particular prediction task.

This article starts with a small, invented fare-prediction example. It follows raw records into a feature matrix, shows what happens when one feature is added, and separates information available at prediction time from information revealed afterward. The example is constructed to make the arithmetic visible; it is not evidence that a particular feature will improve a real system.

## What is a feature?

A **feature** is an input used by a model to make a prediction. A **target** is the value the model is trained to predict. Their roles depend on the question being asked.

For example, consider predicting a trip's final fare at the moment it is requested. If available at that moment:

- An estimated distance can be a feature.
- The request hour can be a feature, or be transformed into another feature.
- The final fare, observed after the trip, is the target in historical training data.

A record may contain more information than the model should use. Actual trip duration is unavailable at request time in this example. Using it to predict the fare before the trip would give the model information it could not have in the intended setting.

The same quantity can have a different role in a different task. Actual duration might be a valid feature in a post-trip audit, or it might itself be the target of an estimated-duration model. A feature is not useful or invalid independently of the prediction question and when the prediction happens.

## Four invented records

Suppose each record has an identifier, an estimated trip distance in kilometres, a request hour already converted to local time, and a final fare. The fare values are fabricated for this example and follow the rule `2 + 3 * distance + 2 * peak`.

```text
record   estimated km   request hour   final fare
101          1              10             5
102          2               8            10
103          3              11            11
104          4              17            16
```

The example defines peak hours as `7 <= hour < 9` or `16 <= hour < 19`. This is an invented rule for the example, not a claim about a real transport system. Encoding it as `1` for peak and `0` otherwise gives:

```text
record   distance feature   peak feature   target fare
101             1                 0              5
102             2                 1             10
103             3                 0             11
104             4                 1             16
```

The identifier distinguishes records but is not included in this example's feature vector. The fare is kept separately as the target; it is not provided as an input feature. The raw hour is available, but this particular representation uses a binary flag derived from it instead.

## From a record to a prediction

For record `102`, the feature vector is `[2, 1]`: estimated distance `2`, peak indicator `1`. A linear model trained on the first three records learns the following coefficients in this example:

```text
predicted fare = 2 + 3 * distance + 2 * peak
               = 2 + 3 * 2        + 2 * 1
               = 10
```

![A record transformed into a feature vector and prediction](/assets/pic/feature-record-to-prediction.png)
_The request hour is converted to a peak indicator using the example's stated rule. The displayed coefficients come from the training records below._

The feature is not the same as the model coefficient. `peak = 1` is an input for this record; `2` is the coefficient learned for that input in this particular fitted model. The same feature vector could be used by a different model with different parameters and predictions.

## The feature matrix and target vector

For a typical tabular model, the feature vectors can be stacked into a matrix `X`, with one row per example and one column per feature. The targets form a separate vector `y`:

```text
X = [[1, 0],   y = [ 5,
     [2, 1],         10,
     [3, 0],         11,
     [4, 1]]         16]

columns of X: [estimated distance, peak indicator]
```

The ordering of columns is part of the representation. A model trained with `[distance, peak]` must not receive `[peak, distance]` at prediction time. Units matter too: feeding metres into a model trained on kilometres without conversion changes what the values mean.

Not all data naturally starts as a fixed-width table. Text, images, audio, and sequences have other structures. Models still require an input representation, but the form and the work needed to build it differ.

## Does adding the peak feature change the result?

Use the first three invented records for training and keep the fourth as a test example. Fit two linear regressions:

1. **Distance only:** input is `[distance]`.
2. **Distance and peak:** input is `[distance, peak]`.

For the fourth record, the distance is `4`, the peak indicator is `1`, and the target fare is `16`:

```text
Distance only:    2.667 + 3 * 4         = 14.667
Distance + peak:  2     + 3 * 4 + 2 * 1 = 16.000
```

The distance-only model cannot distinguish peak from off-peak trips at the same distance. The second model has a separate input for that difference. In this example, the supplied target values were deliberately constructed from distance and the peak indicator, so the second model matches the held-out target.

![Predictions with distance alone and with the peak feature](/assets/pic/feature-engineered-vs-raw.png)
_Three blue points are used for training; the orange star is the single test target. The test distance is outside the training range. The data and peak rule were designed for this illustration._

This is not a fair benchmark for generalization: there are only three training rows and one test row, and the synthetic data was designed around the feature. Real performance depends on the data, model, evaluation design, and whether the relationship persists. An extra feature can also add noise, cost, instability, or leakage.

## Availability is part of the definition

The model in this example predicts **final fare at request time**. It may use the estimated distance and request hour only if the real system actually supplies them at that moment. It cannot use final fare or actual trip duration as input before the trip is complete.

![Prediction time and information available later](/assets/pic/feature-prediction-time.png)
_The availability shown is an assumption of this example, not a universal rule for every fare system._

A more subtle error is computing a feature using information that arrives later than the prediction. For example, an average based on trips completed after the request would not have been available for that request. This is a form of **data leakage**: evaluation can appear stronger than the system would perform when used as intended.

Even when an input is available in principle, a deployed system must construct it consistently. Definitions of peak hours, time zones, missing values, and distance units must agree between training and prediction. The [scikit-learn guide to common pitfalls](https://scikit-learn.org/stable/common_pitfalls.html) discusses inconsistent preprocessing and leakage; its [pipeline documentation](https://scikit-learn.org/stable/modules/compose.html) describes a way to combine transformations with an estimator.

## Run the example

The following script uses the four fabricated records and fits both models using scikit-learn. The last row is held out from fitting. The `peak` transformation is a fixed rule, not a statistic learned from the full dataset.

```python
import numpy as np
import sklearn
from sklearn.linear_model import LinearRegression

# A fabricated, deterministic example; fare is known only after the trip.
records = [
    {"id": 101, "km": 1.0, "hour": 10, "fare": 5.0},
    {"id": 102, "km": 2.0, "hour": 8,  "fare": 10.0},
    {"id": 103, "km": 3.0, "hour": 11, "fare": 11.0},
    {"id": 104, "km": 4.0, "hour": 17, "fare": 16.0},
]

def features(record):
    h = record["hour"]
    peak = int(7 <= h < 9 or 16 <= h < 19)
    return [record["km"], peak]

X = np.array([features(r) for r in records], dtype=float)
y = np.array([r["fare"] for r in records], dtype=float)
X_train, X_test = X[:3], X[3:]
y_train, y_test = y[:3], y[3:]

print(f"scikit-learn {sklearn.__version__}; NumPy {np.__version__}")
print("Columns: estimated_distance_km, peak")
print("X =", X.tolist())
print("y =", y.tolist())
print("Training rows:", len(X_train), "; test rows:", len(X_test))

for name, columns in [("distance only", [0]), ("distance + peak", [0, 1])]:
    model = LinearRegression().fit(X_train[:, columns], y_train)
    prediction = model.predict(X_test[:, columns])[0]
    print(f"{name}: intercept={model.intercept_:.3f}, "
          f"coefficients={np.round(model.coef_, 3).tolist()}, "
          f"prediction={prediction:.3f}, target={y_test[0]:.3f}, "
          f"absolute_error={abs(prediction-y_test[0]):.3f}")
```

Actual output:

```text
scikit-learn 1.9.1; NumPy 2.5.4
Columns: estimated_distance_km, peak
X = [[1.0, 0.0], [2.0, 1.0], [3.0, 0.0], [4.0, 1.0]]
y = [5.0, 10.0, 11.0, 16.0]
Training rows: 3 ; test rows: 1
distance only: intercept=2.667, coefficients=[3.0], prediction=14.667, target=16.000, absolute_error=1.333
distance + peak: intercept=2.000, coefficients=[3.0, 2.0], prediction=16.000, target=16.000, absolute_error=0.000
```

## What comes next

Feature engineering is not simply adding columns. It is deciding what the model can know, how that information is represented, and whether the same representation can be produced when predictions are needed.

The next article examines common transformations for numerical and categorical data: missing values, scaling, outliers, and encoding. Later articles explore creating and selecting features, avoiding leakage, and moving from hand-designed features to learned representations.
