from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health_returns_dataset_rows() -> None:
    response = client.get("/api/v1/health")

    assert response.status_code == 200
    body = response.json()
    assert body["status"] == "ok"
    assert body["api_version"] == "0.1.0"
    assert body["dataset_rows"] == 12462
