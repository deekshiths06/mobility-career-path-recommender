from fastapi.testclient import TestClient

from app.main import app
from app.services.model import model_metadata

client = TestClient(app)


def test_metadata_exposes_actual_model_target() -> None:
    response = client.get("/api/v1/metadata")

    assert response.status_code == 200
    body = response.json()
    assert body["model_file"] == "career_model .pkl"
    assert body["model_target"] == "Past_Jobs_Internships"
    assert body["dataset_target"] == "Suggested_Career_Path"

    if not model_metadata()["available"]:
        assert body["available"] is False
        assert body["reason"]
        assert body["classes"] == []
        return

    assert body["available"] is True
    assert "Suggested_Career_Path" in body["input_features"]
    assert "Past_Jobs_Internships" not in body["input_features"]
    assert len(body["classes"]) == 5
    assert "accuracy" not in body
