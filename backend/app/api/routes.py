from typing import Any, Literal

from fastapi import APIRouter

from app.config import API_VERSION, DATA_PATH
from app.schemas import (
    CareersResponse,
    CareerDetailResponse,
    EligibilityResponse,
    HealthResponse,
    LearningResponse,
    LocationResponse,
    MetadataResponse,
    PathwayResponse,
    ProfileOptionsResponse,
    ProfileRequest,
    RecommendationResponse,
    SkillGapResponse,
    TrainingResponse,
)
from app.services.catalog import career_details, career_names
from app.services.csp import check_eligibility
from app.services.dataset import dataset_summary
from app.services.learning import recommend_learning
from app.services.locations import get_locations
from app.services.model import model_metadata
from app.services.pathfinder import find_path
from app.services.profile_catalog import profile_options
from app.services.recommender import recommend
from app.services.skills import analyze_skill_gap
from app.services.training import build_training_plan

router = APIRouter(prefix="/api/v1", tags=["career-mobility"])


@router.get("/health", response_model=HealthResponse)
def health() -> dict:
    summary = dataset_summary()
    return {
        "status": "ok",
        "api_version": API_VERSION,
        "dataset_rows": summary["rows"],
    }


@router.get("/metadata", response_model=MetadataResponse)
def metadata() -> dict:
    return model_metadata()


@router.get("/careers", response_model=CareersResponse)
def careers() -> dict:
    options = profile_options()
    return {
        "careers": options.get("careers", career_names()),
        "source_dataset": DATA_PATH.name,
        "dataset_careers": options.get("dataset_careers", career_names()),
        "career_catalog": options.get("career_catalog", []),
    }


@router.get("/profile-options", response_model=ProfileOptionsResponse)
def options() -> dict[str, Any]:
    return profile_options()


@router.get("/locations", response_model=LocationResponse)
def locations(
    level: Literal["states", "districts", "cities"],
    parent: str | None = None,
) -> dict[str, Any]:
    return get_locations(level, parent)


@router.get("/careers/{career}", response_model=CareerDetailResponse)
def career(career: str) -> dict:
    return career_details(career)


@router.post("/eligibility", response_model=EligibilityResponse)
def eligibility(profile: ProfileRequest) -> dict:
    from app.services.catalog import is_known_career
    from app.services.recommender import recommend
    if not is_known_career(profile.target_career):
        return recommend(profile)["eligibility"]
    return check_eligibility(profile)


@router.post("/skill-gap", response_model=SkillGapResponse)
def skill_gap(profile: ProfileRequest) -> dict:
    return analyze_skill_gap(profile, profile.target_career)


@router.post("/pathway", response_model=PathwayResponse)
def pathway(profile: ProfileRequest) -> dict:
    from app.services.catalog import is_known_career
    from app.services.recommender import recommend
    if not is_known_career(profile.target_career):
        return recommend(profile)["pathway"]
    return find_path(profile, recommend_learning(profile))


@router.post("/training-plan", response_model=TrainingResponse)
def training_plan(profile: ProfileRequest) -> dict:
    from app.services.catalog import is_known_career
    from app.services.recommender import recommend
    gap = analyze_skill_gap(profile, profile.target_career)
    if not is_known_career(profile.target_career):
        return recommend(profile)["training"]
    return build_training_plan(gap, profile)


@router.post("/learning-recommendations", response_model=LearningResponse)
def learning_recommendations(profile: ProfileRequest) -> dict:
    from app.services.catalog import is_known_career
    from app.services.recommender import recommend
    if not is_known_career(profile.target_career):
        return recommend(profile)["learning"]
    return recommend_learning(profile)


@router.post("/recommend", response_model=RecommendationResponse)
def recommend_career(profile: ProfileRequest) -> dict:
    return recommend(profile)
