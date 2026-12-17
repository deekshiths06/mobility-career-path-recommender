from pathlib import Path
p=Path('backend/tests/test_auth.py')
s=p.read_text(encoding='utf-8')
old = """def test_logout_revokes_token(client: TestClient) -> None:
    client.post(\"/api/v1/auth/register\", json=registration(\"logout@example.com\"))
    token = login(client, \"logout@example.com\")[\"access_token\"]
    assert client.get(\"/api/v1/auth/me\", headers=bearer(token)).status_code == 200

    logout_response = client.post(\"/api/v1/auth/logout\", headers=bearer(token))
    assert logout_response.status_code == 200
    assert logout_response.json()[\"status\"] == \"logged_out\"

    after_logout = client.get(\"/api/v1/auth/me\", headers=bearer(token))
    assert after_logout.status_code == 401
    assert after_logout.json()[\"error\"] == \"invalid_token\""""
new = old + """

def test_user_can_switch_profile_type_and_it_persists(client: TestClient, profile_payload: dict) -> None:
    client.post(\"/api/v1/auth/register\", json=registration(\"switch@example.com\", \"Student\"))
    token = login(client, \"switch@example.com\")[\"access_token\"]
    saved = client.post(\"/api/v1/me/profile\", headers=bearer(token), json={\"profile\": profile_payload})
    assert saved.status_code == 200
    assert saved.json()[\"profile\"][\"user_type\"] == \"Student\"

    switched = client.patch(\"/api/v1/auth/me/user-type\", headers=bearer(token), json={\"user_type\": \"Employee\"})
    assert switched.status_code == 200, switched.text
    body = switched.json()
    assert body[\"user_type\"] == \"Employee\"
    assert body[\"email\"] == \"switch@example.com\"

    me = client.get(\"/api/v1/auth/me\", headers=bearer(token))
    assert me.status_code == 200
    assert me.json()[\"user_type\"] == \"Employee\"

    profile_after = client.get(\"/api/v1/me/profile\", headers=bearer(token))
    assert profile_after.status_code == 200
    prof = profile_after.json()[\"profile\"]
    assert prof[\"user_type\"] == \"Employee\"
    assert prof[\"target_career\"] == \"Data Scientist\"

    # switch back persists
    switched_back = client.patch(\"/api/v1/auth/me/user-type\", headers=bearer(token), json={\"user_type\": \"Student\"})
    assert switched_back.status_code == 200
    assert switched_back.json()[\"user_type\"] == \"Student\"
    token2 = login(client, \"switch@example.com\")[\"access_token\"]
    me2 = client.get(\"/api/v1/auth/me\", headers=bearer(token2))
    assert me2.json()[\"user_type\"] == \"Student\"


def test_switch_profile_type_requires_auth_and_valid_value(client: TestClient) -> None:
    client.post(\"/api/v1/auth/register\", json=registration(\"switch2@example.com\", \"Student\"))
    token = login(client, \"switch2@example.com\")[\"access_token\"]
    assert client.patch(\"/api/v1/auth/me/user-type\", json={\"user_type\": \"Employee\"}).status_code == 401
    bad = client.patch(\"/api/v1/auth/me/user-type\", headers=bearer(token), json={\"user_type\": \"Manager\"})
    assert bad.status_code == 422
    # unchanged after invalid attempt
    me = client.get(\"/api/v1/auth/me\", headers=bearer(token))
    assert me.json()[\"user_type\"] == \"Student\""""
if old not in s:
    print('NOT FOUND')
else:
    p.write_text(s.replace(old,new), encoding='utf-8')
    print('ok')
