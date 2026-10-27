import pytest

from climate_priority_kit.sensitivity import (
    summarize_range,
    sensitivity_summary,
)


# -------------------------
# summarize_range tests
# -------------------------

def test_summarize_range_basic():
    result = summarize_range([0.6, 0.7, 0.8])

    assert result["min"] == pytest.approx(0.6)
    assert result["median"] == pytest.approx(0.7)
    assert result["max"] == pytest.approx(0.8)
    assert result["spread"] == pytest.approx(0.2)


def test_summarize_range_even_values():
    result = summarize_range([0.4, 0.6, 0.8, 1.0])

    assert result["min"] == pytest.approx(0.4)
    assert result["median"] == pytest.approx(0.7)
    assert result["max"] == pytest.approx(1.0)
    assert result["spread"] == pytest.approx(0.6)


def test_summarize_range_single_value():
    result = summarize_range([0.75])

    assert result == {
        "min": 0.75,
        "median": 0.75,
        "max": 0.75,
        "spread": 0.0,
    }


def test_summarize_range_unordered():
    result = summarize_range([0.9, 0.2, 0.6])

    assert result["min"] == pytest.approx(0.2)
    assert result["median"] == pytest.approx(0.6)
    assert result["max"] == pytest.approx(0.9)
    assert result["spread"] == pytest.approx(0.7)


def test_summarize_range_negative_values():
    result = summarize_range([-2, 0, 2])

    assert result["min"] == pytest.approx(-2.0)
    assert result["median"] == pytest.approx(0.0)
    assert result["max"] == pytest.approx(2.0)
    assert result["spread"] == pytest.approx(4.0)


def test_summarize_range_empty():
    with pytest.raises(ValueError):
        summarize_range([])


def test_summarize_range_non_numeric():
    with pytest.raises(TypeError):
        summarize_range([0.5, "bad", 0.8])


# -------------------------
# sensitivity_summary tests
# -------------------------

def test_sensitivity_summary_single_scenario():
    result = sensitivity_summary(
        [0.8, 0.7, 0.9],
        {
            "balanced": [0.4, 0.3, 0.3],
        },
    )

    assert result["balanced"] == pytest.approx(0.80)


def test_sensitivity_summary_multiple_scenarios():
    result = sensitivity_summary(
        [0.8, 0.7, 0.9],
        {
            "balanced": [0.4, 0.3, 0.3],
            "cooling_priority": [0.6, 0.2, 0.2],
            "vulnerability_priority": [0.2, 0.6, 0.2],
        },
    )

    assert result["balanced"] == pytest.approx(0.80)
    assert result["cooling_priority"] == pytest.approx(0.80)
    assert result["vulnerability_priority"] == pytest.approx(0.76)


def test_sensitivity_summary_normalizes_weights():
    result = sensitivity_summary(
        [0.8, 0.7, 0.9],
        {
            "balanced": [4, 3, 3],
        },
    )

    assert result["balanced"] == pytest.approx(0.80)


def test_sensitivity_summary_preserves_order():
    scenarios = {
        "scenario_a": [0.4, 0.3, 0.3],
        "scenario_b": [0.5, 0.2, 0.3],
        "scenario_c": [0.2, 0.5, 0.3],
    }

    result = sensitivity_summary(
        [0.8, 0.7, 0.9],
        scenarios,
    )

    assert list(result.keys()) == [
        "scenario_a",
        "scenario_b",
        "scenario_c",
    ]


def test_sensitivity_summary_empty_scenarios():
    with pytest.raises(ValueError):
        sensitivity_summary(
            [0.8, 0.7, 0.9],
            {},
        )


def test_sensitivity_summary_mismatched_weights():
    with pytest.raises(ValueError):
        sensitivity_summary(
            [0.8, 0.7, 0.9],
            {
                "bad_scenario": [0.5, 0.5],
            },
        )


def test_sensitivity_summary_negative_weight():
    with pytest.raises(ValueError):
        sensitivity_summary(
            [0.8, 0.7, 0.9],
            {
                "bad_scenario": [0.5, -0.2, 0.7],
            },
        )


def test_sensitivity_summary_non_string_name():
    with pytest.raises(TypeError):
        sensitivity_summary(
            [0.8, 0.7, 0.9],
            {
                123: [0.4, 0.3, 0.3],
            },
        )


def test_sensitivity_summary_deterministic():
    criteria = [0.8, 0.7, 0.9]

    scenarios = {
        "balanced": [0.4, 0.3, 0.3],
        "cooling_priority": [0.6, 0.2, 0.2],
    }

    first = sensitivity_summary(criteria, scenarios)
    second = sensitivity_summary(criteria, scenarios)

    assert first == second