from pathlib import Path
p=Path('backend/app/auth.py')
s=p.read_text(encoding='utf-8')
old = """def get_user_by_id(user_id: int) -> dict[str, Any] | None:
    with connect() as connection:
        row = connection.execute(\"SELECT * FROM users WHERE id = ?\", (user_id,)).fetchone()
    return _row_to_user(row) if row else None"""
new = old + r"""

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
    return get_user_by_id(user_id)"""
assert old in s, 'not found'
p.write_text(s.replace(old, new), encoding='utf-8')
print('ok')
