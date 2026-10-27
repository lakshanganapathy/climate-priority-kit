# climate-priority-kit

A lightweight Python library for transparent multi-criteria scoring, ranking, and sensitivity analysis for climate interventions.

`climate-priority-kit` provides reusable tools for comparing climate-intervention options using explicit criteria and user-defined priorities. The calculations are deterministic and transparent, making it easy to understand how a score or ranking was produced.

## Features

- Min-max normalization
- Weighted multi-criteria scoring
- Deterministic ranking
- Sensitivity analysis across alternative weighting assumptions
- Min/median/max range summaries

## Installation

For local development:

```bash
pip install -e .
```

## Quick Start

```python
from climate_priority_kit import weighted_score

criteria = [0.8, 0.7, 0.9]
weights = [0.4, 0.3, 0.3]

score = weighted_score(criteria, weights)

print(score)
```

Output:

```text
0.8
```

Weights are normalized automatically, so `[4, 3, 3]` and `[0.4, 0.3, 0.3]` produce the same result.

## Example: Climate-Intervention Prioritization

A climate-intervention analysis can compare alternatives using criteria such as:

- cooling potential
- social vulnerability
- canopy deficit
- cost
- water demand

For example, a tree-planting prioritization might assign:

- 40% to cooling potential
- 30% to social vulnerability
- 30% to canopy deficit

The library can calculate scores, rank alternatives, and examine how results change when the weighting assumptions change.

See [`examples/quickstart.py`](examples/quickstart.py) for a complete example.

## API

The initial API provides five functions:

```python
normalize_minmax()
weighted_score()
rank_options()
summarize_range()
sensitivity_summary()
```

See [`SPEC.md`](SPEC.md) for detailed behavior and validation rules.

## Testing

Run the test suite with:

```bash
python -m pytest -q
```

## Limitations

`climate-priority-kit` provides mathematical decision-support utilities. It does not determine which criteria or weights are objectively correct and does not provide scientifically validated climate predictions or policy recommendations.

Example values included with the package are illustrative unless otherwise documented.

## License

MIT License