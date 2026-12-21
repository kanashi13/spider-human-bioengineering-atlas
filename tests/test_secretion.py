from atlas.secretion import has_n_terminal_signal_hint, n_terminal_hydrophobic_fraction


def test_n_terminal_hydrophobic_fraction() -> None:
    score = n_terminal_hydrophobic_fraction("MAAAAAAAAAAAA")
    assert 0.0 <= score <= 1.0
    assert score > 0.9


def test_n_terminal_signal_hint_is_heuristic() -> None:
    assert has_n_terminal_signal_hint("MLLLLLLLVVVVVV") is True
