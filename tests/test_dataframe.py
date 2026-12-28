import pandas as pd
import pytest

from climate_priority_kit.dataframe import score_dataframe


def test_score_dataframe_adds_scores_and_ranks():
    data = pd.DataFrame(
        {
            "option": ["A", "B", "C"],
            "cost": [0.8, 0.6, 0.9],
            "quality": [0.7, 0.9, 0.8],
            "reliability": [0.9, 0.8, 0.7],
        }
    )

    weights = {
        "cost": 0.3,
        "quality": 0.4,
        "reliability": 0.3,
    }

    result = score_dataframe(
        data,
        criteria=["cost", "quality", "reliability"],
        weights=weights,
    )

    assert list(result["score"]) == pytest.approx(
        [0.79, 0.78, 0.80]
    )

    assert list(result["rank"]) == [2, 3, 1]


def test_score_dataframe_does_not_modify_input():
    data = pd.DataFrame(
        {
            "a": [0.5, 0.8],
            "b": [0.7, 0.4],
        }
    )

    original = data.copy()

    score_dataframe(
        data,
        criteria=["a", "b"],
        weights={"a": 0.5, "b": 0.5},
    )

    pd.testing.assert_frame_equal(data, original)


def test_score_dataframe_rejects_non_dataframe():
    with pytest.raises(TypeError):
        score_dataframe(
            {"a": [0.5]},
            criteria=["a"],
            weights={"a": 1.0},
        )


def test_score_dataframe_rejects_empty_criteria():
    data = pd.DataFrame({"a": [0.5]})

    with pytest.raises(ValueError):
        score_dataframe(
            data,
            criteria=[],
            weights={},
        )


def test_score_dataframe_rejects_missing_column():
    data = pd.DataFrame({"a": [0.5]})

    with pytest.raises(
        ValueError,
        match="Missing criterion columns",
    ):
        score_dataframe(
            data,
            criteria=["a", "b"],
            weights={"a": 0.5, "b": 0.5},
        )


def test_score_dataframe_rejects_missing_weight():
    data = pd.DataFrame(
        {
            "a": [0.5],
            "b": [0.7],
        }
    )

    with pytest.raises(
        ValueError,
        match="Missing weights",
    ):
        score_dataframe(
            data,
            criteria=["a", "b"],
            weights={"a": 1.0},
        )