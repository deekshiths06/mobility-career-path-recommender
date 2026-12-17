import json
from types import SimpleNamespace
from typing import Any

import pytest
from fastapi.testclient import TestClient

from app import auth
from app.main import app
from app.services import chat as chat_module


@pytest.fixture
def client(tmp_path, monkeypatch) -> TestClient:
    monkeypatch.setenv("CAREER_MOBILITY_DB_PATH", str(tmp_path / "chat.sqlite3"))
    monkeypatch.setenv("GEMINI_API_KEY", "test-key")
    monkeypatch.setenv("GEMINI_MODEL", "gemini-test-model")
    chat_module.chat_rate_limiter._hits.clear()
    auth.init_db()
    return TestClient(app)


class FakeModels:
    def __init__(self, result: Any = None, error: Exception | None = None, events=None) -> None:
        self.result = result or SimpleNamespace(text="A clear general answer.")
        self.error = error
        self.events = events
        self.calls: list[dict[str, Any]] = []

    async def generate_content(self, **kwargs) -> Any:
        self.calls.append(kwargs)
        if self.error is not None:
            raise self.error
        return self.result

    async def generate_content_stream(self, **kwargs) -> Any:
        self.calls.append(kwargs)
        if self.error is not None:
            raise self.error

        async def iterate():
            for event in (self.events or []):
                yield event

        return iterate()


class FakeAio:
    def __init__(self, models: FakeModels) -> None:
        self.models = models
        self.closed = False

    async def aclose(self) -> None:
        self.closed = True


class FakeClient:
    def __init__(self, models: FakeModels) -> None:
        self.aio = FakeAio(models)
        self.models = models


def install_fake_client(monkeypatch, models: FakeModels) -> FakeClient:
    fake = FakeClient(models)

    def factory(api_key: str) -> FakeClient:
        assert api_key == "test-key"
        return fake

    monkeypatch.setattr(chat_module, "_client", factory)
    return fake


def test_general_question_returns_model_answer(client: TestClient, monkeypatch) -> None:
    models = FakeModels()
    fake = install_fake_client(monkeypatch, models)

    response = client.post(
        "/api/v1/chat",
        json={"message": "Who wrote The Origin of Species?"},
    )

    assert response.status_code == 200, response.text
    body = response.json()
    assert body["reply"] == "A clear general answer."
    assert body["model"] == "gemini-test-model"
    assert fake.aio.closed
    call = models.calls[0]
    assert call["model"] == "gemini-test-model"
    assert call["contents"][-1].role == "user"
    assert call["contents"][-1].parts[0].text == "Who wrote The Origin of Species?"
    assert "general-purpose AI assistant" in call["config"].system_instruction


def test_multi_turn_history_is_limited_and_sent(client: TestClient, monkeypatch) -> None:
    models = FakeModels()
    install_fake_client(monkeypatch, models)
    history = [
        {"role": "user" if index % 2 == 0 else "assistant", "content": f"turn {index}"}
        for index in range(20)
    ]

    response = client.post(
        "/api/v1/chat",
        json={"message": "What did we just discuss?", "history": history},
    )

    assert response.status_code == 422
    assert response.json()["error"] == "validation_error"

    accepted = history[:12]
    response = client.post(
        "/api/v1/chat",
        json={"message": "What did we just discuss?", "history": accepted},
    )
    assert response.status_code == 200, response.text
    sent = models.calls[-1]["contents"]
    assert len(sent) == 12
    assert sent[0].parts[0].text == "turn 1"
    assert sent[-1].parts[0].text == "What did we just discuss?"
    assert sent[0].role == "model"  # turn 1 was assistant in history


def test_programming_math_and_career_questions_are_general_purpose(client: TestClient, monkeypatch) -> None:
    models = FakeModels()
    install_fake_client(monkeypatch, models)
    questions = [
        "Explain Python list comprehensions with an example.",
        "Solve 2x + 5 = 17 step by step.",
        "How should a student prepare for a data analyst interview?",
    ]
    for question in questions:
        response = client.post("/api/v1/chat", json={"message": question})
        assert response.status_code == 200, response.text
    assert len(models.calls) == 3


def test_missing_api_key_returns_graceful_error(client: TestClient, monkeypatch) -> None:
    monkeypatch.delenv("GEMINI_API_KEY")
    monkeypatch.delenv("GOOGLE_API_KEY", raising=False)

    response = client.post("/api/v1/chat", json={"message": "Hello"})

    assert response.status_code == 503
    body = response.json()
    assert body["error"] == "chat_unavailable"
    assert "GEMINI_API_KEY" in body["detail"]
    assert "test-key" not in response.text


def test_timeout_returns_provider_error(client: TestClient, monkeypatch) -> None:
    models = FakeModels(error=TimeoutError())
    fake = install_fake_client(monkeypatch, models)

    response = client.post("/api/v1/chat", json={"message": "Hello"})

    assert response.status_code == 502
    assert response.json()["error"] == "chat_provider_error"
    assert "timed out" in response.json()["detail"]
    assert fake.aio.closed


def test_long_and_empty_messages_are_rejected(client: TestClient) -> None:
    long_response = client.post("/api/v1/chat", json={"message": "x" * 4001})
    assert long_response.status_code == 422

    empty_response = client.post("/api/v1/chat", json={"message": "   "})
    assert empty_response.status_code == 422

    unknown_field = client.post(
        "/api/v1/chat", json={"message": "Hello", "api_key": "leaked"}
    )
    assert unknown_field.status_code == 422


def test_rate_limit_is_enforced(client: TestClient, monkeypatch) -> None:
    models = FakeModels()
    install_fake_client(monkeypatch, models)
    monkeypatch.setattr(chat_module, "CHAT_RATE_LIMIT_REQUESTS", 2)

    statuses = [
        client.post("/api/v1/chat", json={"message": "Hello"}).status_code
        for _ in range(3)
    ]

    assert statuses == [200, 200, 429]


def test_authenticated_career_context_is_opt_in(client: TestClient, monkeypatch) -> None:
    models = FakeModels()
    install_fake_client(monkeypatch, models)
    seen: list[Any] = []

    async def fake_context(user):
        seen.append(user)
        return {"available": True, "selected_target_career": "Data Scientist"}

    monkeypatch.setattr(chat_module, "career_context", fake_context)

    client.post("/api/v1/auth/register", json={
        "full_name": "Chat User",
        "email": "chat@example.com",
        "password": "StrongPass123!",
        "confirm_password": "StrongPass123!",
        "user_type": "Student",
    })
    login = client.post("/api/v1/auth/login", json={
        "email": "chat@example.com",
        "password": "StrongPass123!",
    })
    token = login.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    without = client.post("/api/v1/chat", json={"message": "Explain photosynthesis"}, headers=headers)
    with_context = client.post(
        "/api/v1/chat",
        json={
            "message": "Explain my missing skills",
            "include_career_context": True,
        },
        headers=headers,
    )

    assert without.status_code == 200
    assert with_context.status_code == 200
    assert [user["id"] for user in seen] == [login.json()["user"]["id"]]

    instructions = models.calls[-1]["config"].system_instruction
    assert "AUTHORITATIVE BACKEND CAREER CONTEXT" in instructions
    assert "Data Scientist" in instructions


def test_streaming_endpoint_sends_delta_and_done(client: TestClient, monkeypatch) -> None:
    events = [
        SimpleNamespace(text="Hello "),
        SimpleNamespace(text="world"),
    ]
    models = FakeModels(events=events)
    fake = install_fake_client(monkeypatch, models)

    response = client.post(
        "/api/v1/chat/stream",
        json={"message": "Say hello"},
    )

    assert response.status_code == 200
    assert response.headers["content-type"].startswith("text/event-stream")
    frames = [
        json.loads(line.removeprefix("data: "))
        for line in response.text.splitlines()
        if line.startswith("data: ")
    ]
    assert [frame["type"] for frame in frames] == ["delta", "delta", "done"]
    assert frames[-1]["reply"] == "Hello world"
    assert fake.aio.closed


def test_streaming_missing_key_sends_error_event(client: TestClient, monkeypatch) -> None:
    monkeypatch.delenv("GEMINI_API_KEY")
    monkeypatch.delenv("GOOGLE_API_KEY", raising=False)

    response = client.post("/api/v1/chat/stream", json={"message": "Hello"})

    assert response.status_code == 200
    frame = json.loads(response.text.removeprefix("data: ").strip())
    assert frame["type"] == "error"
    assert frame["error"] == "chat_unavailable"
