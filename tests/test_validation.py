import pytest

from climate_priority_kit.validation import (
    validate_numeric,
    validate_weights,
)


def test_validate_numeric_accepts_numbers():
    validate_numeric([1, 2.5, -3], "values")


def test_validate_numeric_rejects_string():
    with pytest.raises(TypeError):
        validate_numeric([1, "bad", 3], "values")


def test_validate_numeric_rejects_bool():
    with pytest.raises(TypeError):
        validate_numeric([1, True, 3], "values")


def test_validate_weights_normalizes_weights():
    result = validate_weights([4, 3, 3])

    assert result == pytest.approx([0.4, 0.3, 0.3])


def test_validate_weights_already_normalized():
    result = validate_weights([0.4, 0.3, 0.3])

    assert result == pytest.approx([0.4, 0.3, 0.3])


def test_validate_weights_rejects_empty():
    with pytest.raises(ValueError):
        validate_weights([])


def test_validate_weights_rejects_negative():
    with pytest.raises(ValueError):
        validate_weights([0.5, -0.2, 0.7])


def test_validate_weights_rejects_zero_total():
    with pytest.raises(ValueError):
        validate_weights([0, 0, 0])


def test_validate_weights_rejects_non_numeric():
    with pytest.raises(TypeError):
        validate_weights([0.5, "bad", 0.5])


def test_validate_weights_rejects_bool():
    with pytest.raises(TypeError):
        validate_weights([0.5, True, 0.5])