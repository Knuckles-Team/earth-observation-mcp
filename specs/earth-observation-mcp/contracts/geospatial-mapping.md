# Contract — Geospatial vocabulary mapping

Provider: medulla MEDULLA-GEOSPATIAL-R001
Consumer: earth-observation-mcp CONN-EARTH-OBSERVATION-MCP-R002

## Wire shape

The stream `earth_obs_stac_scenes` reads the `features` path of the STAC search result. Each item maps onto `CoverageVolume` through the `ontology_class` hint. The field `registeredMark` carries the item `id`. The engine derives the footprint geometry.

## Refusal codes

none. The connector declares the mapping and refuses nothing at this seam.

## Authoritative types

- `earth_observation_mcp/connector_sources.py::SOURCES` holds the declaration.
- `earth_observation_mcp/ontology/earth-observation.ttl` holds the sync-run class only.

## Test vectors

- `tests/test_api_client.py::test_the_declared_source_maps_onto_the_coverage_volume_class`
- `tests/test_api_client.py::test_the_ontology_declares_only_sync_bookkeeping`
