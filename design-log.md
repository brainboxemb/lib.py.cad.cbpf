# Step0109 — Physical sheet cut and pattern composition

Change 0240 / #413, approved 2026-12-06. Accepted S108 source b1e856fa,
snapshot/step0108 8beff013. Production Forge baseline
538faa7e999b5b40c111d1a7c105bbceb15c7ce5; actual MountingRailM8 source
brainboxemb/2026-011-02.cad.solidcraft (pinned source in Change 0240)
(see Change 0240 for exact reference).
Reuse existing standalone sheet rule, detached multi-profile cut,
exact applied-operation selector, rectangular native feature pattern
and fold. Preserve receiver/rule, never turn sheet.perforate metadata
into physical cut geometry. Accepted implementation groups the disjoint
round/slot profiles of one repeat unit in one sketch/extrusion and patterns
that one applied cut. This differs from production's four native seed
features but must give identical physical geometry and repeat intent.
Focused and full native saved-edit tests passed. Exact accepted source
6a0d6e2fd5b3b482aecf00c2a7679940732c7b64; permanent primary and extended
passed; snapshot/step0109 at 2b5ebfead4c659ce0910bb065100ed62378b0457.
See [final review](docs/dhf/history/reviews/step0109-sheet-cut-pattern.md).

No new public pattern API or general sheet Boolean/assembly support.
Actual consumer verification and stable promotion remain separate.
Plastic in-plane placement #210 was deferred by maintainer; S110 is now
configurable module search paths.
