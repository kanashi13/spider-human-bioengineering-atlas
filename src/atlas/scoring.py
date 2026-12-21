"""Deterministic feasibility-score helpers."""

from dataclasses import dataclass

import pandas as pd


@dataclass(frozen=True)
class FeasibilityScore:
    """One record's feasibility components and composite score."""

    accession: str
    codon_adaptation: float
    repeat_stability: float
    secretion_signal: float
    aggregation_risk: float
    immunogenicity: float
    domain_completeness: float
    composite: float


def normalize(x: float, lo: float = 0.0, hi: float = 1.0) -> float:
    """Clamp and linearly normalize a value to [0, 1]."""
    if hi <= lo:
        raise ValueError("hi must be greater than lo")
    if x <= lo:
        return 0.0
    if x >= hi:
        return 1.0
    return (x - lo) / (hi - lo)


def composite_score(values: dict[str, float], weights: dict[str, float]) -> float:
    """Return a weighted mean of supplied components."""
    total_weight = sum(weights.values())
    if total_weight == 0:
        return 0.0
    weighted = sum(values.get(name, 0.0) * weight for name, weight in weights.items())
    return weighted / total_weight


def to_dataframe(scores: list[FeasibilityScore]) -> pd.DataFrame:
    """Convert feasibility-score records to a tabular dataframe."""
    return pd.DataFrame([score.__dict__ for score in scores])
