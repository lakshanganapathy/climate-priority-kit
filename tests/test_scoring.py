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