# Climate Priority Kit — Design Decisions

This document records the major design choices, assumptions, scope boundaries,
and limitations of climate-priority-kit.

## 1. Project Purpose

climate-priority-kit is a small Python package for transparent multi-criteria
prioritization and sensitivity analysis.

It is intended for students, developers, researchers, and prototype builders
who need simple, inspectable decision-support functions.

The package is not intended to provide authoritative climate-policy,
infrastructure, or investment recommendations.

## 2. Why a Separate Python Package

The prioritization logic was separated from application user interfaces so
that the underlying methods can be reused independently.

The package contains calculation logic rather than Streamlit, website, or
database code.

This allows the same methods to be tested and reused in different climate or
civic decision-support prototypes.

## 3. Transparent Scoring

The package favors explicit mathematical operations over black-box prediction.

Core operations include:

- normalization;
- weighted scoring;
- ranking;
- sensitivity analysis; and
- range summaries.

Inputs and weights remain visible so users can understand why one option
receives a different score from another.

## 4. User Weights

Weights represent user-selected priorities.

They should not be interpreted as scientifically established universal
importance values.

Where appropriate, weights are normalized so that users do not need to
manually make them sum exactly to 1.

## 5. Normalization

Normalization is used to place criteria with different numeric scales onto a
comparable scale before weighted scoring.

The package defines explicit behavior for edge cases such as constant values
and invalid inputs rather than silently producing misleading results.

## 6. Ranking

Ranking functions are designed to behave deterministically.

Stable and understandable ranking behavior is preferred over unnecessarily
complex optimization methods.

The package does not claim that the highest-ranked option is objectively the
best real-world intervention.

A ranking is conditional on the supplied criteria, values, assumptions, and
weights.

## 7. Sensitivity Analysis

Sensitivity functions help users examine how scores or rankings respond when
assumptions or weights change.

Sensitivity results indicate dependence on assumptions.

They should not automatically be interpreted as statistical uncertainty or
confidence intervals.

## 8. Input Design

The package primarily uses ordinary Python data structures such as lists and
dictionaries.

This decision keeps the package lightweight and avoids requiring a large
scientific-computing dependency stack for basic use.

## 9. Testing

Core functions are covered by automated unit tests.

Tests include normal cases and important edge cases so that behavior is
explicit and reproducible.

Deterministic output is preferred so results can be inspected and tested
reliably.

## 10. Example Data

Examples involving climate interventions are illustrative unless explicitly
documented otherwise.

Example scores should not be interpreted as measured environmental impact,
validated cost estimates, or official intervention priorities.

## 11. Scope Decisions

The package intentionally does not include:

- a graphical user interface;
- web application code;
- databases;
- authentication;
- live climate-data APIs;
- machine-learning prediction;
- geospatial processing frameworks;
- automatic policy recommendations; or
- a complete climate-risk model.

These features are outside the scope of a small reusable prioritization
library.

## 12. Relationship to Applications

The package is designed so its methods can support climate and civic
decision-support prototypes without being tied to a specific application.

Applications remain responsible for defining and validating their own
criteria, data sources, assumptions, and interpretation.

## 13. Licensing and Reuse

The project includes an open-source license so the terms of reuse are
explicit.

Users who reuse the package remain responsible for validating whether the
method and inputs are appropriate for their particular decision context.

## 14. Current Status

climate-priority-kit is a versioned portfolio Python package with documented
functions, examples, automated tests, package metadata, and GitHub releases.

It demonstrates reusable software design, transparent decision-support
methods, testing, documentation, and package engineering.