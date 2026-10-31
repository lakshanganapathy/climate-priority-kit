import pytest

from climate_priority_kit.normalization import normalize_criterion


def test_higher_direction():
    result = normalize_criterion(
        [40, 45, 50],
        direction="higher",
    )

    assert result == pytest.approx([0.0, 0.5, 1.0])


def test_lower_direction():
    result = normalize_criterion(
        [5, 20, 40],
        direction="lower",
    )

    assert result == pytest.approx([
        1.0,
        0.5714285714,
        0.0,
    ])


def test_default_direction_is_higher():
    result = normalize_criterion([10, 20, 30])

    assert result == pytest.approx([0.0, 0.5, 1.0])


def test_constant_values_return_zeros():
    result = normalize_criterion(
        [10, 10, 10],
        direction="higher",
    )

    assert result == [0.0, 0.0, 0.0]


def test_empty_values_rejected():
    with pytest.raises(ValueError):
        normalize_criterion([])


def test_invalid_direction_rejected():
    with pytest.raises(ValueError):
        normalize_criterion(
            [1, 2, 3],
            direction="sideways",
        )


def test_non_numeric_value_rejected():
    with pytest.raises(TypeError):
        normalize_criterion([1, "bad", 3])


def test_bool_value_rejected():
    with pytest.raises(TypeError):
        normalize_criterion([1, True, 3])