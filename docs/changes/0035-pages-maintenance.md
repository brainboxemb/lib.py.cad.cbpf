# Change 0035 — Pages maintenance after S14

Approved maintenance direction on 2026-12-01, issue #79: finish S14,
restore Pages, preserve historical qualification, reconcile documentation.
No CAD source changes or stable promotion in this slice.

Evidence: build/dev 49613b9f contains all five passing S13 gates while
gh-pages 6b815bac still stops at S11. Pages run 46520339308 was cancelled;
the latest missed deployment cause is not confirmed. Serialize deployment
jobs, retain the freshness guard and use current trusted main on checkout.
Add a main-path push trigger for renderer changes so the fix publishes
without a CAD rebuild. Existing qualification dispatch stays independent.

Historical qualification compares exact step directory tree objects at
the manifest source and lane head. Missing or changed trees remain stale;
do not substitute current model source for the tested revision. This
means the snapshot content matches, not that today's external runtime or
shared tools were requalified. Preserve PR candidate exact-SHA semantics.
Show latest published step, latest source step and canonical main plan.
Support native multi-body measurements (list or dict), retaining artifact
links. Test actual Git trees and both status surfaces, render a preview,
and inspect permanent development Pages. Do not silently relabel
unavailable qualification. All-step regression and stable promotion
remain separate review boundaries.

## Confirmed renderer incompatibility

Pages preview 46623629751 failed before Hugo: main's shared
modeling_render.py rejects quoted Sketch syntax from qualified S11+
modeling.json. Dev already supports this syntax and documented enum
meanings. Bring only that renderer module from qualified dev 64dcab1e
into main, add regression for quoted names, and include it in Pages
path triggers. No model sources or contracts are changed. This explains
the reproducible current publication failure; cancelled deployments were
also observed, but are not the only cause.
