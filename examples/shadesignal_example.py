"""Example: transparent shade-priority screening.

This example demonstrates how climate-priority-kit can support
a ShadeSignal-like application.

The values below are illustrative and are not real census-tract
observations or planting recommendations.
"""

from climate_priority_kit import (
    normalize_criterion,
    rank_scores,
    rank_stability,
    score_breakdown,
    score_options,
    top_n,
    weight_sensitivity,
)


# ---------------------------------------------------------
# 1. Illustrative source data
# ---------------------------------------------------------

locations = {
    "Area A": {
        "heat": 48.0,
        "canopy": 3.0,
        "vulnerability": 0.82,
    },
    "Area B": {
        "heat": 45.0,
        "canopy": 18.0,
        "vulnerability": 0.35,
    },
    "Area C": {
        "heat": 47.0,
        "canopy": 7.0,
        "vulnerability": 0.65,
    },
    "Area D": {
        "heat": 43.0,
        "canopy": 5.0,
        "vulnerability": 0.75,
    },
}


# ---------------------------------------------------------
# 2. Normalize each criterion
# ---------------------------------------------------------

names = list(locations)

heat_values = [
    locations[name]["heat"]
    for name in names
]

canopy_values = [
    locations[name]["canopy"]
    for name in names
]

vulnerability_values = [
    locations[name]["vulnerability"]
    for name in names
]


heat_priority = normalize_criterion(
    heat_values,
    direction="higher",
)

canopy_priority = normalize_criterion(
    canopy_values,
    direction="lower",
)

vulnerability_priority = normalize_criterion(
    vulnerability_values,
    direction="higher",
)


# ---------------------------------------------------------
# 3. Build normalized options
# ---------------------------------------------------------

options = {}

for index, name in enumerate(names):
    options[name] = {
        "heat": heat_priority[index],
        "canopy_deficit": canopy_priority[index],
        "vulnerability": vulnerability_priority[index],
    }


# ---------------------------------------------------------
# 4. Define transparent decision weights
# ---------------------------------------------------------

balanced_weights = {
    "heat": 0.4,
    "canopy_deficit": 0.3,
    "vulnerability": 0.3,
}


# ---------------------------------------------------------
# 5. Score and rank all locations
# ---------------------------------------------------------

scores = score_options(
    options,
    balanced_weights,
)

ranking = rank_scores(scores)

shortlist = top_n(
    scores,
    3,
)


print("\nSHADE PRIORITY SCREENING")
print("------------------------")

for rank, (name, score) in enumerate(
    ranking,
    start=1,
):
    print(
        f"{rank}. {name}: "
        f"{score:.3f}"
    )


# ---------------------------------------------------------
# 6. Explain the highest-ranked location
# ---------------------------------------------------------

highest_name = ranking[0][0]

breakdown = score_breakdown(
    options[highest_name],
    balanced_weights,
)


print(
    f"\nWHY {highest_name} RANKED FIRST"
)

for criterion, contribution in breakdown[
    "contributions"
].items():
    print(
        f"{criterion}: "
        f"{contribution:.3f}"
    )

print(
    f"total score: "
    f"{breakdown['score']:.3f}"
)


# ---------------------------------------------------------
# 7. Test alternative priorities
# ---------------------------------------------------------

scenarios = {
    "balanced": {
        "heat": 0.4,
        "canopy_deficit": 0.3,
        "vulnerability": 0.3,
    },

    "heat_priority": {
        "heat": 0.6,
        "canopy_deficit": 0.2,
        "vulnerability": 0.2,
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

stability = rank_stability(
    sensitivity
)


print("\nRANKING BY SCENARIO")
print("-------------------")

for scenario_name, result in sensitivity.items():

    print(f"\n{scenario_name}")

    for rank, (name, score) in enumerate(
        result["ranking"],
        start=1,
    ):
        print(
            f"  {rank}. {name}: "
            f"{score:.3f}"
        )


print("\nRANK STABILITY")
print("--------------")

for name, summary in stability.items():

    print(
        f"{name}: "
        f"best={summary['best_rank']:.0f}, "
        f"worst={summary['worst_rank']:.0f}, "
        f"spread={summary['rank_spread']:.0f}"
    )


print("\nTOP 3 SHORTLIST")
print("---------------")

for name, score in shortlist:
    print(
        f"{name}: {score:.3f}"
    )


print(
    "\nThese results are illustrative screening outputs, "
    "not planting recommendations."
)