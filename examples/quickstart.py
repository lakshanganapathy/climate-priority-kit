"""Quickstart example for climate-priority-kit."""

from climate_priority_kit import (
    normalize_minmax,
    rank_options,
    sensitivity_summary,
    weighted_score,
)


# Three hypothetical climate-intervention sites
sites = ["Site A", "Site B", "Site C"]

# Illustrative raw criterion values
cooling = [2.1, 1.4, 1.8]
vulnerability = [0.7, 0.9, 0.5]
canopy_deficit = [0.9, 0.6, 0.8]

# Normalize each criterion to the range 0-1
cooling_norm = normalize_minmax(cooling)
vulnerability_norm = normalize_minmax(vulnerability)
canopy_deficit_norm = normalize_minmax(canopy_deficit)

# Example priority weights:
# 40% cooling, 30% vulnerability, 30% canopy deficit
weights = [0.4, 0.3, 0.3]

scores = []

for index in range(len(sites)):
    criteria = [
        cooling_norm[index],
        vulnerability_norm[index],
        canopy_deficit_norm[index],
    ]

    score = weighted_score(criteria, weights)
    scores.append(score)

ranked_sites = rank_options(sites, scores)

print("Climate intervention ranking")
print("----------------------------")

for position, (site, score) in enumerate(ranked_sites, start=1):
    print(f"{position}. {site}: {score:.3f}")


# Examine one site's score under different priorities
site_a_criteria = [
    cooling_norm[0],
    vulnerability_norm[0],
    canopy_deficit_norm[0],
]

scenarios = {
    "balanced": [0.4, 0.3, 0.3],
    "cooling_priority": [0.6, 0.2, 0.2],
    "vulnerability_priority": [0.2, 0.6, 0.2],
}

sensitivity = sensitivity_summary(
    site_a_criteria,
    scenarios,
)

print("\nSite A sensitivity")
print("------------------")

for scenario, score in sensitivity.items():
    print(f"{scenario}: {score:.3f}")