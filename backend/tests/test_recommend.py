from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_recommend_returns_all_sections(profile_payload: dict) -> None:
    response = client.post("/api/v1/recommend", json=profile_payload)

    assert response.status_code == 200
    body = response.json()
    assert body["career"] == "Data Scientist"
    assert body["pathway"]["path"][-1] == "Data Scientist"
    assert body["pathway"]["route_available"] is True
    assert body["pathway"]["stages"]
    assert body["training"]["budget"]["complete"] is False
    assert body["learning"]["courses"]
    assert body["learning"]["certifications"]
    assert "available" in body["auxiliary_model"]


def test_recommend_rejects_invalid_age(profile_payload: dict) -> None:
    response = client.post("/api/v1/recommend", json={**profile_payload, "age": 15})

    assert response.status_code == 422
    assert response.json()["error"] == "validation_error"


def test_career_detail_route_uses_catalog() -> None:
    response = client.get("/api/v1/careers/Data%20Scientist")

    assert response.status_code == 200
    assert response.json()["dominant_interest"] == "Data Science"


def test_custom_career_returns_honest_unsupported_response(profile_payload: dict) -> None:
    payload = {**profile_payload, "target_career": "Aerospace Engineer", "custom_target_career": "Aerospace Engineer"}
    response = client.post("/api/v1/recommend", json=payload)

    assert response.status_code == 200
    body = response.json()
    assert body["career"] == "Aerospace Engineer"
    assert body["supported_by_dataset"] is False
    assert body["eligibility"]["supported_by_dataset"] is False
    assert body["skill_gap"]["requirements"] != []
    assert body["learning"]["courses"] is not None
    assert body["pathway"]["stages"]
    assert body["recommendation_basis"].startswith("General career framework")
