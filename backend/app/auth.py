from __future__ import annotations

import base64
import binascii
import hashlib
import hmac
import json
import os
import secrets
import sqlite3
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from fastapi import Depends
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

from app.config import AUTH_SECRET, DATABASE_PATH, PASSWORD_HASH_ITERATIONS, TOKEN_TTL_SECONDS
from app.errors import AuthenticationError, DuplicateEmailError, InvalidTokenError

security = HTTPBearer(auto_error=False)
TOKEN_ISSUER = "career-mobility"


def database_path() -> Path:
    override = os.getenv("CAREER_MOBILITY_DB_PATH")
    return Path(override) if override else DATABASE_PATH


def connect() -> sqlite3.Connection:
    connection = sqlite3.connect(database_path(), timeout=10)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")
    return connection


def init_db() -> None:
    path = database_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    with connect() as connection:
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                full_name TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE COLLATE NOCASE,
                password_hash TEXT NOT NULL,
                user_type TEXT NOT NULL CHECK (user_type IN ('Student', 'Employee')),
                created_at TEXT NOT NULL
            )
            """
        )
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS user_profiles (
                user_id INTEGER PRIMARY KEY REFERENCES users(id) ON DELETE CASCADE,
                profile_json TEXT NOT NULL,
                updated_at TEXT NOT NULL
            )
            """
        )
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS revoked_tokens (
                jti TEXT PRIMARY KEY,
                revoked_at TEXT NOT NULL
            )
            """
        )


def _utc_now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="milliseconds").replace("+00:00", "Z")


def _b64(data: bytes) -> str:
    return base64.b64encode(data).decode("ascii")


def _b64_decode(value: str) -> bytes:
    return base64.b64decode(value.encode("ascii"), validate=True)


def _b64url(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).rstrip(b"=").decode("ascii")


def _b64url_decode(value: str) -> bytes:
    try:
        return base64.urlsafe_b64decode(value + "=" * (-len(value) % 4))
    except (binascii.Error, ValueError) as error:
        raise InvalidTokenError("Invalid authentication token.") from error


def _secret() -> bytes:
    return os.getenv("CAREER_MOBILITY_AUTH_SECRET", AUTH_SECRET).encode("utf-8")


def hash_password(password: str) -> str:
    salt = secrets.token_bytes(16)
    digest = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, PASSWORD_HASH_ITERATIONS)
    return f"pbkdf2_sha256${PASSWORD_HASH_ITERATIONS}${_b64(salt)}${_b64(digest)}"


def verify_password(password: str, encoded: str) -> bool:
    try:
        algorithm, iterations_raw, salt_raw, digest_raw = encoded.split("$")
        if algorithm != "pbkdf2_sha256":
            return False
        iterations = int(iterations_raw)
        if iterations <= 0:
            return False
        salt = _b64_decode(salt_raw)
        expected = _b64_decode(digest_raw)
    except (ValueError, TypeError, base64.binascii.Error):
        return False

    if len(salt) < 8 or len(expected) != 32:
        return False
    candidate = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, iterations)
    return hmac.compare_digest(candidate, expected)


def create_access_token(user: dict[str, Any]) -> tuple[str, int]:
    issued_at = int(datetime.now(timezone.utc).timestamp())
    expires_at = issued_at + TOKEN_TTL_SECONDS
    header = {"alg": "HS256", "typ": "JWT"}
    payload = {
        "sub": str(user["id"]),
        "name": user["full_name"],
        "email": user["email"],
        "user_type": user["user_type"],
        "iat": issued_at,
        "exp": expires_at,
        "iss": TOKEN_ISSUER,
        "jti": uuid.uuid4().hex,
    }
    encoded_header = _b64url(json.dumps(header, separators=(",", ":")).encode("utf-8"))
    encoded_payload = _b64url(json.dumps(payload, separators=(",", ":")).encode("utf-8"))
    signing_input = f"{encoded_header}.{encoded_payload}".encode("ascii")
    signature = hmac.new(_secret(), signing_input, hashlib.sha256).digest()
    return f"{encoded_header}.{encoded_payload}.{_b64url(signature)}", TOKEN_TTL_SECONDS


def decode_access_token(token: str) -> dict[str, Any]:
    parts = token.split(".")
    if len(parts) != 3:
        raise InvalidTokenError("Invalid authentication token.")

    expected_signature = hmac.new(_secret(), f"{parts[0]}.{parts[1]}".encode("ascii"), hashlib.sha256).digest()
    if not hmac.compare_digest(_b64url_decode(parts[2]), expected_signature):
        raise InvalidTokenError("Invalid authentication token.")

    try:
        header = json.loads(_b64url_decode(parts[0]))
        payload = json.loads(_b64url_decode(parts[1]))
    except (ValueError, UnicodeDecodeError):
        raise InvalidTokenError("Invalid authentication token.") from None

    if header.get("alg") != "HS256" or header.get("typ") != "JWT":
        raise InvalidTokenError("Unsupported authentication token.")

    now = int(datetime.now(timezone.utc).timestamp())
    expiration = payload.get("exp")
    issued_at = payload.get("iat")
    if not isinstance(expiration, int) or expiration <= now:
        raise InvalidTokenError("Session expired. Please log in again.")
    if not isinstance(issued_at, int) or issued_at > now + 60:
        raise InvalidTokenError("Invalid authentication token.")
    if payload.get("iss") != TOKEN_ISSUER or not str(payload.get("sub", "")).isdigit():
        raise InvalidTokenError("Invalid authentication token.")
    if not isinstance(payload.get("jti"), str) or not payload["jti"]:
        raise InvalidTokenError("Invalid authentication token.")
    return payload


def revoke_token(jti: str) -> None:
    with connect() as connection:
        connection.execute(
            "INSERT OR IGNORE INTO revoked_tokens (jti, revoked_at) VALUES (?, ?)",
            (jti, _utc_now()),
        )


def is_token_revoked(jti: str) -> bool:
    with connect() as connection:
        row = connection.execute("SELECT 1 FROM revoked_tokens WHERE jti = ?", (jti,)).fetchone()
    return row is not None


def _row_to_user(row: sqlite3.Row) -> dict[str, Any]:
    return {
        "id": row["id"],
        "full_name": row["full_name"],
        "email": row["email"],
        "user_type": row["user_type"],
        "created_at": row["created_at"],
    }


def get_user_by_email(email: str) -> dict[str, Any] | None:
    with connect() as connection:
        row = connection.execute("SELECT * FROM users WHERE email = ? COLLATE NOCASE", (email,)).fetchone()
    return _row_to_user(row) if row else None


def get_user_by_id(user_id: int) -> dict[str, Any] | None:
    with connect() as connection:
        row = connection.execute("SELECT * FROM users WHERE id = ?", (user_id,)).fetchone()
    return _row_to_user(row) if row else None

def update_user_type(user_id: int, user_type: str) -> dict[str, Any] | None:
    if user_type not in ("Student", "Employee"):
        raise ValueError("Invalid user type.")
    with connect() as connection:
        with connection:
            cursor = connection.execute(
                "UPDATE users SET user_type = ? WHERE id = ?",
                (user_type, user_id),
            )
            if cursor.rowcount == 0:
                return None
            row = connection.execute(
                "SELECT profile_json, updated_at FROM user_profiles WHERE user_id = ?",
                (user_id,),
            ).fetchone()
            if row is not None:
                try:
                    profile = json.loads(row["profile_json"])
                except (TypeError, ValueError, json.JSONDecodeError):
                    profile = None
                if isinstance(profile, dict):
                    profile["user_type"] = user_type
                    if user_type == "Employee" and profile.get("current_academic_level") in (None, "", "Student"):
                        profile["current_academic_level"] = "Working Professional"
                    elif user_type == "Student" and profile.get("current_academic_level") == "Working Professional":
                        profile["current_academic_level"] = "Student"
                    connection.execute(
                        "UPDATE user_profiles SET profile_json = ?, updated_at = ? WHERE user_id = ?",
                        (json.dumps(profile), _utc_now(), user_id),
                    )
    return get_user_by_id(user_id)


def create_user(full_name: str, email: str, password: str, user_type: str) -> dict[str, Any]:
    password_hash = hash_password(password)
    created_at = _utc_now()
    try:
        with connect() as connection:
            cursor = connection.execute(
                """
                INSERT INTO users (full_name, email, password_hash, user_type, created_at)
                VALUES (?, ?, ?, ?, ?)
                """,
                (full_name, email, password_hash, user_type, created_at),
            )
            user_id = cursor.lastrowid
    except sqlite3.IntegrityError:
        raise DuplicateEmailError("An account with this email already exists.") from None
    return {
        "id": user_id,
        "full_name": full_name,
        "email": email,
        "user_type": user_type,
        "created_at": created_at,
    }


def verify_user_credentials(email: str, password: str) -> dict[str, Any] | None:
    with connect() as connection:
        row = connection.execute("SELECT * FROM users WHERE email = ? COLLATE NOCASE", (email,)).fetchone()
    if row is None or not verify_password(password, row["password_hash"]):
        return None
    return _row_to_user(row)


def save_user_profile(user_id: int, profile: dict[str, Any]) -> str:
    updated_at = _utc_now()
    with connect() as connection:
        connection.execute(
            """
            INSERT INTO user_profiles (user_id, profile_json, updated_at)
            VALUES (?, ?, ?)
            ON CONFLICT(user_id) DO UPDATE SET profile_json = excluded.profile_json, updated_at = excluded.updated_at
            """,
            (user_id, json.dumps(profile), updated_at),
        )
    return updated_at


def load_user_profile(user_id: int) -> tuple[dict[str, Any] | None, str | None]:
    with connect() as connection:
        row = connection.execute(
            "SELECT profile_json, updated_at FROM user_profiles WHERE user_id = ?", (user_id,)
        ).fetchone()
    if row is None:
        return None, None
    return json.loads(row["profile_json"]), row["updated_at"]


def clear_user_profile(user_id: int) -> bool:
    with connect() as connection:
        with connection:
            cursor = connection.execute("DELETE FROM user_profiles WHERE user_id = ?", (user_id,))
    return cursor.rowcount > 0


def get_current_user(
    credentials: HTTPAuthorizationCredentials | None = Depends(security),
) -> dict[str, Any]:
    if credentials is None or not credentials.credentials:
        raise AuthenticationError("Please log in to continue.")
    payload = decode_access_token(credentials.credentials)
    if is_token_revoked(payload["jti"]):
        raise InvalidTokenError("This session has ended. Please log in again.")
    user = get_user_by_id(int(payload["sub"]))
    if user is None:
        raise InvalidTokenError("This account no longer exists. Please log in again.")
    return user


def get_optional_user(
    credentials: HTTPAuthorizationCredentials | None = Depends(security),
) -> dict[str, Any] | None:
    if credentials is None or not credentials.credentials:
        return None
    try:
        payload = decode_access_token(credentials.credentials)
        if is_token_revoked(payload["jti"]):
            return None
        return get_user_by_id(int(payload["sub"]))
    except (AuthenticationError, InvalidTokenError, ValueError):
        return None


init_db()
