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

## Cross-connector use cases

The onboarding video family follows the fleet's shared video pattern: every connector commits its own narration source and digest record, the explainer-video production skill renders it offline, and the hosting rule owned in pipelines publishes it as a release asset. The competency questions below answer the family's own surface; no cross-connector join enters the source.

### CQ-1 What does the connector video state?

- Join keys: none — the narration source joins no ontology classes; the scene content digest is the family's only identity.
- OWL: none — the family declares no properties and enters no vocabulary; the words are prose, not triples.
- SHACL: none — no shapes are declared; the bound test holds the JSON shape and the sentence ceilings instead.
- UQL: none — no graph queries exist; the surface is the README embed and the release asset.
- Source: `docs/video/script.json` — one sentence per beat; every sentence echoes a beat of this repository's README and the bound test proves the grounding.

### CQ-2 Where does the video publish and who hosts it?

- Join keys: none — publication joins no classes; the release asset URL is the stable identity.
- OWL: none — the hosting rule declares no ontology; it is a publication policy.
- SHACL: none — the release procedure gates the assets, not a graph; the bound test holds the embed vectors.
- UQL: none — no graph queries exist; consumers read the README link.
- Hosting rule: pipelines' video hosting rule (cited in prose above) — the video publishes as a release asset of the dedicated immutable `video-<version>` release; the Pages deploy carries zero video bytes.

### CQ-3 When does the video re-render?

- Join keys: none — the re-render rule keys on the scene content digest alone.
- OWL: none — the digest is a hash of the committed JSON, not an ontology record.
- SHACL: none — the digest check in the bound test is the only shape the record holds.
- UQL: none — no graph queries exist; the suite reads the record directly.
- Digest: the scene content digest recorded in `docs/video/digest.json` is the SHA-256 of the canonical JSON of the two scene sources, hashed in name order.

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

## User Scenarios & Testing

### User Story 1 - Draw a box, retrieve imagery (Priority: P1)

An analyst agent searches recent Sentinel-2 scenes over a map box. It uses the scene records to decide which imagery to fetch.

**Given** a box whose west edge does not pass its east edge, a start/end interval of two timezone-aware instants and a limit of 1 to 100, **When** the agent calls `earth_observation_search_scenes`, **Then** the result holds one bounded page of STAC items.

**Given** a box corner outside its range, **When** the agent calls the tool, **Then** the call raises a ValueError that the contract names `OUT_OF_RANGE_COORDINATE`, and it sends no request.

**Given** a box whose west edge passes its east edge, **When** the agent calls the tool, **Then** the call raises a ValueError that the contract names `INVERTED_BOX`.

**Given** a naive or malformed datetime range, **When** the agent calls the tool, **Then** the call raises a ValueError that the contract names `BAD_DATETIME_RANGE`.

**Given** a limit outside 1 to 100, **When** the agent calls the tool, **Then** the call raises a ValueError that the contract names `BAD_LIMIT`.

### User Story 2 - Scenes enter the world model through one vocabulary (Priority: P2)

A graph owner wants each scene to land as one coverage fact. The owner wants no second copy of the domain class.

**Given** the source declaration, **When** the SDK loads it, **Then** the stream `earth_obs_stac_scenes` maps each item onto `CoverageVolume`.

**Given** the connector ontology, **When** the SDK serves it, **Then** it declares only the sync-run class and its stream property.

### User Story 3 - Imagery is data, never people (Priority: P2)

A privacy reviewer checks that the connector tracks no natural person.

**Given** the source, data locations and ontology, **When** the reviewer reads them, **Then** none maps onto a person class.

### Edge Cases

- A box with its west edge equal to its east edge passes the guard.
- A datetime range with a start after its end raises the `BAD_DATETIME_RANGE` ValueError.
- A boolean or non-integer limit raises a TypeError.
- A box with its south edge above its north edge passes the guard, because the code checks the west and east edges only.
- More scenes than one page exist: the connector returns one page, and the SDK source lifecycle pages beyond it.

## Requirements

- **FR-001**: The connector serves one search tool with guarded parameters. Rows: CONN-EARTH-OBSERVATION-MCP-R001.
- **FR-002**: The connector declares one stream that maps scenes onto `CoverageVolume`. Rows: CONN-EARTH-OBSERVATION-MCP-R002.
- **FR-003**: The connector ontology declares sync bookkeeping only. Rows: CONN-EARTH-OBSERVATION-MCP-R003.
- **FR-004**: The connector models scene records and never a person. Rows: CONN-EARTH-OBSERVATION-MCP-R004.

## Success Criteria

- **SC-001**: A valid search returns at most 100 items, and an invalid parameter sends zero requests. Rows: CONN-EARTH-OBSERVATION-MCP-R001.
- **SC-002**: The declared source set holds 1 stream and the ontology holds 1 class. Rows: CONN-EARTH-OBSERVATION-MCP-R002, CONN-EARTH-OBSERVATION-MCP-R003.
- **SC-003**: Zero served declarations map onto a person class. Rows: CONN-EARTH-OBSERVATION-MCP-R004.

## Assumptions

- The Earth Search STAC API serves the collection `sentinel-2-l2a` through a public `GET /search`.
- The SDK serves one tool per `Api` method and owns the client. The SDK also serves a ValueError or TypeError as an invalid-params error without the contract code.
- The engine derives the footprint geometry at certification; the connector computes none.

Cross-repo ID: PIPE-PAGES-R071 (pipelines' video hosting rule — the release-asset publication of CONN-EARTH-OBSERVATION-MCP-R007; it resolves against pipelines' main when its hosting PR merges).
