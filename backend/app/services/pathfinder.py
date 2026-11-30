import heapq
from itertools import count
from typing import Any

from app.config import CAREER_SIMILARITY_WEIGHTS, PATH_GAP_WEIGHT, PATH_MAX_EXPANSIONS
from app.errors import RecommendationInfeasibleError
from app.schemas import ProfileRequest
from app.services.catalog import (
    career_distance,
    career_graph,
    career_names,
    dominant_interest,
    get_career,
)
from app.services.skills import analyze_skill_gap


def _text(value: Any) -> str | None:
    text = str(value).strip() if value is not None else ""
    return text or None


def _values(value: Any) -> list[Any]:
    if value is None:
        return []
    if isinstance(value, (list, tuple, set)):
        return list(value)
    return [value]


def _unique_text(value: Any, limit: int | None = None) -> list[str]:
    result: list[str] = []
    seen: set[str] = set()
    for item in _values(value):
        text = _text(item)
        if not text:
            continue
        key = text.casefold()
        if key in seen:
            continue
        seen.add(key)
        result.append(text)
        if limit is not None and len(result) >= limit:
            break
    return result


def _profile_distance(profile: ProfileRequest, career: str) -> float:
    target = get_career(career)
    comparisons = (
        (set(profile.technical_skills), set(target.technical_skills), "technical"),
        (set(profile.soft_skills), set(target.soft_skills), "soft"),
        (set(profile.certifications), set(target.certifications), "certification"),
    )
    distance = 0.0
    for user_skills, career_skills, category in comparisons:
        union = user_skills | career_skills
        overlap = len(user_skills & career_skills) / len(union) if union else 1.0
        distance += CAREER_SIMILARITY_WEIGHTS[category] * (1.0 - overlap)
    if dominant_interest(career) != profile.fields_of_interest:
        distance += CAREER_SIMILARITY_WEIGHTS["interest"]
    return round(float(distance), 6)


def _starting_position(profile: ProfileRequest) -> dict[str, Any]:
    if profile.user_type == "Employee":
        role = _text(profile.job_title) or _text(profile.job_role)
        details = [
            _text(profile.current_industry),
            _text(profile.organization),
            f"{profile.years_experience:g} years experience" if profile.years_experience is not None else None,
        ]
        return {
            "label": role or _text(profile.employment_status) or "Working professional",
            "type": "current_role" if role else "employment",
            "detail": " · ".join(item for item in details if item) or None,
        }

    qualification = (
        _text(profile.other_qualification)
        if profile.highest_qualification == "Other qualification"
        else _text(profile.highest_qualification)
    )
    education = _text(profile.education_level) or _text(profile.current_academic_level)
    label = qualification or education or "Student"
    label = {"12th": "Class 12", "10th": "Class 10"}.get(label, label)
    if profile.current_academic_level == "Student" and "student" not in label.casefold():
        label = f"{label} student"
    details = [
        (
            _text(profile.academic_stream) or _text(profile.stream)
            if (profile.academic_stream or profile.stream != "Other")
            else None
        ),
        _text(profile.current_year),
        _text(profile.institution),
    ]
    return {
        "label": label,
        "type": "education",
        "detail": " · ".join(item for item in details if item) or None,
    }


def _profile_skill_rows(profile: ProfileRequest, gap: dict[str, Any], limit: int = 5) -> list[dict[str, Any]]:
    matched = {str(item.get("skill", "")).strip() for item in gap.get("matched_skills", [])}
    rows: list[dict[str, Any]] = []
    seen: set[str] = set()
    fields = (
        "technical_skills",
        "soft_skills",
        "certifications",
        "professional_skills",
        "custom_skills",
        "skills_gained",
        "management_skills",
        "areas_of_expertise",
    )
    items = [*_unique_text(sorted(matched)), *(item for field in fields for item in _unique_text(getattr(profile, field, [])))]
    for label in items:
        key = label.casefold()
        if key in seen:
            continue
        seen.add(key)
        basis = "Matched with dataset pattern" if label in matched else "Profile you entered"
        rows.append(
            {
                "label": label,
                "status": "Reported in profile",
                "basis": basis,
            }
        )
        if len(rows) >= limit:
            break
    return rows


def _dataset_skill_rows(gap: dict[str, Any], limit: int = 6) -> list[dict[str, Any]]:
    career = get_career(str(gap.get("career", "")))
    rows: list[dict[str, Any]] = []
    ordered = [*_values(gap.get("matched_skills", [])), *_values(gap.get("missing_skills", []))]
    seen: set[str] = set()
    for item in ordered:
        row = item if isinstance(item, dict) else {}
        label = _text(row.get("skill"))
        if not label:
            continue
        key = label.casefold()
        if key in seen:
            continue
        seen.add(key)
        count = row.get("count")
        count_text = f"{count} of {career.sample_count}" if isinstance(count, int) else "available dataset records"
        rows.append(
            {
                "label": label,
                "status": "Reported in profile" if row.get("user_has_skill") else "Not reported in profile",
                "basis": f"Observed in {count_text} dataset records",
            }
        )
        if len(rows) >= limit:
            break
    return rows


def _learning_rows(learning: dict[str, Any], limit: int = 5) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for raw_course in _values(learning.get("courses"))[:3]:
        course = raw_course if isinstance(raw_course, dict) else {}
        title = _text(course.get("title"))
        if not title:
            continue
        detail = _text(course.get("provider")) or _text(course.get("reason")) or "Verified learning option"
        rows.append(
            {
                "label": title,
                "status": "Verified option",
                "basis": "Verified course source",
                "detail": detail,
                "url": _text(course.get("source_url")),
            }
        )
    for raw_certification in _values(learning.get("certifications"))[:2]:
        certification = raw_certification if isinstance(raw_certification, dict) else {}
        label = _text(certification.get("certification"))
        if not label:
            continue
        rows.append(
            {
                "label": label,
                "status": "Dataset pattern",
                "basis": "Dataset certification pattern",
                "detail": _text(certification.get("reason")) or "Certification area to explore",
                "url": None,
            }
        )
        if len(rows) >= limit:
            break
    return rows[:limit]


def _practical_rows(profile: ProfileRequest, limit: int = 5) -> list[dict[str, Any]]:
    field_labels = (
        ("projects", "Project"),
        ("internships", "Internship"),
        ("research_work", "Research"),
        ("past_jobs_internships", "Experience"),
        ("projects_handled", "Project"),
        ("training_completed", "Training"),
    )
    rows: list[dict[str, Any]] = []
    for field, label in field_labels:
        for item in _unique_text(getattr(profile, field, [])):
            rows.append(
                {
                    "label": f"{label}: {item}",
                    "status": "Reported in profile",
                    "basis": "Profile you entered",
                }
            )
            if len(rows) >= limit:
                return rows
    return [
        {
            "label": "No project or work evidence recorded",
            "status": "Not reported",
            "basis": "Add evidence only after completing it",
        }
    ]


def _readiness(gap: dict[str, Any]) -> str:
    matched = len(_values(gap.get("matched_skills", [])))
    total = len(_values(gap.get("requirements", [])))
    coverage = gap.get("coverage")
    if matched and isinstance(coverage, (int, float)):
        return (
            f"You already mention {matched} of {total} abilities observed for this career "
            f"({coverage:.0%} profile coverage)."
        )
    return "No abilities observed for this career were found in your profile."


def _shared_category_count(first: str, second: str) -> int:
    first_profile = get_career(first)
    second_profile = get_career(second)
    return len(
        (set(first_profile.technical_skills) & set(second_profile.technical_skills))
        | (set(first_profile.soft_skills) & set(second_profile.soft_skills))
        | (set(first_profile.certifications) & set(second_profile.certifications))
    )


def _stage(
    number: int,
    identifier: str,
    kind: str,
    eyebrow: str,
    title: str,
    achieve: str,
    skills: list[dict[str, Any]],
    learning: list[dict[str, Any]],
    practical: list[dict[str, Any]],
    why: str,
    readiness: str | None,
) -> dict[str, Any]:
    return {
        "number": number,
        "id": identifier,
        "kind": kind,
        "eyebrow": eyebrow,
        "title": title,
        "achieve": achieve,
        "skills": skills,
        "learning": learning,
        "practical": practical,
        "why": why,
        "readiness": readiness,
    }


def _build_stages(
    profile: ProfileRequest,
    route: dict[str, Any],
    gaps: dict[str, dict[str, Any]],
    learning: dict[str, Any],
) -> list[dict[str, Any]]:
    goal = route["target_career"]
    path = _values(route.get("path"))
    start_career = route.get("start_career") or (path[0] if path else goal)
    target_gap = gaps[goal]
    starting_position = route.get("starting_position", {})
    start_label = _text(starting_position.get("label")) or "Your starting point"
    start_eyebrow = "Current stage" if starting_position.get("type") == "education" else "Current role"
    practical = _practical_rows(profile)
    learning_rows = _learning_rows(learning)

    stages = [
        _stage(
            1,
            "current-position",
            "current",
            start_eyebrow,
            start_label,
            "Start the route from the education or role you entered.",
            _profile_skill_rows(profile, target_gap),
            [],
            practical,
            "This is the starting point from your profile; no role or qualification was added automatically.",
            "Starting point confirmed from your profile",
        ),
        _stage(
            2,
            "skill-gap",
            "skill_gap",
            "Skill gap",
            "Close the gaps that matter",
            f"Show the abilities most often recorded for {goal}.",
            _dataset_skill_rows(target_gap, 7),
            [],
            [],
            "These abilities come from dataset records for this career; they are patterns, not verified entry requirements.",
            _readiness(target_gap),
        ),
        _stage(
            3,
            "learning",
            "learning",
            "Learning and certifications",
            "Build through focused learning",
            f"Use verified learning options and certification areas linked to {goal}.",
            [
                {"label": item["label"], "status": "Focus area", "basis": "Target skill gap"}
                for item in _dataset_skill_rows(target_gap, 4)
            ],
            learning_rows,
            [],
            "Courses appear only with a verified source. Certification areas are dataset patterns, not course titles.",
            None,
        ),
        _stage(
            4,
            "practical-evidence",
            "practical",
            "Practical experience",
            "Show what you have practised",
            "Add projects, internships, or work evidence that demonstrates the skills you build.",
            _profile_skill_rows(profile, target_gap, 4),
            [],
            practical,
            "Only experience and projects entered in your profile are shown; none was invented.",
            (
                "Practical evidence reported in your profile"
                if any(item.get("status") == "Reported in profile" for item in practical)
                else "No practical evidence reported"
            ),
        ),
    ]

    for index, role in enumerate(path[1:-1], start=1):
        role_gap = gaps[role]
        next_role = path[path.index(role) + 1]
        shared_current = _shared_category_count(start_career, role)
        shared_next = _shared_category_count(role, next_role)
        stages.append(
            _stage(
                len(stages) + 1,
                f"intermediate-{index}",
                "intermediate",
                "Intermediate career progression",
                role,
                f"Build evidence for {role} before moving toward {next_role}.",
                _dataset_skill_rows(role_gap, 5),
                [],
                _practical_rows(profile, 3),
                (
                    f"{role} is a catalog career on this route. It shares {shared_current} recorded "
                    f"skill or certification categories with {start_career} and {shared_next} with {next_role}."
                ),
                _readiness(role_gap),
            )
        )

    stages.extend(
        [
            _stage(
                len(stages) + 1,
                "target-readiness",
                "readiness",
                "Target readiness",
                f"Check readiness for {goal}",
                f"Check whether your profile now shows the abilities commonly observed for {goal}.",
                _dataset_skill_rows(target_gap, 5),
                _learning_rows(learning, 3),
                _practical_rows(profile, 4),
                "This readiness check uses your profile and dataset patterns; it is not a hiring decision.",
                _readiness(target_gap),
            ),
            _stage(
                len(stages) + 1,
                "target-career",
                "target",
                "Target career",
                goal,
                f"Move toward {goal} after the preparation and evidence stages.",
                [],
                [],
                [],
                "This is the career you selected. No job, admission, promotion, or salary outcome is promised.",
                None,
            ),
        ]
    )
    return stages


def _unavailable_route(profile: ProfileRequest, goal: str, start: str, expanded: int) -> dict[str, Any]:
    gaps = {name: analyze_skill_gap(profile, name) for name in career_names()}
    result = {
        "start_career": start,
        "starting_position": _starting_position(profile),
        "target_career": goal,
        "path": [],
        "intermediate_roles": [],
        "route_type": "unavailable",
        "route_available": False,
        "steps": [],
        "total_cost": 0.0,
        "expanded_nodes": expanded,
        "notes": [
            "A complete route through catalog careers was not found within the search limits.",
            "The preparation stages below use only the profile and target details you entered.",
            "No intermediate careers or requirements were invented.",
        ],
    }
    result["stages"] = _build_stages(profile, result, gaps, {})
    return result


def find_path(profile: ProfileRequest, learning: dict[str, Any] | None = None) -> dict[str, Any]:
    goal = profile.target_career
    get_career(goal)
    names = career_names()
    start = min(names, key=lambda name: _profile_distance(profile, name))
    gaps = {name: analyze_skill_gap(profile, name) for name in names}
    graph = career_graph()
    tie_breaker = count()

    def heuristic(node: str) -> float:
        return career_distance(node, goal)

    frontier: list[tuple[float, int, str]] = [(heuristic(start), next(tie_breaker), start)]
    best_cost = {start: 0.0}
    previous: dict[str, str] = {}
    edge_details: dict[str, dict[str, Any]] = {}
    closed: set[str] = set()
    expanded = 0
    found = start == goal

    try:
        while frontier and expanded < PATH_MAX_EXPANSIONS:
            _, _, node = heapq.heappop(frontier)
            if node in closed:
                continue
            if node == goal:
                found = True
                break
            closed.add(node)
            expanded += 1

            for neighbor in graph[node]:
                similarity_distance = career_distance(node, neighbor)
                interest_match = dominant_interest(neighbor) == profile.fields_of_interest
                edge_cost = similarity_distance + PATH_GAP_WEIGHT * gaps[neighbor]["gap_ratio"]
                if not interest_match:
                    edge_cost += CAREER_SIMILARITY_WEIGHTS["interest"]
                edge_cost = round(float(edge_cost), 6)
                candidate = best_cost[node] + edge_cost

                if candidate < best_cost.get(neighbor, float("inf")) - 1e-9:
                    best_cost[neighbor] = candidate
                    previous[neighbor] = node
                    edge_details[neighbor] = {
                        "cost": edge_cost,
                        "similarity_distance": similarity_distance,
                        "skill_gap_ratio": gaps[neighbor]["gap_ratio"],
                        "interest_match": interest_match,
                    }
                    heapq.heappush(
                        frontier,
                        (candidate + heuristic(neighbor), next(tie_breaker), neighbor),
                    )

        if not found:
            raise RecommendationInfeasibleError(
                "No pathway was found within the search limit",
                f"start={start}, target={goal}, expanded={expanded}",
            )
    except RecommendationInfeasibleError:
        return _unavailable_route(profile, goal, start, expanded)

    path = [goal]
    while path[-1] != start:
        path.append(previous[path[-1]])
    path.reverse()

    steps = []
    for index in range(1, len(path)):
        neighbor = path[index]
        detail = edge_details[neighbor]
        steps.append({"from": path[index - 1], "to": neighbor, **detail})

    route_type = "direct" if len(path) <= 2 else "stepwise"

    result = {
        "start_career": start,
        "starting_position": _starting_position(profile),
        "target_career": goal,
        "path": path,
        "intermediate_roles": path[1:-1],
        "route_type": route_type,
        "route_available": True,
        "steps": steps,
        "total_cost": round(best_cost[goal], 6),
        "expanded_nodes": expanded,
        "notes": [
            "This route is a guide to possible steps, not a promise of a job transition.",
            "Intermediate roles appear only when they are part of a supported route.",
            "Preparation steps reflect the profile and target you entered.",
            "Skill lists reflect recorded career patterns, not verified hiring requirements.",
        ],
    }
    result["stages"] = _build_stages(profile, result, gaps, learning or {})
    return result
