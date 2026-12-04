# Change 0114 — Step0086 composed cut patterns

Maintainer approved continuation 2026-12-04; #372, related #371.
Integrate verified Change 0109 / #379 before final acceptance; S85 remains frozen.

## Design and ordered work

1. Prove native rectangular pattern of two direct cut features with exact
   cylinder/frustum geometry and saved count/pitch/depth edits. Do not assume
   kernel support for Combine or dynamic body-pattern consumption.
2. If proven, reuse the existing public applied-cutter identity and primitive
   lowering, retaining exact ordered native feature identities for the selected
   cut union. Only distribute a cut over a union when the supported leaves and
   placements permit exact lowering. Preserve unrelated Boolean semantics,
   named/copy/presentation ownership and existing rejection boundaries.
3. Add focused source tests for command order, exact selection, unsupported
   cases and one public native saved-edit case. Keep existing APIs and neutral
   IR where possible. Production reference pin
   538faa7e999b5b40c111d1a7c105bbceb15c7ce5; inspect multi-feature pattern
   behavior, not a new special Hole constructor.
4. Qualify full exact head on dev target, then publish and archive new S86
   with the optimized checkout. Verify immutable tags and measure actual archive.
   Consumer migration is independent; keep existing revolve-cut fallback.

Native evidence must prove one closed body, exact volume, conical and flat
floor geometry and symbolic count changes (80/60/100/80 consumer equivalent).
No separate public feature API, Python loop of repeated instances or
approximation. If direct primitive patterns are rejected by the backend,
record the exact response and investigate native supported alternatives before
changing public semantics. No broad claim for mixed Boolean tools.
