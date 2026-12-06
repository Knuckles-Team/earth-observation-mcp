"""Declared data sources: typed data the SDK reads with `load_declaration`.

The earth-observation stream maps onto the medulla geospatial-v1 vocabulary:
one STAC scene becomes one :CoverageVolume (MEDULLA-GEOSPATIAL-R001) through
the `ontology_class` hint, never by re-declaring the class here. The declared
field carries the catalog mark alone (:registeredMark from the STAC item id —
the entity-resolution key); the scene footprint geometry is a derived coverage
region that materializes engine-side at certification time (the mapping
contract's rule 3: `estimateKind` `derived` with the method named in its
evidence), so the connector computes no geometry of its own. The Copernicus
Sentinel licence — free with attribution, "Contains modified Copernicus
Sentinel data {year}" — and the source provenance ride the evidence spine
(`:sourceRef`/artifacts) per the mapping contract's rule 5. Bounded sweeps and
durable receipts are the SDK source lifecycle (SCION-SOURCE-INGEST-R001); the
retention window for this scene catalog is a governed engine fact
(MEDULLA-GEOSPATIAL-R005) — the connector holds no retention code of its own.
See CONN-EARTH-OBSERVATION-MCP-R002 and the binding contracts: medulla
specs/geospatial-world-model/contracts/connector-geospatial-mapping.md and
scion-sdk specs/scion-source-ingest/contracts/geospatial-live-feed.md.
"""

from scion_sdk.ingest.live_declaration import source_meta

SCHEMA_VERSION = 1

SOURCES = (
    source_meta(
        tool="earth_observation_search_scenes",
        source_id="earth_obs_stac_scenes",
        record_type="CoverageVolume",
        records_path="features",
        id_field="id",
        title_field="properties.datetime",
        ontology_class="CoverageVolume",
        fields={"registeredMark": "id"},
    ),
)