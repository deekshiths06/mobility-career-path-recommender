from app.schemas import ProfileRequest
from app.services.csp import check_eligibility


def test_matching_interest_is_eligible(profile_payload: dict) -> None:
    profile = ProfileRequest.model_validate(profile_payload)
    result = check_eligibility(profile)

    assert result["eligible"] is True
    assert not [item for item in result["violations"] if item["severity"] == "hard"]


def test_mismatched_interest_is_a_soft_warning(profile_payload: dict) -> None:
    payload = {**profile_payload, "fields_of_interest": "Marketing"}
    profile = ProfileRequest.model_validate(payload)
    result = check_eligibility(profile)

    assert result["eligible"] is True
    assert "interest_not_aligned" in [item["code"] for item in result["violations"]]
    assert "interest_match" in [item["code"] for item in result["missing_requirements"]]
