from typing import Any

from app.schemas import ProfileRequest
from app.services.catalog import career_requirements


def _all_user_skills(profile: ProfileRequest) -> set[str]:
    fields = (
        "skills_gained",
        "technical_skills",
        "soft_skills",
        "professional_skills",
        "certifications",
        "custom_skills",
        "custom_qualifications",
        "skills_to_improve",
        "areas_of_expertise",
        "management_skills",
        "training_completed",
        "projects_handled",
        "projects",
        "research_work",
        "online_courses",
        "subjects_of_interest",
        "research_interests",
        "interests",
        "achievements",
    )
    values: set[str] = set()
    for field in fields:
        for item in getattr(profile, field, []) or []:
            text = str(item).strip()
            if text:
                values.add(text.casefold())
    for field in ("certification_name", "iti_trade", "highest_degree", "specialization", "job_role", "job_title"):
        value = getattr(profile, field, None)
        if isinstance(value, str) and value.strip():
            values.add(value.strip().casefold())
    return values


def _user_has_skill(profile: ProfileRequest, category: str, skill: str, user_skills: set[str]) -> bool:
    if skill.casefold() in user_skills:
        return True
    if category == "technical":
        return any(item.casefold() == skill.casefold() for item in profile.technical_skills)
    if category == "soft":
        return any(item.casefold() == skill.casefold() for item in profile.soft_skills)
    if category == "certification":
        return any(item.casefold() == skill.casefold() for item in profile.certifications)
    return False


def analyze_skill_gap(profile: ProfileRequest, career: str) -> dict[str, Any]:
    from app.services.catalog import is_known_career
    if not is_known_career(career):
        return {
            "career": career,
            "coverage": 0.0,
            "gap_ratio": 1.0,
            "requirements": [],
            "missing_skills": [],
            "matched_skills": [],
            "supported_by_dataset": False,
            "notes": [
                "This career is not in the current dataset-backed catalog, so required skills cannot be estimated from observed career records.",
                "Add this career to the dataset-backed catalog with verified requirements to enable skill-gap analysis.",
            ],
        }
    requirements = career_requirements(career)
    total_share = sum(item["share"] for item in requirements)
    missing: list[dict[str, Any]] = []
    matched: list[dict[str, Any]] = []
    user_skills = _all_user_skills(profile)

    for requirement in requirements:
        has_skill = _user_has_skill(profile, requirement["category"], requirement["skill"], user_skills)
        item = {**requirement, "user_has_skill": has_skill}
        if has_skill:
            matched.append(item)
        else:
            missing.append(item)

    matched_share = sum(item["share"] for item in matched)
    coverage = round(matched_share / total_share, 4) if total_share else 1.0
    return {
        "career": career,
        "coverage": coverage,
        "gap_ratio": round(1.0 - coverage, 4),
        "supported_by_dataset": True,
        "requirements": requirements,
        "missing_skills": missing,
        "matched_skills": matched,
        "notes": [
            "Listed skills are common abilities associated with this career.",
            "Coverage shows how many of those abilities your profile already mentions.",
        ],
    }
