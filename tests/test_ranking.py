import pytest

from climate_priority_kit.ranking import rank_scores, top_n


def test_rank_scores_highest_first():
    scores = {
        "Tract A": 0.81,
        "Tract B": 0.51,
        "Tract C": 0.74,
        "Tract D": 0.88,
    }

    result = rank_scores(scores)

    assert result == [
        ("Tract D", 0.88),
        ("Tract A", 0.81),
        ("Tract C", 0.74),
        ("Tract B", 0.51),
    ]


def test_rank_scores_preserves_tie_order():
    scores = {
        "Tract A": 0.80,
        "Tract B": 0.80,
        "Tract C": 0.60,
    }

    result = rank_scores(scores)

    assert result == [
        ("Tract A", 0.80),
        ("Tract B", 0.80),
        ("Tract C", 0.60),
    ]


def test_rank_scores_empty():
    assert rank_scores({}) == []


def test_rank_scores_rejects_non_numeric_score():
    with pytest.raises(TypeError):
        rank_scores({
            "Tract A": 0.8,
            "Tract B": "bad",
        })


def test_rank_scores_rejects_bool_score():
    with pytest.raises(TypeError):
        rank_scores({
            "Tract A": 0.8,
            "Tract B": True,
        })


def test_top_n_returns_requested_number():
    scores = {
        "Tract A": 0.81,
        "Tract B": 0.51,
        "Tract C": 0.74,
        "Tract D": 0.88,
    }

    result = top_n(scores, 2)

    assert result == [
        ("Tract D", 0.88),
        ("Tract A", 0.81),
    ]


def test_top_n_larger_than_available():
    scores = {
        "Tract A": 0.81,
        "Tract B": 0.51,
    }

    assert top_n(scores, 10) == [
        ("Tract A", 0.81),
        ("Tract B", 0.51),
    ]


def test_top_n_zero():
    assert top_n({"Tract A": 0.8}, 0) == []


def test_top_n_rejects_negative():
    with pytest.raises(ValueError):
        top_n({"Tract A": 0.8}, -1)


def test_top_n_rejects_non_integer():
    with pytest.raises(TypeError):
        top_n({"Tract A": 0.8}, 2.5)


def test_top_n_rejects_bool():
    with pytest.raises(TypeError):
        top_n({"Tract A": 0.8}, True)