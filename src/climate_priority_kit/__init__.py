"""Transparent multi-criteria decision-support tools."""
from climate_priority_kit.normalization import normalize_criterion
from climate_priority_kit.ranking import (
    rank_scores,
    top_n,
)
from climate_priority_kit.scoring import (
    normalize_minmax,
    rank_options,
    score_breakdown,
    score_options,
    weighted_score,
)
from climate_priority_kit.sensitivity import (
    rank_stability,
    sensitivity_summary,
    summarize_range,
    weight_sensitivity,
)
from climate_priority_kit.validation import validate_weights
from .dataframe import score_dataframe
__version__ = "0.3.0"

__all__ = [
    "normalize_minmax",
    "normalize_criterion",
    "weighted_score",
    "score_breakdown",
    "score_options",
    "rank_options",
    "rank_scores",
    "top_n",
    "summarize_range",
    "sensitivity_summary",
    "weight_sensitivity",
    "rank_stability",
    "validate_weights",
    "score_dataframe",
]