# CONN-EARTH-OBSERVATION-MCP — Research

Governing spec: [spec.md](spec.md). Plan: [plan.md](plan.md).

## Grounding

- Entry point: `pyproject.toml:21` binds the console script `earth-observation-mcp` to `scion_sdk.cli:serve`.
- Entry point: `pyproject.toml:25` binds the connector entry point to `earth_observation_mcp/__init__.py:8` (`connector`).
- Caller: the SDK serves `Api.search_scenes` at `earth_observation_mcp/api_client.py:71` as one tool.
- Caller: `earth_observation_mcp/auth.py:19` (`get_client`) builds the `Api` over the SDK client from `earth_observation_mcp/auth.py:11`.
- Caller: the SDK `load_declaration` reads `earth_observation_mcp/connector_sources.py:26` (`SOURCES`).
- Data store: none at runtime. `earth_observation_mcp/api_client.py:32` fixes the collection `sentinel-2-l2a`.
- Data store: `earth_observation_mcp/ontology/earth-observation.ttl:19` declares `EarthObservationSyncRun`.
- Contract: `earth_observation_mcp/connector_contracts.py:29`, `:33`, `:37` and `:41` declare the four refusals.
- Contract: `earth_observation_mcp/connector_contracts.py:57` declares the data location.
- Contract: `contracts/geospatial-mapping.md:1` and `contracts/source-ingest-resolver.md:1` name the two seams.
- Guard: `earth_observation_mcp/api_client.py:41` (`_coordinate`), `:54` (`_instant`) and `:37` (limit bounds).
- Existing row: `CONN-EARTH-OBSERVATION-MCP-R001`, `CONN-EARTH-OBSERVATION-MCP-R002`, `CONN-EARTH-OBSERVATION-MCP-R003` and `CONN-EARTH-OBSERVATION-MCP-R004`.
- Cross-repo row: `MEDULLA-GEOSPATIAL-R001` (vocabulary and ethics line) and `MEDULLA-GEOSPATIAL-R002` (shapes).
- Cross-repo row: `MEDULLA-GEOSPATIAL-R005` (retention window) and `SCION-SOURCE-INGEST-R001` (source lifecycle).
- Cross-repo row: `SCION-SOURCE-INGEST-R018` (class resolver).

## Assumptions

- A-1: The catalog is public and needs no key. Status: resolved-by-fact `earth_observation_mcp/auth.py:13`. Decision: use `NoAuth`.
- A-2: One page of 1 to 100 items fits the read. Status: decided D-1. Decision: refuse other limits, and leave paging to the SDK source lifecycle.
- A-3: A plain GET serves the search. Status: resolved-by-fact `earth_observation_mcp/api_client.py:125`. Decision: send the filters as query parameters.
- A-4: The engine derives the footprint geometry. Status: resolved-by-fact `earth_observation_mcp/connector_sources.py:1`. Decision: declare the catalog mark `registeredMark` only.
- A-5: A naive datetime is ambiguous. Status: resolved-by-fact `earth_observation_mcp/api_client.py:60`. Decision: refuse it.
- A-6: `CoverageVolume` is a geospatial-v1 class. Status: resolved-by-fact `earth_observation_mcp/connector_sources.py:34`. Decision: map through the hint.

## Gap sweep

- crud: n/a: the surface is read-only and has no create, update or delete path
- consumers: CONN-EARTH-OBSERVATION-MCP-R001
- config: CONN-EARTH-OBSERVATION-MCP-R001
- docs: CONN-EARTH-OBSERVATION-MCP-R001
- observability: n/a: the SDK serves traces and metrics for each tool call, and the connector adds none
- security-privacy: CONN-EARTH-OBSERVATION-MCP-R004
- performance: CONN-EARTH-OBSERVATION-MCP-R001
- deploy: n/a: the SDK serves the connector and the service repository path deploys it
- non-goals: CONN-EARTH-OBSERVATION-MCP-R002

## Contradictions

- same-repo: none found against the rows of this repository
- cross-repo-index: none found; the index is absent locally, so the cited rows are checked by name only
- constitution: none found
- ecosystem-boundaries: none found; medulla owns the footprint and retention, and the SDK owns paging
- C-1: The service deploy note names `EARTH_OBSERVATION_TOKEN`, while the code uses `NoAuth` and reads no token. Resolution: decided D-2. Decision: the code is the fact, and the service note needs a fix in its own repository.

## Alternatives

- Declare a second domain class in the connector ontology. Rejected: medulla owns `CoverageVolume`, and a copy drifts.
- Compute the footprint geometry in the connector. Rejected: the engine derives it at certification with the method named.
- Search with a JSON POST. Rejected: a browser caller needs a preflight on every POST search.
- Page inside the tool. Rejected: paging belongs to the SDK source lifecycle with durable receipts.
- Add a single-item fetch now. Rejected: no caller reads it yet.

## Decisions

- D-1: One page of 1 to 100 items is the read, and the SDK source lifecycle owns paging.
- D-2: The code is the fact for the token, and the service note needs its own fix.
- D-3: The connector keeps the contract codes as declared names and raises plain exceptions, because the SDK offers no code mapping. (Superseded by CONN-EARTH-OBSERVATION-MCP-R005: SDK 0.16 ships `RefusalError`, so the declared refusals now ride the typed-refusal exception and carry their codes.)
- D-4: The south-above-north case stays a non-goal, because no spec row asks for a south-north guard.
- D-5: The resolver claim rests on the connector source docstring and the cross-repo row, and the cross-repo index checks it later.

## SDK refusal mapping

Fact: the SDK invokes an `Api` method with no exception handler (`scion_sdk/mcp/_method_invoke.py:98-137`). The served middleware stack puts `TypedRefusalErrorHandlingMiddleware` first (`scion_sdk/mcp/middleware.py:125-128`). That class passes through only an exception with an integer `code` and a string `reason`, or a `PermissionError` (`scion_sdk/mcp/middleware.py:59-78`). A plain ValueError or TypeError falls to the stock handler, which returns the MCP error `-32602 Invalid params: <message>` (`fastmcp/server/middleware/error_handling.py:105-106`). The SDK reads `Refusal(code=...)` entries only to render the contract graph and to count declared refusals (`scion_sdk/surface_contracts/__init__.py:335-341`, `:565-570`). It maps no code onto a raised exception. The caller sees the message text and the invalid-params code, and never the contract code.

## Review

- Author: connector author agent
- Reviewer: independent reviewer agent
- R-1: The contract declares four refusal codes, yet the code raises plain ValueError or TypeError and the SDK never maps the codes. Closed by: decided D-3.
- R-2: The code checks the west and east edges only, so a south edge above the north edge passes. Closed by: decided D-4.
- R-3: The rows said the SDK client sets the request timeout, and no cited code shows it. Closed by: CONN-EARTH-OBSERVATION-MCP-R001.
- R-4: The row said the title field is the datetime or product, while the code maps `properties.datetime` only. Closed by: CONN-EARTH-OBSERVATION-MCP-R002.
- R-5: The contract text names `scion_sdk.geospatial.resolve_ontology_class`, which the installed SDK 0.15.1 does not contain. Closed by: decided D-5.
- The hosting rule and the digest reference implementation are owned in pipelines (PIPE-PAGES-R071): CONN-EARTH-OBSERVATION-MCP-R006 and CONN-EARTH-OBSERVATION-MCP-R007 consume them by reference; this connector commits the scene sources, the digest record and the README embed.
