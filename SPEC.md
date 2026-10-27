# climate-priority-kit Specification

## Purpose

`climate-priority-kit` is a lightweight Python library for transparent multi-criteria scoring, ranking, and sensitivity analysis for climate interventions.

The library helps users compare alternatives using multiple criteria and explicit user-defined weights. It provides mathematical decision-support tools; it does not determine which priorities are objectively correct.

## Core Functions

### `normalize_minmax(values)`

Normalizes numeric values to the range 0 to 1.

Example:

```python
normalize_minmax([10, 20, 30])
# [0.0, 0.5, 1.0]
```

Rules:

- Empty input raises `ValueError`.
- Non-numeric values raise `TypeError`.
- Constant values return zeros.
- Input order is preserved.

---

### `weighted_score(criteria, weights)`

Calculates a weighted score from criterion values and user-defined weights.

Example:

```python
weighted_score(
    [0.8, 0.7, 0.9],
    [0.4, 0.3, 0.3]
)
# 0.80
```

Rules:

- Criteria and weights must have equal lengths.
- Inputs must be numeric.
- Weights must be non-negative.
- Weights are normalized automatically if they do not sum to 1.
- A total weight of zero raises `ValueError`.

---

### `rank_options(options, scores)`

Ranks alternatives from highest score to lowest score.

Example:

```python
rank_options(
    ["Site A", "Site B", "Site C"],
    [0.80, 0.65, 0.72]
)

# [
#   ("Site A", 0.80),
#   ("Site C", 0.72),
#   ("Site B", 0.65)
# ]
```

Rules:

- Options and scores must have equal lengths.
- Duplicate option names are rejected.
- Scores must be numeric.
- Ties preserve the original input order.
- Empty input returns an empty list.

---

### `summarize_range(values)`

Summarizes values across scenarios.

Returns:

- minimum
- median
- maximum
- spread

Example:

```python
summarize_range([0.6, 0.7, 0.8])

# {
#   "min": 0.6,
#   "median": 0.7,
#   "max": 0.8,
#   "spread": 0.2
# }
```

Rules:

- Empty input raises `ValueError`.
- Non-numeric values raise `TypeError`.
- Both odd- and even-length inputs are supported.

---

### `sensitivity_summary(criteria, scenarios)`

Evaluates how a weighted score changes under different weighting assumptions.

Example:

```python
criteria = [0.8, 0.7, 0.9]

scenarios = {
    "balanced": [0.4, 0.3, 0.3],
    "cooling_priority": [0.6, 0.2, 0.2],
    "vulnerability_priority": [0.2, 0.6, 0.2]
}
```

Each scenario is evaluated using `weighted_score`.

Rules:

- Scenario names are preserved.
- Each scenario must contain the correct number of weights.
- Empty scenarios are rejected.
- Results are deterministic.

Sensitivity results describe changes caused by weighting assumptions. They are not statistical confidence intervals.

## Example Application

A climate-intervention analysis may compare alternatives using criteria such as:

- cooling potential;
- social vulnerability;
- canopy deficit;
- cost;
- water demand.

For example, a tree-planting prioritization could use:

- cooling potential: 40%
- social vulnerability: 30%
- canopy deficit: 30%

The criteria and weights are supplied by the user. The library performs the calculations and ranking transparently.

## Non-Goals

Version 0.1.0 does not:

- train machine-learning models;
- predict temperature or climate conditions;
- download datasets;
- perform GIS processing;
- provide a web interface;
- make API calls;
- make official policy recommendations.

## Testing

The library will use `pytest`.

Tests will cover:

- normal inputs;
- empty inputs;
- invalid types;
- constant values;
- mismatched lengths;
- invalid weights;
- ranking ties;
- duplicate options;
- odd and even medians;
- multiple sensitivity scenarios.

All tests must pass with:

```bash
python -m pytest -q
```

before version `0.1.0` is released.