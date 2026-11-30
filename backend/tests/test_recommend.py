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
