"""Basic sequence statistics and repeat heuristics."""

from collections import Counter
from dataclasses import dataclass

from Bio.SeqRecord import SeqRecord

from .codon import back_translate


def gc_content(seq: str) -> float:
    """Return the fraction of G or C bases in a nucleotide sequence."""
    bases = seq.upper()
    if not bases:
        return 0.0
    return sum(base in "GC" for base in bases) / len(bases)


def amino_acid_fraction(seq: str, aa: str) -> float:
    """Return the fraction of a requested amino-acid character."""
    residues = seq.upper()
    if not residues or not aa:
        return 0.0
    return sum(residue == aa.upper() for residue in residues) / len(residues)


def repeat_score(seq: str, motif_len: int = 3) -> float:
    """Score non-overlapping motif repetition using a frequency heuristic."""
    if motif_len < 1:
        raise ValueError("motif_len must be positive")
    if seq:
        for period in range(1, min(motif_len, len(seq)) + 1):
            if len(seq) >= period * 2 and all(
                seq[index] == seq[index % period] for index in range(len(seq))
            ):
                return 1.0
    chunks = [seq[index : index + motif_len] for index in range(0, len(seq), motif_len)]
    if not chunks:
        return 0.0
    counts = Counter(chunks)
    return counts.most_common(1)[0][1] / len(chunks)


@dataclass(frozen=True)
class SequenceStats:
    """Summary statistics for one sequence record."""

    accession: str
    length: int
    gc_fraction: float
    alanine_fraction: float
    glycine_fraction: float
    repeat_score: float


def stats(record: SeqRecord) -> SequenceStats:
    """Compute summary statistics for a sequence record."""
    seq = str(record.seq)
    # A UniProt FASTA contains amino-acid residues, not a nucleotide string.
    # For a transparent nucleotide proxy, back-translate naive codons.
    nucleotide_proxy = back_translate(seq)
    return SequenceStats(
        accession=record.id.split("|")[1] if "|" in record.id else record.id,
        length=len(seq),
        gc_fraction=gc_content(nucleotide_proxy),
        alanine_fraction=amino_acid_fraction(seq, "A"),
        glycine_fraction=amino_acid_fraction(seq, "G"),
        repeat_score=repeat_score(seq),
    )


def strip_signal_peptide(seq: str) -> str:
    """Placeholder that removes a leading methionine only; not a signal-peptide predictor."""
    if seq.startswith("M"):
        return seq[1:]
    return seq
