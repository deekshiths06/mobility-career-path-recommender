from typing import Any

from app.schemas import ProfileRequest
from app.services.csp import check_eligibility
from app.services.learning import recommend_learning
from app.services.model import auxiliary_experience_signal
from app.services.pathfinder import find_path
from app.services.skills import analyze_skill_gap
from app.services.training import build_training_plan


REQUIREMENT_LABELS = {
    "interest_match": "Area of interest",
    "work_style_not_observed": "Preferred work style",
    "work_type_not_observed": "Preferred work type",
    "qualification_not_observed": "Qualification",
    "stream_not_observed": "Field of study",
    "location_not_observed": "Location",
    "age_range": "Age range",
    "grade_range": "Academic grade",
}


def _requirement_label(item: dict[str, Any]) -> str:
    code = str(item.get("code") or "")
    raw = str(item.get("label") or "")
    return REQUIREMENT_LABELS.get(code, raw.replace("_", " ").strip().title() or "Profile detail")


def _plain_explanation(
    profile: ProfileRequest,
    career: str,
    eligibility: dict[str, Any],
    gap: dict[str, Any],
    pathway: dict[str, Any],
    learning: dict[str, Any],
) -> dict[str, Any]:
    met = [_requirement_label(item) for item in eligibility.get("satisfied_requirements", [])[:4]]
    missing_requirements = [
        _requirement_label(item) for item in eligibility.get("missing_requirements", [])[:4]
    ]
    missing_skills = [str(item.get("skill")) for item in gap.get("missing_skills", [])[:6]]
    courses = []
    for course in learning.get("courses", [])[:3]:
        fee = course.get("fee_amount")
        fee_text = "free" if course.get("is_free") else f"₹{fee:g}" if isinstance(fee, (int, float)) else "fee not published"
        cover = ", ".join(str(skill) for skill in course.get("matched_missing_skills", [])[:3])
        courses.append(
            {
                "title": course.get("title"),
                "provider": course.get("provider"),
                "fee": fee_text,
                "budget_fit": course.get("budget_fit"),
                "helps_with": cover or "general skill development",
                "reason": course.get("reason"),
            }
        )
    budget = learning.get("budget_summary", {}) or {}
    if budget.get("used_free_alternatives"):
        budget_fit = (
            f"No verified course was a strong match within your {budget.get('band', 'stated')} budget. "
            "Verified free alternatives are shown, but they may not cover every skill."
        )
    elif courses:
        budget_fit = (
            f"Suggested courses were checked against your {budget.get('band', 'stated')} budget "
            f"(maximum course fee ₹{budget.get('max_course_fee', 0):g})."
        )
    else:
        budget_fit = "No verified course matched this profile and budget; none was invented."
    why = (
        f"{career} is the career you chose to explore. We compared your education or current role, "
        "skills, interests, and learning budget with the abilities this role commonly calls for. "
        "Use this as guidance; it is not a promise of a job, admission, promotion, or salary."
    )
    return {
        "why_this_career": why,
        "requirements_met": met,
        "requirements_to_check": missing_requirements,
        "skills_to_improve": missing_skills,
        "courses_for_those_skills": courses,
        "budget_fit": budget_fit,
        "notes": [
            "Fit checks are guidance, not a guarantee of eligibility.",
            "Course details are shown only when an official source is available.",
        ],
    }


def recommend(profile: ProfileRequest) -> dict[str, Any]:
    career = profile.target_career
    eligibility = check_eligibility(profile, career)
    gap = analyze_skill_gap(profile, career)
    learning = recommend_learning(profile, career)
    pathway = find_path(profile, learning)
    training = build_training_plan(gap, profile)
    auxiliary = auxiliary_experience_signal(profile, career)

    course_sources = learning.get("sources", {}) or {}
    data_sources = {
        "dataset": "backend/data/cleaned_dataset.csv",
        "verified_courses": "backend/data/verified_courses.json",
        "course_sources": "; ".join(f"{name}: {url}" for name, url in course_sources.items())
        or "No verified course sources returned",
        "india_locations": "backend/data/india_locations.json",
        "model_artifact": "backend/models/career_model .pkl",
    }
    return {
        "career": career,
        "target_career_requested": profile.custom_target_career,
        "profile_version": profile.profile_version,
        "eligible": eligibility["eligible"],
        "recommendation_basis": "Your profile, the abilities needed for the target role, and verified learning options",
        "explanation": _plain_explanation(profile, career, eligibility, gap, pathway, learning),
        "eligibility": eligibility,
        "skill_gap": gap,
        "pathway": pathway,
        "training": training,
        "learning": learning,
        "auxiliary_model": auxiliary,
        "data_sources": data_sources,
        "notes": [
            "Course recommendations are shown only when an official source is available.",
            "When no verified course fits your profile and budget, we say so instead of inventing options.",
        ],
    }
