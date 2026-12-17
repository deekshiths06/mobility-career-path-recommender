import re
from typing import Any

from app.schemas import ProfileRequest
from app.services.career_framework import build_framework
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
        fee_text = "free" if course.get("is_free") else f"INR {fee:g}" if isinstance(fee, (int, float)) else "fee not published"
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
            f"(maximum course fee INR {budget.get('max_course_fee', 0):g})."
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


def _tokens(value: object) -> set[str]:
    return {t for t in re.findall(r"[a-z0-9+#.]+", str(value or "").lower()) if len(t) > 2}


def _profile_skill_set(profile: ProfileRequest) -> set[str]:
    values: list[str] = []
    for field in ("technical_skills", "soft_skills", "professional_skills", "certifications", "skills_gained", "skills_to_improve", "areas_of_expertise", "management_skills", "training_completed", "projects", "interests", "career_interests"):
        values.extend(getattr(profile, field, []) or [])
    for field in ("highest_qualification", "academic_stream", "specialization", "job_title", "job_role", "current_industry", "fields_of_interest"):
        v = getattr(profile, field, None)
        if isinstance(v, str) and v.strip():
            values.append(v)
    out: set[str] = set()
    for item in values:
        out |= _tokens(item)
    return out


def _framework_skill_rows(profile: ProfileRequest, framework: dict[str, Any]) -> tuple[list[dict[str, Any]], list[dict[str, Any]], list[dict[str, Any]]]:
    user_tokens = _profile_skill_set(profile)
    profile_text = " ".join(str(getattr(profile, f, "") or "").lower() for f in ("highest_qualification","academic_stream","specialization","job_title","job_role","current_industry","fields_of_interest"))
    reqs = []
    matched = []
    missing = []
    for skill in framework.get("required_skills", []):
        stokens = _tokens(skill)
        # conservative match: only when a meaningful token appears as a user skill/token; avoid broad false positives
        has = bool(stokens & user_tokens)
        if not has:
            # small heuristic for common cases
            low = skill.lower()
            if "communication" in low and {"communication","leadership","teamwork"} & user_tokens: has=True
            if "python" in low and "python" in user_tokens: has=True
            if "sql" in low and "sql" in user_tokens: has=True
        row = {
            "skill": skill,
            "category": "core",
            "count": None,
            "share": None,
            "user_has_skill": has,
            "basis": "General career-preparation guidance (estimated; verify official requirements).",
        }
        reqs.append(row)
        (matched if has else missing).append(row)
    # if everything matched by accident (unlikely), keep at least core items as focus areas
    if not missing and reqs:
        missing = reqs[:3]
        matched = [r for r in reqs if r not in missing]
        for r in missing: r["user_has_skill"] = False
    return reqs, matched, missing


def _framework_learning(profile: ProfileRequest, framework: dict[str, Any], career: str) -> dict[str, Any]:
    # Reuse verified course recommender by scoring against framework skills as missing skills.
    pseudo_gap = {"career": career, "missing_skills": [{"skill": s, "category": "core", "count": 0, "share": 0} for s in framework.get("required_skills", [])[:10]]}
    try:
        from app.services.courses import recommend_credentials, recommend_verified_courses
        verified = recommend_verified_courses(profile, pseudo_gap, career)
        creds = recommend_credentials(profile, pseudo_gap, career)
    except Exception:
        verified = {"courses": [], "budget_summary": {"band": getattr(profile.learning_budget, "band", None), "max_course_fee": None, "notes": []}, "sources": {}, "last_verified": None, "notes": []}
        creds = {"credentials": [], "credential_summary": {}, "notes": []}

    courses = list(verified.get("courses", []))
    # add safe general platform suggestions (no fake links beyond official provider homepages already known)
    platform_links = {
        "Microsoft Learn": "https://learn.microsoft.com/training/",
        "AWS Skill Builder": "https://skillbuilder.aws/",
        "Google Cloud Skills Boost": "https://www.cloudskillsboost.google/",
        "Cisco Networking Academy": "https://www.netacad.com/",
        "IBM SkillsBuild": "https://skillsbuild.org/",
        "Coursera": "https://www.coursera.org/",
        "edX": "https://www.edx.org/",
        "freeCodeCamp": "https://www.freecodecamp.org/learn/",
        "HackerRank": "https://www.hackerrank.com/",
        "LeetCode": "https://leetcode.com/",
        "GitHub Skills": "https://skills.github.com/",
        "Google Skillshop": "https://skillshop.withgoogle.com/",
    }
    existing = {str(c.get("title", "")).strip().lower() for c in courses}
    for name in (framework.get("certifications") or [])[:4]:
        title = f"Explore: {name}"
        key = title.lower()
        if key in existing:
            continue
        provider = "Official provider"
        url = None
        for p, link in platform_links.items():
            if p.lower().split()[0] in name.lower() or p.lower() in name.lower():
                provider = p
                url = link
                break
        if not url:
            # pick a relevant default platform by domain
            domain = framework.get("domain")
            defaults = {
                "software": "Microsoft Learn", "data_ai": "Microsoft Learn", "cybersecurity": "Cisco Networking Academy",
                "engineering": "Coursera", "aerospace": "Coursera", "healthcare": "Coursera", "finance": "Coursera",
                "business": "Coursera", "education": "Coursera", "law": "Coursera", "research": "edX", "design_media": "Coursera", "government": "Coursera",
            }
            provider = defaults.get(domain, "Coursera")
            url = platform_links[provider]
        courses.append({
            "title": title,
            "provider": provider,
            "is_free": None,
            "fee_amount": None,
            "fee_currency": "INR",
            "fee_verified": False,
            "duration": None,
            "duration_verified": False,
            "modes": ["online"],
            "source_url": url,
            "source_name": provider,
            "last_verified": None,
            "skills": framework.get("required_skills", [])[:4],
            "reason": f"General learning/certification direction for {career}. Verify the exact course/certification name, price, and eligibility on the official provider page.",
            "budget_fit": "check_official_source",
            "matched_missing_skills": framework.get("required_skills", [])[:3],
            "evidence": [],
            "relevance_score": 0,
        })

    notes = [
        "This career is not fully dataset-backed. Course suggestions include verified catalog matches where available and general official-platform learning directions.",
        "No fake course prices, fake durations, or fake certification claims were added. Verify details on official provider pages.",
    ]
    notes.extend(verified.get("notes", []))
    notes.extend(creds.get("notes", []))
    return {
        "career": career,
        "courses": courses[:8],
        "certifications": [],
        "credentials": creds.get("credentials", []),
        "credential_summary": creds.get("credential_summary", {}),
        "budget_summary": verified.get("budget_summary", {}),
        "sources": verified.get("sources", {}),
        "last_verified": verified.get("last_verified"),
        "notes": notes,
        "supported_by_dataset": False,
        "guidance_mode": "general_framework",
    }


def _stage(number: int, kind: str, eyebrow: str, title: str, achieve: str, skills: list[str], actions: list[str], why: str) -> dict[str, Any]:
    return {
        "number": number,
        "id": kind,
        "kind": kind,
        "eyebrow": eyebrow,
        "title": title,
        "achieve": achieve,
        "skills": [{"label": s, "status": "Estimated focus area", "basis": "General career guidance"} for s in skills[:5]],
        "learning": [{"label": a, "status": "Suggested action", "basis": "General career guidance"} for a in actions[:4]],
        "practical": [],
        "why": why,
        "readiness": "Estimated preparation guidance",
    }


def _framework_pathway(profile: ProfileRequest, career: str, framework: dict[str, Any], missing: list[dict[str, Any]]) -> dict[str, Any]:
    start = "Student" if profile.user_type == "Student" else (profile.job_title or profile.job_role or "Working professional")
    milestones = framework.get("milestones") or []
    stages = [
        _stage(1, "current", "Current stage", start, "Start from your current education/role and confirm the real entry requirements for the target career.", framework.get("profile_strengths", [])[:4], ["Review official eligibility/role requirements", "Identify transferable strengths"], "Uses your current profile as the starting point."),
        _stage(2, "gap", "Skill gap / requirements", "Build core requirements", f"Develop the core skills and knowledge commonly needed for {career}.", [m.get("skill") for m in missing[:6]] or framework.get("required_skills", [])[:6], framework.get("priority_actions", [])[:4], "Estimated from a general career framework because this career is not dataset-backed."),
        _stage(3, "learning", "Learning plan", "Learn and credential up", "Use verified learning resources and role-relevant certifications/education.", framework.get("required_skills", [])[:4], framework.get("certifications", [])[:3] + framework.get("student_actions" if profile.user_type == "Student" else "employee_actions", [])[:2], "Includes only official platforms/verified sources where available; exact requirements must be checked."),
        _stage(4, "projects", "Practical preparation", "Gain practical evidence", "Build projects, internships, volunteering, research, or supervised practice relevant to the role.", framework.get("required_skills", [])[:3], framework.get("projects", [])[:4], "Practical evidence improves readiness but does not guarantee selection."),
        _stage(5, "target", "Target readiness", career, f"Prepare for applications, interviews, and official eligibility checks for {career}.", [], framework.get("interview_prep", [])[:4] + framework.get("eligibility_notes", [])[:2], "Final eligibility depends on official requirements and selection criteria."),
    ]
    notes = [
        "This is an AI-generated/general preparation pathway because the career is not in the dataset-backed catalog.",
        "No unverified intermediate job title is presented as a guaranteed transition. Milestones are preparation steps, not promised job offers.",
        framework.get("source_note", "Verify official requirements."),
    ]
    for n in framework.get("eligibility_notes", [])[:3]:
        notes.append(n)
    return {
        "start_career": start,
        "starting_position": {"label": start, "type": "profile"},
        "target_career": career,
        "path": [start, career],
        "intermediate_roles": [],
        "route_type": "general_preparation",
        "route_available": True,
        "steps": [],
        "stages": stages,
        "total_cost": None,
        "expanded_nodes": 0,
        "notes": notes,
        "supported_by_dataset": False,
        "guidance_mode": "general_framework",
    }


def recommend(profile: ProfileRequest) -> dict[str, Any]:
    career = profile.target_career
    from app.services.catalog import is_known_career
    supported = is_known_career(career)

    if supported:
        eligibility = check_eligibility(profile, career)
        gap = analyze_skill_gap(profile, career)
        learning = recommend_learning(profile, career)
        pathway = find_path(profile, learning)
        training = build_training_plan(gap, profile)
        auxiliary = auxiliary_experience_signal(profile, career)
        course_sources = learning.get("sources", {}) or {}
        source_parts: list[str] = []
        for key, value in course_sources.items():
            if isinstance(value, dict):
                name = value.get("name") or key
                url = value.get("url") or ""
                source_parts.append(f"{name}: {url}".strip())
            else:
                source_parts.append(f"{key}: {value}")
        learning = dict(learning)
        learning["learning_plan"] = {
            "student": {
                "title": "Student Learning Plan",
                "items": [
                    "Build fundamentals for the target role and complete role-relevant coursework/projects.",
                    "Use verified courses/certifications from this page that match your skill gaps and budget.",
                    "Prepare for internships, campus placements, and interviews with a portfolio/resume.",
                ],
                "placement_prep": ["Aptitude and logical reasoning practice (where relevant)", "Communication and group discussion practice", "Resume and LinkedIn basics", "Technical/role interview preparation", "Internship and project building"],
            },
            "employee": {
                "title": "Employee Professional Development Plan",
                "items": [
                    "Focus on advanced, role-relevant skills and verified certifications that match your target career.",
                    "Use current experience as transferable evidence and close only the missing skill gaps.",
                    "Prepare for experienced-role interviews with measurable project/impact examples.",
                ],
                "transition_prep": ["Map transferable skills", "Build role-specific portfolio evidence", "Target professional certifications", "Prepare for experienced-role interviews"],
            },
            "recommended_for_user": "student" if profile.user_type == "Student" else "employee",
        }
        return {
            "career": career,
            "target_career_requested": profile.custom_target_career,
            "profile_version": profile.profile_version,
            "supported_by_dataset": True,
            "eligible": eligibility["eligible"],
            "recommendation_basis": "Your profile, the abilities needed for the target role, and verified learning options",
            "explanation": _plain_explanation(profile, career, eligibility, gap, pathway, learning),
            "eligibility": eligibility,
            "skill_gap": gap,
            "pathway": pathway,
            "training": training,
            "learning": learning,
            "auxiliary_model": auxiliary,
            "data_sources": {
                "dataset": "backend/data/cleaned_dataset.csv",
                "verified_courses": "backend/data/verified_courses.json",
                "credential_catalog": "backend/data/verified_courses.json (certifications section)",
                "course_sources": "; ".join(source_parts) or "No verified course sources returned",
                "india_locations": "backend/data/india_locations.json",
                "model_artifact": "backend/models/career_model .pkl",
            },
            "notes": [
                "Course recommendations are shown only when an official source is available.",
                "When no verified course fits your profile and budget, we say so instead of inventing options.",
            ],
        }

    framework = build_framework(profile, career)
    reqs, matched, missing = _framework_skill_rows(profile, framework)
    gap = {
        "career": career,
        "coverage": round(len(matched) / len(reqs), 4) if reqs else 0.0,
        "gap_ratio": round(1 - (len(matched) / len(reqs)), 4) if reqs else 1.0,
        "requirements": reqs,
        "missing_skills": missing,
        "matched_skills": matched,
        "supported_by_dataset": False,
        "notes": [
            "Skills shown are general preparation guidance for this career because dataset-backed requirements are unavailable.",
            "Verify official role/agency/program eligibility before making decisions.",
        ],
    }
    learning = _framework_learning(profile, framework, career)
    learning_plan = {
        "student": {
            "title": "Student Learning Plan",
            "items": framework.get("student_actions", []),
            "placement_prep": ["Aptitude and logical reasoning practice (where relevant)", "Communication and group discussion practice", "Resume and LinkedIn basics", "Technical/role interview preparation", "Internship and project building"],
        },
        "employee": {
            "title": "Employee Professional Development Plan",
            "items": framework.get("employee_actions", []),
            "transition_prep": ["Map transferable skills", "Build role-specific portfolio evidence", "Target professional certifications", "Prepare for experienced-role interviews"],
        },
        "recommended_for_user": "student" if profile.user_type == "Student" else "employee",
    }
    learning["learning_plan"] = learning_plan
    pathway = _framework_pathway(profile, career, framework, missing)
    training = {
        "career": career,
        "plan": [{"skill": item["skill"], "category": "core", "training_focus": item["skill"], "priority_share": None, "observed_count": None, "cost_amount": None, "cost_currency": None, "cost_source": None, "within_profile_budget": None} for item in missing[:8]],
        "budget": {"total_amount": None, "currency": "INR", "complete": False, "costed_skills": [], "unpriced_skills": [item["skill"] for item in missing[:8]], "sources": [], "notes": ["Costs are not estimated for non-dataset careers unless a verified course price is available."]},
        "profile_budget": {},
        "notes": ["Training plan is general guidance for this custom/non-dataset career."],
        "supported_by_dataset": False,
    }
    explanation = {
        "why_this_career": f"{career} was selected as your target. It is not fully dataset-backed, so this page shows a general, role-relevant preparation plan with verified learning links where available and clearly labeled estimated guidance where needed.",
        "requirements_met": [s["skill"] for s in matched[:5]],
        "requirements_to_check": framework.get("eligibility_notes", [])[:4] or ["Verify official eligibility and entry requirements."],
        "skills_to_improve": [s["skill"] for s in missing[:8]] or framework.get("required_skills", [])[:6],
        "courses_for_those_skills": [{"title": c.get("title"), "provider": c.get("provider"), "fee": ("free" if c.get("is_free") else (f"INR {c.get('fee_amount'):g}" if isinstance(c.get("fee_amount"), (int, float)) else "check official page")), "budget_fit": c.get("budget_fit"), "helps_with": ", ".join((c.get("matched_missing_skills") or [])[:3]) or "role preparation", "reason": c.get("reason")} for c in learning.get("courses", [])[:3]],
        "budget_fit": "Verified course prices are used only when available; general guidance items may require checking the official provider page.",
        "notes": [
            "Estimated/general guidance is labeled and should be verified with official sources.",
            "No fabricated job placements, salaries, or guaranteed transitions are shown.",
        ],
    }
    return {
        "career": career,
        "target_career_requested": profile.custom_target_career,
        "profile_version": profile.profile_version,
        "supported_by_dataset": False,
        "guidance_mode": "general_framework",
        "eligible": None,
        "recommendation_basis": "General career framework + your profile + verified learning links where available (dataset-backed requirements unavailable)",
        "explanation": explanation,
        "eligibility": {"career": career, "eligible": None, "hard_constraints_passed": True, "supported_by_dataset": False, "satisfied_requirements": [], "missing_requirements": [{"code":"verify_requirements","label":"Verify official requirements","satisfied":False,"user_value":None,"observed_count":0,"observed_share":0}], "evidence": {}, "notes": framework.get("eligibility_notes", [])[:5] + ["This career is not dataset-backed; eligibility is not claimed as verified."]},
        "skill_gap": gap,
        "pathway": pathway,
        "training": training,
        "learning": learning,
        "auxiliary_model": {"available": False, "used": False, "model_target": "Past_Jobs_Internships", "conditioned_on_career": career, "predicted_experience": None, "probabilities": {}, "notes": ["Auxiliary ML model not used for custom/non-dataset career recommendations."]},
        "data_sources": {"dataset": "backend/data/cleaned_dataset.csv", "verified_courses": "backend/data/verified_courses.json", "career_framework": "backend/data/career_frameworks.json", "model_artifact": "backend/models/career_model .pkl"},
        "notes": [
            "This career is not in the current dataset-backed catalog. The page shows general preparation guidance instead of fabricated dataset facts.",
            "Verify official eligibility, licensing, exams, and program requirements before applying.",
        ],
    }
