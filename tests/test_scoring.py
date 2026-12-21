from atlas.scoring import composite_score


def test_composite_score_bounds() -> None:
    score = composite_score({"a": 1.0, "b": 0.0}, {"a": 1.0, "b": 1.0})
    assert 0.4 <= score <= 0.6


def test_composite_score_zero_weights() -> None:
    assert composite_score({"a": 1.0}, {}) == 0.0
