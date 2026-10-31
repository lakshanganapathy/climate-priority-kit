# climate-priority-kit Specification

## Purpose

`climate-priority-kit` is a lightweight Python library for transparent multi-criteria scoring, ranking, and sensitivity analysis.

The library helps users compare alternatives using multiple criteria and explicit user-defined weights.

It provides deterministic mathematical decision-support tools. It does not determine which priorities are objectively correct and does not make policy or intervention decisions for the user.

Typical applications may include:

- climate-intervention prioritization;
- urban heat and shade screening;
- water-conservation alternatives;
- resilience project comparison;
- environmental restoration prioritization;
- other transparent multi-criteria decision-support problems.

---

# Design Principles

The library is designed around the following principles:

1. **Transparent** — calculations should be understandable and inspectable.
2. **Deterministic** — identical inputs produce identical outputs.
3. **Explainable** — users can inspect how individual criteria contribute to a score.
4. **Reusable** — functions are not tied to a particular city, dataset, or application.
5. **Minimal** — the library does not require a large scientific or geospatial dependency stack.
6. **Explicit assumptions** — weights and criterion direction are supplied by the user.
7. **Decision support, not decision replacement** — rankings identify alternatives for further consideration rather than prescribing actions.

---

# Core API

## `normalize_minmax(values)`

Normalizes numeric values to the range 0 to 1.

Example:

```python
normalize_minmax([10, 20, 30])

# [0.0, 0.5, 1.0]
```

### Rules

- Empty input raises `ValueError`.
- Non-numeric values raise `TypeError`.
- Boolean values are rejected.
- Constant values return zeros.
- Input order is preserved.

---

# Criterion Normalization

## `normalize_criterion(values, direction="higher")`

Normalizes criterion values to a 0-to-1 **priority scale**.

The `direction` argument determines whether larger or smaller original values represent greater priority.

### Higher-is-priority example

```python
normalize_criterion(
    [40, 45, 50],
    direction="higher",
)

# [0.0, 0.5, 1.0]
```

This may represent a criterion such as heat, where higher values indicate greater screening priority.

### Lower-is-priority example

```python
normalize_criterion(
    [5, 20, 40],
    direction="lower",
)

# approximately:
# [1.0, 0.5714, 0.0]
```

This may represent tree canopy, where lower existing canopy can represent greater canopy deficit.

### Rules

- `direction` must be `"higher"` or `"lower"`.
- Empty input raises `ValueError`.
- Non-numeric values raise `TypeError`.
- Boolean values are rejected.
- Constant values return zeros.
- Output values remain between 0 and 1.

### Interpretation

Criterion direction is a modeling decision supplied by the user.

The library does not determine whether higher or lower values should represent priority.

---

# Weight Validation

## `validate_weights(weights)`

Validates and normalizes non-negative criterion weights.

Example:

```python
validate_weights([4, 3, 3])

# [0.4, 0.3, 0.3]
```

Therefore:

```python
[4, 3, 3]
```

and:

```python
[0.4, 0.3, 0.3]
```

represent the same relative weighting.

### Rules

- Empty weights raise `ValueError`.
- Negative weights raise `ValueError`.
- A total weight of zero raises `ValueError`.
- Non-numeric values raise `TypeError`.
- Boolean values are rejected.
- Valid weights are normalized to sum to 1.

Weights represent user-defined priorities. They are not treated as scientifically universal values.

---

# Weighted Scoring

## `weighted_score(criteria, weights)`

Calculates a weighted score from criterion values and user-defined weights.

Example:

```python
weighted_score(
    [0.8, 0.7, 0.9],
    [0.4, 0.3, 0.3],
)

# 0.80
```

Weights are normalized internally.

Therefore:

```python
weighted_score(
    [0.8, 0.7, 0.9],
    [4, 3, 3],
)
```

produces the same result.

### Rules

- Criteria and weights must have equal lengths.
- Inputs must be numeric.
- Boolean values are rejected.
- Weights must be non-negative.
- Weights are normalized automatically.
- A total weight of zero raises `ValueError`.
- Empty criteria or weights raise `ValueError`.

---

# Score Explanation

## `score_breakdown(criteria, weights)`

Calculates a weighted score while preserving the contribution of each criterion.

Example:

```python
criteria = {
    "heat": 0.9,
    "canopy_deficit": 0.8,
    "vulnerability": 0.7,
}

weights = {
    "heat": 0.4,
    "canopy_deficit": 0.3,
    "vulnerability": 0.3,
}

score_breakdown(criteria, weights)
```

Conceptually produces:

```python
{
    "weights": {
        "heat": 0.4,
        "canopy_deficit": 0.3,
        "vulnerability": 0.3,
    },
    "contributions": {
        "heat": 0.36,
        "canopy_deficit": 0.24,
        "vulnerability": 0.21,
    },
    "score": 0.81,
}
```

This makes the final score explainable.

Instead of showing only:

```text
Priority score = 0.81
```

an application can also show how each criterion contributed to that score.

### Rules

- Criteria must not be empty.
- Weights must not be empty.
- Criteria and weights must contain the same keys.
- Criterion values must be numeric.
- Weights are validated and normalized.
- The returned score is the sum of the criterion contributions.

---

# Multiple-Option Scoring

## `score_options(options, weights)`

Calculates scores for multiple alternatives using the same