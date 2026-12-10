# Contract — Source-ingest class resolver

Provider: scion-sdk SCION-SOURCE-INGEST-R018
Consumer: earth-observation-mcp CONN-EARTH-OBSERVATION-MCP-R002

## Wire shape

The resolver `scion_sdk.geospatial.resolve_ontology_class` accepts the twenty geospatial-v1 classes. The declaration `source_meta(..., ontology_class="CoverageVolume")` names one of them.

## Refusal codes

none. The connector names a class inside the geospatial-v1 set.

## Authoritative types

- `earth_observation_mcp/connector_sources.py::SOURCES` and `SCHEMA_VERSION`.

## Test vectors

- `tests/test_api_client.py::test_the_declared_source_maps_onto_the_coverage_volume_class`
