# Changelog

All notable changes to `climate-priority-kit` will be documented here.

## [0.3.0] - 2026-12-28

### Added

- Pandas DataFrame support through `score_dataframe()`.
- Automatic score and rank columns for DataFrame-based alternatives.
- Validation for missing criterion columns and missing criterion weights.
- Tests for DataFrame scoring, ranking, input preservation, and validation.
- Documentation and examples for pandas-based workflows.

### Changed

- Added pandas as a package dependency.
- Expanded package metadata for MCDA/MCDM, weighted scoring, ranking, sensitivity analysis, and decision-analysis discoverability.
- Updated the README with DataFrame scoring and ranking examples.

## [0.2.0]

### Added

- Criterion normalization with higher- and lower-priority directions.
- Shared numeric and weight validation utilities.
- Multi-option scoring.
- Per-criterion score contribution breakdowns.
- Mapping-based ranking utilities.
- Top-N shortlist generation.
- Multi-scenario weight sensitivity analysis.
- Rank-stability summaries.
- Shade-priority screening example.

### Changed

- Expanded the public API for transparent multi-criteria decision analysis.
- Updated specification for version 0.2 functionality.

### Compatibility

- Existing version 0.1 scoring, ranking, range-summary, and sensitivity functions remain available.

## [0.1.0] - 2026-10-27

### Added

- Min-max normalization.
- Weighted multi-criteria scoring.
- Deterministic option ranking.
- Range summaries.
- Weight sensitivity analysis.
- Input validation and error handling.
- Automated test suite.
- Quickstart example.