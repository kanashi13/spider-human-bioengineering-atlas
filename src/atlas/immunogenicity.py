"""Conservative, non-predictive motif-risk heuristics."""

import re

MOTIF_RISK: dict[str, re.Pattern[str]] = {
    "NGlyc": re.compile(r"N[^P][ST]"),
    "Deamidation": re.compile(r"N[GS]"),
    "Isomerization": re.compile(r"D[GS]"),
    "Oxidation": re.compile(r"M"),
}


def motif_hits(seq: str) -> dict[str, int]:
    """Count heuristic motif matches in a protein sequence."""
    residues = seq.upper()
    return {name: len(pattern.findall(residues)) for name, pattern in MOTIF_RISK.items()}


def motif_risk_score(seq: str) -> float:
    """Return a normalized heuristic score.

    This is not a substitute for NetMHC or IEDB and has no predictive
    clinical meaning (PMID: TBD — grade D).
    """
    if not seq:
        return 0.0
    return min(1.0, sum(motif_hits(seq).values()) / len(seq))
