"""Core scoring utilities for climate-priority-kit.

This module provides transparent, deterministic functions for
normalizing criteria, calculating weighted scores, and ranking options.
"""

from numbers import Real
from typing import Sequence


def _validate_numeric(values: Sequence[Real], name: str) -> None:
    """Validate that every value in a sequence is numeric."""
    for value in values:
        if isinstance(value, bool) or not isinstance(value, Real):
            raise TypeError(f"{name} must contain only numeric values.")


def normalize_minmax(values: Sequence[Real]) -> list[float]:
    """Normalize numeric values to the range 0 to 1.

    If all values are equal, a list of zeros is returned because
    the values provide no relative differentiation.

    Parameters
    ----------
    values:
        Numeric values to normalize.

    Returns
    -------
    list[float]
        Values normalized to the interval [0, 1].

    Raises
    ------
    ValueError
        If values is empty.
    TypeError
        If any value is non-numeric.
    """
    if len(values) == 0:
        raise ValueError("values must not be empty.")

    _validate_numeric(values, "values")

    minimum = min(values)
    maximum = max(values)

    if maximum == minimum:
        return [0.0 for _ in values]

    value_range = maximum - minimum

    return [
        float((value - minimum) / value_range)
        for value in values
    ]


def weighted_score(
    criteria: Sequence[Real],
    weights: Sequence[Real],
) -> float:
    """Calculate a weighted score from criteria and user-defined weights.

    Weights are normalized internally, so weights such as [4, 3, 3]
    are equivalent to [0.4, 0.3, 0.3].

    Parameters
    ----------
    criteria:
        Numeric criterion values.
    weights:
        Non-negative weights corresponding to each criterion.

    Returns
    -------
    float
        Weighted score.

    Raises
    ------
    ValueError
        If inputs are empty, lengths differ, a weight is negative,
        or the total weight is zero.
    TypeError
        If criteria or weights contain non-numeric values.
    """
    if len(criteria) == 0:
        raise ValueError("criteria must not be empty.")

    if len(weights) == 0:
        raise ValueError("weights must not be empty.")

    if len(criteria) != len(weights):
        raise ValueError(
            "criteria and weights must have the same length."
        )

    _validate_numeric(criteria, "criteria")
    _validate_numeric(weights, "weights")

    if any(weight < 0 for weight in weights):
        raise ValueError("weights must be non-negative.")

    total_weight = sum(weights)

    if total_weight == 0:
        raise ValueError("total weight must be greater than zero.")

    normalized_weights = [
        weight / total_weight
        for weight in weights
    ]

    score = sum(
        criterion * weight
        for criterion, weight in zip(criteria, normalized_weights)
    )

    return float(score)


def rank_options(
    options: Sequence[str],
    scores: Sequence[Real],
) -> list[tuple[str, float]]:
    """Rank options from highest score to lowest score.

    Tied scores retain their original input order.

    Parameters
    ----------
    options:
        Unique option names.
    scores:
        Numeric scores corresponding to each option.

    Returns
    -------
    list[tuple[str, float]]
        Option-score pairs ordered from highest to lowest score.

    Raises
    ------
    ValueError
        If lengths differ or option names are duplicated.
    TypeError
        If option names are not strings or scores are non-numeric.
    """
    if len(options) != len(scores):
        raise ValueError(
            "options and scores must have the same length."
        )

    if any(not isinstance(option, str) for option in options):
        raise TypeError("options must contain only strings.")

    if len(set(options)) != len(options):
        raise ValueError("option names must be unique.")

    _validate_numeric(scores, "scores")

    ranked = sorted(
        zip(options, scores),
        key=lambda item: item[1],
        reverse=True,
    )

    return [
        (option, float(score))
        for option, score in ranked
    ]
def score_breakdown(
    criteria: dict[str, Real],
    weights: dict[str, Real],
) -> dict[str, object]:
    """Calculate a weighted score and show each criterion's contribution.

    Criterion and weight dictionaries must contain the same keys.
    Weights are normalized automatically.

    Returns a dictionary containing normalized weights,
    weighted contributions, and the total score.
    """
    if not criteria:
        raise ValueError("criteria must not be empty.")

    if not weights:
        raise ValueError("weights must not be empty.")

    if set(criteria) != set(weights):
        raise ValueError(
            "criteria and weights must contain the same keys."
        )

    _validate_numeric(list(criteria.values()), "criteria")

    from climate_priority_kit.validation import validate_weights

    criterion_names = list(criteria.keys())

    normalized_weights = validate_weights(
        [weights[name] for name in criterion_names]
    )

    contributions = {
        name: float(criteria[name] * weight)
        for name, weight in zip(
            criterion_names,
            normalized_weights,
        )
    }

    total = float(sum(contributions.values()))

    return {
        "weights": {
            name: weight
            for name, weight in zip(
                criterion_names,
                normalized_weights,
            )
        },
        "contributions": contributions,
        "score": total,
    }


def score_options(
    options: dict[str, dict[str, Real]],
    weights: dict[str, Real],
) -> dict[str, float]:
    """Calculate weighted scores for multiple options.

    Each option must provide the same criteria represented by weights.
    """
    if not options:
        return {}

    if not weights:
        raise ValueError("weights must not be empty.")

    results: dict[str, float] = {}

    for option_name, criteria in options.items():
        if not isinstance(option_name, str):
            raise TypeError("option names must be strings.")

        breakdown = score_breakdown(criteria, weights)
        results[option_name] = float(breakdown["score"])

    return results