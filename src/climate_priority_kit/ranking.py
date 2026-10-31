"""Ranking utilities for climate-priority-kit."""

from numbers import Real
from typing import Mapping

from climate_priority_kit.validation import validate_numeric


def rank_scores(
    scores: Mapping[str, Real],
) -> list[tuple[str, float]]:
    """Rank named options from highest score to lowest score.

    Ties preserve the original mapping order.
    """
    if not scores:
        return []

    if any(not isinstance(name, str) for name in scores):
        raise TypeError("option names must be strings.")

    validate_numeric(list(scores.values()), "scores")

    ranked = sorted(
        scores.items(),
        key=lambda item: item[1],
        reverse=True,
    )

    return [
        (name, float(score))
        for name, score in ranked
    ]


def top_n(
    scores: Mapping[str, Real],
    n: int,
) -> list[tuple[str, float]]:
    """Return the highest-scoring n options.

    Parameters
    ----------
    scores:
        Mapping from option names to numeric scores.
    n:
        Number of highest-scoring options to return.
    """
    if isinstance(n, bool) or not isinstance(n, int):
        raise TypeError("n must be an integer.")

    if n < 0:
        raise ValueError("n must be non-negative.")

    if n == 0:
        return []

    return rank_scores(scores)[:n]