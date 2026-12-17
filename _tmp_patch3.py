from pathlib import Path
p=Path('backend/app/api/auth_routes.py')
s=p.read_text(encoding='utf-8')
old = """from app.auth import (
    clear_user_profile,
    create_access_token,
    create_user,
    decode_access_token,
    get_current_user,
    load_user_profile,
    revoke_token,
    save_user_profile,
    security,
    verify_user_credentials,
)"""
new = """from app.auth import (
    clear_user_profile,
    create_access_token,
    create_user,
    decode_access_token,
    get_current_user,
    load_user_profile,
    revoke_token,
    save_user_profile,
    security,
    update_user_type,
    verify_user_credentials,
)"""
assert old in s
s=s.replace(old,new)
old2 = """from app.schemas import (
    LoginRequest,
    LogoutResponse,
    ProfileRequest,
    RecommendationResponse,
    RegisterRequest,
    SavedProfileRequest,
    SavedProfileResponse,
    TokenResponse,
    UserResponse,
)"""
new2 = """from app.schemas import (
    LoginRequest,
    LogoutResponse,
    ProfileRequest,
    RecommendationResponse,
    RegisterRequest,
    SavedProfileRequest,
    SavedProfileResponse,
    TokenResponse,
    UserResponse,
    UserTypeUpdateRequest,
)"""
assert old2 in s
s=s.replace(old2,new2)
old3 = """@router.get(\"/me/profile\", response_model=SavedProfileResponse)
def get_my_profile(user: dict[str, Any] = Depends(get_current_user)) -> dict[str, Any]:
    profile, updated_at = load_user_profile(user[\"id\"])
    return {\"profile\": profile, \"updated_at\": updated_at}"""
new3 = old3 + """

@router.patch(\"/auth/me/user-type\", response_model=UserResponse)
def update_my_user_type(
    payload: UserTypeUpdateRequest,
    user: dict[str, Any] = Depends(get_current_user),
) -> dict[str, Any]:
    updated = update_user_type(int(user[\"id\"]), payload.user_type)
    if updated is None:
        raise InvalidCredentialsError(\"This account no longer exists. Please log in again.\")
    return updated"""
assert old3 in s
s=s.replace(old3,new3)
p.write_text(s, encoding='utf-8')
print('ok')
