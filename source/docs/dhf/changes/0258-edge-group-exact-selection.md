# Change 0258 — Verify exact edge-group selection

## Scope and rationale
The existing 21 native edge-group cases check the selected edge count and, where available, analytic volume. A wrong selection with the same count can survive those checks. Move the test family into the integration/forge owner and strengthen the existing assertions using the topology already recorded immediately before the fillet.

## Implementation
- Preserve the existing fixtures, 21 cases, measurements, saved model and trace paths.
- Use the shared native case and query fixtures instead of importing private legacy helpers.
- Compare the actual bound edge indices with independently calculated coordinate predicates for the cardinal pairs, vertical/horizontal groups, all edges, X-parallel and diagonal groups.
- Check the original selection before the upstream dimension edit; retain the existing post-edit volume assertions.
- Consume the existing pre-fillet model.edges observation; do not introduce backend calls or use the production edge selector to derive expected indices.
- Remove only this family's legacy qualification entry; preserve primary qualification.

## Qualification
Replay against the accepted S111 topology, run the focused source checks, then run full primary qualification. Compare collected cases, statuses, native tool-call sequences and evidence paths with S111; expect only the explicit ownership migration. No product, public API, or accepted snapshot changes. This change is a candidate for the next compatible milestone, not a rewrite of S111.
