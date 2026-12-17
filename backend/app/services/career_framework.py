from __future__ import annotations

import json
import re
from functools import lru_cache
from pathlib import Path
from typing import Any

from app.config import BACKEND_DIR

FRAMEWORK_PATH = BACKEND_DIR / "data" / "career_frameworks.json"

DOMAIN_RULES = [
    ("aerospace", ["astronaut", "aerospace", "aeronaut", "avionics", "space", "pilot", "aircraft", "flight"]),
    ("healthcare", ["doctor", "physician", "nurse", "medical", "health", "clinical", "pharma", "dent", "physio", "psycholog", "therap"]),
    ("data_ai", ["data scientist", "data analyst", "machine learning", "ai", "artificial intelligence", "deep learning", "ml engineer"]),
    ("cybersecurity", ["cyber", "security", "ethical hacker", "soc", "forensic"]),
    ("software", ["software", "developer", "programmer", "frontend", "backend", "full stack", "web", "mobile app", "devops", "cloud engineer", "sre"]),
    ("engineering", ["engineer", "robotics", "mechanical", "civil", "electrical", "electronics", "chemical", "mechatronics"]),
    ("business", ["business", "manager", "product manager", "marketing", "sales", "hr", "operations", "consultant", "entrepreneur", "finance analyst"]),
    ("finance", ["accountant", "chartered accountant", "bank", "finance", "auditor", "investment", "tax"]),
    ("education", ["teacher", "professor", "lecturer", "educator", "counsellor", "trainer", "instructional"]),
    ("law", ["lawyer", "legal", "advocate", "judge", "compliance"]),
    ("research", ["research", "scientist", "biotechnolog", "chemist", "physicist", "environmental scientist"]),
    ("design_media", ["designer", "architect", "artist", "writer", "journalist", "animator", "video editor", "content"]),
    ("government", ["civil services", "government", "public service", "police", "defence", "army", "navy", "ias", "ips"]),
]

def _norm(value: object) -> str:
    return " ".join(str(value or "").strip().lower().split())

def _tokens(value: object) -> set[str]:
    return set(re.findall(r"[a-z0-9+#]+", _norm(value)))

@lru_cache(maxsize=1)
def load_frameworks() -> dict[str, Any]:
    if not FRAMEWORK_PATH.is_file():
        return {"domains": {}, "default": {}}
    try:
        return json.loads(FRAMEWORK_PATH.read_text(encoding="utf-8-sig"))
    except Exception:
        return {"domains": {}, "default": {}}


def detect_domain(career: str) -> str:
    text = _norm(career)
    for domain, keywords in DOMAIN_RULES:
        if any(k in text for k in keywords):
            return domain
    return "default"


def _profile_strengths(profile: Any) -> list[str]:
    fields = [
        "technical_skills", "soft_skills", "professional_skills", "certifications",
        "skills_gained", "areas_of_expertise", "projects", "internships", "training_completed",
    ]
    out = []
    for field in fields:
        for item in getattr(profile, field, []) or []:
            v = str(item).strip()
            if v and v not in out:
                out.append(v)
    for field in ("highest_qualification", "academic_stream", "specialization", "job_title", "job_role", "current_industry"):
        v = getattr(profile, field, None)
        if isinstance(v, str) and v.strip() and v.strip() not in out:
            out.append(v.strip())
    return out[:10]


def build_framework(profile: Any, career: str) -> dict[str, Any]:
    data = load_frameworks()
    domain = detect_domain(career)
    domain_data = (data.get("domains") or {}).get(domain) or (data.get("default") or {})
    base = data.get("default") or {}
    # merge shallowly
    merged = {**base, **domain_data}
    strengths = _profile_strengths(profile)
    user_type = str(getattr(profile, "user_type", "Student") or "Student")

    required_skills = list(dict.fromkeys([*(merged.get("core_skills") or []), *(merged.get("tools_or_knowledge") or [])]))[:12]
    if not required_skills:
        required_skills = list(dict.fromkeys([*(merged.get("required_skills") or []), *(base.get("core_skills") or []), *(base.get("tools_or_knowledge") or [])]))[:12]
    student_actions = list(merged.get("student_actions") or base.get("student_actions") or [])[:8]
    employee_actions = list(merged.get("employee_actions") or base.get("employee_actions") or [])[:8]
    projects = list(merged.get("projects") or base.get("projects") or [])[:6]
    interview_prep = list(merged.get("interview_prep") or base.get("interview_prep") or [])[:6]
    certs = list(merged.get("certifications") or base.get("certifications") or [])[:6]
    milestones = list(merged.get("milestones") or base.get("milestones") or [])[:6]
    eligibility_notes = list(merged.get("eligibility_notes") or [])[:6]
    overview = str(merged.get("overview") or f"{career} requires role-specific education, skills, and practical evidence.").replace("{career}", career)

    # personalize
    if user_type == "Student":
        priority_actions = student_actions
    else:
        priority_actions = employee_actions

    # career-specific special notes
    lower = _norm(career)
    if "astronaut" in lower:
        eligibility_notes = list(dict.fromkeys([
            "Astronaut selection is highly competitive and depends on the official eligibility criteria of the relevant space agency/program (for example NASA, ESA, ISRO, or commercial programs).",
            "There is no single guaranteed job transition into astronaut roles; candidates usually come from strong STEM, aviation, medical, military, or research backgrounds and must meet agency-specific medical/fitness/citizenship requirements.",
            *eligibility_notes,
        ]))
        milestones = [
            "Build a strong STEM foundation (engineering/science/medicine/aviation as relevant).",
            "Gain advanced education or exceptional operational experience in a relevant field.",
            "Develop physical fitness, teamwork, communication, and high-responsibility operational experience.",
            "Pursue mission-relevant research, aviation, technical leadership, or field experience.",
            "Meet agency/program-specific astronaut candidate eligibility and apply only through official announcements.",
        ]
    if any(x in lower for x in ["doctor", "physician", "nurse", "pharmacist", "lawyer", "chartered accountant", "pilot"]):
        eligibility_notes = list(dict.fromkeys([
            f"{career} may require formal education, licensing/registration, supervised training, or examinations. Verify the exact requirements with the official regulator or institution in your country/region.",
            *eligibility_notes,
        ]))

    return {
        "career": career,
        "domain": domain,
        "overview": overview,
        "required_skills": required_skills,
        "milestones": milestones,
        "student_actions": student_actions,
        "employee_actions": employee_actions,
        "priority_actions": priority_actions,
        "projects": projects,
        "certifications": certs,
        "interview_prep": interview_prep,
        "eligibility_notes": eligibility_notes,
        "profile_strengths": strengths,
        "source_note": "General career-preparation guidance (not a dataset-verified pathway). Verify official eligibility, licensing, and vacancy requirements before applying.",
    }
