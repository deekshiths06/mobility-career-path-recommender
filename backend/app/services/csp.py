from typing import Any

from app.schemas import ProfileRequest
from app.services.catalog import dominant_interest, get_career
from app.services.profile_catalog import resolve_sector_id, sector_for_career

DISPLAY_LABELS = {
    "field_of_interest": "Area of interest",
    "preferred_work_style": "Preferred work style",
    "work_type_interest": "Preferred work type",
    "highest_qualification": "Qualification",
    "stream": "Field of study",
    "location": "Location",
}



def _display_label(key: str) -> str:
    return DISPLAY_LABELS.get(key, key.replace("_", " ").strip().title())


def _normalize(value: object) -> str:
    return " ".join(str(value or "").strip().casefold().split())


def _sector_values(profile: ProfileRequest) -> set[str]:
    values: list[str] = []
    values.extend(profile.sector_interests or [])
    values.extend(profile.custom_sectors or [])
    values.append(profile.preferred_sector or "")
    values.append(profile.current_industry or "")
    values.append(profile.target_industry or "")
    values.append(profile.fields_of_interest or "")
    result: set[str] = set()
    for value in values:
        resolved = resolve_sector_id(value)
        if resolved:
            result.add(resolved)
    return result


def _interest_result(profile: ProfileRequest, career_name: str, observed_interest: str) -> dict[str, Any]:
    target_sector = sector_for_career(career_name) or "other"
    user_sectors = _sector_values(profile)
    career_interests = {_normalize(item) for item in (profile.career_interests or []) + (profile.custom_careers or [])}
    observed_normalized = _normalize(observed_interest)
    matched = (
        observed_normalized == _normalize(profile.fields_of_interest)
        or target_sector in user_sectors
        or _normalize(career_name) in career_interests
        or target_sector == "other"
    )
    return {
        "matches": matched,
        "target_sector": target_sector,
        "user_sectors": sorted(user_sectors),
        "dataset_observed_interest": observed_interest,
        "user_field_of_interest": profile.fields_of_interest,
    }


def _observe(
    career: Any,
    label: str,
    value: str,
    counts: dict[str, int],
    code: str,
    evidence: dict[str, Any],
    violations: list[dict[str, Any]],
    satisfied: list[dict[str, Any]],
    missing: list[dict[str, Any]],
) -> None:
    count = counts.get(value, 0)
    observed = count > 0
    share = round(count / career.sample_count, 4) if career.sample_count else 0.0
    evidence[label] = {
        "user_value": value,
        "observed": observed,
        "observed_count": count,
        "observed_share": share,
    }
    requirement = {
        "code": code,
        "label": _display_label(label),
        "satisfied": observed,
        "user_value": value,
        "observed_count": count,
        "observed_share": share,
    }
    if observed:
        satisfied.append(requirement)
    else:
        missing.append(requirement)
        violations.append(
            {
                "code": code,
                "severity": "soft",
                "message": f"Your {_display_label(label).lower()} does not match the profile commonly seen for this career.",
            }
        )


def check_eligibility(profile: ProfileRequest, career_name: str | None = None) -> dict[str, Any]:
    target = career_name or profile.target_career
    from app.services.catalog import is_known_career
    if not is_known_career(target):
        return {
            "career": target,
            "eligible": False,
            "hard_constraints_passed": True,
            "violations": [],
            "satisfied_requirements": [],
            "missing_requirements": [],
            "evidence": {},
            "supported_by_dataset": False,
            "notes": [
                "This career is not in the current dataset-backed catalog, so eligibility cannot be verified from observed career records.",
                "Your profile can be saved, but no dataset-based eligibility claim was generated for this custom career.",
            ],
        }
    career = get_career(target)
    observed_interest = dominant_interest(target)
    violations: list[dict[str, Any]] = []
    satisfied: list[dict[str, Any]] = []
    missing: list[dict[str, Any]] = []
    evidence: dict[str, Any] = {}

    interest = _interest_result(profile, target, observed_interest)
    evidence["field_of_interest"] = interest
    interest_requirement = {
        "code": "interest_match",
        "label": "Area of interest",
        "satisfied": interest["matches"],
        "user_value": profile.fields_of_interest,
        "dataset_value": observed_interest,
        "target_sector": interest["target_sector"],
    }
    if interest["matches"]:
        satisfied.append(interest_requirement)
    else:
        missing.append(interest_requirement)
        violations.append(
            {
                "code": "interest_not_aligned",
                "severity": "soft",
                "message": (
                    "Your interests do not yet align with the area commonly seen for this career."
                ),
            }
        )

    _observe(
        career,
        "preferred_work_style",
        profile.preferred_work_style,
        career.work_styles,
        "work_style_not_observed",
        evidence,
        violations,
        satisfied,
        missing,
    )
    _observe(
        career,
        "work_type_interest",
        profile.work_type_interest,
        career.work_types,
        "work_type_not_observed",
        evidence,
        violations,
        satisfied,
        missing,
    )
    _observe(
        career,
        "highest_qualification",
        profile.highest_qualification,
        career.qualifications,
        "qualification_not_observed",
        evidence,
        violations,
        satisfied,
        missing,
    )
    _observe(
        career,
        "stream",
        profile.stream,
        career.streams,
        "stream_not_observed",
        evidence,
        violations,
        satisfied,
        missing,
    )
    _observe(
        career,
        "location",
        profile.location,
        career.locations,
        "location_not_observed",
        evidence,
        violations,
        satisfied,
        missing,
    )

    age_observed = profile.age is not None and career.age_min <= profile.age <= career.age_max
    evidence["age"] = {
        "user_value": profile.age,
        "observed_min": career.age_min,
        "observed_max": career.age_max,
        "observed": age_observed,
    }
    age_requirement = {
        "code": "age_range",
        "label": "Age range",
        "satisfied": age_observed,
        "user_value": profile.age,
        "observed_min": career.age_min,
        "observed_max": career.age_max,
    }
    if age_observed:
        satisfied.append(age_requirement)
    else:
        missing.append(age_requirement)
        violations.append(
            {
                "code": "age_outside_observed_range",
                "severity": "soft",
                "message": "Your age is outside the range commonly seen for this career.",
            }
        )

    grade_observed = (
        profile.grade_cgpa_percentage is not None
        and career.grade_min <= profile.grade_cgpa_percentage <= career.grade_max
    )
    evidence["grade_cgpa_percentage"] = {
        "user_value": profile.grade_cgpa_percentage,
        "observed_min": career.grade_min,
        "observed_max": career.grade_max,
        "observed": grade_observed,
    }
    grade_requirement = {
        "code": "grade_range",
        "label": "Grade range",
        "satisfied": grade_observed,
        "user_value": profile.grade_cgpa_percentage,
        "observed_min": career.grade_min,
        "observed_max": career.grade_max,
    }
    if grade_observed:
        satisfied.append(grade_requirement)
    else:
        missing.append(grade_requirement)
        violations.append(
            {
                "code": "grade_outside_observed_range",
                "severity": "soft",
                "message": "Your grade is outside the range commonly seen for this career.",
            }
        )

    evidence["relocation"] = {
        "willing_to_relocate": profile.willing_to_relocate,
        "current_location_observed": profile.location in career.locations,
    }
    hard_passed = not any(item["severity"] == "hard" for item in violations)
    return {
        "career": target,
        "eligible": hard_passed,
        "hard_constraints_passed": hard_passed,
        "supported_by_dataset": True,
        "violations": violations,
        "satisfied_requirements": satisfied,
        "missing_requirements": missing,
        "evidence": evidence,
        "notes": [
            "Interest alignment considers your selected interests and career choices.",
            "Other checks are guidance, not guaranteed entry requirements.",
        ],
    }
