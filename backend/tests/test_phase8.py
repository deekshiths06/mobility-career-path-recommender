import json

import pytest
from fastapi.testclient import TestClient

from app import auth
from app.main import app
from app.schemas import ProfileRequest
from app.services.courses import load_course_catalog
from app.services.locations import get_locations
from app.services.skills import analyze_skill_gap

client = TestClient(app)

SCENARIOS = [
    (
        "school_student",
        {
            "user_type": "Student",
            "education_level": "school",
            "class_grade": "10th",
            "highest_qualification": "10th",
            "academic_stream": "General",
            "target_career": "Data Scientist",
            "fields_of_interest": "Data Science",
        },
    ),
    (
        "commerce_student",
        {
            "user_type": "Student",
            "education_level": "higher_secondary",
            "highest_qualification": "12th",
            "academic_stream": "Commerce",
            "target_career": "Business Manager",
            "fields_of_interest": "Management",
        },
    ),
    (
        "arts_student",
        {
            "user_type": "Student",
            "education_level": "undergraduate",
            "highest_qualification": "BA",
            "academic_stream": "History",
            "target_career": "Graphic Designer",
            "fields_of_interest": "Design",
        },
    ),
    (
        "diploma_student",
        {
            "user_type": "Student",
            "education_level": "diploma",
            "highest_qualification": "Diploma",
            "diploma_discipline": "Computer Applications",
            "target_career": "Software Engineer",
            "fields_of_interest": "Software Development",
        },
    ),
    (
        "iti_student",
        {
            "user_type": "Student",
            "education_level": "iti_vocational",
            "highest_qualification": "ITI",
            "iti_trade": "Electrician",
            "target_career": "Operations Manager",
            "fields_of_interest": "Management",
        },
    ),
    (
        "engineering_student",
        {
            "user_type": "Student",
            "education_level": "undergraduate",
            "highest_qualification": "B.Tech",
            "academic_stream": "CSE",
            "target_career": "Backend Developer",
            "fields_of_interest": "Software Development",
        },
    ),
    (
        "healthcare_student",
        {
            "user_type": "Student",
            "education_level": "undergraduate",
            "highest_qualification": "BPharm",
            "academic_stream": "Pharmacy",
            "target_career": "Data Scientist",
            "fields_of_interest": "Data Science",
        },
    ),
    (
        "it_employee",
        {
            "user_type": "Employee",
            "employment_status": "Employed full-time",
            "current_industry": "Information Technology",
            "job_title": "Software Engineer",
            "years_experience": 4,
            "target_career": "Backend Developer",
            "fields_of_interest": "Software Development",
        },
    ),
    (
        "manufacturing_employee",
        {
            "user_type": "Employee",
            "employment_status": "Employed full-time",
            "current_industry": "Manufacturing",
            "job_title": "Production Supervisor",
            "years_experience": 7,
            "target_career": "Operations Manager",
            "fields_of_interest": "Management",
        },
    ),
    (
        "banking_employee",
        {
            "user_type": "Employee",
            "employment_status": "Employed full-time",
            "current_industry": "Banking and Finance",
            "job_title": "Bank Officer",
            "years_experience": 5,
            "target_career": "Business Analyst",
            "fields_of_interest": "Data Science",
        },
    ),
    (
        "education_employee",
        {
            "user_type": "Employee",
            "employment_status": "Employed full-time",
            "current_industry": "Education",
            "job_title": "Teacher",
            "years_experience": 6,
            "target_career": "Business Manager",
            "fields_of_interest": "Management",
        },
    ),
]


@pytest.mark.parametrize("name,overrides", SCENARIOS)
def test_universal_profile_scenarios_return_full_dashboard(
    profile_payload: dict, name: str, overrides: dict
) -> None:
    payload = {**profile_payload, **overrides}
    response = client.post("/api/v1/recommend", json=payload)

    assert response.status_code == 200, f"{name}: {response.text}"
    body = response.json()
    assert body["career"] == payload["target_career"]
    assert body["eligible"] is True
    assert body["profile_version"] == 2
    assert body["eligibility"]["satisfied_requirements"] or body["eligibility"]["missing_requirements"]
    assert body["skill_gap"]["requirements"]
    assert body["pathway"]["path"]
    assert body["training"]["profile_budget"]["max_course_fee"] is not None
    assert body["learning"]["budget_summary"]["verified_course_count"] > 0
    assert body["explanation"]["why_this_career"]
    assert body["explanation"]["budget_fit"]
    assert body["data_sources"]


def test_profile_options_endpoint_covers_sectors_and_education_levels() -> None:
    response = client.get("/api/v1/profile-options")

    assert response.status_code == 200
    body = response.json()
    assert len(body["sectors"]) == 36
    assert len(body["education_levels"]) == 8
    labels = [item["label"] for item in body["sectors"]]
    assert "IT and Software" in labels
    assert "Other / Interdisciplinary" in labels
    assert "Information Technology and Software" not in labels
    assert body["budget_bands"]


def test_profile_options_distinguish_dataset_and_user_interests() -> None:
    response = client.get("/api/v1/profile-options")
    assert response.status_code == 200
    body = response.json()

    assert body["sector_aliases"]["information technology and software"] == "information_technology"
    assert body["professional_skills"]
    it_sector = body["sector_careers"]["information_technology"]
    assert "dataset_careers" in it_sector
    assert "suggested_roles" in it_sector
    assert "user interests" in it_sector["note"]
    assert body["career_sources"]["dataset_careers"]


def test_custom_interests_and_preferred_duration_reach_recommendations(profile_payload: dict) -> None:
    payload = {
        **profile_payload,
        "custom_sectors": ["Solar Energy Services"],
        "custom_careers": ["Solar Installer"],
        "professional_skills": ["Client Management"],
        "learning_budget": {
            "band": "₹1,000–₹5,000",
            "amount": 5000,
            "course_preference": "Both free and paid courses",
            "preferred_duration": "1–3 months",
        },
    }
    response = client.post("/api/v1/recommend", json=payload)

    assert response.status_code == 200, response.text
    body = response.json()
    assert body["learning"]["budget_summary"]["preferred_duration"] == "1–3 months"
    assert body["explanation"]["why_this_career"]
    assert body["explanation"]["courses_for_those_skills"] is not None


def test_location_endpoints_cover_all_states_and_cascade() -> None:
    states = client.get("/api/v1/locations", params={"level": "states"})
    assert states.status_code == 200
    state_body = states.json()
    assert state_body["coverage"]["states_and_union_territories"] if "coverage" in state_body else True
    assert len(state_body["values"]) == 36
    names = {item["name"] for item in state_body["values"]}
    assert {"Ladakh", "Telangana", "Maharashtra"}.issubset(names)

    districts = client.get("/api/v1/locations", params={"level": "districts", "parent": "Kerala"})
    assert districts.status_code == 200
    assert any(item["name"] == "Ernakulam" for item in districts.json()["values"])

    cities = client.get("/api/v1/locations", params={"level": "cities", "parent": "Kerala|Alappuzha"})
    assert cities.status_code == 200
    city_body = cities.json()
    assert city_body["values"]
    assert all(item["state"] == "Kerala" for item in city_body["values"])
    assert all(item["district"] == "Alappuzha" for item in city_body["values"])


def test_course_catalog_only_contains_verified_official_sources() -> None:
    catalog = load_course_catalog()

    assert catalog["courses"]
    assert catalog["last_verified"] == "2026-12-14"
    for course in catalog["courses"]:
        assert course["provider"]
        assert course["fee_verified"] is True
        assert course["fee_amount"] is not None
        assert course["source_url"].startswith("https://")


def test_credential_catalog_is_official_and_pricing_safe() -> None:
    catalog = load_course_catalog()
    credentials = catalog["certifications"]
    allowed_types = {
        "professional_certification",
        "course_completion",
        "practical_credential",
        "free_learning",
    }

    assert credentials
    for credential in credentials:
        assert credential["provider"]
        assert credential["title"]
        assert credential["source_url"].startswith("https://")
        assert credential["credential_type"] in allowed_types
        assert isinstance(credential["fee_verified"], bool)
        if credential["fee_verified"]:
            assert credential["fee_amount"] is not None
        else:
            assert credential["fee_amount"] is None
            assert "Check official provider pricing" in credential["price_note"]

    catalog_text = json.dumps(catalog).lower()
    assert "nptel" not in catalog_text


def test_credentials_are_budget_aware(profile_payload: dict) -> None:
    free_payload = {
        **profile_payload,
        "learning_budget": {"band": "Free learning only (₹0)", "amount": 0},
    }
    free = client.post("/api/v1/learning-recommendations", json=free_payload)
    assert free.status_code == 200, free.text
    free_body = free.json()
    assert free_body["credentials"]
    assert all(
        item["fee_verified"] is True and item["fee_amount"] == 0
        for item in free_body["credentials"]
    )
    assert free_body["credential_summary"]["price_unverified_count"] == 0

    paid_payload = {
        **profile_payload,
        "learning_budget": {
            "band": "₹5,000–₹10,000",
            "amount": 10000,
            "course_preference": "Both free and paid courses",
        },
    }
    paid = client.post("/api/v1/learning-recommendations", json=paid_payload)
    assert paid.status_code == 200, paid.text
    paid_body = paid.json()
    assert paid_body["credentials"]
    unverified = [
        item for item in paid_body["credentials"] if item["budget_fit"] == "price_unverified"
    ]
    assert unverified
    assert all(item["fee_amount"] is None for item in unverified)
    assert all(item["price_note"] for item in unverified)


def test_budget_filters_courses_and_reports_empty_result(profile_payload: dict) -> None:
    free_payload = {**profile_payload, "learning_budget": {"band": "Free learning only (₹0)", "amount": 0}}
    free = client.post("/api/v1/learning-recommendations", json=free_payload)
    assert free.status_code == 200
    assert free.json()["courses"]
    assert all(item["fee_amount"] == 0 for item in free.json()["courses"])

    paid_payload = {
        **profile_payload,
        "learning_budget": {
            "band": "₹5,000–₹10,000",
            "amount": 10000,
            "course_preference": "Both free and paid courses",
        },
    }
    paid = client.post("/api/v1/learning-recommendations", json=paid_payload)
    assert paid.status_code == 200
    assert all(item["fee_amount"] <= 10000 for item in paid.json()["courses"])

    impossible_payload = {
        **profile_payload,
        "learning_budget": {
            "band": "Custom budget",
            "custom_amount": 1,
            "amount": 1,
            "course_preference": "Paid courses",
        },
    }
    impossible = client.post("/api/v1/learning-recommendations", json=impossible_payload)
    assert impossible.status_code == 200
    body = impossible.json()
    assert body["courses"] == []
    assert body["budget_summary"]["selected_count"] == 0
    assert any("No verified course" in note for note in body["notes"])


def test_custom_skills_and_custom_target_career_are_supported(profile_payload: dict) -> None:
    payload = {
        **profile_payload,
        "technical_skills": [],
        "custom_skills": ["Python"],
        "custom_target_career": "Nutrition Coach",
    }
    profile = ProfileRequest.model_validate(payload)
    gap = analyze_skill_gap(profile, profile.target_career)

    assert any(
        item["skill"] == "Python" and item["user_has_skill"] for item in gap["matched_skills"]
    )

    response = client.post("/api/v1/recommend", json=payload)
    assert response.status_code == 200
    body = response.json()
    assert body["career"] == "Data Scientist"
    assert body["target_career_requested"] == "Nutrition Coach"


def test_saved_profile_recommendations_use_authenticated_identity(tmp_path, monkeypatch, profile_payload: dict) -> None:
    monkeypatch.setenv("CAREER_MOBILITY_DB_PATH", str(tmp_path / "phase8.sqlite3"))
    auth.init_db()
    auth_client = TestClient(app)

    registration = {
        "full_name": "Phase Eight User",
        "email": "phase8@example.com",
        "password": "StrongPass123!",
        "confirm_password": "StrongPass123!",
        "user_type": "Student",
    }
    assert auth_client.post("/api/v1/auth/register", json=registration).status_code == 201
    login = auth_client.post(
        "/api/v1/auth/login",
        json={"email": "phase8@example.com", "password": "StrongPass123!"},
    )
    token = login.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    saved = auth_client.post("/api/v1/me/profile", headers=headers, json={"profile": profile_payload})
    assert saved.status_code == 200

    recommendations = auth_client.post("/api/v1/me/recommendations", headers=headers)
    assert recommendations.status_code == 200
    assert recommendations.json()["career"] == "Data Scientist"

    second_registration = {**registration, "email": "other@example.com"}
    assert auth_client.post("/api/v1/auth/register", json=second_registration).status_code == 201
    second_login = auth_client.post(
        "/api/v1/auth/login",
        json={"email": "other@example.com", "password": "StrongPass123!"},
    )
    second_headers = {"Authorization": f"Bearer {second_login.json()['access_token']}"}
    second_recommendations = auth_client.post("/api/v1/me/recommendations", headers=second_headers)
    assert second_recommendations.status_code == 422
    assert second_recommendations.json()["error"] == "profile_not_found"
    assert auth_client.get("/api/v1/me/profile", headers=second_headers).json()["profile"] is None


def test_location_service_reports_snapshot_metadata() -> None:
    states = get_locations("states")
    assert states["country"] == "India"
    assert states["license"]
    assert states["snapshot_date"]
    assert "Local Government Directory" in states["source"]
