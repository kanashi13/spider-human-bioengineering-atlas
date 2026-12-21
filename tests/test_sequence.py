from Bio.Seq import Seq
from Bio.SeqRecord import SeqRecord

from atlas.sequence import gc_content, repeat_score, stats


def test_gc_content() -> None:
    assert gc_content("GGCCAA") == 4 / 6
    assert gc_content("") == 0.0


def test_repeat_score_high_for_repeats() -> None:
    assert repeat_score("GAGAGAGA" * 10) > 0.5


def test_stats_length() -> None:
    record = SeqRecord(Seq("M" + "A" * 19), id="test")
    result = stats(record)
    assert result.length == 20
    assert result.alanine_fraction > 0.9


def test_stats_normalizes_uniprot_accession() -> None:
    record = SeqRecord(Seq("M" + "A" * 19), id="sp|P19837|SPD1_TRICX")
    assert stats(record).accession == "P19837"
