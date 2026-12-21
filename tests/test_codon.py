from atlas.codon import codon_adaptation_index, gc_per_window


def test_cai_positive() -> None:
    assert codon_adaptation_index("ATG" * 100) > 0.5


def test_cai_empty() -> None:
    assert codon_adaptation_index("") == 0.0


def test_gc_window() -> None:
    assert gc_per_window("GC" * 100, window=60) > 0.9
