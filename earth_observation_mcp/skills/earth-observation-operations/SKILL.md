---
name: earth-observation-operations
skill_type: skill
domain: connector
description: >-
  Read the Sentinel-2 scene catalog through the connector's MCP tools. Use
  when answering questions about recent satellite imagery, scene dates,
  cloud cover or scene footprints over a bounding box.
---

# Earth Observation operations

1. Search the scene catalog with `earth_observation_search_scenes`, naming
   the box (west, south, east, north), the STAC datetime interval
   (`start/end` of two instants) and the page limit (bounded).
2. Report scenes with their ids, datetimes, cloud covers and footprints.
   Never invent a scene the search does not return.
3. "Draw a bbox, retrieve imagery" is the served use: the scene footprints
   are derived CoverageVolumes materialized engine-side. The connector
   serves the catalog, not the pixels — COG and pixel reads are the
   engine's follow-up.
4. The catalog models imagery, never people: no answer names a natural
   person as a subject of the data.
