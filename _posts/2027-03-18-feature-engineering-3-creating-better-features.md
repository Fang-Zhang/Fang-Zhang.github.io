---
title: "Feature Engineering, Explained (3/5): Creating Better Features"
date: 2027-03-18 05:55:00 +1300
categories: [Tech, AI/ML]
tags: [feature engineering, interactions, time series, machine learning]
description: "Create interaction, ratio, aggregation, lag, and rolling-window features without using future information."
---

A useful feature does not have to appear as a column in the raw data. It can describe a relationship between inputs, summarize recent history, or express a quantity in more meaningful units.

Creating a feature does not create new information from nothing. It changes how available information is presented to a model. That can make a relationship easier for one model to express, but the added feature may also bring noise, cost, or leakage.

This article uses small, fabricated transport examples to construct interactions, ratios, group aggregates, lags, and rolling averages. All numerical results are illustrative, not evidence that these features improve a real model.

## Interactions: when one input changes another's effect

Suppose a fare model receives an estimated distance and a peak-hour flag. A linear model with only those inputs can assign each a separate effect:

```text
fare = intercept + a * distance + b * peak
```

In that expression, changing distance by one kilometre changes the predicted fare by `a` whether `peak` is `0` or `1`. Adding the product `distance * peak` lets the distance slope differ between the two conditions:

```text
fare = intercept + a * distance + b * peak + c * distance * peak
```

For an illustrative formula, choose `intercept = 2`, `a = 3`, `b = 2`, and `c = 0.5`. These coefficients are chosen for the example; they are not fitted from data.

```text
peak = 0: fare = 2 + 3 * distance
peak = 1: fare = 4 + 3.5 * distance
```

At `4 km`, the two results are `14` and `18` units. The interaction feature itself is `4 * 1 = 4` for the peak trip and `4 * 0 = 0` for the off-peak trip.

![Distance and peak interaction changes the model's slope](/assets/pic/feature-interaction-slopes.png)
_The coefficients are invented to show the mechanism; the lines are not results from a trained fare model._

The expanded model is still linear in its coefficients, even though it includes a product of inputs. Other models can learn some interactions without an explicit product feature. Creating many interactions can increase complexity and overfitting risk, so test them rather than assuming that more is better. Scikit-learn's [PolynomialFeatures](https://scikit-learn.org/stable/modules/generated/sklearn.preprocessing.PolynomialFeatures.html) can generate products and other polynomial terms.

## Ratios: relationships with units

A ratio can express a relationship that is less obvious from either input alone. Suppose a request-time system provides an estimated duration of `12 minutes` and an estimated distance of `4 km`:

```text
estimated duration / estimated distance = 12 / 4 = 3 minutes per km
```

This is a pace-like quantity, not kilometres per hour. The numerator and denominator must both be available when the prediction is made. Actual duration after the trip would not be a valid request-time input in this example.

![Ratio and zero-denominator examples](/assets/pic/feature-ratio-zero.png)
_The example treats a zero denominator as an undefined value, represented as missing rather than dividing by zero._

Ratios need explicit rules for zero, near-zero, and missing denominators. A very small denominator can create an extreme value; replacing an undefined ratio with `0` would give it a different meaning. Depending on the task, preserve a missing indicator, apply a justified threshold, or use another representation. A ratio can also discard useful magnitude information: two trips can have the same minutes per kilometre but very different distances. Keeping the original inputs alongside the ratio may be useful.

## Aggregations: summarize a group over a window

A group-level feature can summarize events related to an entity or category. For example, at `10:00 UTC`, count completed trips in the north zone during the previous two hours. Define the event-time window precisely as `[08:00, 10:00)`: the start is included and the end is excluded.

The separate fabricated event table below also records **when each completion became available** to the feature system. Assume this snapshot includes records available at or before `10:00`:

![Events included in a point-in-time north-zone aggregate](/assets/pic/feature-aggregation-availability.png)
_Only events B and C satisfy the zone, completion-time window, and availability conditions. Event D occurred in the window but arrived after the snapshot._

The point-in-time count is `2`. Looking only at completion timestamps would include B, C, and D and produce `3`, even though D was not yet available at the prediction time. Event F is available at the cutoff but its completion time is exactly the excluded right boundary. Event E belongs to a different zone.

This distinction matters when reconstructing historical training examples: a later data extract may contain events or corrections unavailable to the model at the earlier decision time. A point-in-time reconstruction should reproduce the information actually available then, including relevant arrival delays and updates. [Feast's point-in-time join documentation](https://docs.feast.dev/getting-started/concepts/point-in-time-joins) describes joining historical feature values as of an entity timestamp; an application must still check whether its own timestamp and availability semantics capture late data correctly.

Counts are only one kind of aggregation. Sums, means, rates, and time since the last event can describe different behavior. Every version needs an entity, window, boundary convention, and rule for missing or late records. An aggregate calculated over the whole dataset can leak future information into earlier examples.

## Lags: use a previous observation

For a different task, suppose a system forecasts the number of trips in the hour `[10:00, 11:00)` at `10:00 UTC`. In this separate toy example, the counts in completed hourly bins are:

```text
interval      completed trips
06:00-07:00         8
07:00-08:00        12
08:00-09:00        10
09:00-10:00        14
```

Assume all four counts are available at the forecast time. The most recent completed hour is the **one-hour lag**, `14`; the hour before it is the **two-hour lag**, `10`. The target count for `[10:00, 11:00)` is not yet known and must not be used as an input.

Lag features can describe recent demand, but their meaning depends on the interval and forecast horizon. A lag that is available for a one-step forecast may not be available when predicting several future hours at once. If counts arrive late, even the most recent completed interval may not yet be usable.

## Rolling windows: summarize recent history

A rolling window summarizes a sequence of observations. At the same `10:00` forecast time, the mean of the last three completed hourly counts is:

```text
(12 + 10 + 14) / 3 = 12
```

![Lagged counts and a rolling mean before the forecast](/assets/pic/feature-lag-rolling-history.png)
_The green bins form the three-hour mean. This illustration assumes each completed count is available by 10:00; the next hour is the target, not an input._

A rolling mean is a feature, not necessarily the forecast itself. The window could instead use a sum, minimum, maximum, or another statistic. Specify whether the window is measured in elapsed time or number of observations; missing intervals and irregular events can make those different questions. Specify minimum history too: an early row may not have three previous observations.

When calculating windows in a dataframe, check the alignment and boundary conventions. A rolling calculation that includes the current target or later values leaks information. The scikit-learn [lagged-feature forecasting example](https://scikit-learn.org/stable/auto_examples/applications/plot_time_series_lagged_features.html) demonstrates constructing lagged features for a forecasting task; the [pandas rolling documentation](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.rolling.html) describes window and boundary settings.

## Run the examples

The script below uses only Python's standard library. The request features, hourly counts, and event table are **separate fabricated examples**, not three views of one dataset. The event times and availability times are UTC. No model is trained.

```python
from datetime import datetime, timedelta, timezone

# Fabricated request-time information for a fare model.
distance_km, peak, eta_minutes = 4.0, 1, 12.0
interaction = distance_km * peak
minutes_per_km = eta_minutes / distance_km if distance_km > 0 else None
zero_distance = 0.0
zero_distance_ratio = eta_minutes / zero_distance if zero_distance > 0 else None
print(f"interaction: {distance_km:.1f} km * {peak} = {interaction:.1f}")
print(f"ratio: {eta_minutes:.1f} minutes / {distance_km:.1f} km = "
      f"{minutes_per_km:.1f} minutes/km")
print("ratio when distance is zero:", zero_distance_ratio)
for peak_flag in (0, 1):
    estimate = 2 + 3*distance_km + 2*peak_flag + 0.5*distance_km*peak_flag
    print(f"illustrative fare: distance=4, peak={peak_flag}, estimate={estimate:.1f}")

# A separate toy demand forecast: each interval is [start, end), UTC.
# All four completed counts are assumed available at 10:00.
hourly_counts = [8, 12, 10, 14]  # 06-07, 07-08, 08-09, 09-10
lag_1, lag_2 = hourly_counts[-1], hourly_counts[-2]
rolling_3 = sum(hourly_counts[-3:]) / 3
print(f"forecast at 10:00: lag_1={lag_1}, lag_2={lag_2}, "
      f"last_3_hour_mean={rolling_3:.1f}")

# A separate event table: event time is completion time, not ingestion time.
def utc(hour, minute):
    return datetime(2027, 1, 1, hour, minute, tzinfo=timezone.utc)

cutoff = utc(10, 0)
window_start = cutoff - timedelta(hours=2)
events = [
    ("A", "north", utc(7, 55), utc(7, 56)),
    ("B", "north", utc(8, 15), utc(8, 16)),
    ("C", "north", utc(9, 30), utc(9, 31)),
    ("D", "north", utc(9, 40), utc(10, 10)),
    ("E", "south", utc(9, 20), utc(9, 21)),
    ("F", "north", utc(10, 0), utc(10, 0)),
]
window_north = [e for e in events
                if e[1] == "north" and window_start <= e[2] < cutoff]
available = [e for e in window_north if e[3] <= cutoff]
print("north events by event time only:", [e[0] for e in window_north])
print("north events actually available by cutoff:", [e[0] for e in available])
print("point-in-time north count:", len(available))
```

Actual output:

```text
interaction: 4.0 km * 1 = 4.0
ratio: 12.0 minutes / 4.0 km = 3.0 minutes/km
ratio when distance is zero: None
illustrative fare: distance=4, peak=0, estimate=14.0
illustrative fare: distance=4, peak=1, estimate=18.0
forecast at 10:00: lag_1=14, lag_2=10, last_3_hour_mean=12.0
north events by event time only: ['B', 'C', 'D']
north events actually available by cutoff: ['B', 'C']
point-in-time north count: 2
```

## Make the feature definition complete

A feature name such as `recent_trips` is not enough to reproduce a value. A usable definition specifies the entity, event type, window, boundaries, units, decision time, availability rules, and treatment of missing data.

Interactions and ratios can make relationships explicit. Aggregations, lags, and rolling windows can express history. Their value still has to be tested on an appropriate evaluation split, with the same information constraints the model will face in use.
