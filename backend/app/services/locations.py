import json
from functools import lru_cache
from typing import Any

from app.config import INDIA_LOCATIONS_PATH


@lru_cache(maxsize=1)
def load_locations() -> dict[str, Any]:
    if not INDIA_LOCATIONS_PATH.is_file():
        return {
            "country": "India",
            "source": "Location data unavailable",
            "license": "",
            "snapshot_date": "",
            "states": [],
        }
    try:
        data = json.loads(INDIA_LOCATIONS_PATH.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return {
            "country": "India",
            "source": "Location data unavailable",
            "license": "",
            "snapshot_date": "",
            "states": [],
        }
    return data if isinstance(data, dict) else {"country": "India", "source": "", "license": "", "snapshot_date": "", "states": []}


def _metadata(data: dict[str, Any]) -> dict[str, str]:
    return {
        "source": str(data.get("source", "")),
        "license": str(data.get("license", "")),
        "snapshot_date": str(data.get("snapshot_date", "")),
    }


def _same(value: str, expected: str) -> bool:
    return value.strip().casefold() == expected.strip().casefold()


def _state(data: dict[str, Any], name: str | None) -> dict[str, Any] | None:
    if not name:
        return None
    for item in data.get("states", []):
        if _same(str(item.get("name", "")), name):
            return item
    return None


def list_states() -> dict[str, Any]:
    data = load_locations()
    values = [
        {
            "name": item.get("name"),
            "code": item.get("code"),
            "kind": item.get("kind"),
            "district_count": len(item.get("districts", [])),
        }
        for item in data.get("states", [])
    ]
    values.sort(key=lambda item: str(item["name"]))
    return {"country": "India", "level": "states", "values": values, **_metadata(data)}


def list_districts(state_name: str | None) -> dict[str, Any]:
    data = load_locations()
    state = _state(data, state_name)
    values = []
    if state:
        for item in state.get("districts", []):
            values.append(
                {
                    "name": item.get("name"),
                    "code": item.get("code"),
                    "state": state.get("name"),
                    "city_count": len(item.get("cities", [])),
                }
            )
        values.sort(key=lambda item: str(item["name"]))
    return {
        "country": "India",
        "level": "districts",
        "parent": state_name,
        "values": values,
        **_metadata(data),
    }


def list_cities(parent: str | None) -> dict[str, Any]:
    data = load_locations()
    state_name = None
    district_name = None
    if parent:
        parts = [part.strip() for part in parent.split("|") if part.strip()]
        if len(parts) >= 2:
            state_name, district_name = parts[0], parts[1]
        else:
            state_name = parts[0]
    state = _state(data, state_name)
    values = []
    if state:
        for district in state.get("districts", []):
            if district_name and not _same(str(district.get("name", "")), district_name):
                continue
            for city in district.get("cities", []):
                values.append(
                    {
                        "name": city.get("name"),
                        "code": city.get("code"),
                        "state": state.get("name"),
                        "district": district.get("name"),
                    }
                )
        values.sort(key=lambda item: (str(item["district"]), str(item["name"])))
    return {
        "country": "India",
        "level": "cities",
        "parent": parent,
        "values": values,
        **_metadata(data),
    }


def get_locations(level: str, parent: str | None = None) -> dict[str, Any]:
    if level == "states":
        return list_states()
    if level == "districts":
        return list_districts(parent)
    if level == "cities":
        return list_cities(parent)
    return {
        "country": "India",
        "level": level,
        "parent": parent,
        "values": [],
        "source": "Unsupported level.",
        "license": "",
        "snapshot_date": "",
    }
