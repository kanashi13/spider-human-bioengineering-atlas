"""Codon heuristics based on the Kazusa human codon table."""

from collections.abc import Iterator

from Bio.Seq import Seq

# Relative adaptiveness values; source:
# https://www.kazusa.or.jp/codon/cgi-bin/showcodon.cgi?species=9606
HUMAN_CODON_USAGE: dict[str, float] = {
    "TTT": 0.46,
    "TTC": 0.54,
    "TTA": 0.08,
    "TTG": 0.13,
    "TCT": 0.19,
    "TCC": 0.22,
    "TCA": 0.15,
    "TCG": 0.06,
    "TAT": 0.44,
    "TAC": 0.56,
    "TAA": 0.30,
    "TAG": 0.30,
    "TGT": 0.46,
    "TGC": 0.54,
    "TGA": 0.47,
    "CTT": 0.13,
    "CTC": 0.20,
    "CTA": 0.07,
    "CTG": 0.40,
    "CCT": 0.29,
    "CCC": 0.33,
    "CCA": 0.28,
    "CCG": 0.11,
    "CAT": 0.42,
    "CAC": 0.58,
    "CAA": 0.27,
    "CAG": 0.73,
    "CGT": 0.08,
    "CGC": 0.18,
    "CGA": 0.11,
    "CGG": 0.21,
    "ATT": 0.36,
    "ATC": 0.48,
    "ATA": 0.16,
    "ATG": 1.00,
    "ACT": 0.24,
    "ACC": 0.36,
    "ACA": 0.28,
    "ACG": 0.11,
    "AAT": 0.47,
    "AAC": 0.53,
    "AAA": 0.43,
    "AAG": 0.57,
    "AGT": 0.15,
    "AGC": 0.24,
    "AGA": 0.20,
    "AGG": 0.20,
    "GTT": 0.18,
    "GTC": 0.24,
    "GTA": 0.12,
    "GTG": 0.46,
    "GCT": 0.27,
    "GCC": 0.40,
    "GCA": 0.23,
    "GCG": 0.11,
    "GAT": 0.46,
    "GAC": 0.54,
    "GAA": 0.42,
    "GAG": 0.58,
    "GGT": 0.16,
    "GGC": 0.34,
    "GGA": 0.25,
    "GGG": 0.25,
}


def back_translate(protein: str) -> str:
    """Naively back-translate amino acids using the first codon in the standard table."""
    table = {
        "A": "GCT",
        "R": "CGT",
        "N": "AAT",
        "D": "GAT",
        "C": "TGT",
        "Q": "CAA",
        "E": "GAA",
        "G": "GGT",
        "H": "CAT",
        "I": "ATT",
        "L": "CTT",
        "K": "AAA",
        "M": "ATG",
        "F": "TTT",
        "P": "CCT",
        "S": "TCT",
        "T": "ACT",
        "W": "TGG",
        "Y": "TAT",
        "V": "GTT",
    }
    return str(Seq("".join(table.get(residue.upper(), "") for residue in protein)))


def _codons(seq: str) -> Iterator[str]:
    """Yield complete in-frame codons from an input nucleotide sequence."""
    clean = seq.upper().replace(" ", "")
    for index in range(0, len(clean) - 2, 3):
        yield clean[index : index + 3]


def codon_adaptation_index(seq: str) -> float:
    """Return mean human relative codon weight, excluding stop codons."""
    weights = [
        HUMAN_CODON_USAGE[codon]
        for codon in _codons(seq)
        if codon in HUMAN_CODON_USAGE and codon not in {"TAA", "TAG", "TGA"}
    ]
    if not weights:
        return 0.0
    return sum(weights) / len(weights)


def gc_per_window(seq: str, window: int = 60) -> float:
    """Return mean GC fraction across non-overlapping windows."""
    if window < 1:
        raise ValueError("window must be positive")
    clean = seq.upper()
    if not clean:
        return 0.0
    windows = [clean[index : index + window] for index in range(0, len(clean), window)]
    fractions = [
        sum(base in "GC" for base in segment) / len(segment) for segment in windows if segment
    ]
    return sum(fractions) / len(fractions)
