"""Sensitivity analysis utilities for climate-priority-kit.

This module provides deterministic functions for summarizing ranges
and evaluating how weighted scores change under alternative weighting
assumptions.
"""

from numbers import Real
from statistics import median
from typing import Mapping, Sequence

from climate_priority_kit.scoring import weighted_score


def _validate_numeric(values: Sequence[Real], name: str) -> None:
    """Validate that every value in a sequence is numeric."""
    for value in values:
        if isinstance(value, bool) or not isinstance(value, Real):
            raise TypeError(f"{name} must contain only numeric values.")


def summarize_range(values: Sequence[Real]) -> dict[str, float]:
    """Summarize the range of numeric scenario results.

    Parameters
    ----------
    values:
        Numeric values to summarize.

    Returns
    -------
    dict[str, float]
        Dictionary containing minimum, median, maximum, and spread.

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

    return {
        "min": float(minimum),
        "median": float(median(values)),
        "max": float(maximum),
        "spread": float(maximum - minimum),
    }


def sensitivity_summary(
    criteria: Sequence[Real],
    scenarios: Mapping[str, Sequence[Real]],
) -> dict[str, float]:
    """Evaluate weighted scores under alternative weighting scenarios.

    Each scenario contains a set of weights applied to the same
    criterion values. Weight validation and normalization are handled
    by ``weighted_score``.

    Parameters
    ----------
    criteria:
        Numeric criterion values.

    scenarios:
        Mapping from scenario names to weight sequences.

    Returns
    -------
    dict[str, float]
        Mapping from scenario names to calculated weighted scores.

    Raises
    ------
    ValueError
        If scenarios is empty or a scenario has invalid weights.
    TypeError
        If a scenario name is not a string or inputs contain
        unsupported values.
    """
    if len(scenarios) == 0:
        raise ValueError("scenarios must not be empty.")

    results: dict[str, float] = {}

    for scenario_name, weights in scenarios.items():

        if not isinstance(scenario_name, str):
            raise TypeError("scenario names must be strings.")

        results[scenario_name] = weighted_score(
            criteria,
            weights,
        )

    return results