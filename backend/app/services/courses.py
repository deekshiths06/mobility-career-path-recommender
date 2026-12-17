import json
import re
from functools import lru_cache
from typing import Any

from app.config import VERIFIED_COURSES_PATH
from app.services.profile_catalog import resolve_sector_id, sector_for_career


@lru_cache(maxsize=1)
def load_course_catalog() -> dict[str, Any]:
    if not VERIFIED_COURSES_PATH.is_file():
        return {
            "currency": "INR",
            "last_verified": None,
            "sources": {},
            "notes": ["Verified course catalog is unavailable."],
            "courses": [],
            "certifications": [],
        }
    try:
        data = json.loads(VERIFIED_COURSES_PATH.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return {
            "currency": "INR",
            "last_verified": None,
            "sources": {},
            "notes": ["Verified course catalog could not be read."],
            "courses": [],
            "certifications": [],
        }
    if not isinstance(data, dict):
        return {
            "currency": "INR",
            "last_verified": None,
            "sources": {},
            "notes": ["Verified course catalog must contain an object."],
            "courses": [],
            "certifications": [],
        }
    if not isinstance(data.get("courses"), list):
        data["courses"] = []
    if not isinstance(data.get("certifications"), list):
        data["certifications"] = []
    return data


def _normalize(value: object) -> str:
    return " ".join(str(value or "").strip().casefold().split())


def _tokens(value: object) -> set[str]:
    return {
        token
        for token in re.findall(r"[a-z0-9+#.]+", _normalize(value))
        if token not in {"and", "of", "the", "to", "in", "for"}
    }


def _sector_ids(profile: Any) -> set[str]:
    values: list[str] = []
    values.extend(getattr(profile, "sector_interests", []) or [])
    values.extend(getattr(profile, "custom_sectors", []) or [])
    values.append(getattr(profile, "preferred_sector", "") or "")
    values.append(getattr(profile, "current_industry", "") or "")
    values.append(getattr(profile, "target_industry", "") or "")
    values.append(getattr(profile, "fields_of_interest", "") or "")
    values.extend(getattr(profile, "career_interests", []) or [])
    target_sector = sector_for_career(getattr(profile, "target_career", "") or "")
    if target_sector:
        values.append(target_sector)

    result: set[str] = set()
    for value in values:
        resolved = resolve_sector_id(value)
        if resolved:
            result.add(resolved)
    return result


def _duration_months(value: object) -> tuple[int | None, int | None]:
    text = _normalize(value)
    if not text or "self" in text or "flexible" in text:
        return None, None
    nums = [int(n) for n in re.findall(r"\d+", text)]
    if not nums:
        return None, None
    if "year" in text:
        nums = [n * 12 for n in nums]
    elif "week" in text:
        nums = [max(1, round(n / 4.3)) for n in nums]
    elif "day" in text:
        nums = [max(1, round(n / 30)) for n in nums]
    if "less than" in text or "under" in text:
        return 0, nums[0]
    if "more than" in text or "over" in text or "+" in text:
        return nums[0], None
    if len(nums) >= 2:
        return min(nums[0], nums[1]), max(nums[0], nums[1])
    return nums[0], nums[0]


def _duration_match(preferred: object, actual: object) -> bool | None:
    pmin, pmax = _duration_months(preferred)
    amin, amax = _duration_months(actual)
    if pmin is None and pmax is None:
        return None
    if amin is None and amax is None:
        return None
    if pmax is not None and amin is not None and amin > pmax:
        return False
    if amax is not None and pmin is not None and amax < pmin:
        return False
    return True


def budget_limit(profile: Any) -> dict[str, Any]:
    budget = getattr(profile, "learning_budget", None)
    amount = float(getattr(budget, "amount", 0.0) or 0.0)
    period = _normalize(getattr(budget, "period", "one_time"))
    multiplier = 1
    period_notes: list[str] = []
    preferred_duration = str(getattr(budget, "preferred_duration", "") or "").strip()
    if preferred_duration:
        period_notes.append(
            "Preferred learning duration is saved; courses without a verified duration are not excluded."
        )
    if "month" in period:
        multiplier = 12
        period_notes.append("Monthly budgets are compared with course fees over 12 months.")
    elif "year" in period:
        multiplier = 12
        period_notes.append("Yearly budgets are compared with full course fees.")
    elif "flexible" in period or "no fixed" in period:
        amount = 1000000.0
        period_notes.append("Flexible budget allows all verified courses in the catalog.")

    return {
        "amount": round(amount, 2),
        "currency": getattr(budget, "currency", "INR") or "INR",
        "band": getattr(budget, "band", "Free learning only (₹0)"),
        "period": getattr(budget, "period", "one_time"),
        "course_preference": getattr(budget, "course_preference", "both"),
        "mode": getattr(budget, "mode", "online"),
        "preferred_duration": preferred_duration or None,
        "max_course_fee": round(amount * multiplier, 2),
        "notes": period_notes,
    }


def _mode_allowed(course: dict[str, Any], mode: object) -> bool:
    normalized = _normalize(mode)
    if not normalized or normalized in {"both", "any", "online"}:
        return True
    modes = {_normalize(item) for item in course.get("modes", [])}
    if "classroom" in normalized or "hybrid" in normalized:
        return bool(modes & {"classroom", "hybrid", "odl", "distance"})
    return True


def _preference_allowed(course: dict[str, Any], preference: object) -> bool:
    normalized = _normalize(preference)
    is_free = bool(course.get("is_free"))
    if "free" in normalized and "paid" not in normalized and "both" not in normalized:
        return is_free
    if "paid" in normalized and "free" not in normalized and "both" not in normalized:
        return not is_free
    return True


def _course_sector_ids(course: dict[str, Any]) -> set[str]:
    result: set[str] = set()
    for item in course.get("sectors", []) or []:
        resolved = resolve_sector_id(item)
        if resolved:
            result.add(resolved)
    return result


def _missing_score(course: dict[str, Any], missing: list[dict[str, Any]]) -> tuple[float, list[dict[str, Any]]]:
    course_skills = course.get("skills", []) or []
    matched: list[dict[str, Any]] = []
    score = 0.0
    for item in missing:
        skill = item.get("skill", "")
        skill_norm = _normalize(skill)
        skill_tokens = _tokens(skill)
        for course_skill in course_skills:
            course_norm = _normalize(course_skill)
            if not course_norm:
                continue
            exact = course_norm == skill_norm
            token_overlap = bool(skill_tokens & _tokens(course_skill))
            if exact:
                score += 4.0
                matched.append({"skill": skill, "match": "exact", **item})
                break
            if token_overlap:
                score += 1.5
                matched.append({"skill": skill, "match": "related", **item})
                break
    return score, matched


def recommend_verified_courses(
    profile: Any,
    gap: dict[str, Any],
    career: str | None = None,
    limit: int = 5,
) -> dict[str, Any]:
    catalog = load_course_catalog()
    budget = budget_limit(profile)
    target = career or getattr(profile, "target_career", None)
    user_sectors = _sector_ids(profile)
    missing = gap.get("missing_skills", []) or []
    target_careers = {_normalize(target)} if target else set()
    target_careers.update(_normalize(item) for item in (getattr(profile, "career_interests", []) or []))
    all_courses = [item for item in catalog.get("courses", []) if isinstance(item, dict)]

    affordable: list[dict[str, Any]] = []
    unaffordable: list[dict[str, Any]] = []
    for course in all_courses:
        fee = course.get("fee_amount")
        fee = float(fee) if isinstance(fee, (int, float)) else None
        verified = bool(course.get("fee_verified")) and fee is not None
        within_budget = verified and fee <= budget["max_course_fee"]
        allowed = (
            within_budget
            and _preference_allowed(course, budget["course_preference"])
            and _mode_allowed(course, budget["mode"])
        )
        if allowed:
            affordable.append(course)
        elif not within_budget:
            unaffordable.append(course)

    def score_course(course: dict[str, Any]) -> tuple[float, list[dict[str, Any]]]:
        skill_score, matched = _missing_score(course, missing)
        score = skill_score
        course_sectors = _course_sector_ids(course)
        if "all" in {_normalize(item) for item in course.get("sectors", []) or []}:
            score += 0.5
        score += 2.0 * len(user_sectors & course_sectors)
        course_careers = {_normalize(item) for item in course.get("target_careers", [])}
        if target_careers & course_careers:
            score += 3.0
        if course.get("is_free"):
            score += 0.25
        return score, matched

    scored: list[tuple[float, dict[str, Any], list[dict[str, Any]], str]] = []
    for course in affordable:
        score, matched = score_course(course)
        scored.append((score, course, matched, "within_budget"))

    preference = _normalize(budget["course_preference"])
    paid_only = "paid" in preference and "free" not in preference and "both" not in preference
    used_free_alternatives = False
    if not scored and not paid_only:
        free_candidates = [
            course
            for course in all_courses
            if course.get("is_free")
            and course.get("fee_verified")
            and float(course.get("fee_amount") or 0) == 0
            and _mode_allowed(course, budget["mode"])
        ]
        for course in free_candidates:
            score, matched = score_course(course)
            scored.append((score, course, matched, "free_alternative"))
        used_free_alternatives = bool(scored)

    scored.sort(key=lambda item: (-item[0], float(item[1].get("fee_amount") or 0), str(item[1].get("title"))))
    courses: list[dict[str, Any]] = []
    for score, course, matched, budget_fit in scored[:limit]:
        evidence = [
            {
                "skill": item.get("skill"),
                "category": item.get("category"),
                "observed_count": item.get("count"),
                "observed_share": item.get("share"),
                "match": item.get("match"),
            }
            for item in matched
        ]
        if matched:
            reason = "Covers skills you want to develop: " + ", ".join(
                sorted({str(item.get("skill")) for item in matched})
            ) + "."
        elif user_sectors & _course_sector_ids(course):
            reason = "Matches the sector or industry selected in the profile."
        elif target_careers & {_normalize(item) for item in course.get("target_careers", [])}:
            reason = "Matches the target career or selected career interests."
        else:
            reason = "Verified course available within the stated budget."
        if budget_fit == "free_alternative":
            reason = (
                "Verified free alternative within your budget; it is not claimed to cover every missing skill. "
                + reason
            )
        courses.append(
            {
                "id": course.get("id"),
                "title": course.get("title"),
                "provider": course.get("provider"),
                "price": course.get("price"),
                "fee_amount": course.get("fee_amount"),
                "fee_currency": course.get("fee_currency"),
                "fee_verified": course.get("fee_verified"),
                "is_free": course.get("is_free"),
                "duration": course.get("duration"),
                "duration_verified": course.get("duration_verified"),
                "modes": course.get("modes", []),
                "source_url": course.get("source_url"),
                "source_name": course.get("source_name"),
                "last_verified": course.get("last_verified"),
                "eligibility": course.get("eligibility"),
                "skills": course.get("skills", []),
                "sectors": course.get("sectors", []),
                "target_careers": course.get("target_careers", []),
                "notes": course.get("notes", []),
                "reason": reason,
                "budget_fit": budget_fit,
                "matched_missing_skills": [item.get("skill") for item in matched],
                "evidence": evidence,
                "relevance_score": round(score, 2),
            }
        )

    notes = list(catalog.get("notes", []))
    notes.extend(budget["notes"])
    if used_free_alternatives:
        notes.append(
            "No verified course with a strong profile match fit the stated budget. Verified free alternatives are shown separately; they are not claimed to cover every missing skill."
        )
    elif not courses:
        notes.append("No verified course matched this profile and budget; no unverified course was substituted.")
    return {
        "courses": courses,
        "budget_summary": {
            "requested_budget": budget["amount"],
            "currency": budget["currency"],
            "band": budget["band"],
            "period": budget["period"],
            "course_preference": budget["course_preference"],
            "mode": budget["mode"],
            "preferred_duration": budget["preferred_duration"],
            "max_course_fee": budget["max_course_fee"],
            "verified_course_count": len(all_courses),
            "affordable_count": len(affordable),
            "unaffordable_count": len(unaffordable),
            "selected_count": len(courses),
            "free_alternative_count": sum(1 for course in courses if course["budget_fit"] == "free_alternative"),
            "used_free_alternatives": used_free_alternatives,
            "assumption": "Course fees are compared with the full programme fee shown on the official source.",
        },
        "sources": catalog.get("sources", {}),
        "last_verified": catalog.get("last_verified"),
        "notes": notes,
    }


def _profile_track(profile: Any) -> str:
    user_type = _normalize(getattr(profile, "user_type", ""))
    return "student" if user_type == "student" else "employee"


def _credential_sector_ids(credential: dict[str, Any]) -> set[str]:
    return _course_sector_ids(credential)


def _credential_reason(
    credential: dict[str, Any],
    matched: list[dict[str, Any]],
    user_sectors: set[str],
    target_careers: set[str],
    budget_fit: str,
) -> str:
    if matched:
        reason = "Builds skills you want to develop: " + ", ".join(
            sorted({str(item.get("skill")) for item in matched})
        ) + "."
    elif user_sectors & _credential_sector_ids(credential):
        reason = "Relevant to the sector or industry selected in the profile."
    elif target_careers & {
        _normalize(item) for item in credential.get("target_careers", []) or []
    }:
        reason = "Recognised credential for the target career or selected career interests."
    else:
        reason = "Official credential from a recognised provider."

    if budget_fit == "price_unverified":
        reason += " India pricing is not verified in the catalog; check the official provider page."
    elif budget_fit in {"free", "within_budget"}:
        reason += " The verified fee fits the stated learning budget."
    return reason


def recommend_credentials(
    profile: Any,
    gap: dict[str, Any],
    career: str | None = None,
    limit: int = 6,
) -> dict[str, Any]:
    catalog = load_course_catalog()
    budget = budget_limit(profile)
    target = career or getattr(profile, "target_career", None)
    user_sectors = _sector_ids(profile)
    missing = gap.get("missing_skills", []) or []
    target_careers = {_normalize(target)} if target else set()
    target_careers.update(
        _normalize(item) for item in (getattr(profile, "career_interests", []) or [])
    )
    all_credentials = [
        item for item in catalog.get("certifications", []) if isinstance(item, dict)
    ]

    track = _profile_track(profile)
    preference = _normalize(budget["course_preference"])
    free_only = "free" in preference and "paid" not in preference and "both" not in preference
    paid_only = "paid" in preference and "free" not in preference and "both" not in preference
    budget_is_zero = budget["max_course_fee"] <= 0

    candidates: list[tuple[dict[str, Any], str, bool, float | None]] = []
    for credential in all_credentials:
        tracks = {_normalize(item) for item in credential.get("tracks", []) or []}
        if tracks and track not in tracks and "both" not in tracks:
            continue

        fee_value = credential.get("fee_amount")
        fee = float(fee_value) if isinstance(fee_value, (int, float)) else None
        verified = bool(credential.get("fee_verified")) and fee is not None
        verified_free = verified and fee == 0

        if free_only and not verified_free:
            continue
        if paid_only and verified_free:
            continue
        if budget_is_zero and not verified_free:
            continue
        if verified and fee is not None and fee > budget["max_course_fee"]:
            continue

        if verified:
            budget_fit = "free" if fee == 0 else "within_budget"
        else:
            budget_fit = "price_unverified"
        candidates.append((credential, budget_fit, verified, fee))

    scored: list[tuple[float, dict[str, Any], list[dict[str, Any]], str]] = []
    for credential, budget_fit, verified, fee in candidates:
        skill_score, matched = _missing_score(credential, missing)
        score = skill_score
        if "all" in {_normalize(item) for item in credential.get("sectors", []) or []}:
            score += 0.5
        score += 2.0 * len(user_sectors & _credential_sector_ids(credential))
        credential_careers = {
            _normalize(item) for item in credential.get("target_careers", []) or []
        }
        if target_careers & credential_careers:
            score += 3.0
        if verified and fee == 0:
            score += 0.5
        if track in {_normalize(item) for item in credential.get("tracks", []) or []}:
            score += 0.25
        if not verified:
            score -= 0.5
        scored.append((score, credential, matched, budget_fit))

    scored.sort(
        key=lambda item: (
            -item[0],
            0 if item[3] in {"free", "within_budget"} else 1,
            str(item[1].get("title")),
        )
    )

    credentials: list[dict[str, Any]] = []
    for score, credential, matched, budget_fit in scored[:limit]:
        evidence = [
            {
                "skill": item.get("skill"),
                "category": item.get("category"),
                "observed_count": item.get("count"),
                "observed_share": item.get("share"),
                "match": item.get("match"),
            }
            for item in matched
        ]
        credentials.append(
            {
                "id": credential.get("id"),
                "title": credential.get("title"),
                "provider": credential.get("provider"),
                "credential_type": credential.get("credential_type"),
                "level": credential.get("level"),
                "tracks": credential.get("tracks", []),
                "exam_required": credential.get("exam_required"),
                "prerequisites": credential.get("prerequisites"),
                "duration": credential.get("duration"),
                "duration_verified": credential.get("duration_verified"),
                "modes": credential.get("modes", []),
                "skills": credential.get("skills", []),
                "sectors": credential.get("sectors", []),
                "target_careers": credential.get("target_careers", []),
                "fee_amount": credential.get("fee_amount"),
                "fee_currency": credential.get("fee_currency"),
                "fee_verified": credential.get("fee_verified"),
                "is_free": credential.get("is_free"),
                "price_note": credential.get("price_note"),
                "official_fee_note": credential.get("official_fee_note"),
                "eligibility": credential.get("eligibility"),
                "source_url": credential.get("source_url"),
                "source_name": credential.get("source_name"),
                "last_verified": credential.get("last_verified"),
                "notes": credential.get("notes", []),
                "reason": _credential_reason(
                    credential, matched, user_sectors, target_careers, budget_fit
                ),
                "budget_fit": budget_fit,
                "matched_missing_skills": [item.get("skill") for item in matched],
                "evidence": evidence,
                "relevance_score": round(score, 2),
            }
        )

    summary = {
        "requested_budget": budget["amount"],
        "currency": budget["currency"],
        "band": budget["band"],
        "period": budget["period"],
        "course_preference": budget["course_preference"],
        "mode": budget["mode"],
        "max_course_fee": budget["max_course_fee"],
        "profile_track": track,
        "catalog_count": len(all_credentials),
        "selected_count": len(credentials),
        "free_count": sum(1 for item in credentials if item["budget_fit"] == "free"),
        "within_budget_count": sum(
            1 for item in credentials if item["budget_fit"] == "within_budget"
        ),
        "price_unverified_count": sum(
            1 for item in credentials if item["budget_fit"] == "price_unverified"
        ),
        "assumption": (
            "Only verified fees are compared with the budget; unverified credential fees "
            "are labelled and never assumed to fit."
        ),
    }

    notes: list[str] = []
    if summary["price_unverified_count"]:
        notes.append(
            "Some credentials do not publish a verifiable India fee; their pricing is marked "
            "as unverified and should be checked on the official provider page."
        )
    if not credentials:
        notes.append(
            "No official credential matched this profile, learner type, and budget; none was invented."
        )

    return {
        "credentials": credentials,
        "credential_summary": summary,
        "notes": notes,
    }
