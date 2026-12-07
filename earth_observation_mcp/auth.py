"""The one place the earth-observation client is declared, from SDK components."""

from scion_sdk.auth.declare import NoAuth, client_factory

from .api_client import Api

# The STAC scene catalog is a public document: no outbound authentication.
# Auth scheme, TLS profile, delegation, retries and credential rotation are
# SDK components. EARTH_OBSERVATION_BASE_URL names the STAC API base
# (https://earth-search.aws.element84.com/v1).
_http = client_factory(
    url_env="EARTH_OBSERVATION_BASE_URL",
    auth=NoAuth(),
    tls="earth-observation",
    delegation=False,
)


def get_client() -> Api:
    """Return the earth-observation client over the SDK-governed HTTP client."""
    return Api(_http())
