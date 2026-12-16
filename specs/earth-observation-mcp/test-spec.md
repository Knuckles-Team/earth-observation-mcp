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
| T-008 | `CONN-EARTH-OBSERVATION-MCP-R006` | `tests/test_repo_video_source.py::test_the_video_source_shape_is_valid` |
| T-009 | `CONN-EARTH-OBSERVATION-MCP-R006` | `tests/test_repo_video_source.py::test_the_video_source_stays_inside_the_sentence_ceiling` |
| T-010 | `CONN-EARTH-OBSERVATION-MCP-R006` | `tests/test_repo_video_source.py::test_the_video_source_names_its_grounding` |
| T-011 | `CONN-EARTH-OBSERVATION-MCP-R006` | `tests/test_repo_video_source.py::test_the_video_source_holds_no_private_content` |
| T-012 | `CONN-EARTH-OBSERVATION-MCP-R007` | `tests/test_repo_video_source.py::test_the_scene_content_digest_matches_the_sources` |
| T-013 | `CONN-EARTH-OBSERVATION-MCP-R007` | `tests/test_repo_video_source.py::test_the_readme_links_the_video_by_release_asset_url` |
| T-014 | `CONN-EARTH-OBSERVATION-MCP-R008` | `tests/test_repo_video_source.py::test_the_video_source_shape_is_valid` |
| T-015 | `CONN-EARTH-OBSERVATION-MCP-R008` | `tests/test_repo_video_source.py::test_the_video_source_stays_inside_the_sentence_ceiling` |
| T-016 | `CONN-EARTH-OBSERVATION-MCP-R008` | `tests/test_repo_video_source.py::test_the_video_source_names_its_grounding` |
| T-017 | `CONN-EARTH-OBSERVATION-MCP-R008` | `tests/test_repo_video_source.py::test_the_video_source_holds_no_private_content` |
| T-018 | `CONN-EARTH-OBSERVATION-MCP-R009` | `tests/test_repo_video_source.py::test_the_scene_content_digest_matches_the_sources` |
| T-019 | `CONN-EARTH-OBSERVATION-MCP-R009` | `tests/test_repo_video_source.py::test_the_readme_links_the_video_by_release_asset_url` |

SDK-generated behavior tests (fleet name, content, ontology, source, startup,
version) run from the SDK pytest plugin in any environment that installs it;
this repository copies none of them.

## Failure modes

| Row | Invalid input | Missing dependency | Concurrency or race | Partial failure | Retry and idempotency | Timeout or limit | Authz boundary | Upgrade, migration, rollback |
|---|---|---|---|---|---|---|---|---|
| `CONN-EARTH-OBSERVATION-MCP-R001` | `CONN-EARTH-OBSERVATION-MCP-R001` (a bad corner, box, interval or limit raises before any request; the contract names the codes) | n/a: the SDK client factory owns a missing base URL | n/a: each search is stateless and holds no shared state | n/a: one search is one request, so no partial result exists | n/a: the search is a side-effect-free GET, safe to repeat | `CONN-EARTH-OBSERVATION-MCP-R001` (the limit is bounded to 1..100; the connector sets no timeout of its own) | n/a: the catalog is public and the surface is read-only | n/a: the connector stores nothing; the collection is fixed in code |
| `CONN-EARTH-OBSERVATION-MCP-R002` | n/a: the declaration takes no input | n/a: the declaration is static data | n/a: the declaration is immutable | n/a: the SDK source lifecycle owns receipts and checkpoints | n/a: loading is a pure read | n/a: the SDK source lifecycle owns bounded sweeps | n/a: the declaration holds no credential | `CONN-EARTH-OBSERVATION-MCP-R002` (the `ontology_class` hint carries the mapping, so a vocabulary move edits one declaration) |
| `CONN-EARTH-OBSERVATION-MCP-R003` | n/a: the ontology takes no input | n/a: the ontology is a bundled file | n/a: the ontology is immutable | n/a: the file loads whole or not at all | n/a: serving is a pure read | n/a: no I/O beyond the bundled file | n/a: the ontology holds no credential | `CONN-EARTH-OBSERVATION-MCP-R003` (the ontology declares no domain class, so a vocabulary move never changes stored data) |
| `CONN-EARTH-OBSERVATION-MCP-R004` | n/a: the boundary takes no input | n/a: the boundary needs no dependency | n/a: the declarations are immutable | n/a: the declarations load whole | n/a: serving is a pure read | n/a: no I/O | `CONN-EARTH-OBSERVATION-MCP-R004` (no served declaration names a person) | n/a: the boundary holds in every version |
| `CONN-EARTH-OBSERVATION-MCP-R005` | n/a: the row reads a manifest and a lock, it takes no input | n/a: the dependency set is fixed by pyproject.toml | n/a: resolution is single-threaded at build time | n/a: the manifest and the lock resolve whole or not at all | n/a: reading them is a pure read | n/a: no I/O beyond the local files | n/a: the row holds no credential | `CONN-EARTH-OBSERVATION-MCP-R005` (the bound test fails when a pin leaves the 0.16 line or the lock resolves another line) |
| `CONN-EARTH-OBSERVATION-MCP-R006` | `CONN-EARTH-OBSERVATION-MCP-R006` (an empty sentence or a broken palette color refuses, named by the bound test) | n/a: the bound test reads no external service | n/a: one test process reads the files | n/a: validation refuses before any upload | n/a: the suite reruns identically | n/a: the suite bounds the run | n/a: the test reads the checkout only | n/a: no state persists between releases |
| `CONN-EARTH-OBSERVATION-MCP-R007` | `CONN-EARTH-OBSERVATION-MCP-R007` (a stale digest refuses before any upload) | n/a: the README holds a plain release URL | n/a: one release cuts per version | n/a: a missing asset fails the release procedure | n/a: cutting the release is idempotent | n/a: the release procedure bounds the run | n/a: only the owner cuts a release | n/a: a removed release fails the embed check |
| `CONN-EARTH-OBSERVATION-MCP-R008` | `CONN-EARTH-OBSERVATION-MCP-R008` (an empty sentence or a broken palette color refuses, named by the bound test) | n/a: the bound test reads no external service | n/a: one test process reads the files | n/a: validation refuses before any upload | n/a: the suite reruns identically | n/a: the suite bounds the run | n/a: the test reads the checkout only | n/a: no state persists between releases |
| `CONN-EARTH-OBSERVATION-MCP-R009` | `CONN-EARTH-OBSERVATION-MCP-R009` (a stale digest refuses before any upload) | n/a: the README holds a plain release URL | n/a: one release cuts per version | n/a: a missing asset fails the release procedure | n/a: cutting the release is idempotent | n/a: the release procedure bounds the run | n/a: only the owner cuts a release | n/a: a removed release fails the embed check |

## Row test entries

- `CONN-EARTH-OBSERVATION-MCP-R008`: `tests/test_repo_video_source.py::test_the_video_source_shape_is_valid` (with the ceiling, grounding and privacy tests beside it): the committed source validates against its shape, stays inside the sentence ceiling, names the document each sentence echoes, and holds no private content.
- `CONN-EARTH-OBSERVATION-MCP-R009`: `tests/test_repo_video_source.py::test_the_scene_content_digest_matches_the_sources` (with the release-asset embed test beside it): the recorded scene content digest matches the committed scene sources, and the README links the video by release asset URL.

- `CONN-EARTH-OBSERVATION-MCP-R006`: `tests/test_repo_video_source.py::test_the_video_source_shape_is_valid` (with the ceiling, grounding and privacy tests beside it): the committed source validates against its shape, stays inside the sentence ceiling, names the document each sentence echoes, and holds no private content.
- `CONN-EARTH-OBSERVATION-MCP-R007`: `tests/test_repo_video_source.py::test_the_scene_content_digest_matches_the_sources` (with the release-asset embed test beside it): the recorded scene content digest matches the committed scene sources, and the README links the video by release asset URL.

- `CONN-EARTH-OBSERVATION-MCP-R005`: `tests/test_scion_0_16.py::test_the_scion_sdk_0_16_line_is_served` — parses pyproject.toml, asserts every scion-sdk requirement holds >=0.16.0,<0.17, reads uv.lock for a resolved 0.16.x scion-sdk, and imports the SDK RefusalError the served refusals ride on.
