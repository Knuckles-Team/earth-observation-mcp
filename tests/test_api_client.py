"""Tests of the earth-observation client logic and its declarations. SDK behavior is tested by the SDK plugin."""

from __future__ import annotations

from pathlib import Path
from typing import Any
from unittest.mock import MagicMock

import pytest
from scion_sdk.exceptions import RefusalError

from earth_observation_mcp.api_client import Api
from earth_observation_mcp.connector_contracts import LOCATIONS
from earth_observation_mcp.connector_sources import SOURCES

PKG = Path(__file__).resolve().parents[1] / "earth_observation_mcp"

STAC_DOCUMENT = {
    "features": [
        {
            "id": "S2A_32UPR_20240115_0_Z",
            "properties": {
                "datetime": "2024-01-15T10:20:36.032000Z",
                "sentinel:data_coverage": 42.1,
            },
            "geometry": {
                "type": "Polygon",
                "coordinates": [
                    [
                        [12.0, 45.0],
                        [13.0, 45.0],
                        [13.0, 46.0],
                        [12.0, 46.0],
                        [12.0, 45.0],
                    ]
                ],
            },
        }
    ]
}

BOX = (12.0, 45.0, 13.0, 46.0)
WINDOW = "2024-01-01T00:00:00Z/2024-02-01T00:00:00Z"


def _source_entries(sources: tuple[dict[str, Any], ...]) -> list[dict[str, Any]]:
    entries: list[dict[str, Any]] = []
    for declaration in sources:
        for value in declaration.values():
            if isinstance(value, list):
                entries.extend(entry for entry in value if isinstance(entry, dict))
    return entries


# spec: CONN-EARTH-OBSERVATION-MCP-R001
@pytest.mark.spec("CONN-EARTH-OBSERVATION-MCP-R001")
@pytest.mark.parametrize("limit", [1, 20, 100])
def test_scene_search_reads_the_stac_search(limit: int) -> None:
    http = MagicMock()
    http.get.return_value.json.return_value = STAC_DOCUMENT

    result = Api(http).search_scenes(*BOX, WINDOW, limit)

    assert result == STAC_DOCUMENT
    http.get.assert_called_once_with(
        "/search",
        params={
            "collections": "sentinel-2-l2a",
            "bbox": "12.0,45.0,13.0,46.0",
            "datetime": WINDOW,
            "limit": limit,
            "sortby": "-properties.datetime",
        },
    )


# spec: CONN-EARTH-OBSERVATION-MCP-R001
@pytest.mark.spec("CONN-EARTH-OBSERVATION-MCP-R001")
@pytest.mark.parametrize(
    ("west", "south", "east", "north", "error", "reason"),
    [
        (14.0, 45.0, 13.0, 46.0, RefusalError, "INVERTED_BOX"),
        (-181.0, 45.0, 13.0, 46.0, RefusalError, "OUT_OF_RANGE_COORDINATE"),
        (12.0, 45.0, 181.0, 46.0, RefusalError, "OUT_OF_RANGE_COORDINATE"),
        (12.0, -91.0, 13.0, 46.0, RefusalError, "OUT_OF_RANGE_COORDINATE"),
        (12.0, 45.0, 13.0, 91.0, RefusalError, "OUT_OF_RANGE_COORDINATE"),
        (float("nan"), 45.0, 13.0, 46.0, ValueError, None),
        ("abc", 45.0, 13.0, 46.0, ValueError, None),
    ],
)
def test_a_box_outside_the_coordinate_ranges_or_inverted_refuses(
    west: float,
    south: float,
    east: float,
    north: float,
    error: type[Exception],
    reason: str | None,
) -> None:
    http = MagicMock()
    with pytest.raises(error) as caught:
        Api(http).search_scenes(west, south, east, north, WINDOW, 20)
    if reason is not None:
        assert caught.value.reason == reason
    http.get.assert_not_called()


# spec: CONN-EARTH-OBSERVATION-MCP-R001
@pytest.mark.spec("CONN-EARTH-OBSERVATION-MCP-R001")
@pytest.mark.parametrize(
    "datetime_range",
    [
        "2024-01-01T00:00:00Z",
        "2024-01-01T00:00:00Z/2024-02-01T00:00:00Z/extra",
        "not-a-date/not-a-date",
        "2024-01-01T00:00:00/2024-02-01T00:00:00",
        "2024-02-01T00:00:00Z/2024-01-01T00:00:00Z",
    ],
)
def test_a_datetime_range_that_is_not_an_instant_interval_refuses(
    datetime_range: str,
) -> None:
    http = MagicMock()
    with pytest.raises(RefusalError) as caught:
        Api(http).search_scenes(*BOX, datetime_range, 20)
    assert caught.value.reason == "BAD_DATETIME_RANGE"
    http.get.assert_not_called()


# spec: CONN-EARTH-OBSERVATION-MCP-R001
@pytest.mark.spec("CONN-EARTH-OBSERVATION-MCP-R001")
@pytest.mark.parametrize(
    ("limit", "error", "reason"),
    [
        (0, RefusalError, "BAD_LIMIT"),
        (101, RefusalError, "BAD_LIMIT"),
        (-1, RefusalError, "BAD_LIMIT"),
        (True, TypeError, None),
        (False, TypeError, None),
        ("20", TypeError, None),
        (20.5, TypeError, None),
    ],
)
def test_a_limit_outside_the_bounded_page_size_refuses(
    limit: Any, error: type[Exception], reason: str | None
) -> None:
    http = MagicMock()
    with pytest.raises(error) as caught:
        Api(http).search_scenes(*BOX, WINDOW, limit)
    if reason is not None:
        assert caught.value.reason == reason
    http.get.assert_not_called()


# spec: CONN-EARTH-OBSERVATION-MCP-R002
@pytest.mark.spec("CONN-EARTH-OBSERVATION-MCP-R002")
def test_the_declared_source_maps_onto_the_coverage_volume_class() -> None:
    entries = _source_entries(SOURCES)
    assert len(entries) == 1
    entry = entries[0]

    assert entry["source_id"] == "earth_obs_stac_scenes"
    assert entry["record_type"] == "CoverageVolume"
    assert entry["records_path"] == "features"
    assert entry["id_field"] == "id"
    assert entry["title_field"] == "properties.datetime"
    assert entry["tool"] == "earth_observation_search_scenes"
    assert entry["mapping"]["ontology_class"] == "CoverageVolume"
    assert entry["mapping"]["fields"] == {"registeredMark": "id"}


# spec: CONN-EARTH-OBSERVATION-MCP-R003
@pytest.mark.spec("CONN-EARTH-OBSERVATION-MCP-R003")
def test_the_ontology_declares_only_sync_bookkeeping() -> None:
    body = (PKG / "ontology" / "earth-observation.ttl").read_text(encoding="utf-8")

    assert ":EarthObservationSyncRun a owl:Class" in body
    assert "rdfs:subClassOf core:Event" in body
    for domain_class in (
        ":CoverageVolume a",
        ":Camera a",
        ":EarthquakeEvent a",
        ":Fix a",
        ":Person a",
    ):
        assert domain_class not in body, f"the connector redeclares {domain_class}"


# spec: CONN-EARTH-OBSERVATION-MCP-R004
@pytest.mark.spec("CONN-EARTH-OBSERVATION-MCP-R004")
def test_the_connector_never_tracks_a_person() -> None:
    for entry in _source_entries(SOURCES):
        assert "person" not in entry["record_type"].lower()
        assert "person" not in entry["mapping"]["ontology_class"].lower()
    for location in LOCATIONS:
        assert all("person" not in held.lower() for held in location.holds)
    body = (PKG / "ontology" / "earth-observation.ttl").read_text(encoding="utf-8")
    assert ":Person" not in body
