"""What the earth-observation surface declares: tool use, links, data locations and roles.

The SDK serves these as the `ontology://` contracts resource and answers "how
do I do task X" from them. Every tool is called by a step and named by a link.
The location holds the medulla geospatial-v1 class the stream maps onto
(:CoverageVolume, MEDULLA-GEOSPATIAL-R001); the connector's own ontology
declares only its sync-lifecycle bookkeeping (CONN-EARTH-OBSERVATION-MCP-R003).
"""

from scion_sdk.surface_contracts import (
    BusinessRole,
    DataLocation,
    Refusal,
    SurfaceLink,
    ToolStep,
    ToolUseContract,
)

CONTRACTS = (
    ToolUseContract(
        "search-scenes",
        (
            ToolStep(
                "earth_observation_search_scenes",
                params=("west", "south", "east", "north", "datetime_range", "limit"),
                result=("features",),
                refusals=(
                    Refusal(
                        "OUT_OF_RANGE_COORDINATE",
                        "a box corner is outside its latitude or longitude range",
                    ),
                    Refusal(
                        "INVERTED_BOX",
                        "the box west edge exceeds its east edge",
                    ),
                    Refusal(
                        "BAD_DATETIME_RANGE",
                        "the datetime range is not a STAC start/end interval of two instants",
                    ),
                    Refusal(
                        "BAD_LIMIT",
                        "the limit is outside the bounded STAC page size",
                    ),
                ),
            ),
        ),
    ),
)
LINKS = (
    SurfaceLink(
        "search-scenes",
        tools=("earth_observation_search_scenes",),
        prompts=("earth-observation-operator", "earth-observation-steward"),
        skills=("earth-observation-operations",),
    ),
)
LOCATIONS = (
    DataLocation(
        "earth_obs_stac_scenes",
        ("CoverageVolume",),
        "EARTH_OBSERVATION_BASE_URL",
        "earth_observation_search_scenes",
        federation_key="id",
    ),
)
ROLES = (BusinessRole("steward", tasks=("search-scenes",)),)
