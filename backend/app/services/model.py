from functools import lru_cache
from typing import Any

import joblib
import pandas as pd

from app.config import (
    DATASET_TARGET_COLUMN,
    MODEL_EXPECTED_SKLEARN_VERSION,
    MODEL_PATH,
    MODEL_TARGET_COLUMN,
)
from app.errors import ModelUnavailableError
from app.schemas import ProfileRequest


@lru_cache(maxsize=1)
def _model_state() -> dict[str, Any]:
    if not MODEL_PATH.is_file():
        return {
            "available": False,
            "model": None,
            "reason": f"Model not found: {MODEL_PATH.name}",
        }
    try:
        model = joblib.load(MODEL_PATH)
    except Exception as exc:
        return {
            "available": False,
            "model": None,
            "reason": f"Existing model could not be loaded: {type(exc).__name__}: {exc}",
        }
    return {"available": True, "model": model, "reason": None}


def load_model() -> Any:
    state = _model_state()
    if not state["available"]:
        raise ModelUnavailableError("Existing model is unavailable", state["reason"])
    return state["model"]


def model_metadata() -> dict[str, Any]:
    state = _model_state()
    base = {
        "available": bool(state["available"]),
        "reason": state["reason"],
        "model_file": MODEL_PATH.name,
        "pipeline_type": None,
        "classifier_type": None,
        "model_target": MODEL_TARGET_COLUMN,
        "dataset_target": DATASET_TARGET_COLUMN,
        "classes": [],
        "input_features": [],
        "notes": [
            f"Serialized with scikit-learn {MODEL_EXPECTED_SKLEARN_VERSION}.",
            f"The pickle predicts {MODEL_TARGET_COLUMN} and receives {DATASET_TARGET_COLUMN} as an input.",
            "It is used only as an auxiliary profile signal, not as a career predictor.",
            "No accuracy figure is reported because none was measured in this project.",
        ],
    }
    if not state["available"]:
        base["notes"].append(state["reason"])
        return base

    model = state["model"]
    steps = getattr(model, "steps", [])
    classifier = steps[-1][1] if steps else model
    base["pipeline_type"] = type(model).__name__
    base["classifier_type"] = type(classifier).__name__
    base["classes"] = [str(value) for value in getattr(model, "classes_", [])]
    base["input_features"] = [str(value) for value in getattr(model, "feature_names_in_", [])]
    return base


def _profile_frame(profile: ProfileRequest, target_career: str, features: list[str]) -> pd.DataFrame:
    values = {
        "Age": profile.age,
        "Gender": profile.gender,
        "Location": profile.location,
        "Highest_qualification": profile.highest_qualification,
        "Stream": profile.stream,
        "Current_Academic_Level": profile.current_academic_level,
        "Grade_CGPA_Percentage": profile.grade_cgpa_percentage,
        "Technical_Skills": ", ".join(profile.technical_skills),
        "Soft_Skills": ", ".join(profile.soft_skills),
        "Languages_Known": ", ".join(profile.languages_known),
        "Certifications": ", ".join(profile.certifications),
        "Fields_of_Interest": profile.fields_of_interest,
        "Preferred_Work_Style": profile.preferred_work_style,
        "Work_Type_Interest": profile.work_type_interest,
        "Achievements": ", ".join(profile.achievements),
        "Skills_Gained": ", ".join(profile.skills_gained),
        "Willing_to_Relocate": "Yes" if profile.willing_to_relocate else "No",
        DATASET_TARGET_COLUMN: target_career,
    }
    row = {feature: values.get(feature, "") for feature in features}
    return pd.DataFrame([row], columns=features)


def auxiliary_experience_signal(profile: ProfileRequest, career: str) -> dict[str, Any]:
    state = _model_state()
    base = {
        "available": False,
        "used": False,
        "model_target": MODEL_TARGET_COLUMN,
        "conditioned_on_career": career,
        "predicted_experience": None,
        "probabilities": {},
        "notes": [
            f"The pickle predicts {MODEL_TARGET_COLUMN}, not a suggested career path.",
            "Recommendation output never depends on this signal.",
        ],
    }
    if not state["available"]:
        base["reason"] = state["reason"]
        return base

    model = state["model"]
    features = [str(value) for value in getattr(model, "feature_names_in_", [])]
    if MODEL_TARGET_COLUMN in features or DATASET_TARGET_COLUMN not in features:
        base["reason"] = "Model input schema does not match the expected auxiliary schema."
        return base

    try:
        frame = _profile_frame(profile, career, features)
        probabilities = model.predict_proba(frame)[0]
        prediction = model.predict(frame)[0]
    except Exception as exc:
        base["reason"] = f"Auxiliary prediction failed: {type(exc).__name__}: {exc}"
        return base

    base["available"] = True
    base["used"] = True
    base["predicted_experience"] = str(prediction)
    base["probabilities"] = {
        str(label): round(float(value), 4)
        for label, value in zip(getattr(model, "classes_", []), probabilities)
    }
    return base
