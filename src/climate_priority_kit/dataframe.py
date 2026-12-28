"""Pandas DataFrame helpers for multi-criteria scoring."""

from collections.abc import Mapping, Sequence

import pandas as pd

from climate_priority_kit.scoring import weighted_score


def score_dataframe(
    data: pd.DataFrame,
    criteria: Sequence[str],
    weights: Mapping[str, float],
) -> pd.DataFrame:
    """Score rows of a DataFrame using weighted multi-criteria scoring.

    Parameters
    ----------
    data:
        Input DataFrame. Each row represents one alternative.
    criteria:
        Column names to use as scoring criteria.
    weights:
        Mapping from criterion name to its decision weight.

    Returns
    -------
    pandas.DataFrame
        A copy of the input DataFrame with ``score`` and ``rank`` columns.

    Notes
    -----
    Criterion values are expected to already be normalized before calling
    this function.
    """
    if not isinstance(data, pd.DataFrame):
        raise TypeError("data must be a pandas DataFrame")

    if not criteria:
        raise ValueError("criteria must contain at least one column")

    criteria = list(criteria)

    missing_columns = [
        criterion for criterion in criteria if criterion not in data.columns
    ]
    if missing_columns:
        raise ValueError(
            f"Missing criterion columns: {missing_columns}"
        )

    missing_weights = [
        criterion for criterion in criteria if criterion not in weights
    ]
    if missing_weights:
        raise ValueError(
            f"Missing weights for criteria: {missing_weights}"
        )

    result = data.copy()

    result["score"] = result.apply(
        lambda row: weighted_score(
            [row[criterion] for criterion in criteria],
            [weights[criterion] for criterion in criteria],
        ),
        axis=1,
    )

    result["rank"] = (
        result["score"]
        .rank(method="first", ascending=False)
        .astype(int)
    )

    return result