"""The Earth-observation STAC operations. The SDK serves one MCP tool per public method.

Element 84 Earth Search (earth-search.aws.element84.com/v1) serves the
Sentinel-2 L2A scene catalog as a STAC API: one public search endpoint
(`GET /search`) queried per bounding box with a datetime window. The God's
Eye View recent-imagery layer queries that endpoint per bbox with a 30-day
window and bounded paging (a plain GET, because a JSON POST needs a CORS
preflight on every search); this connector mirrors that bounded shape —
the served use is "draw a bbox, retrieve imagery".

The catalog is a public document — read-only, no authentication, no write
path. Each STAC item becomes one :CoverageVolume fact of the medulla
geospatial-v1 vocabulary through the declared source mapping
(:mod:`earth_observation_mcp.connector_sources`): the scene footprint
geometry is a derived coverage region materialized engine-side at
certification time (the mapping contract's rule 3), so the connector
declares the catalog mark only and computes no geometry. COG and pixel
reads are out of this landing — the surface names them as the engine's
follow-up (CONN-EARTH-OBSERVATION-MCP-R001/R002).
"""

from __future__ import annotations

import math
from datetime import datetime
from typing import Any

from scion_sdk.exceptions import RefusalError

# The one STAC operation the God's Eye View layer reads: the search endpoint.
SEARCH_PATH = "/search"

# The landed collection: Sentinel-2 L2A on Element 84 Earth Search.
COLLECTION = "sentinel-2-l2a"

# The bounded page size the GEV layer reads (its PAGE_SIZE): one search
# answer is one bounded page; paging beyond it is the SDK source lifecycle's
# bounded extract, never a second cursor here.
_LIMIT_MIN = 1
_LIMIT_MAX = 100


def _coordinate(name: str, value: Any, low: float, high: float) -> float:
    """One bounding-box corner as a finite number inside its range."""
    try:
        number = float(value)
    except (TypeError, ValueError):
        raise ValueError(f"{name} {value!r} is not a coordinate") from None
    if not math.isfinite(number):
        raise ValueError(f"{name} {value!r} is not a finite coordinate")
    if not low <= number <= high:
        raise RefusalError(
            "OUT_OF_RANGE_COORDINATE", f"{name} {number} is outside {low}..{high}"
        )
    return number


def _instant(text: str) -> datetime:
    """One end of the STAC datetime interval: a real, timezone-aware instant."""
    try:
        moment = datetime.fromisoformat(text.strip())
    except ValueError:
        raise RefusalError(
            "BAD_DATETIME_RANGE", f"the datetime {text!r} is not an ISO-8601 instant"
        ) from None
    if moment.tzinfo is None:
        raise RefusalError(
            "BAD_DATETIME_RANGE",
            f"the datetime {text!r} is naive; the window needs instants",
        )
    return moment


class Api:
    """One method per Earth-observation STAC operation."""

    def __init__(self, http: Any) -> None:
        self._http = http

    def search_scenes(
        self,
        west: float,
        south: float,
        east: float,
        north: float,
        datetime_range: str,
        limit: int,
    ) -> dict[str, Any]:
        """GET /search: read the Sentinel-2 scene catalog over one box and window.

        `west`, `south`, `east`, `north` bound the box (longitudes -180..180,
        latitudes -90..90, the west edge never past the east edge);
        `datetime_range` is the STAC interval `start/end` of two
        timezone-aware instants; `limit` is bounded to the STAC page size
        (1..100). Read-only: the catalog is a public document, and a value
        outside a guard refuses before any request.
        """
        corners = (
            ("west", west, -180.0, 180.0),
            ("south", south, -90.0, 90.0),
            ("east", east, -180.0, 180.0),
            ("north", north, -90.0, 90.0),
        )
        checked = {
            name: _coordinate(name, value, low, high)
            for name, value, low, high in corners
        }
        if checked["west"] > checked["east"]:
            raise RefusalError(
                "INVERTED_BOX",
                f"the box west edge {checked['west']} exceeds its east edge {checked['east']}",
            )
        parts = str(datetime_range).split("/")
        if len(parts) != 2:
            raise RefusalError(
                "BAD_DATETIME_RANGE",
                f"the datetime range {datetime_range!r} is not a STAC start/end interval",
            )
        start = _instant(parts[0])
        end = _instant(parts[1])
        if start > end:
            raise RefusalError(
                "BAD_DATETIME_RANGE", "the datetime range starts after it ends"
            )
        if isinstance(limit, bool) or not isinstance(limit, int):
            raise TypeError(f"the limit {limit!r} is not a page count")
        if not _LIMIT_MIN <= limit <= _LIMIT_MAX:
            raise RefusalError(
                "BAD_LIMIT",
                f"the limit {limit} is outside the bounded page size {_LIMIT_MIN}..{_LIMIT_MAX}",
            )
        params = {
            "collections": COLLECTION,
            "bbox": f"{checked['west']},{checked['south']},{checked['east']},{checked['north']}",
            "datetime": str(datetime_range).strip(),
            "limit": limit,
            "sortby": "-properties.datetime",
        }
        return self._http.get(SEARCH_PATH, params=params).json()
