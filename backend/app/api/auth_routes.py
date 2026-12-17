from typing import Any

from fastapi import APIRouter, Depends, status
from fastapi.security import HTTPAuthorizationCredentials

from app.auth import (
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
)
from app.errors import InvalidCredentialsError, ProfileNotFoundError
from app.schemas import (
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
)
from app.services.recommender import recommend

router = APIRouter(prefix="/api/v1", tags=["authentication"])


@router.post("/auth/register", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def register(payload: RegisterRequest) -> dict[str, Any]:
    return create_user(
        full_name=payload.full_name,
        email=payload.email,
        password=payload.password,
        user_type=payload.user_type,
    )


@router.post("/auth/login", response_model=TokenResponse)
def login(payload: LoginRequest) -> dict[str, Any]:
    user = verify_user_credentials(payload.email, payload.password)
    if user is None:
        raise InvalidCredentialsError("Incorrect email or password.")
    token, expires_in = create_access_token(user)
    return {
        "access_token": token,
        "token_type": "bearer",
        "expires_in": expires_in,
        "user": user,
    }


@router.get("/auth/me", response_model=UserResponse)
def current_user(user: dict[str, Any] = Depends(get_current_user)) -> dict[str, Any]:
    return user


@router.post("/auth/logout", response_model=LogoutResponse)
def logout(
    user: dict[str, Any] = Depends(get_current_user),
    credentials: HTTPAuthorizationCredentials | None = Depends(security),
) -> dict[str, Any]:
    if credentials is not None:
        payload = decode_access_token(credentials.credentials)
        revoke_token(payload["jti"])
    return {"status": "logged_out"}


@router.get("/me/profile", response_model=SavedProfileResponse)
def get_my_profile(user: dict[str, Any] = Depends(get_current_user)) -> dict[str, Any]:
    profile, updated_at = load_user_profile(user["id"])
    return {"profile": profile, "updated_at": updated_at}

@router.patch("/auth/me/user-type", response_model=UserResponse)
def update_my_user_type(
    payload: UserTypeUpdateRequest,
    user: dict[str, Any] = Depends(get_current_user),
) -> dict[str, Any]:
    updated = update_user_type(int(user["id"]), payload.user_type)
    if updated is None:
        raise InvalidCredentialsError("This account no longer exists. Please log in again.")
    return updated


@router.post("/me/profile", response_model=SavedProfileResponse)
def save_my_profile(
    payload: SavedProfileRequest,
    user: dict[str, Any] = Depends(get_current_user),
) -> dict[str, Any]:
    profile = payload.profile.model_dump(mode="json")
    profile["user_type"] = user["user_type"]
    updated_at = save_user_profile(user["id"], profile)
    return {"profile": profile, "updated_at": updated_at}


@router.delete("/me/profile")
def delete_my_profile(user: dict[str, Any] = Depends(get_current_user)) -> dict[str, Any]:
    cleared = clear_user_profile(int(user["id"]))
    return {
        "status": "cleared",
        "profile_cleared": cleared,
        "message": (
            "Your saved career profile was cleared. Your account remains active."
            if cleared
            else "No saved career profile was found."
        ),
    }


@router.post("/me/recommendations", response_model=RecommendationResponse)
def my_recommendations(user: dict[str, Any] = Depends(get_current_user)) -> dict[str, Any]:
    profile, _ = load_user_profile(user["id"])
    if profile is None:
        raise ProfileNotFoundError("Save a profile before requesting recommendations.")
    profile["user_type"] = user["user_type"]
    return recommend(ProfileRequest.model_validate(profile))
