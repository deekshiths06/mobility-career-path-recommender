from pathlib import Path

BACKEND_DIR = Path(__file__).resolve().parents[1]
DATA_PATH = BACKEND_DIR / "data" / "cleaned_dataset.csv"
MODEL_PATH = BACKEND_DIR / "models" / "career_model .pkl"

API_PREFIX = "/api/v1"
API_VERSION = "0.1.0"
ALLOWED_ORIGINS = [
    "http://localhost:5173",
    "http://127.0.0.1:5173",
]

DATASET_TARGET_COLUMN = "Suggested_Career_Path"
MODEL_TARGET_COLUMN = "Past_Jobs_Internships"
MODEL_EXPECTED_SKLEARN_VERSION = "1.6.1"

REQUIRED_COLUMNS = (
    "Age",
    "Gender",
    "Location",
    "Highest_qualification",
    "Stream",
    "Current_Academic_Level",
    "Grade_CGPA_Percentage",
    "Technical_Skills",
    "Soft_Skills",
    "Languages_Known",
    "Certifications",
    "Fields_of_Interest",
    "Preferred_Work_Style",
    "Work_Type_Interest",
    "Past_Jobs_Internships",
    "Achievements",
    "Skills_Gained",
    "Willing_to_Relocate",
    "Suggested_Career_Path",
)

TRAINING_COSTS_PATH = BACKEND_DIR / "data" / "training_costs.json"
INDIA_LOCATIONS_PATH = BACKEND_DIR / "data" / "india_locations.json"
VERIFIED_COURSES_PATH = BACKEND_DIR / "data" / "verified_courses.json"

DATABASE_PATH = BACKEND_DIR / "data" / "career_mobility.sqlite3"
AUTH_SECRET = "career-mobility-local-development-secret-change-in-production"
TOKEN_TTL_SECONDS = 86400
PASSWORD_HASH_ITERATIONS = 310000

CATALOG_LIMITS = {
    "technical": 5,
    "soft": 4,
    "certification": 4,
}

CAREER_SIMILARITY_WEIGHTS = {
    "technical": 0.5,
    "soft": 0.25,
    "certification": 0.15,
    "interest": 0.1,
}

PATH_GAP_WEIGHT = 0.35
PATH_MAX_EXPANSIONS = 500

LEARNING_LIMITS = {
    "course_focuses": 5,
    "certifications": 4,
    "related_skills": 3,
}
