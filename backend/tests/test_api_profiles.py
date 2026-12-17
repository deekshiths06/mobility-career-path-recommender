import pytest
from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


@pytest.mark.parametrize("fixture_name", ["profile_payload", "employee_payload"])
def test_recommendation_engine_handles_student_and_employee(
    request: pytest.FixtureRequest, fixture_name: str
) -> None:
    payload = request.getfixturevalue(fixture_name)
    response = client.post("/api/v1/recommend", json=payload)

    assert response.status_code == 200
    body = response.json()
    assert body["career"] == payload["target_career"]
    assert body["eligible"] is True
    assert body["pathway"]["path"][-1] == payload["target_career"]
    assert body["skill_gap"]["requirements"]
    assert body["training"]["plan"]
    assert body["learning"]["courses"]
    assert body["pathway"]["starting_position"]["type"] in {"education", "employment", "current_role"}
    assert body["pathway"]["starting_position"]["label"]
    assert body["pathway"]["route_type"] in {"direct", "stepwise"}
    assert all("A*" not in str(note) and "dataset" not in str(note).lower() for note in body["pathway"]["notes"])
    assert "A*" not in body["explanation"]["why_this_career"]
    assert "dataset" not in body["explanation"]["why_this_career"].lower()


def test_docs_endpoint_is_available() -> None:
    response = client.get("/docs")

    assert response.status_code == 200
    assert "swagger" in response.text.lower()


def test_student_starting_position_uses_education(profile_payload: dict) -> None:
    response = client.post("/api/v1/recommend", json=profile_payload)

    assert response.status_code == 200
    body = response.json()
    starting = body["pathway"]["starting_position"]
    assert starting["type"] == "education"
    assert "B.Tech" in starting["label"]
    assert starting["label"] != body["pathway"]["start_career"]


def test_unknown_career_returns_structured_error() -> None:
    response = client.get("/api/v1/careers/Astronaut")

    assert response.status_code == 404
    assert response.json()["error"] == "career_not_found"


def test_profile_options_include_comprehensive_career_catalog() -> None:
    response = client.get("/api/v1/profile-options")

    assert response.status_code == 200
    body = response.json()
    careers = body["careers"]
    assert "Security Engineer" in careers
    assert "Aerospace Engineer" in careers
    assert "Teacher" in careers
    assert "Accountant" in careers
    assert "Government Officer" in careers
    assert len(careers) >= 50
    assert any(item["label"] == "Aerospace Engineer" for item in body["career_catalog"])


def test_validation_error_identifies_the_field(profile_payload: dict) -> None:
    payload = {**profile_payload, "desired_location": "unknown field"}

    response = client.post("/api/v1/recommend", json=payload)

    assert response.status_code == 422
    body = response.json()
    assert body["error"] == "validation_error"
    assert "desired_location" in body["detail"]
    assert any("desired_location" in error["loc"] for error in body["errors"])
