# CONN-EARTH-OBSERVATION-MCP — Tasks

Governing spec: [spec.md](spec.md). Design: [plan.md](plan.md). Rows: [requirements.md](requirements.md).

Each task line reads `- [ ] T001 [P] [US1] <ID>-R001 description`. Order is producer first.

- [x] T001 [US1] CONN-EARTH-OBSERVATION-MCP-R001 One tool per catalog operation, with the box, datetime-range and page-limit guards.
- [x] T002 [US2] CONN-EARTH-OBSERVATION-MCP-R002 The declared source maps onto the geospatial `CoverageVolume` class.
- [x] T003 [US2] CONN-EARTH-OBSERVATION-MCP-R003 The ontology declares lifecycle bookkeeping only.
- [x] T004 [US3] CONN-EARTH-OBSERVATION-MCP-R004 The ethics boundary: imagery is data, never people.
- [x] T005 [US1] CONN-EARTH-OBSERVATION-MCP-R005 Serve the scion-sdk 0.16 line: move the pin, relock, and bind the test.
