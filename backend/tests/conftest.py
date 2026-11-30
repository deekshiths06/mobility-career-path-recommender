import os
import tempfile
from pathlib import Path

import pytest

os.environ.setdefault("CAREER_MOBILITY_DB_PATH", str(Path(tempfile.gettempdir()) / "career-mobility-pytest.sqlite3"))


@pytest.fixture
def profile_payload() -> dict:
    return {
        "user_type": "Student",
        "age": 22,
        "gender": "Female",
        "location": "Hyderabad",
        "highest_qualification": "B.Tech",
        "stream": "CSE",
        "current_academic_level": "Student",
        "grade_cgpa_percentage": 85.5,
        "technical_skills": ["Python", "SQL"],
        "soft_skills": ["Teamwork"],
        "languages_known": ["English"],
        "certifications": [],
        "fields_of_interest": "Data Science",
        "preferred_work_style": "Remote",
        "work_type_interest": "Analytical",
        "past_jobs_internships": [],
        "achievements": [],
        "skills_gained": ["Programming"],
        "willing_to_relocate": True,
        "target_career": "Data Scientist",
    }


@pytest.fixture
def employee_payload() -> dict:
    return {
        "user_type": "Employee",
        "age": 29,
        "gender": "Male",
        "location": "Bangalore",
        "highest_qualification": "M.Tech",
        "stream": "IT",
        "current_academic_level": "Working Professional",
        "grade_cgpa_percentage": 78.0,
        "technical_skills": ["Java", "HTML/CSS", "Node.js"],
        "soft_skills": ["Communication", "Teamwork"],
        "languages_known": ["English", "Kannada"],
        "certifications": ["Full Stack Development"],
        "fields_of_interest": "Software Development",
        "preferred_work_style": "Hybrid",
        "work_type_interest": "Technical",
        "past_jobs_internships": ["Part-time Job"],
        "achievements": ["Employee of the Month"],
        "skills_gained": ["Project Management"],
        "willing_to_relocate": False,
        "target_career": "Backend Developer",
    }
