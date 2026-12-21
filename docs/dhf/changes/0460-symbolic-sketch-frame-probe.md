# Change Request 0460 — Investigate direct parameter-dependent sketch rotation

Status: approved research only, 2026-12-21.
Issue: [#1153](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/1153).
Baseline: DEV 7f31ff1bf23df86b1b481c22613786a2f5e7f17c; SolidCraft 0.61.0, runtime 0.3.14.

## Reason
Guide Rail Square uses four construction planes for diagonal reinforcing
ribs. Their angles depend on editable width and span. Direct Sketch
rotation presently accepts fixed angles only.

## Research and decision
Read the pinned SolidCraft schema and command implementation. The explicit
sketch plane accepts expressions in its origin but numeric directions only.
Check the restriction against the pinned runtime by issuing sketch.create
with a literal frame and with an expression in a direction. The existing
shared angled plane witness is the supported comparison.

If the command refuses expressions, keep the current construction planes.
Do not evaluate the angle once, remove editability, add post-extrusion
moves or change the catalog geometry. A direct editable angle requires a
SolidCraft capability that retains orientation expressions during rebuild.

## Verification
Use the existing backend test file and a focused Draft request. A literal
orthonormal direction must succeed; an expression direction must be
refused with a direction diagnostic. Existing fixed-frame tests must pass.
Do not merge the probe or alter the active step, product API or CI policy.
Record results on the PR and issue; retain the exact research revision.
