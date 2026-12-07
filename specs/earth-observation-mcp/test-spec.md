# CONN-EARTH-OBSERVATION-MCP — Test specification

| Test ID | Requirement | Proving test |
|---|---|---|
| T-001 | `CONN-EARTH-OBSERVATION-MCP-R001` | `tests/test_api_client.py::test_scene_search_reads_the_stac_search` |
| T-002 | `CONN-EARTH-OBSERVATION-MCP-R001` | `tests/test_api_client.py::test_a_box_outside_the_coordinate_ranges_or_inverted_refuses` |
| T-003 | `CONN-EARTH-OBSERVATION-MCP-R001` | `tests/test_api_client.py::test_a_datetime_range_that_is_not_an_instant_interval_refuses` |
| T-004 | `CONN-EARTH-OBSERVATION-MCP-R001` | `tests/test_api_client.py::test_a_limit_outside_the_bounded_page_size_refuses` |
| T-005 | `CONN-EARTH-OBSERVATION-MCP-R002` | `tests/test_api_client.py::test_the_declared_source_maps_onto_the_coverage_volume_class` |
| T-006 | `CONN-EARTH-OBSERVATION-MCP-R003` | `tests/test_api_client.py::test_the_ontology_declares_only_sync_bookkeeping` |
| T-007 | `CONN-EARTH-OBSERVATION-MCP-R004` | `tests/test_api_client.py::test_the_connector_never_tracks_a_person` |

SDK-generated behavior tests (fleet name, content, ontology, source, startup,
version) run from the SDK pytest plugin in any environment that installs it;
this repository copies none of them.
