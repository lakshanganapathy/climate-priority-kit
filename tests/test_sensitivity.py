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

def test_weight_sensitivity():
    from climate_priority_kit.sensitivity import weight_sensitivity

    options = {
        "Tract A": {
            "heat": 0.9,
            "canopy_deficit": 0.8,
            "vulnerability": 0.4,
        },
        "Tract B": {
            "heat": 0.6,
            "canopy_deficit": 0.5,
            "vulnerability": 0.9,
        },
        "Tract C": {
            "heat": 0.7,
            "canopy_deficit": 0.7,
            "vulnerability": 0.6,
        },
    }

    scenarios = {
        "balanced": {
            "heat": 0.4,
            "canopy_deficit": 0.3,
            "vulnerability": 0.3,
        },
        "equity_priority": {
            "heat": 0.2,
            "canopy_deficit": 0.2,
            "vulnerability": 0.6,
        },
    }

    result = weight_sensitivity(options, scenarios)

    assert set(result) == {
        "balanced",
        "equity_priority",
    }

    assert result["balanced"]["ranking"][0][0] == "Tract A"
    assert result["equity_priority"]["ranking"][0][0] == "Tract B"


def test_weight_sensitivity_rejects_empty_options():
    from climate_priority_kit.sensitivity import weight_sensitivity

    with pytest.raises(ValueError):
        weight_sensitivity(
            {},
            {
                "balanced": {
                    "heat": 0.4,
                    "canopy": 0.3,
                    "vulnerability": 0.3,
                }
            },
        )


def test_weight_sensitivity_rejects_empty_scenarios():
    from climate_priority_kit.sensitivity import weight_sensitivity

    with pytest.raises(ValueError):
        weight_sensitivity(
            {
                "Tract A": {
                    "heat": 0.8,
                }
            },
            {},
        )


def test_rank_stability():
    from climate_priority_kit.sensitivity import (
        rank_stability,
        weight_sensitivity,
    )

    options = {
        "Tract A": {
            "heat": 0.9,
            "canopy_deficit": 0.8,
            "vulnerability": 0.4,
        },
        "Tract B": {
            "heat": 0.6,
            "canopy_deficit": 0.5,
            "vulnerability": 0.9,
        },
        "Tract C": {
            "heat": 0.7,
            "canopy_deficit": 0.7,
            "vulnerability": 0.6,
        },
    }

    scenarios = {
        "balanced": {
            "heat": 0.4,
            "canopy_deficit": 0.3,
            "vulnerability": 0.3,
        },
        "equity_priority": {
            "heat": 0.2,
            "canopy_deficit": 0.2,
            "vulnerability": 0.6,
        },
    }

    sensitivity = weight_sensitivity(
        options,
        scenarios,
    )

    result = rank_stability(sensitivity)

    assert result["Tract A"]["best_rank"] == 1.0
    assert result["Tract A"]["worst_rank"] == 3.0
    assert result["Tract A"]["rank_spread"] == 2.0

    assert result["Tract B"]["best_rank"] == 1.0
    assert result["Tract B"]["worst_rank"] == 3.0
    assert result["Tract B"]["rank_spread"] == 2.0


def test_rank_stability_for_stable_option():
    from climate_priority_kit.sensitivity import rank_stability

    sensitivity_results = {
        "scenario_1": {
            "ranking": [
                ("Tract A", 0.9),
                ("Tract B", 0.7),
            ]
        },
        "scenario_2": {
            "ranking": [
                ("Tract A", 0.8),
                ("Tract B", 0.6),
            ]
        },
    }

    result = rank_stability(sensitivity_results)

    assert result["Tract A"]["best_rank"] == 1.0
    assert result["Tract A"]["worst_rank"] == 1.0
    assert result["Tract A"]["rank_spread"] == 0.0


def test_rank_stability_rejects_empty():
    from climate_priority_kit.sensitivity import rank_stability

    with pytest.raises(ValueError):
        rank_stability({})