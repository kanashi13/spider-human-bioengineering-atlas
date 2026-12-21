"""FASTA input and output helpers."""

from pathlib import Path

from Bio import SeqIO
from Bio.SeqRecord import SeqRecord


def read_fasta(path: str | Path) -> list[SeqRecord]:
    """Read FASTA records from a local file.

    Args:
        path: FASTA file path.

    Raises:
        FileNotFoundError: If the file does not exist.
    """
    fasta_path = Path(path)
    if not fasta_path.is_file():
        raise FileNotFoundError(f"FASTA file not found: {fasta_path}")
    return list(SeqIO.parse(fasta_path, "fasta"))


def write_fasta(records: list[SeqRecord], path: str | Path) -> None:
    """Write FASTA records and create the destination directory."""
    output_path = Path(path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    SeqIO.write(records, output_path, "fasta")
