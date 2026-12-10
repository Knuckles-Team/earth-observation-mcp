"""MCP connector for the Earth-observation STAC scene catalog."""

from scion_sdk.connector import Connector

from .api_client import Api
from .auth import get_client

connector = Connector(
    api=Api,
    get_client=get_client,
    instructions=(
        "Operate the Earth-observation STAC catalog. Search the scene "
        "catalog by box and time window; the catalog is a public document — "
        "never invent a scene the search does not return."
    ),
)
