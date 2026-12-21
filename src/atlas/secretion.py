"""Heuristic signal-peptide hints."""


def has_n_terminal_signal_hint(seq: str) -> bool:
    """Return a crude N-terminal hydrophobic-run hint.

    This is heuristic only. It is not a substitute for SignalP or
    experimental validation (PMID: TBD — grade D).
    """
    residues = seq.upper()
    if not residues or residues[0] != "M" or len(residues) < 13:
        return False
    hydrophobic = set("AVILMFWY")
    return sum(residue in hydrophobic for residue in residues[1:13]) >= 7


def n_terminal_hydrophobic_fraction(seq: str) -> float:
    """Return the fraction of hydrophobic residues in the first 12 residues."""
    residues = seq.upper()
    if not residues:
        return 0.0
    window = residues[1:13]
    if not window:
        return 0.0
    hydrophobic = set("AVILMFWY")
    return sum(residue in hydrophobic for residue in window) / len(window)
