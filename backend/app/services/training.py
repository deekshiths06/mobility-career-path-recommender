import json
from pathlib import Path
from typing import Any

from app.config import TRAINING_COSTS_PATH
from app.services.courses import budget_limit


def _number(value: object) -> float | None:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return None
    return float(value)


def load_training_costs() -> dict[str, Any]:
    if not TRAINING_COSTS_PATH.is_file():
        return {
            "currency": None,
            "skills": {},
            "notes": [f"Cost catalog not found: {TRAINING_COSTS_PATH.name}."],
        }

    try:
        data = json.loads(TRAINING_COSTS_PATH.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        return {
            "currency": None,
            "skills": {},
            "notes": [f"Cost catalog could not be read: {type(exc).__name__}."],
        }

    if not isinstance(data, dict):
        return {
            "currency": None,
            "skills": {},
            "notes": ["Cost catalog must contain a JSON object."],
        }

    currency = data.get("currency")
    skills = data.get("skills")
    notes = data.get("notes")
    return {
        "currency": currency if isinstance(currency, str) and currency else None,
        "skills": skills if isinstance(skills, dict) else {},
        "notes": [str(item) for item in notes] if isinstance(notes, list) else [],
    }


def _cost_entry(value: object, default_currency: str | None) -> dict[str, Any] | None:
    amount = _number(value)
    if amount is not None:
        return {"amount": amount, "currency": default_currency, "source": None}
    if not isinstance(value, dict):
        return None

    amount = _number(value.get("amount"))
    if amount is None:
        return None
    currency = value.get("currency")
    source = value.get("source")
    return {
        "amount": amount,
        "currency": currency if isinstance(currency, str) and currency else default_currency,
        "source": str(source) if source else None,
    }


def estimate_budget(missing_skills: list[dict[str, Any]]) -> dict[str, Any]:
    catalog = load_training_costs()
    skills = catalog["skills"]
    default_currency = catalog["currency"]
    costed: list[dict[str, Any]] = []
    unpriced: list[str] = []
    currencies: set[str] = set()
    sources: set[str] = set()

    for item in missing_skills:
        skill = str(item.get("skill", ""))
        entry = _cost_entry(skills.get(skill), default_currency)
        if entry is None:
            unpriced.append(skill)
            continue
        costed.append({"skill": skill, **entry})
        if entry["currency"]:
            currencies.add(str(entry["currency"]))
        if entry["source"]:
            sources.add(str(entry["source"]))

    total = sum(item["amount"] for item in costed) if costed else (0.0 if not missing_skills else None)
    currency = next(iter(currencies)) if len(currencies) == 1 else (default_currency if not currencies else None)
    notes = list(catalog["notes"])
    if unpriced:
        notes.append("Unpriced skills are reported with null estimates; no costs were invented.")

    return {
        "total_amount": round(total, 2) if total is not None else None,
        "currency": currency,
        "complete": not unpriced,
        "costed_skills": costed,
        "unpriced_skills": unpriced,
        "sources": sorted(sources),
        "notes": notes,
    }


def build_training_plan(gap: dict[str, Any], profile: Any = None) -> dict[str, Any]:
    missing_skills = gap["missing_skills"]
    budget = estimate_budget(missing_skills)
    cost_by_skill = {item["skill"]: item for item in budget["costed_skills"]}
    requested = budget_limit(profile) if profile is not None else None
    plan: list[dict[str, Any]] = []

    for item in missing_skills:
        cost = cost_by_skill.get(item["skill"])
        within_budget = None
        if requested is not None and cost and cost["currency"] == requested["currency"]:
            within_budget = cost["amount"] <= requested["max_course_fee"]
        plan.append(
            {
                "skill": item["skill"],
                "category": item["category"],
                "training_focus": item["skill"],
                "priority_share": item["share"],
                "observed_count": item["count"],
                "cost_amount": cost["amount"] if cost else None,
                "cost_currency": cost["currency"] if cost else None,
                "cost_source": cost["source"] if cost else None,
                "within_profile_budget": within_budget,
            }
        )

    notes = [
        "Training focuses are the missing skills observed for the target career in the dataset.",
        "Unpriced skill costs remain null; verified courses are recommended by the learning service.",
    ]
    if requested and requested["notes"]:
        notes.extend(requested["notes"])
    return {
        "career": gap["career"],
        "plan": plan,
        "budget": budget,
        "profile_budget": requested or {},
        "notes": notes,
    }
