from collections import Counter
from dataclasses import dataclass
from functools import lru_cache
from typing import Any

from app.config import CAREER_SIMILARITY_WEIGHTS, CATALOG_LIMITS, DATASET_TARGET_COLUMN
from app.errors import CareerNotFoundError
from app.services.dataset import load_dataset


@dataclass(frozen=True)
class CareerProfile:
    name: str
    sample_count: int
    interests: dict[str, int]
    work_styles: dict[str, int]
    work_types: dict[str, int]
    qualifications: dict[str, int]
    streams: dict[str, int]
    locations: dict[str, int]
    technical_skills: dict[str, int]
    soft_skills: dict[str, int]
    certifications: dict[str, int]
    skills_gained: dict[str, int]
    experiences: dict[str, int]
    age_min: int
    age_max: int
    grade_min: float
    grade_max: float

    def as_dict(self) -> dict[str, Any]:
        return {
            "name": self.name,
            "sample_count": self.sample_count,
            "interests": dict(self.interests),
            "work_styles": dict(self.work_styles),
            "work_types": dict(self.work_types),
            "qualifications": dict(self.qualifications),
            "streams": dict(self.streams),
            "locations": dict(self.locations),
            "technical_skills": dict(self.technical_skills),
            "soft_skills": dict(self.soft_skills),
            "certifications": dict(self.certifications),
            "skills_gained": dict(self.skills_gained),
            "experiences": dict(self.experiences),
            "age_min": self.age_min,
            "age_max": self.age_max,
            "grade_min": self.grade_min,
            "grade_max": self.grade_max,
        }


def split_items(value: object) -> list[str]:
    if value is None:
        return []
    text = str(value).strip()
    if not text:
        return []
    return list(dict.fromkeys(item.strip() for item in text.split(",") if item.strip()))


def _ordered_counts(counts: Counter[str]) -> dict[str, int]:
    return {
        key: int(value)
        for key, value in sorted(counts.items(), key=lambda pair: (-pair[1], pair[0]))
    }


def _value_counts(frame: Any, column: str) -> dict[str, int]:
    values = frame[column].dropna().astype(str)
    return _ordered_counts(Counter(values.tolist()))


def _item_counts(frame: Any, column: str) -> dict[str, int]:
    counts: Counter[str] = Counter()
    for value in frame[column].dropna().tolist():
        counts.update(split_items(value))
    return _ordered_counts(counts)


def _build_career_profile(frame: Any, name: str) -> CareerProfile:
    ages = frame["Age"].dropna().astype(int)
    grades = frame["Grade_CGPA_Percentage"].dropna().astype(float)
    return CareerProfile(
        name=name,
        sample_count=int(len(frame)),
        interests=_value_counts(frame, "Fields_of_Interest"),
        work_styles=_value_counts(frame, "Preferred_Work_Style"),
        work_types=_value_counts(frame, "Work_Type_Interest"),
        qualifications=_value_counts(frame, "Highest_qualification"),
        streams=_value_counts(frame, "Stream"),
        locations=_value_counts(frame, "Location"),
        technical_skills=_item_counts(frame, "Technical_Skills"),
        soft_skills=_item_counts(frame, "Soft_Skills"),
        certifications=_item_counts(frame, "Certifications"),
        skills_gained=_item_counts(frame, "Skills_Gained"),
        experiences=_item_counts(frame, "Past_Jobs_Internships"),
        age_min=int(ages.min()) if len(ages) else 0,
        age_max=int(ages.max()) if len(ages) else 0,
        grade_min=float(grades.min()) if len(grades) else 0.0,
        grade_max=float(grades.max()) if len(grades) else 0.0,
    )


@lru_cache(maxsize=1)
def load_catalog() -> dict[str, CareerProfile]:
    frame = load_dataset()
    catalog: dict[str, CareerProfile] = {}
    for name, group in frame.groupby(DATASET_TARGET_COLUMN, sort=True):
        catalog[str(name)] = _build_career_profile(group, str(name))
    return catalog


def career_names() -> list[str]:
    return sorted(load_catalog())


def is_known_career(name: str) -> bool:
    return str(name).strip() in load_catalog()


def get_career(name: str) -> CareerProfile:
    try:
        return load_catalog()[str(name).strip()]
    except KeyError as exc:
        raise CareerNotFoundError(f"Career not found: {name}") from exc


def dominant_value(counts: dict[str, int]) -> str | None:
    return next(iter(counts), None)


def dominant_interest(name: str) -> str | None:
    return dominant_value(get_career(name).interests)


def career_details(name: str) -> dict[str, Any]:
    details = get_career(name).as_dict()
    details["dominant_interest"] = dominant_value(details["interests"])
    return details


def _share(count: int, total: int) -> float:
    return round(count / total, 4) if total else 0.0


def career_requirements(name: str) -> list[dict[str, Any]]:
    career = get_career(name)
    groups = (
        ("technical", career.technical_skills, CATALOG_LIMITS["technical"]),
        ("soft", career.soft_skills, CATALOG_LIMITS["soft"]),
        ("certification", career.certifications, CATALOG_LIMITS["certification"]),
    )
    requirements: list[dict[str, Any]] = []
    for category, counts, limit in groups:
        for skill, count in list(counts.items())[:limit]:
            requirements.append(
                {
                    "skill": skill,
                    "category": category,
                    "count": count,
                    "share": _share(count, career.sample_count),
                }
            )
    return sorted(requirements, key=lambda item: (-item["share"], item["skill"]))


def _jaccard_distance(first: set[str], second: set[str]) -> float:
    union = first | second
    if not union:
        return 0.0
    return 1.0 - len(first & second) / len(union)


def career_distance(first: str, second: str) -> float:
    first_profile = get_career(first)
    second_profile = get_career(second)
    weights = CAREER_SIMILARITY_WEIGHTS
    distance = (
        weights["technical"]
        * _jaccard_distance(set(first_profile.technical_skills), set(second_profile.technical_skills))
        + weights["soft"]
        * _jaccard_distance(set(first_profile.soft_skills), set(second_profile.soft_skills))
        + weights["certification"]
        * _jaccard_distance(set(first_profile.certifications), set(second_profile.certifications))
    )
    if dominant_value(first_profile.interests) != dominant_value(second_profile.interests):
        distance += weights["interest"]
    return round(float(distance), 6)


def career_graph() -> dict[str, list[str]]:
    names = career_names()
    return {name: [other for other in names if other != name] for name in names}
