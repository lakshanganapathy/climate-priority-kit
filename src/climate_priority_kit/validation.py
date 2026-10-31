"""Validation helpers for climate-priority-kit."""

from numbers import Real
from typing import Sequence


def validate_numeric(values: Sequence[Real], name: str = "values") -> None:
    """Validate that a sequence contains only real numeric values."""
    for value in values:
        if isinstance(value, bool) or not isinstance(value, Real):
            raise TypeError(f"{name} must contain only numeric values.")


def validate_weights(weights: Sequence[Real]) -> list[float]:
    """Validate and normalize non-negative criterion weights.

    Weights do not need to sum to one. For example, [4, 3, 3]
    is normalized to [0.4, 0.3, 0.3].
    """
    if len(weights) == 0:
        raise ValueError("weights must not be empty.")

    validate_numeric(weights, "weights")

    if any(weight < 0 for weight in weights):
        raise ValueError("weights must be non-negative.")

    total = sum(weights)

    if total == 0:
        raise ValueError("total weight must be greater than zero.")

    return [float(weight / total) for weight in weights]