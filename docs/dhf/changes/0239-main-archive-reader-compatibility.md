# Change 0239 — Stable Pages archive reader compatibility

Refs #525, #549 and #550. The trusted Pages publisher runs the reviewed
main renderer, not dev code. The dev register relocation cannot safely
land until main understands the new module-owned register path.

## Scope and work plan

1. Apply only the four Pages reader/test hunks from #550 to current main.
   Both historical paths remain valid, the module-owned path is additive,
   and multiple registers are rejected. Keep exact source fetching and
   historical source identity checks unchanged.
2. Qualify the independent Pages module, real-Git shallow checkout and
   historical rendering regressions for all three layouts, and the exact
   main primary and Pages preview. No archive register move on main, no
   CAD API or product source/test changes, no snapshot/tag rewrite, no
   changes to workflow privileges or publication freshness.
3. Integrate via owner policy after exact qualification. Verify permanent
   main and live Pages publication, then notify #550 that the trusted
   reader can consume the new layout. Synchronize main infrastructure
   ancestry with dev during the coordinated relocation/promotion; do not
   overwrite newer dev product code. Preserve immutable historical evidence.

This is the compatibility prerequisite of the approved register move,
not a stable product release or a promotion of S108.
