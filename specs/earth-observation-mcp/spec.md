# CONN-EARTH-OBSERVATION-MCP — Earth Observation connector

Owner: earth-observation-mcp.

## Outcome

The earth-observation connector serves the Element 84 Earth Search STAC
scene-catalog surface over MCP: one read tool per catalog operation, and one
declared ingest source that maps each STAC item onto the medulla
geospatial-v1 `:CoverageVolume` class — so Sentinel-2 scene records enter the
world model through one vocabulary, with the Copernicus licence and the
source provenance on the evidence spine, and with no person as a subject
anywhere in the catalog.

"Draw a bbox, retrieve imagery" is the served use. The scene footprint
geometry is a derived coverage region: the STAC item's GeoJSON footprint
materializes engine-side at certification time as a `:CoverageVolume`
(`estimateKind` `derived`, the method named at certification — the mapping
contract's rule 3). The connector declares the catalog mark only and computes
no geometry of its own.

## Caller chain

A caller searches the scene catalog through the served tool
`earth_observation_search_scenes` (`earth_observation_mcp/api_client.py`); the
SDK serves one tool per `Api` method and the declared source
(`earth_observation_mcp/connector_sources.py`) through `connector://resources`.
Ingestion rides the SDK source lifecycle (SCION-SOURCE-INGEST-R001: bounded
extract, durable receipts, checkpoint advance); the retention window for this
scene catalog is a governed engine fact (MEDULLA-GEOSPATIAL-R005) — the
connector holds no retention code of its own.

## Cross-repo seams

- Binds the medulla contract `specs/geospatial-world-model/contracts/connector-geospatial-mapping.md`
  (MEDULLA-GEOSPATIAL-R001 vocabulary, MEDULLA-GEOSPATIAL-R002 shapes): the
  stream maps onto `:CoverageVolume`; it never redeclares a domain class.
  The derived footprint geometry carries `estimateKind` `derived` with the
  method named in its evidence (rule 3).
- Binds the scion-sdk contract `specs/scion-source-ingest/contracts/geospatial-live-feed.md`
  (SCION-SOURCE-INGEST-R018): the source declaration and the `ontology_class`
  hint follow the geospatial live-feed family convention, resolved against
  the twenty geospatial-v1 classes.

## Scope

In scope: the search operation, the source mapping, the prompts, skills and
ontology bookkeeping of the earth-observation surface.
Out of scope: COG and pixel reads (the surface names them as the engine's
follow-up; the God's Eye View layer reads the COGs browser-side, that
surface is not this connector), the single-item fetch by id (the God's Eye
View layer reads only the search endpoint; the operation lands when a caller
needs it), server start, tests of SDK behavior, version files, container
rendering and gates (the SDK and pipelines own them); the geospatial
vocabulary itself (medulla); the footprint math (the engine); retention
enforcement (the engine).

## Why a new spec

No spec in this repository owns the earth-observation operations, and no
connector spec owns the STAC scene-catalog surface. The geospatial vocabulary
this connector maps onto is owned by medulla (MEDULLA-GEOSPATIAL); the
adapter family convention is owned by scion-sdk (SCION-SOURCE-INGEST-R018).
This spec owns this connector's behavior against those contracts.
