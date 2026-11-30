from fastapi.testclient import TestClient

from app.main import app
from app.schemas import ProfileRequest
from app.services.learning import recommend_learning

client = TestClient(app)


def test_learning_recommendations_are_dataset_derived(profile_payload: dict) -> None:
    profile = ProfileRequest.model_validate(profile_payload)
    result = recommend_learning(profile)

    assert result["career"] == "Data Scientist"
    assert result["courses"]
    assert result["certifications"]
    assert all(item["provider"] for item in result["courses"])
    assert all(item["source_url"].startswith("https://") for item in result["courses"])
    assert all(item["fee_verified"] is True for item in result["courses"])
    assert all(item["fee_amount"] is not None for item in result["courses"])
    assert result["budget_summary"]["verified_course_count"] > 0
    assert all(item["cost_amount"] is None for item in result["certifications"])


def test_learning_recommendations_endpoint(profile_payload: dict) -> None:
    response = client.post("/api/v1/learning-recommendations", json=profile_payload)

    assert response.status_code == 200
    body = response.json()
    assert body["career"] == "Data Scientist"
    assert body["courses"]
    assert body["certifications"]
