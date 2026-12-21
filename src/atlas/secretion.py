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
