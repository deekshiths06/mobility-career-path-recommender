import app.services.pathfinder as pathfinder
from app.schemas import ProfileRequest
from app.services.catalog import career_names
from app.services.pathfinder import _build_stages, _starting_position, find_path
from app.services.skills import analyze_skill_gap


def test_astar_path_ends_at_target(profile_payload: dict) -> None:
    profile = ProfileRequest.model_validate(profile_payload)
    result = find_path(profile)

    assert result["start_career"] in career_names()
    assert result["path"][-1] == "Data Scientist"
    assert len(result["steps"]) == len(result["path"]) - 1
    assert result["total_cost"] >= 0


def test_pathway_stages_use_profile_and_dataset_evidence(profile_payload: dict) -> None:
    profile = ProfileRequest.model_validate(profile_payload)
    result = find_path(profile)

    stages = result["stages"]
    assert [stage["id"] for stage in stages[:4]] == [
        "current-position",
        "skill-gap",
        "learning",
        "practical-evidence",
    ]
    assert stages[-2]["id"] == "target-readiness"
    assert stages[-1]["id"] == "target-career"
    assert stages[0]["title"] == "B.Tech student"
    assert any("Python" in item["label"] for item in stages[0]["skills"])
    for stage in stages:
        assert stage["number"] > 0
        assert stage["achieve"]
        assert stage["why"]
        assert isinstance(stage["skills"], list)
        assert isinstance(stage["learning"], list)
        assert isinstance(stage["practical"], list)


def test_employee_pathway_starts_from_current_role(employee_payload: dict) -> None:
    profile = ProfileRequest.model_validate(employee_payload)
    result = find_path(profile)

    expected_roles = {profile.job_title, profile.job_role, "Working professional"}
    assert result["starting_position"]["type"] in {"current_role", "employment"}
    assert result["stages"][0]["title"] in expected_roles
    assert result["path"][-1] == profile.target_career


def test_pathway_stages_include_astar_intermediate_career(profile_payload: dict) -> None:
    profile = ProfileRequest.model_validate(profile_payload)
    path = ["Business Analyst", "Data Analyst", "Data Scientist"]
    route = {
        "target_career": "Data Scientist",
        "start_career": "Business Analyst",
        "starting_position": _starting_position(profile),
        "path": path,
    }
    gaps = {career: analyze_skill_gap(profile, career) for career in path}
    stages = _build_stages(profile, route, gaps, {})

    intermediate = [stage for stage in stages if stage["kind"] == "intermediate"]
    assert len(intermediate) == 1
    assert intermediate[0]["title"] == "Data Analyst"
    assert "catalog career" in intermediate[0]["why"]
    assert intermediate[0]["skills"]


def test_unavailable_pathway_explains_limit_without_inventing_route(
    profile_payload: dict, monkeypatch
) -> None:
    monkeypatch.setattr(pathfinder, "PATH_MAX_EXPANSIONS", 0)
    profile = ProfileRequest.model_validate(profile_payload)
    result = find_path(profile)

    assert result["route_available"] is False
    assert result["path"] == []
    assert result["intermediate_roles"] == []
    assert result["stages"]
    assert any("not found" in note for note in result["notes"])
