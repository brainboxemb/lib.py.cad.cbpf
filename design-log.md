# Step0109 — Physical sheet cut and pattern composition

Change 0240 / #413, approved 2026-12-06. Accepted S108 source b1e856fa,
snapshot/step0108 8beff013. Production Forge baseline
538faa7e999b5b40c111d1a7c105bbceb15c7ce5; actual MountingRailM8 source
brainboxemb/2026-011-02.cad.solidcraft (pinned source in Change 0240)
(see Change 0240 for exact reference).
Reuse existing standalone sheet rule, detached multi-profile cut,
exact applied-operation selector, rectangular native feature pattern
and fold. Preserve receiver/rule, never turn sheet.perforate metadata
into physical cut geometry. First bounded candidate groups the disjoint
round/slot profiles of one repeat unit in one sketch/extrusion and patterns
that one applied cut. This differs from production's four native seed
features but must give identical physical geometry and repeat intent.
If native identity or geometry fails, retain evidence and investigate
the existing multi-feature binding rather than substituting approximate
geometry or silently dropping the contract.

No new public pattern API or general sheet Boolean/assembly support.
Actual consumer verification and stable promotion remain separate.
S110 plastic in-plane placement is explicitly next, not included.
