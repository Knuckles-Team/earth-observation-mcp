# CONN-EARTH-OBSERVATION-MCP — Plan

Governing spec: [spec.md](spec.md). Rows: [requirements.md](requirements.md).

## Summary

`earth_observation_mcp/api_client.py` holds one method per STAC operation, with guards on the box, the datetime interval and the page limit. `earth_observation_mcp/auth.py` builds the client from SDK components (`NoAuth`, because the catalog is public). `earth_observation_mcp/connector_sources.py` declares one stream that maps each STAC item onto the geospatial-v1 `CoverageVolume` class through the `ontology_class` hint. The SDK `Connector` and `run` entry serve one tool per method, the prompts, skills, ontology resources and the source declaration.

## Technical Context

- **Language/Version**: Python 3.12 or newer (the repository standard).
- **Primary Dependencies**: `scion-sdk` (connector, auth, ingest declaration) and `fastmcp` through the SDK.
- **Storage**: none at runtime.
- **Testing**: `pytest` with a mock HTTP client in `tests/test_api_client.py`; 60 s per-test timeout in `pytest.ini`.
- **Target Platform**: Linux console script over stdio, plus the published container image.
- **Project Type**: connector library with a console entry point.
- **Performance Goals**: one request per search; the connector sets no timeout of its own.
- **Constraints**: read-only; limit 1 to 100; collection fixed to `sentinel-2-l2a`; no credential.
- **Scale/Scope**: one tool, one source stream, one ontology class.

## Constitution Check

- R-I. One external system: pass. The connector wraps the Earth Search STAC catalog only.
- R-II. One tool per API operation: pass. `search_scenes` is the one operation and the one tool.
- R-III. The SDK is the only dependency: pass. Auth, TLS, retries and paging come from SDK components.
- Organization limits: pass. The connector sets no numeric limit of its own.

## Project Structure

```text
earth_observation_mcp/
  __init__.py             existing: the Connector value
  api_client.py           existing: Api.search_scenes and the guards
  auth.py                 existing: SDK client factory, NoAuth
  connector_contracts.py  existing: tool contract, refusals, data location
  connector_sources.py    existing: the CoverageVolume source
  ontology/earth-observation.ttl  existing: sync bookkeeping ontology
  prompts/ skills/        existing: served content
tests/test_api_client.py  existing: all bound tests
```

## Phase 0: Research

Unknowns existed and are resolved in [research.md](research.md): the page bound, the GET method and the footprint ownership.

## Phase 1: Design

Written to [quickstart.md](quickstart.md) (the served proof path) and [contracts/](contracts/) (the two seams).

1. **Owner.** This repository owns every row. Medulla owns the vocabulary and the footprint maths; the SDK owns the resolver and the source lifecycle.
2. **Cohesion.** The guards live beside the one read they protect. The source declaration and the ontology change for other reasons and stay apart.
3. **Dependency direction.** Package code imports the SDK and the standard library only.
4. **Interface depth.** The public surface is one `Api` method. The guards `_coordinate` and `_instant` stay private. Interface depth adds none.
5. **Special cases.** The corner check runs uniformly over the four corners. No branch patches one symptom.
6. **State.** none: the connector holds no lifecycle. The sync-run class in the ontology is bookkeeping the SDK owns.
7. **Environment.** The deployment varies `EARTH_OBSERVATION_BASE_URL`. `earth_observation_mcp/auth.py` is the one configuration reader.

Decisions:

- One read tool per catalog operation. The search endpoint is the only operation the first caller reads.
- The guards refuse before any request. Paging beyond one page belongs to the SDK source lifecycle.
- The search is a plain GET, because a JSON POST needs a preflight on every browser search.
- The engine derives the footprint at certification. The connector declares the catalog mark only.
- The ontology holds bookkeeping only, never a second copy of `CoverageVolume`.
- The connector holds no retention code. The engine owns the window.
- The public catalog needs no token, so the client uses `NoAuth`.

## Phase 2: Task approach

Producer first: the search tool (T001), then the source (T002) and the ontology (T003), then the ethics boundary (T004). Each task lands with its bound test.

## Complexity Tracking

none. The check passed.

## Build contract

Gates: `ruff`, `pytest -q` with the 60 s per-test timeout, and the pre-commit wave of `.pre-commit-config.yaml`. Code shapes: one `Api` method per operation, declarations as data, no copy of an SDK capability.

## Production caller chain

Console script `earth-observation-mcp` (`pyproject.toml:21`) starts `scion_sdk.cli:serve`. It loads `earth_observation_mcp/__init__.py::connector` through the entry point at `pyproject.toml:25`. The SDK serves `Api.search_scenes` at `earth_observation_mcp/api_client.py:71`. Each call builds the client through `earth_observation_mcp/auth.py::get_client`. The SDK reads the source from `earth_observation_mcp/connector_sources.py:26`.

## Cross-repo seams

- `MEDULLA-GEOSPATIAL-R001`, owned by medulla: the vocabulary seam. This repository's row is `CONN-EARTH-OBSERVATION-MCP-R002`. See [contracts/geospatial-mapping.md](contracts/geospatial-mapping.md).
- `SCION-SOURCE-INGEST-R018`, owned by scion-sdk: the resolver seam. This repository's row is `CONN-EARTH-OBSERVATION-MCP-R002`. See [contracts/source-ingest-resolver.md](contracts/source-ingest-resolver.md).
