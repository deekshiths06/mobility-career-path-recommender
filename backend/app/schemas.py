from typing import Any, Literal

from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator

UserType = Literal["Student", "Employee"]
Gender = str
Location = str
Qualification = str
Stream = str
AcademicLevel = str
TechnicalSkill = str
SoftSkill = str
Language = str
Certification = str
Interest = str
WorkStyle = str
WorkType = str
PastExperience = str
Achievement = str
SkillGained = str
CareerPath = str

BUDGET_BANDS = (
    "Free learning only (₹0)",
    "Below ₹1,000",
    "₹1,000–₹5,000",
    "₹5,000–₹10,000",
    "₹10,000–₹25,000",
    "₹25,000–₹50,000",
    "Above ₹50,000",
    "Custom budget",
)

BUDGET_PERIODS = (
    "One-time",
    "Monthly",
    "Quarterly",
    "Half-yearly",
    "Yearly",
)

COURSE_PREFERENCES = (
    "Free courses only",
    "Paid courses only",
    "Both free and paid courses",
)

LEARNING_DURATIONS = (
    "Less than 1 month",
    "1–3 months",
    "3–6 months",
    "6–12 months",
    "More than 1 year",
    "Flexible / Self-paced",
)
def _normalize_items(value: object) -> list[str]:
    if value is None:
        return []
    if isinstance(value, str):
        value = [value]
    items = (str(item).strip() for item in value)
    return list(dict.fromkeys(item for item in items if item))


class LearningBudget(BaseModel):
    model_config = ConfigDict(extra="forbid")

    band: str = BUDGET_BANDS[0]
    amount: float | None = 0.0
    currency: str = "INR"
    period: str = "One-time"
    course_preference: str = "Both free and paid courses"
    mode: str = "online"
    custom_amount: float | None = None
    preferred_duration: str | None = None

    @field_validator("band")
    @classmethod
    def validate_band(cls, value: str) -> str:
        text = str(value).strip()
        # tolerate legacy/garbled encodings from older saved profiles
        compact = "".join(ch.lower() for ch in text if ch.isalnum())
        legacy = {
            "freelearningonly0": "Free learning only (₹0)",
            "below1000": "Below ₹1,000",
            "10005000": "₹1,000–₹5,000",
            "500010000": "₹5,000–₹10,000",
            "1000025000": "₹10,000–₹25,000",
            "2500050000": "₹25,000–₹50,000",
            "above50000": "Above ₹50,000",
            "custombudget": "Custom budget",
        }
        if compact in legacy:
            return legacy[compact]
        if text not in BUDGET_BANDS:
            raise ValueError(f"Choose one of: {', '.join(BUDGET_BANDS)}")
        return text

    @field_validator("period", mode="before")
    @classmethod
    def normalize_period(cls, value: object) -> object:
        if not isinstance(value, str):
            return value
        text = value.strip()
        if not text:
            return "One-time"
        lowered = text.casefold()
        mapping = {
            "one_time": "One-time", "one-time": "One-time", "one time": "One-time", "one-time learning budget": "One-time",
            "monthly": "Monthly", "monthly learning budget": "Monthly",
            "quarterly": "Quarterly", "half-yearly": "Half-yearly", "half yearly": "Half-yearly",
            "yearly": "Yearly", "annual": "Yearly", "annually": "Yearly",
            "flexible": "One-time", "flexible / no fixed budget": "One-time",
        }
        return mapping.get(lowered, text)

    @field_validator("period")
    @classmethod
    def validate_period(cls, value: str) -> str:
        if value not in BUDGET_PERIODS:
            raise ValueError(f"Choose one of: {', '.join(BUDGET_PERIODS)}")
        return value

    @field_validator("course_preference", mode="before")
    @classmethod
    def normalize_course_preference(cls, value: object) -> object:
        if not isinstance(value, str):
            return value
        text = value.strip()
        if not text:
            return "Both free and paid courses"
        lowered = text.casefold()
        mapping = {
            "free": "Free courses only", "free courses": "Free courses only", "free courses only": "Free courses only",
            "paid": "Paid courses only", "paid courses": "Paid courses only", "paid courses only": "Paid courses only",
            "both": "Both free and paid courses", "both free and paid courses": "Both free and paid courses",
        }
        return mapping.get(lowered, text)

    @field_validator("course_preference")
    @classmethod
    def validate_course_preference(cls, value: str) -> str:
        if value not in COURSE_PREFERENCES:
            raise ValueError(f"Choose one of: {', '.join(COURSE_PREFERENCES)}")
        return value

    @field_validator("preferred_duration", mode="before")
    @classmethod
    def normalize_preferred_duration(cls, value: object) -> object:
        if not isinstance(value, str):
            return value
        text = value.strip()
        if not text:
            return None
        lowered = text.casefold().replace("\u2013", "-").replace("\u2014", "-").replace("\u2212", "-")
        # normalize common mojibake / dash variants by collapsing to ascii-ish tokens
        compact = "-".join(lowered.replace("/", " ").replace("\u00e2", " ").replace("\u20ac", " ").replace("\u201c", " ").replace("\u201d", " ").replace("?", " ").split())
        # keep only simple chars for mapping
        simple = "".join(ch if (ch.isalnum() or ch in "- ") else " " for ch in compact)
        simple = "-".join(simple.split())
        mapping = {
            "less-than-1-month": "Less than 1 month",
            "1-3-months": "1-3 months",
            "3-6-months": "3-6 months",
            "6-12-months": "6-12 months",
            "more-than-12-months": "More than 1 year",
            "more-than-1-year": "More than 1 year",
            "flexible-self-paced": "Flexible / Self-paced",
            "self-paced": "Flexible / Self-paced",
        }
        canonical = {
            "less than 1 month": "Less than 1 month",
            "flexible / self-paced": "Flexible / Self-paced",
        }
        if simple in mapping:
            # return the canonical label used by this codebase's constants (may be mojibake in file)
            target = mapping[simple]
            # map to actual constant value present in LEARNING_DURATIONS when possible
            for opt in LEARNING_DURATIONS:
                norm = "-".join("".join(ch if (ch.isalnum() or ch in "- ") else " " for ch in opt.casefold().replace("\u2013","-").replace("\u2014","-").replace("\u2212","-")).split())
                if norm == simple or opt.casefold() == target.casefold():
                    return opt
            return target
        # direct match against existing options (handles mojibake stored values)
        for opt in LEARNING_DURATIONS:
            norm = "-".join("".join(ch if (ch.isalnum() or ch in "- ") else " " for ch in opt.casefold().replace("\u2013","-").replace("\u2014","-").replace("\u2212","-")).split())
            if norm == simple:
                return opt
        return canonical.get(lowered, text)

    @field_validator("preferred_duration")
    @classmethod
    def validate_preferred_duration(cls, value: str | None) -> str | None:
        if value is None:
            return None
        if value not in LEARNING_DURATIONS:
            raise ValueError(f"Choose one of: {', '.join(LEARNING_DURATIONS)}")
        return value

    @field_validator("amount", "custom_amount", mode="before")
    @classmethod
    def normalize_amount(cls, value: object) -> object:
        if value in (None, ""):
            return None
        return value

    @field_validator("amount", "custom_amount")
    @classmethod
    def validate_amount(cls, value: float | None) -> float | None:
        if value is not None and value < 0:
            raise ValueError("Budget amounts cannot be negative.")
        return value

    @model_validator(mode="after")
    def apply_budget_rules(self) -> "LearningBudget":
        if self.band == "Custom budget":
            if self.custom_amount is None or self.custom_amount <= 0:
                raise ValueError("Enter a custom learning budget greater than zero.")
            self.amount = float(self.custom_amount)
        elif self.band == "Free learning only (₹0)":
            self.amount = 0.0
        elif self.band == "Below ₹1,000":
            self.amount = min(self.amount or 999.0, 999.0)
        elif self.band == "₹1,000–₹5,000":
            self.amount = min(max(self.amount or 5000.0, 1000.0), 5000.0)
        elif self.band == "₹5,000–₹10,000":
            self.amount = min(max(self.amount or 10000.0, 5000.0), 10000.0)
        elif self.band == "₹10,000–₹25,000":
            self.amount = min(max(self.amount or 25000.0, 10000.0), 25000.0)
        elif self.band == "₹25,000–₹50,000":
            self.amount = min(max(self.amount or 50000.0, 25000.0), 50000.0)
        elif self.band == "Above ₹50,000":
            self.amount = max(self.amount or 50000.0, 50000.0)
        return self


class ProfileRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    profile_version: int = 2
    user_type: UserType
    full_name: str | None = None
    email: str | None = None
    age: int | None = Field(default=None, ge=16, le=100)
    date_of_birth: str | None = None
    gender: Gender = "Prefer not to say"
    country: str = "India"
    state: str | None = None
    district: str | None = None
    city: str | None = None
    location: Location = "Other / Not listed"
    preferred_state: str | None = None
    preferred_district: str | None = None
    preferred_city: str | None = None
    preferred_location: str | None = None
    willing_to_relocate: bool = False
    languages_known: list[Language] = Field(default_factory=list, max_length=30)

    education_level: str | None = None
    highest_qualification: Qualification = "Other qualification"
    other_qualification: str | None = None
    board: str | None = None
    class_grade: str | None = None
    academic_stream: str | None = None
    subjects_of_interest: list[str] = Field(default_factory=list, max_length=20)
    diploma_discipline: str | None = None
    specialization: str | None = None
    iti_trade: str | None = None
    certification_name: str | None = None
    institution: str | None = None
    current_year: str | None = None
    graduation_year: str | None = None
    completion_status: str | None = None
    grade_scale: str | None = None
    grade_cgpa_percentage: float | None = Field(default=None, ge=0, le=100)
    research_field: str | None = None
    research_interests: list[str] = Field(default_factory=list, max_length=20)
    stream: Stream = "Other"
    current_academic_level: AcademicLevel = "Student"
    other_specialization: str | None = None

    employment_status: str | None = None
    current_industry: str | None = None
    organization: str | None = None
    job_title: str | None = None
    job_role: str | None = None
    department: str | None = None
    years_experience: float | None = Field(default=None, ge=0, le=60)
    employment_type: str | None = None
    employment_location: str | None = None
    highest_degree: str | None = None
    management_skills: list[str] = Field(default_factory=list, max_length=20)
    training_completed: list[str] = Field(default_factory=list, max_length=20)
    projects_handled: list[str] = Field(default_factory=list, max_length=20)
    areas_of_expertise: list[str] = Field(default_factory=list, max_length=20)
    leadership_experience: str | None = None
    career_level: str | None = None
    target_industry: str | None = None
    desired_state: str | None = None
    desired_district: str | None = None
    desired_city: str | None = None
    mobility_goal: str | None = None
    skills_to_improve: list[str] = Field(default_factory=list, max_length=30)

    preferred_sector: str = "Other sectors"
    other_sector: str | None = None
    sector_interests: list[str] = Field(default_factory=list, max_length=12)
    career_interests: list[str] = Field(default_factory=list, max_length=12)
    custom_sectors: list[str] = Field(default_factory=list, max_length=12)
    custom_careers: list[str] = Field(default_factory=list, max_length=12)
    technical_skills: list[TechnicalSkill] = Field(default_factory=list, max_length=30)
    soft_skills: list[SoftSkill] = Field(default_factory=list, max_length=30)
    professional_skills: list[str] = Field(default_factory=list, max_length=30)
    certifications: list[Certification] = Field(default_factory=list, max_length=30)
    custom_skills: list[str] = Field(default_factory=list, max_length=30)
    custom_qualifications: list[str] = Field(default_factory=list, max_length=20)
    online_courses: list[str] = Field(default_factory=list, max_length=20)
    internships: list[str] = Field(default_factory=list, max_length=20)
    projects: list[str] = Field(default_factory=list, max_length=20)
    research_work: list[str] = Field(default_factory=list, max_length=20)
    volunteering: list[str] = Field(default_factory=list, max_length=20)
    achievements: list[Achievement] = Field(default_factory=list, max_length=20)
    extracurricular_activities: list[str] = Field(default_factory=list, max_length=20)
    interests: list[str] = Field(default_factory=list, max_length=20)
    past_jobs_internships: list[PastExperience] = Field(default_factory=list, max_length=20)
    skills_gained: list[SkillGained] = Field(default_factory=list, max_length=30)
    fields_of_interest: Interest = "Other"
    preferred_work_style: WorkStyle = "Hybrid"
    work_type_interest: WorkType = "Technical"
    higher_education_interest: str | None = None
    job_internship_preference: str | None = None
    short_term_goal: str | None = None
    long_term_goal: str | None = None
    target_career: str = Field(min_length=1, max_length=120)
    custom_target_career: str | None = Field(default=None, max_length=120)

    learning_budget: LearningBudget = Field(default_factory=LearningBudget)

    @field_validator(
        "technical_skills",
        "soft_skills",
        "languages_known",
        "certifications",
        "past_jobs_internships",
        "achievements",
        "skills_gained",
        "subjects_of_interest",
        "research_interests",
        "management_skills",
        "training_completed",
        "projects_handled",
        "areas_of_expertise",
        "skills_to_improve",
        "sector_interests",
        "career_interests",
        "custom_sectors",
        "custom_careers",
        "professional_skills",
        "custom_skills",
        "custom_qualifications",
        "online_courses",
        "internships",
        "projects",
        "research_work",
        "volunteering",
        "extracurricular_activities",
        "interests",
        mode="before",
    )
    @classmethod
    def normalize_lists(cls, value: object) -> list[str]:
        return _normalize_items(value)

    @field_validator("full_name", "email", "state", "district", "city", "specialization", "job_title", mode="before")
    @classmethod
    def normalize_text(cls, value: object) -> object:
        return value.strip() if isinstance(value, str) else value

    @model_validator(mode="after")
    def derive_bridge_fields(self) -> "ProfileRequest":
        if not self.location or self.location == "Other / Not listed":
            parts = [self.city, self.district, self.state]
            derived = ", ".join(part for part in parts if part)
            if derived:
                self.location = derived
        if self.user_type == "Employee" and self.current_academic_level in {"", "Student"}:
            self.current_academic_level = "Working Professional"
        elif self.user_type == "Student" and self.current_academic_level == "Working Professional":
            self.current_academic_level = "Student"
        if not self.target_career or not str(self.target_career).strip():
            raise ValueError("Select a target career.")
        self.target_career = str(self.target_career).strip()
        if self.custom_target_career is not None:
            self.custom_target_career = str(self.custom_target_career).strip() or None
        return self


EMAIL_PATTERN = r"^[^\s@]+@[^\s@]+\.[^\s@]+$"


class RegisterRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    full_name: str = Field(min_length=1, max_length=120)
    email: str = Field(pattern=EMAIL_PATTERN, max_length=254)
    password: str = Field(min_length=8, max_length=128)
    confirm_password: str = Field(min_length=8, max_length=128)
    user_type: UserType

    @field_validator("full_name", "email", mode="before")
    @classmethod
    def normalize_identity(cls, value: object) -> object:
        return value.strip() if isinstance(value, str) else value

    @field_validator("email", mode="after")
    @classmethod
    def lowercase_email(cls, value: str) -> str:
        return value.lower()

    @model_validator(mode="after")
    def passwords_match(self) -> "RegisterRequest":
        if self.password != self.confirm_password:
            raise ValueError("Passwords do not match.")
        return self


class LoginRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    email: str = Field(pattern=EMAIL_PATTERN, max_length=254)
    password: str = Field(min_length=1, max_length=128)

    @field_validator("email", mode="before")
    @classmethod
    def normalize_email(cls, value: object) -> object:
        return value.strip().lower() if isinstance(value, str) else value


class UserResponse(BaseModel):
    id: int
    full_name: str
    email: str
    user_type: UserType
    created_at: str

class UserTypeUpdateRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    user_type: UserType


class TokenResponse(BaseModel):
    access_token: str
    token_type: Literal["bearer"]
    expires_in: int
    user: UserResponse


class SavedProfileRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    profile: ProfileRequest


class SavedProfileResponse(BaseModel):
    profile: dict[str, Any] | None = None
    updated_at: str | None = None


class LogoutResponse(BaseModel):
    status: Literal["logged_out"]


class HealthResponse(BaseModel):
    status: Literal["ok"]
    api_version: str
    dataset_rows: int


class MetadataResponse(BaseModel):
    available: bool
    reason: str | None = None
    model_file: str
    pipeline_type: str | None = None
    classifier_type: str | None = None
    model_target: str
    dataset_target: str
    classes: list[str] = Field(default_factory=list)
    input_features: list[str] = Field(default_factory=list)
    notes: list[str] = Field(default_factory=list)


class CareersResponse(BaseModel):
    careers: list[str]
    source_dataset: str
    dataset_careers: list[str] = Field(default_factory=list)
    career_catalog: list[dict[str, Any]] = Field(default_factory=list)


class CareerDetailResponse(BaseModel):
    name: str
    sample_count: int
    dominant_interest: str | None = None
    interests: dict[str, int] = Field(default_factory=dict)
    work_styles: dict[str, int] = Field(default_factory=dict)
    work_types: dict[str, int] = Field(default_factory=dict)
    qualifications: dict[str, int] = Field(default_factory=dict)
    streams: dict[str, int] = Field(default_factory=dict)
    locations: dict[str, int] = Field(default_factory=dict)
    technical_skills: dict[str, int] = Field(default_factory=dict)
    soft_skills: dict[str, int] = Field(default_factory=dict)
    certifications: dict[str, int] = Field(default_factory=dict)
    skills_gained: dict[str, int] = Field(default_factory=dict)
    experiences: dict[str, int] = Field(default_factory=dict)
    age_min: int
    age_max: int
    grade_min: float
    grade_max: float


class ProfileOptionsResponse(BaseModel):
    sectors: list[dict[str, Any]]
    education_levels: list[dict[str, Any]]
    degree_types: dict[str, list[str]]
    specializations_by_sector: dict[str, list[str]]
    roles_by_sector: dict[str, list[str]]
    skills_by_sector: dict[str, list[str]]
    sector_aliases: dict[str, str] = Field(default_factory=dict)
    dataset_interests_by_sector: dict[str, list[str]] = Field(default_factory=dict)
    sector_careers: dict[str, dict[str, Any]] = Field(default_factory=dict)
    career_sources: dict[str, Any] = Field(default_factory=dict)
    career_catalog: list[dict[str, Any]] = Field(default_factory=list)
    technical_skills: list[str]
    soft_skills: list[str]
    professional_skills: list[str] = Field(default_factory=list)
    languages: list[str]
    certifications: list[str]
    employment_statuses: list[str]
    employment_types: list[str]
    career_levels: list[str]
    mobility_goals: list[str]
    gender_options: list[str]
    learning_modes: list[str]
    course_preferences: list[str]
    budget_periods: list[str]
    budget_bands: list[str]
    learning_durations: list[str] = Field(default_factory=list)
    careers: list[str]
    dataset_careers: list[str] = Field(default_factory=list)
    notes: list[str] = Field(default_factory=list)


class LocationResponse(BaseModel):
    country: str
    level: str
    parent: str | None = None
    values: list[dict[str, Any]]
    source: str
    license: str
    snapshot_date: str


class EligibilityResponse(BaseModel):
    career: str
    eligible: bool | None = None
    hard_constraints_passed: bool
    violations: list[dict[str, object]] = Field(default_factory=list)
    satisfied_requirements: list[dict[str, object]] = Field(default_factory=list)
    missing_requirements: list[dict[str, object]] = Field(default_factory=list)
    evidence: dict[str, object] = Field(default_factory=dict)
    notes: list[str] = Field(default_factory=list)


class SkillGapResponse(BaseModel):
    career: str
    coverage: float
    gap_ratio: float
    requirements: list[dict[str, object]] = Field(default_factory=list)
    missing_skills: list[dict[str, object]] = Field(default_factory=list)
    matched_skills: list[dict[str, object]] = Field(default_factory=list)
    notes: list[str] = Field(default_factory=list)


class PathwayResponse(BaseModel):
    start_career: str
    starting_position: dict[str, object] = Field(default_factory=dict)
    target_career: str
    path: list[str]
    intermediate_roles: list[str] = Field(default_factory=list)
    route_type: str = "stepwise"
    route_available: bool = True
    steps: list[dict[str, object]] = Field(default_factory=list)
    stages: list[dict[str, object]] = Field(default_factory=list)
    total_cost: float
    expanded_nodes: int
    notes: list[str] = Field(default_factory=list)


class TrainingResponse(BaseModel):
    career: str
    plan: list[dict[str, object]] = Field(default_factory=list)
    budget: dict[str, object] = Field(default_factory=dict)
    notes: list[str] = Field(default_factory=list)


class LearningResponse(BaseModel):
    career: str
    courses: list[dict[str, object]] = Field(default_factory=list)
    certifications: list[dict[str, object]] = Field(default_factory=list)
    credentials: list[dict[str, object]] = Field(default_factory=list)
    credential_summary: dict[str, object] = Field(default_factory=dict)
    budget_summary: dict[str, object] = Field(default_factory=dict)
    sources: dict[str, object] = Field(default_factory=dict)
    last_verified: str | None = None
    notes: list[str] = Field(default_factory=list)


class RecommendationResponse(BaseModel):
    career: str
    eligible: bool | None = None
    supported_by_dataset: bool = True
    recommendation_basis: str
    explanation: dict[str, Any] = Field(default_factory=dict)
    target_career_requested: str | None = None
    profile_version: int = 2
    eligibility: dict[str, object] = Field(default_factory=dict)
    skill_gap: dict[str, object] = Field(default_factory=dict)
    pathway: dict[str, object] = Field(default_factory=dict)
    training: dict[str, object] = Field(default_factory=dict)
    learning: dict[str, object] = Field(default_factory=dict)
    auxiliary_model: dict[str, object] = Field(default_factory=dict)
    data_sources: dict[str, object] = Field(default_factory=dict)
    notes: list[str] = Field(default_factory=list)


class ChatMessage(BaseModel):
    model_config = ConfigDict(extra="forbid")

    role: Literal["user", "assistant"]
    content: str = Field(min_length=1, max_length=4000)

    @field_validator("content", mode="before")
    @classmethod
    def normalize_content(cls, value: object) -> object:
        if not isinstance(value, str):
            return value
        cleaned = value.strip()
        if "\x00" in cleaned:
            raise ValueError("Message contains invalid characters.")
        return cleaned


class ChatRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    message: str = Field(min_length=1, max_length=4000)
    history: list[ChatMessage] = Field(default_factory=list, max_length=12)
    include_career_context: bool = False

    @field_validator("message", mode="before")
    @classmethod
    def normalize_message(cls, value: object) -> object:
        if not isinstance(value, str):
            return value
        cleaned = value.strip()
        if "\x00" in cleaned:
            raise ValueError("Message contains invalid characters.")
        return cleaned


class ChatResponse(BaseModel):
    reply: str
    model: str
