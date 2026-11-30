from app.services.catalog import career_details, career_names, career_requirements


def test_career_catalog_is_derived_from_dataset() -> None:
    names = career_names()

    assert len(names) == 22
    assert "Data Scientist" in names


def test_career_details_include_observed_interest() -> None:
    details = career_details("Data Scientist")

    assert details["sample_count"] > 0
    assert details["dominant_interest"] == "Data Science"
    assert details["dominant_interest"] in details["interests"]


def test_career_requirements_include_dataset_skills() -> None:
    requirements = career_requirements("Data Scientist")

    assert requirements
    assert all(item["count"] > 0 for item in requirements)
    assert all(0 < item["share"] <= 1 for item in requirements)
