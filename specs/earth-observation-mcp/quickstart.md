# CONN-EARTH-OBSERVATION-MCP — Quickstart

Governing spec: [spec.md](spec.md). The served proof is `tests/test_api_client.py::test_the_declared_source_maps_onto_the_coverage_volume_class`.

## Configure

1. Install the package with `uv sync`.
2. Set `EARTH_OBSERVATION_BASE_URL` to the STAC API base URL. The catalog is public, so no key is needed.

## Serve

The console script `earth-observation-mcp` starts the connector. It serves `earth_observation_search_scenes` and the declared source `earth_obs_stac_scenes`.

## Prove

Run `uv run pytest -q tests/test_api_client.py`. The tests use a mock HTTP client and need no network.
