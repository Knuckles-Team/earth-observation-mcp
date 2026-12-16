# earth-observation-mcp

![PyPI - Version](https://img.shields.io/pypi/v/earth-observation-mcp)
![PyPI - License](https://img.shields.io/pypi/l/earth-observation-mcp)
![GitHub last commit](https://img.shields.io/github/last-commit/Knuckles-Team/earth-observation-mcp)

> MCP connector for the Earth-observation STAC scene catalog.

**Narrated overview:** [watch the video (about a minute)](https://github.com/Knuckles-Team/earth-observation-mcp/releases/download/video-0.1.0/final.mp4) ·
[poster frame](https://github.com/Knuckles-Team/earth-observation-mcp/releases/download/video-0.1.0/poster.png)

## Overview

The SDK serves everything over MCP: tools, prompts, skills, ontology resources and the data-source declaration (`connector://resources`).

"Draw a bbox, retrieve imagery" is the served use: one bounded STAC search
per box and time window, mirroring the God's Eye View shape (a 30-day window,
bounded paging on the Sentinel-2 L2A collection). Each STAC item becomes one
`CoverageVolume` fact of the medulla geospatial-v1 vocabulary through the
declared source mapping — the scene footprint geometry is a derived coverage
region materialized engine-side at certification, the connector declares the
catalog mark only and computes no geometry, and COG/pixel reads stay out of
this landing (the engine's follow-up). The connector never redeclares a
domain class, models imagery (data, never people), and leaves bounded sweeps,
durable receipts and the retention window to the SDK and the engine. See
`specs/earth-observation-mcp/`.

## Tools

The SDK serves one tool per `Api` method of `earth_observation_mcp/api_client.py`, named `<prefix>_<method>`. Every tool is read-only.

| Tool | What it does |
|---|---|
| `earth_observation_search_scenes` | GET /search: read the Sentinel-2 scene catalog over one box and window. |

## Data sources

Declared in `earth_observation_mcp/connector_sources.py` and served as `connector://resources`.

| Source | Tool | Record type |
|---|---|---|
| `earth_obs_stac_scenes` | `earth_observation_search_scenes` | `CoverageVolume` |

## Installation

```bash
pip install earth-observation-mcp
earth-observation-mcp --transport stdio
```

For HTTP, `earth-observation-mcp --transport streamable-http --host 0.0.0.0 --port 8000`. The connector is also published as a container image by the shared release pipeline.

## Configuration

| Variable | Kind |
|---|---|
| `EARTH_OBSERVATION_BASE_URL` | Endpoint |

`EARTH_OBSERVATION_BASE_URL` — the STAC API base
(`https://earth-search.aws.element84.com/v1`, Element 84 Earth Search). The
catalog is a public document: no token is required.

Transport, auth, TLS profile, retries and credential rotation are SDK components; see the scion-sdk documentation for the inherited `SCION_*` and `MCP_*` variables.

## Specifications

Every behavior is a row in `specs/earth-observation-mcp/` with a bound test (`specs/README.md` indexes the specs). Status is computed, never written.

## Development

```bash
uv sync --all-extras
uv run pytest
pre-commit run --all-files
```

`AGENTS.md` holds the contributor guidance, the spec-driven flow and the release steps (bump first, tag last).

## License

MIT. See `LICENSE`.
