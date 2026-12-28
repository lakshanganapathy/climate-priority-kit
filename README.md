# climate-priority-kit
[![PyPI version](https://img.shields.io/pypi/v/climate-priority-kit.svg)](https://pypi.org/project/climate-priority-kit/)

A lightweight Python library for **multi-criteria decision analysis (MCDA/MCDM), weighted scoring, ranking, explanation, and sensitivity analysis**.

`climate-priority-kit` helps Python applications compare and prioritize alternatives using multiple criteria and explicit user-defined weights. It provides transparent weighted scoring, deterministic ranking, score explanations, and sensitivity analysis so users can understand why an option ranked highly and how rankings change when decision priorities change.

The package is domain-independent. It can support climate and environmental decision-support applications without being tied to a particular city, dataset, or user interface.

## Features

- Min-max normalization
- Priority-aware criterion normalization
- Higher-is-priority and lower-is-priority criteria
- Weight validation and automatic weight normalization
- Weighted multi-criteria scoring
- Multi-option scoring
- Pandas DataFrame scoring and ranking
- Per-criterion score contribution breakdowns
- Deterministic ranking
- Top-N shortlist generation
- Weight-sensitivity analysis
- Rank-stability analysis
- Min/median/max range summaries

## Installation

Install from PyPI:

```bash
pip install climate-priority-kit
```

For local development:

```bash
pip install -e .
```

## Quick Start

```python
from climate_priority_kit import weighted_score

criteria = [0.8, 0.7, 0.9]
weights = [0.4, 0.3, 0.3]

score = weighted_score(
    criteria,
    weights,
)

print(score)
```

Output:

```text
0.8
```

Weights are normalized automatically, so:

```python
[4, 3, 3]
```

and:

```python
[0.4, 0.3, 0.3]
```

represent the same relative weighting.

## Pandas DataFrame Support

`score_dataframe()` makes it easy to score and rank alternatives already stored in a pandas DataFrame.

Each row represents an alternative, while selected columns contain normalized criterion values.

```python
import pandas as pd

from climate_priority_kit import score_dataframe

df = pd.DataFrame({
    "option": ["A", "B", "C"],
    "cost": [0.8, 0.6, 0.9],
    "quality": [0.7, 0.9, 0.8],
    "reliability": [0.9, 0.8, 0.7],
})

result = score_dataframe(
    df,
    criteria=["cost", "quality", "reliability"],
    weights={
        "cost": 0.3,
        "quality": 0.4,
        "reliability": 0.3,
    },
)

print(result)

Output:
  option  cost  quality  reliability  score  rank
0      A   0.8      0.7          0.9   0.79     2
1      B   0.6      0.9          0.8   0.78     3
2      C   0.9      0.8          0.7   0.80     1

## Criterion Direction
Different criteria may have different relationships with priority.

For example, in an urban-shade screening application:

- higher surface heat may indicate greater priority;
- higher social vulnerability may indicate greater priority;
- lower existing tree canopy may indicate greater priority.

`normalize_criterion()` handles this explicitly.

### Higher Values Mean Higher Priority

```python
from climate_priority_kit import normalize_criterion

heat = normalize_criterion(
    [40, 45, 50],
    direction="higher",
)

print(heat)
```

Output:

```text
[0.0, 0.5, 1.0]
```

### Lower Values Mean Higher Priority

```python
canopy = normalize_criterion(
    [5, 20, 40],
    direction="lower",
)

print(canopy)
```

The location with the lowest existing canopy receives the highest normalized priority value.

Criterion direction is supplied by the user. The library does not determine which direction is appropriate for a particular decision.

## Multi-Criteria Scoring

Suppose three normalized criteria are used:

```text
Heat                40%
Canopy deficit      30%
Vulnerability       30%
```

These percentages are **decision weights**.

They do not mean that heat will decrease by 40% or that these weights are universally correct.

They simply specify how strongly each criterion contributes to the combined score under one decision model.

## Explainable Scores

`score_breakdown()` shows how each criterion contributes to a final score.

```python
from climate_priority_kit import score_breakdown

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

result = score_breakdown(
    criteria,
    weights,
)

print(result)
```

Conceptually:

```text
Heat contribution             0.360
Canopy-deficit contribution   0.240
Vulnerability contribution    0.210
                              -----
Total score                   0.810
```

This allows a consuming application to explain **why** an option received its score instead of presenting an unexplained ranking.

## Score Multiple Options

`score_options()` applies the same decision model to multiple alternatives.

```python
from climate_priority_kit import score_options

options = {
    "Area A": {
        "heat": 0.9,
        "canopy_deficit": 0.8,
        "vulnerability": 0.7,
    },
    "Area B": {
        "heat": 0.6,
        "canopy_deficit": 0.5,
        "vulnerability": 0.4,
    },
}

weights = {
    "heat": 0.4,
    "canopy_deficit": 0.3,
    "vulnerability": 0.3,
}

scores = score_options(
    options,
    weights,
)

print(scores)
```

## Ranking

Scores can be converted into a deterministic ranking.

```python
from climate_priority_kit import rank_scores

ranking = rank_scores(scores)

print(ranking)
```

Higher scores appear first.

Ties preserve the original input order.

## Create a Shortlist

`top_n()` returns the highest-scoring alternatives.

```python
from climate_priority_kit import top_n

shortlist = top_n(
    scores,
    3,
)
```

A shortlist is a screening result. It should not automatically be interpreted as an intervention recommendation.

## Sensitivity Analysis

Decision rankings can depend on the selected weights.

For example:

```text
Balanced
Heat                40%
Canopy deficit      30%
Vulnerability       30%

Heat priority
Heat                60%
Canopy deficit      20%
Vulnerability       20%

Equity priority
Heat                20%
Canopy deficit      20%
Vulnerability       60%
```

`weight_sensitivity()` recalculates scores and rankings under alternative weighting assumptions.

```python
from climate_priority_kit import weight_sensitivity

scenarios = {
    "balanced": {
        "heat": 0.4,
        "canopy_deficit": 0.3,
        "vulnerability": 0.3,
    },
    "heat_priority": {
        "heat": 0.6,
        "canopy_deficit": 0.2,
        "vulnerability": 0.2,
    },
    "equity_priority": {
        "heat": 0.2,
        "canopy_deficit": 0.2,
        "vulnerability": 0.6,
    },
}

results = weight_sensitivity(
    options,
    scenarios,
)
```

This answers:

> **Does the decision change when the priorities change?**

## Rank Stability

`rank_stability()` summarizes how much an alternative moves across weighting scenarios.

```python
from climate_priority_kit import rank_stability

stability = rank_stability(results)
```

For example:

```text
Area A
Best rank:    1
Worst rank:   2
Rank spread:  1
```

indicates relatively stable ranking across the tested scenarios.

Whereas:

```text
Area B
Best rank:    1
Worst rank:   8
Rank spread:  7
```

indicates that the apparent priority of Area B depends strongly on the weighting assumptions.

Rank stability is a sensitivity measure. It is **not a statistical confidence interval**.

## Example: Shade-Priority Screening

A shade-screening application could use:

```text
Surface heat
      +
Canopy deficit
      +
Social vulnerability
      ↓
Normalize criteria
      ↓
Apply explicit weights
      ↓
Calculate scores
      ↓
Explain contributions
      ↓
Rank alternatives
      ↓
Create shortlist
      ↓
Test alternative priorities
      ↓
Evaluate rank stability
```

The package includes an illustrative example:

```text
examples/shadesignal_example.py
```

Run it with:

```bash
python examples/shadesignal_example.py
```

The example values are illustrative and are **not real census-tract observations or planting recommendations**.

## Public API

Version 0.2 provides:

```python
normalize_minmax()
normalize_criterion()

validate_weights()

weighted_score()
score_breakdown()
score_options()
score_dataframe()
rank_options()
rank_scores()
top_n()

summarize_range()
sensitivity_summary()
weight_sensitivity()
rank_stability()
```

See [`SPEC.md`](SPEC.md) for detailed behavior, validation rules, examples, and non-goals.

## Relationship to Applications

`climate-priority-kit` performs decision calculations.

A consuming application is responsible for obtaining and preparing its own data.

Conceptually:

```text
Data sources
     ↓
Application data processing
     ↓
climate-priority-kit
     ↓
Scores + ranking + explanations + sensitivity
     ↓
Application interface
     ↓
Human decision-maker
```

The library itself does not know whether an option represents a census tract, restoration project, water-conservation strategy, infrastructure project, or another type of alternative.

This separation keeps the package reusable.

## Missing Data

Version 0.2 does not silently replace missing criterion values.

A consuming application should explicitly determine whether incomplete alternatives should be:

- excluded from scoring;
- reported separately;
- or handled using a documented external imputation method.

Missing data should not automatically become zero unless zero is genuinely the intended value.

## Testing

Run the complete test suite with:

```bash
python -m pytest -q
```

Version 0.2 includes tests covering:

- normal inputs;
- empty inputs;
- invalid types;
- Boolean values;
- constant values;
- criterion direction;
- invalid weights;
- automatic weight normalization;
- mismatched criteria;
- score contributions;
- multi-option scoring;
- deterministic ranking;
- ranking ties;
- Top-N shortlists;
- range summaries;
- alternative weighting scenarios;
- rank changes;
- rank stability.

## Design Boundaries

`climate-priority-kit` intentionally does **not**:

- train machine-learning models;
- predict temperature;
- predict climate conditions;
- simulate tree growth;
- estimate cooling from a number of trees;
- download public datasets;
- perform GIS processing;
- render maps;
- provide a web interface;
- make network calls;
- manage databases;
- authenticate users;
- determine objectively correct decision weights;
- make official policy or planting recommendations.

These boundaries keep the package lightweight, transparent, testable, and reusable.

## Limitations

The package performs mathematical decision-support calculations.

A high score means that an option ranks highly **under the supplied criteria, normalization choices, and weights**.

It does not prove that the option is objectively better, physically feasible, scientifically optimal, or appropriate for implementation.

Domain expertise, data quality, feasibility assessment, and human judgment remain necessary.

## License

MIT License