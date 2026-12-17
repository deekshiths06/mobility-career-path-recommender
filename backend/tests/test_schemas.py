import pytest
from pydantic import ValidationError

from app.schemas import ProfileRequest

PROFILE = {
    "user_type": "Student",
    "age": 22,
    "gender": "Female",
    "location": "Hyderabad",
    "highest_qualification": "B.Tech",
    "stream": "CSE",
    "current_academic_level": "Student",
    "grade_cgpa_percentage": 85.5,
    "technical_skills": ["Python", "SQL", "Python"],
    "soft_skills": ["Teamwork"],
    "languages_known": ["English"],
    "certifications": [],
    "fields_of_interest": "Data Science",
    "preferred_work_style": "Remote",
    "work_type_interest": "Analytical",
    "past_jobs_internships": [],
    "achievements": [],
    "skills_gained": ["Programming"],
    "willing_to_relocate": True,
    "target_career": "Data Scientist",
}


def test_profile_request_normalizes_duplicate_skills() -> None:
    profile = ProfileRequest.model_validate(PROFILE)

    assert profile.technical_skills == ["Python", "SQL"]


def test_profile_request_rejects_unknown_field() -> None:
    payload = {**PROFILE, "unexpected": "value"}

    with pytest.raises(ValidationError):
        ProfileRequest.model_validate(payload)


def test_profile_request_accepts_custom_target_career() -> None:
    payload = {**PROFILE, "target_career": "Astronaut", "custom_target_career": "Astronaut"}

    profile = ProfileRequest.model_validate(payload)

    assert profile.target_career == "Astronaut"
    assert profile.custom_target_career == "Astronaut"


def test_profile_request_rejects_out_of_range_age() -> None:
    payload = {**PROFILE, "age": 15}

    with pytest.raises(ValidationError):
        ProfileRequest.model_validate(payload)


def test_learning_budget_keeps_selected_values() -> None:
    payload = {
        **PROFILE,
        "learning_budget": {
            "band": "₹1,000–₹5,000",
            "period": "Monthly",
            "course_preference": "Paid courses only",
            "mode": "hybrid",
            "preferred_duration": "3–6 months",
        },
    }

    profile = ProfileRequest.model_validate(payload)

    assert profile.learning_budget.amount == 5000.0
    assert profile.learning_budget.period == "Monthly"
    assert profile.learning_budget.course_preference == "Paid courses only"
    assert profile.learning_budget.mode == "hybrid"
    assert profile.learning_budget.preferred_duration == "3–6 months"


def test_learning_budget_accepts_legacy_values() -> None:
    payload = {
        **PROFILE,
        "learning_budget": {
            "band": "Below ₹1,000",
            "period": "monthly",
            "course_preference": "paid",
            "preferred_duration": "3-6 months",
        },
    }

    profile = ProfileRequest.model_validate(payload)

    assert profile.learning_budget.period == "Monthly"
    assert profile.learning_budget.course_preference == "Paid courses only"
    assert profile.learning_budget.preferred_duration == "3–6 months"


def test_invalid_budget_band_is_reported() -> None:
    payload = {**PROFILE, "learning_budget": {"band": "Unknown"}}

    with pytest.raises(ValidationError) as exc:
        ProfileRequest.model_validate(payload)

    assert "learning_budget.band" in str(exc.value)
