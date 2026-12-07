# CONN-EARTH-OBSERVATION-MCP — Plan

## Architecture

`earth_observation_mcp/api_client.py` holds one method per STAC operation
with the parameter guards on the box, the datetime interval and the page
limit. `earth_observation_mcp/auth.py` builds the client from SDK components
(`NoAuth` — the catalog is a public document). The SDK `Connector` and `run`
entry serve one tool per method, the prompts, skills, ontology resources and
the source declaration.

## Interfaces

Entry point `scion_sdk.connector`: `earth-observation-mcp = "earth_observation_mcp:connector"`.
Settings: `EARTH_OBSERVATION_BASE_URL` — the STAC API base
(`https://earth-search.aws.element84.com/v1`, Element 84 Earth Search). Tools:
`earth_observation_search_scenes`. Source: `earth_obs_stac_scenes` →
`CoverageVolume` (geospatial-v1).

## Reuse

Auth, TLS, delegation and retries: `scion_sdk.auth.client_factory`. Paging and
bounded extract: the SDK source lifecycle. The geospatial vocabulary and its
shapes: medulla geospatial-v1 (MEDULLA-GEOSPATIAL-R001/R002). The adapter
family convention: scion-sdk SCION-SOURCE-INGEST-R018/R018.1. The COG and
pixel reads: the engine's follow-up — out of this connector, which serves the
scene catalog and names the searches.

## Decisions

- One read tool per catalog operation: the search endpoint is the only STAC
  operation the God's Eye View layer reads; a single-item fetch lands when a
  caller needs it, not before.
- The parameter guards refuse before any request: box ranges, box
  orientation, the STAC interval shape and the bounded page size. The limit
  mirrors the GEV page size (1..100); paging beyond one page is the SDK
  lifecycle's bounded extract, never a second cursor here.
- GET, not POST: the GEV layer queries the STAC search with a plain GET,
  because a JSON POST needs a CORS preflight on every search.
- The footprint geometry is derived engine-side at certification
  (`estimateKind` `derived`, mapping contract rule 3); the connector
  declares the catalog mark only and computes no geometry.
- Bookkeeping-only ontology: the connector declares `EarthObservationSyncRun`,
  never a second copy of `CoverageVolume` (the medulla mapping contract).
- No retention code: the window fact is governed engine-side (R005).
- Public documents need no token: `NoAuth`, no secret in source or config.

## Geospatial mapping

The stream rolls up onto medulla's geospatial-v1 `:CoverageVolume` through
the `ontology_class` hint in `earth_observation_mcp/connector_sources.py`;
the package ontology holds only this connector's sync-lifecycle bookkeeping
and never redeclares a domain class. Binding contracts: medulla
`specs/geospatial-world-model/contracts/connector-geospatial-mapping.md` and
scion-sdk `specs/scion-source-ingest/contracts/geospatial-live-feed.md`.
