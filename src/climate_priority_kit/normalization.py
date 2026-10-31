"""Normalization utilities for climate-priority-kit."""

from numbers import Real
from typing import Literal, Sequence

from climate_priority_kit.validation import validate_numeric


Direction = Literal["higher", "lower"]


def normalize_criterion(
    values: Sequence[Real],
    direction: Direction = "higher",
) -> list[float]:
    """Normalize criterion values to a 0-to-1 priority scale.

    Parameters
    ----------
    values:
        Numeric criterion values.

    direction:
        ``"higher"`` means larger original values represent greater
        priority.

        ``"lower"`` means smaller original values represent greater
        priority.

    Returns
    -------
    list[float]
        Normalized priority values between 0 and 1.

    Raises
    ------
    ValueError
        If values is empty or direction is invalid.
    TypeError
        If values contains non-numeric values.
    """
    if len(values) == 0:
        raise ValueError("values must not be empty.")

    if direction not in ("higher", "lower"):
        raise ValueError(
            "direction must be either 'higher' or 'lower'."
        )

    validate_numeric(values, "values")

    minimum = min(values)
    maximum = max(values)

    if maximum == minimum:
        return [0.0 for _ in values]

    value_range = maximum - minimum

    normalized = [
        float((value - minimum) / value_range)
        for value in values
    ]

    if direction == "lower":
        return [1.0 - value for value in normalized]

    return normalized