from app.services.training import estimate_budget


def test_unpriced_skills_have_null_estimates() -> None:
    budget = estimate_budget([{"skill": "Python", "count": 10, "share": 0.5}])

    assert budget["total_amount"] is None
    assert budget["complete"] is False
    assert budget["unpriced_skills"] == ["Python"]


def test_no_gaps_have_zero_budget() -> None:
    budget = estimate_budget([])

    assert budget["total_amount"] == 0.0
    assert budget["complete"] is True
