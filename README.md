# earth-observation-mcp

MCP connector for the Earth-observation STAC scene catalog. The SDK serves everything over MCP:
tools, prompts, skills, ontology resources and the data-source declaration
(`connector://resources`).

    pip install earth-observation-mcp
    earth-observation-mcp --transport stdio

Settings: `EARTH_OBSERVATION_BASE_URL` — the STAC API base
(`https://earth-search.aws.element84.com/v1`, Element 84 Earth Search). The
catalog is a public document: no token is required.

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
