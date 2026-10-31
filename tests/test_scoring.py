import pytest

from climate_priority_kit.scoring import (
    normalize_minmax,
    weighted_score,
    rank_options,
)


# -------------------------
# normalize_minmax tests
# -------------------------

def test_normalize_minmax_basic():
    result = normalize_minmax([10, 20, 30])
    assert result == pytest.approx([0.0, 0.5, 1.0])


def test_normalize_minmax_negative_values():
    result = normalize_minmax([-10, 0, 10])
    assert result == pytest.approx([0.0, 0.5, 1.0])


def test_normalize_minmax_constant_values():
    result = normalize_minmax([5, 5, 5])
    assert result == pytest.approx([0.0, 0.0, 0.0])


def test_normalize_minmax_empty():
    with pytest.raises(ValueError):
        normalize_minmax([])


def test_normalize_minmax_non_numeric():
    with pytest.raises(TypeError):
        normalize_minmax([1, "bad", 3])


# -------------------------
# weighted_score tests
# -------------------------

def test_weighted_score_basic():
    result = weighted_score(
        [0.8, 0.7, 0.9],
        [0.4, 0.3, 0.3],
    )
    assert result == pytest.approx(0.80)


def test_weighted_score_normalizes_weights():
    result = weighted_score(
        [0.8, 0.7, 0.9],
        [4, 3, 3],
    )
    assert result == pytest.approx(0.80)


def test_weighted_score_mismatched_lengths():
    with pytest.raises(ValueError):
        weighted_score(
            [0.8, 0.7],
            [0.4, 0.3, 0.3],
        )


def test_weighted_score_negative_weight():
    with pytest.raises(ValueError):
        weighted_score(
            [0.8, 0.7],
            [1.0, -0.5],
        )


def test_weighted_score_zero_total_weight():
    with pytest.raises(ValueError):
        weighted_score(
            [0.8, 0.7],
            [0.0, 0.0],
        )


def test_weighted_score_non_numeric():
    with pytest.raises(TypeError):
        weighted_score(
            [0.8, "bad"],
            [0.5, 0.5],
        )


# -------------------------
# rank_options tests
# -------------------------

def test_rank_options_basic():
    result = rank_options(
        ["Site A", "Site B", "Site C"],
        [0.80, 0.65, 0.72],
    )

    assert result == [
        ("Site A", 0.80),
        ("Site C", 0.72),
        ("Site B", 0.65),
    ]


def test_rank_options_preserves_ties():
    result = rank_options(
        ["Site A", "Site B", "Site C"],
        [0.8, 0.8, 0.6],
    )

    assert result == [
        ("Site A", 0.8),
        ("Site B", 0.8),
        ("Site C", 0.6),
    ]


def test_rank_options_empty():
    assert rank_options([], []) == []


def test_rank_options_mismatched_lengths():
    with pytest.raises(ValueError):
        rank_options(
            ["Site A", "Site B"],
            [0.8],
        )


def test_rank_options_duplicate_options():
    with pytest.raises(ValueError):
        rank_options(
            ["Site A", "Site A"],
            [0.8, 0.7],
        )


def test_rank_options_non_numeric_score():
    with pytest.raises(TypeError):
        rank_options(
            ["Site A", "Site B"],
            [0.8, "bad"],
        )
def test_score_breakdown():
    from climate_priority_kit.scoring import score_breakdown

    result = score_breakdown(
        {
            "heat": 0.9,
            "canopy_deficit": 0.8,
            "vulnerability": 0.7,
        },
        {
            "heat": 0.4,
            "canopy_deficit": 0.3,
            "vulnerability": 0.3,
        },
    )

    assert result["score"] == pytest.approx(0.81)

    assert result["contributions"]["heat"] == pytest.approx(0.36)
    assert result["contributions"]["canopy_deficit"] == pytest.approx(0.24)
    assert result["contributions"]["vulnerability"] == pytest.approx(0.21)


def test_score_breakdown_normalizes_weights():
    from climate_priority_kit.scoring import score_breakdown

    result = score_breakdown(
        {
            "heat": 0.9,
            "canopy_deficit": 0.8,
            "vulnerability": 0.7,
        },
        {
            "heat": 4,
            "canopy_deficit": 3,
            "vulnerability": 3,
        },
    )

    assert result["weights"]["heat"] == pytest.approx(0.4)
    assert result["score"] == pytest.approx(0.81)


def test_score_breakdown_rejects_mismatched_criteria():
    from climate_priority_kit.scoring import score_breakdown

    with pytest.raises(ValueError):
        score_breakdown(
            {
                "heat": 0.9,
                "canopy_deficit": 0.8,
            },
            {
                "heat": 0.4,
                "canopy_deficit": 0.3,
                "vulnerability": 0.3,
            },
        )


def test_score_options():
    from climate_priority_kit.scoring import score_options

    options = {
        "Tract A": {
            "heat": 0.9,
            "canopy_deficit": 0.8,
            "vulnerability": 0.7,
        },
        "Tract B": {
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

    result = score_options(options, weights)

    assert result["Tract A"] == pytest.approx(0.81)
    assert result["Tract B"] == pytest.approx(0.51)


def test_score_options_empty_returns_empty_dict():
    from climate_priority_kit.scoring import score_options

    assert score_options(
        {},
        {
            "heat": 0.4,
            "canopy": 0.3,
            "vulnerability": 0.3,
        },
    ) == {}


def test_score_options_rejects_missing_criterion():
    from climate_priority_kit.scoring import score_options

    options = {
        "Tract A": {
            "heat": 0.9,
            "canopy_deficit": 0.8,
        }
    }

    weights = {
        "heat": 0.4,
        "canopy_deficit": 0.3,
        "vulnerability": 0.3,
    }

    with pytest.raises(ValueError):
        score_options(options, weights)