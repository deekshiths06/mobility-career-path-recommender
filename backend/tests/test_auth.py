import sqlite3

import pytest
from fastapi.testclient import TestClient

from app import auth
from app.main import app


@pytest.fixture
def client(tmp_path, monkeypatch) -> TestClient:
    monkeypatch.setenv("CAREER_MOBILITY_DB_PATH", str(tmp_path / "auth.sqlite3"))
    auth.init_db()
    return TestClient(app)


def registration(email: str, user_type: str = "Student", password: str = "StrongPass123!") -> dict:
    return {
        "full_name": "Test User",
        "email": email,
        "password": password,
        "confirm_password": password,
        "user_type": user_type,
    }


def bearer(token: str) -> dict[str, str]:
    return {"Authorization": f"Bearer {token}"}


def login(client: TestClient, email: str, password: str = "StrongPass123!") -> dict:
    response = client.post("/api/v1/auth/login", json={"email": email, "password": password})
    assert response.status_code == 200, response.text
    return response.json()


def test_student_registration_persists_hashed_password(client: TestClient, tmp_path) -> None:
    response = client.post("/api/v1/auth/register", json=registration("student@example.com", "Student"))
    assert response.status_code == 201, response.text
    user = response.json()
    assert user["full_name"] == "Test User"
    assert user["email"] == "student@example.com"
    assert user["user_type"] == "Student"
    assert "password" not in user

    with sqlite3.connect(tmp_path / "auth.sqlite3") as connection:
        row = connection.execute(
            "SELECT password_hash, user_type FROM users WHERE email = ?", ("student@example.com",)
        ).fetchone()
    assert row is not None
    assert row[0].startswith("pbkdf2_sha256$")
    assert "StrongPass123!" not in row[0]
    assert row[1] == "Student"


def test_employee_registration(client: TestClient) -> None:
    response = client.post("/api/v1/auth/register", json=registration("employee@example.com", "Employee"))
    assert response.status_code == 201, response.text
    assert response.json()["user_type"] == "Employee"


def test_valid_login_returns_token_and_user(client: TestClient) -> None:
    client.post("/api/v1/auth/register", json=registration("member@example.com", "Employee"))
    data = login(client, "MEMBER@example.com")
    assert data["token_type"] == "bearer"
    assert data["expires_in"] > 0
    assert data["access_token"].count(".") == 2
    assert data["user"]["email"] == "member@example.com"
    assert data["user"]["user_type"] == "Employee"


def test_incorrect_credentials_return_401(client: TestClient) -> None:
    client.post("/api/v1/auth/register", json=registration("member@example.com"))
    response = client.post(
        "/api/v1/auth/login", json={"email": "member@example.com", "password": "WrongPass123!"}
    )
    assert response.status_code == 401
    body = response.json()
    assert body["error"] == "invalid_credentials"
    assert "Incorrect email or password" in body["detail"]


def test_duplicate_email_registration_is_rejected(client: TestClient) -> None:
    first = client.post("/api/v1/auth/register", json=registration("dupe@example.com"))
    second = client.post("/api/v1/auth/register", json=registration("DUPE@example.com", "Employee"))
    assert first.status_code == 201
    assert second.status_code == 409
    assert second.json()["error"] == "email_already_registered"


def test_password_mismatch_and_invalid_email_are_rejected(client: TestClient) -> None:
    mismatch = registration("valid@example.com")
    mismatch["confirm_password"] = "DifferentPass123!"
    response = client.post("/api/v1/auth/register", json=mismatch)
    assert response.status_code == 422

    invalid_email = registration("not-an-email")
    response = client.post("/api/v1/auth/register", json=invalid_email)
    assert response.status_code == 422


def test_protected_endpoints_require_authentication(client: TestClient) -> None:
    for path in ("/api/v1/auth/me", "/api/v1/me/profile"):
        response = client.get(path)
        assert response.status_code == 401, path
        assert response.json()["error"] == "authentication_required"


def test_malformed_token_returns_structured_401(client: TestClient) -> None:
    response = client.get("/api/v1/auth/me", headers=bearer("invalid.token.value"))
    assert response.status_code == 401
    assert response.json()["error"] == "invalid_token"


def test_logout_revokes_token(client: TestClient) -> None:
    client.post("/api/v1/auth/register", json=registration("logout@example.com"))
    token = login(client, "logout@example.com")["access_token"]
    assert client.get("/api/v1/auth/me", headers=bearer(token)).status_code == 200

    logout_response = client.post("/api/v1/auth/logout", headers=bearer(token))
    assert logout_response.status_code == 200
    assert logout_response.json()["status"] == "logged_out"

    after_logout = client.get("/api/v1/auth/me", headers=bearer(token))
    assert after_logout.status_code == 401
    assert after_logout.json()["error"] == "invalid_token"

def test_user_can_switch_profile_type_and_it_persists(client: TestClient, profile_payload: dict) -> None:
    client.post("/api/v1/auth/register", json=registration("switch@example.com", "Student"))
    token = login(client, "switch@example.com")["access_token"]
    saved = client.post("/api/v1/me/profile", headers=bearer(token), json={"profile": profile_payload})
    assert saved.status_code == 200
    assert saved.json()["profile"]["user_type"] == "Student"

    switched = client.patch("/api/v1/auth/me/user-type", headers=bearer(token), json={"user_type": "Employee"})
    assert switched.status_code == 200, switched.text
    body = switched.json()
    assert body["user_type"] == "Employee"
    assert body["email"] == "switch@example.com"

    me = client.get("/api/v1/auth/me", headers=bearer(token))
    assert me.status_code == 200
    assert me.json()["user_type"] == "Employee"

    profile_after = client.get("/api/v1/me/profile", headers=bearer(token))
    assert profile_after.status_code == 200
    prof = profile_after.json()["profile"]
    assert prof["user_type"] == "Employee"
    assert prof["target_career"] == "Data Scientist"

    # switch back persists
    switched_back = client.patch("/api/v1/auth/me/user-type", headers=bearer(token), json={"user_type": "Student"})
    assert switched_back.status_code == 200
    assert switched_back.json()["user_type"] == "Student"
    token2 = login(client, "switch@example.com")["access_token"]
    me2 = client.get("/api/v1/auth/me", headers=bearer(token2))
    assert me2.json()["user_type"] == "Student"


def test_switch_profile_type_requires_auth_and_valid_value(client: TestClient) -> None:
    client.post("/api/v1/auth/register", json=registration("switch2@example.com", "Student"))
    token = login(client, "switch2@example.com")["access_token"]
    assert client.patch("/api/v1/auth/me/user-type", json={"user_type": "Employee"}).status_code == 401
    bad = client.patch("/api/v1/auth/me/user-type", headers=bearer(token), json={"user_type": "Manager"})
    assert bad.status_code == 422
    # unchanged after invalid attempt
    me = client.get("/api/v1/auth/me", headers=bearer(token))
    assert me.json()["user_type"] == "Student"


def test_full_flow_registration_login_profile_recommendation(client: TestClient, profile_payload: dict) -> None:
    client.post("/api/v1/auth/register", json=registration("flow@example.com", "Student"))
    token = login(client, "flow@example.com")["access_token"]

    saved = client.post("/api/v1/me/profile", headers=bearer(token), json={"profile": profile_payload})
    assert saved.status_code == 200, saved.text
    assert saved.json()["profile"]["user_type"] == "Student"

    restored = client.get("/api/v1/me/profile", headers=bearer(token))
    assert restored.status_code == 200
    assert restored.json()["profile"]["target_career"] == "Data Scientist"
    assert restored.json()["profile"]["user_type"] == "Student"
    assert restored.json()["updated_at"]

    recommendation = client.post("/api/v1/recommend", json=restored.json()["profile"])
    assert recommendation.status_code == 200, recommendation.text
    dashboard_data = recommendation.json()
    assert dashboard_data["career"] == "Data Scientist"
    assert dashboard_data["eligibility"]
    assert dashboard_data["skill_gap"]
    assert dashboard_data["pathway"]


def test_clear_profile_is_authenticated_and_scoped(
    client: TestClient, profile_payload: dict
) -> None:
    client.post("/api/v1/auth/register", json=registration("clear-one@example.com", "Student"))
    client.post("/api/v1/auth/register", json=registration("clear-two@example.com", "Student"))
    first_token = login(client, "clear-one@example.com")["access_token"]
    second_token = login(client, "clear-two@example.com")["access_token"]

    assert client.post(
        "/api/v1/me/profile", headers=bearer(first_token), json={"profile": profile_payload}
    ).status_code == 200
    second_profile = dict(profile_payload, target_career="Business Analyst")
    assert client.post(
        "/api/v1/me/profile", headers=bearer(second_token), json={"profile": second_profile}
    ).status_code == 200

    assert client.delete("/api/v1/me/profile").status_code == 401
    cleared = client.delete("/api/v1/me/profile", headers=bearer(first_token))
    assert cleared.status_code == 200, cleared.text
    assert cleared.json()["profile_cleared"] is True

    first_after = client.get("/api/v1/me/profile", headers=bearer(first_token))
    assert first_after.status_code == 200
    assert first_after.json()["profile"] is None

    second_after = client.get("/api/v1/me/profile", headers=bearer(second_token))
    assert second_after.status_code == 200
    assert second_after.json()["profile"]["target_career"] == "Business Analyst"

    still_logged_in = client.get("/api/v1/auth/me", headers=bearer(first_token))
    assert still_logged_in.status_code == 200
    assert still_logged_in.json()["email"] == "clear-one@example.com"
