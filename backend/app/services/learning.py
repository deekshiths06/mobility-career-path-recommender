from collections import Counter
from functools import lru_cache
from typing import Any

from app.config import DATASET_TARGET_COLUMN, LEARNING_LIMITS
from app.schemas import ProfileRequest
from app.services.catalog import get_career, split_items
from app.services.courses import recommend_credentials, recommend_verified_courses
from app.services.dataset import load_dataset
from app.services.skills import analyze_skill_gap
from app.services.training import estimate_budget


@lru_cache(maxsize=1)
def _dataset() -> Any:
    return load_dataset()


@lru_cache(maxsize=None)
def _career_frame(career: str) -> Any:
    frame = _dataset()
    return frame[frame[DATASET_TARGET_COLUMN] == career]


@lru_cache(maxsize=None)
def _certification_skill_counts(career: str) -> dict[str, Counter[str]]:
    counts: dict[str, Counter[str]] = {}
    group = _career_frame(career)
    profile = get_career(career)

    for certification in profile.certifications:
        subset = group[
            group["Certifications"].apply(
                lambda value: certification in split_items(value)
            )
        ]
        skill_counts: Counter[str] = Counter()
        for value in subset["Technical_Skills"].tolist():
            skill_counts.update(split_items(value))
        counts[certification] = skill_counts
    return counts


def _cost_fields(skill: str) -> dict[str, Any]:
    budget = estimate_budget([{"skill": skill}])
    costed = budget["costed_skills"]
    if not costed:
        return {"cost_amount": None, "cost_currency": None, "cost_source": None}
    entry = costed[0]
    return {
        "cost_amount": entry["amount"],
        "cost_currency": entry["currency"],
        "cost_source": entry["source"],
    }


def recommend_learning(profile: ProfileRequest, career: str | None = None) -> dict[str, Any]:
    target = career or profile.target_career
    career_profile = get_career(target)
    gap = analyze_skill_gap(profile, target)
    missing = gap["missing_skills"]
    missing_names = {item["skill"] for item in missing}
    certification_counts = _certification_skill_counts(target)

    verified = recommend_verified_courses(profile, gap, target)
    courses: list[dict[str, Any]] = verified["courses"]
    credentials = recommend_credentials(profile, gap, target)

    certifications: list[dict[str, Any]] = []
    certification_missing = [item for item in missing if item["category"] == "certification"]
    for item in certification_missing[: LEARNING_LIMITS["certifications"]]:
        certification = item["skill"]
        counts = certification_counts.get(certification, Counter())
        total_with_certification = career_profile.certifications.get(certification, 0)
        related = sorted(counts.items(), key=lambda pair: (-pair[1], pair[0]))[
            : LEARNING_LIMITS["related_skills"]
        ]
        certifications.append(
            {
                "certification": certification,
                "reason": (
                    f"{certification} is not present in the profile and appears in "
                    f"{item['count']} of {career_profile.sample_count} {target} records."
                ),
                "evidence": {
                    "observed_count": item["count"],
                    "observed_share": item["share"],
                    "category": item["category"],
                },
                "related_skills": [
                    {
                        "skill": skill,
                        "observed_count": count,
                        "observed_share": round(count / total_with_certification, 4)
                        if total_with_certification
                        else 0.0,
                        "missing_from_profile": skill in missing_names,
                    }
                    for skill, count in related
                ],
                **_cost_fields(certification),
            }
        )

    notes = [
        "Course details are shown only when an official source is available.",
        "Certification areas indicate skills to explore; they are not course titles.",
        "Professional certifications and course-completion credentials link to official provider pages.",
        "Prices appear only when a verified price is available; unverified pricing is labelled.",
    ]
    notes.extend(verified["notes"])
    notes.extend(credentials["notes"])
    return {
        "career": target,
        "courses": courses,
        "certifications": certifications,
        "credentials": credentials["credentials"],
        "credential_summary": credentials["credential_summary"],
        "budget_summary": verified["budget_summary"],
        "sources": verified["sources"],
        "last_verified": verified["last_verified"],
        "notes": notes,
    }
