# Change 0266 — SolidCraft 0.57.0 runtime qualification (#596)

Maintainer approval 2026-12-07: upgrade S115 before backend audit S116
(#597), then sheet-metal semantic selectors (#595). S114 source
b22cb6dbb3c3739d75e4f807c307fa544dd6b9e7 permanent qualification
47774630405 and extended 47775220812 succeeded. Snapshot
a2d758b1c09dda169a313c31112f048abf5ef5c2 matches the source tree
f0219e53a2b004f86118ada1cdabdcdafbdfb6d9. Start from the current dev
including independent history publication #593.

## Design impact and ordered checkpoints

1. Switch the active runtime and composition evidence pin together to
   immutable cad-solidcraft:v0.3.13, CLI 0.57.0, digest
   sha256:2c4335dd7124c03237e48006608fbdbc591e1a37636e9e37dd05bab011344849.
   Docker release build 47775178861, job 146480636690, records both
   the registry manifest and successful CLI smoke check. No Docker
   changes, no accepted snapshot changes.
2. Run unchanged-contract static, unit, source integration, docs and
   native qualification, then compare native timing, geometry, feature
   identity, persisted parameter edits, drawing and composition evidence
   against S114. Investigate actual failures; preserve independent
   expected geometry and tests. Do not mask failures with new tolerances
   or disable tests. Record any unavoidable contract/geometry changes
   separately for maintainer review.
3. Investigate drawing tangent edges using the native v0.57.0
   schema/drawing_view.rs: TangentEdgesParam accepts hide/show (hide
   default), ViewSet.tangent_edges supports absent/inherited or explicit
   override; inspect reports the effective setting and source. Existing
   CBPF DrawingView supports placement, scale and visual_style only.
   Assess drawing/template versus per-view setting; propose neutral API
   semantics, preserve existing omitted behavior, qualify show and hide
   on a rounded witness with observable rendered lines, not merely
   request acceptance. Obtain contract approval before implementation.
4. Reconcile documentation and verified native evidence, report
   baseline/new timings, qualification and any remaining gaps. Full
   exact-head/base qualification, governed merge, permanent evidence
   and immutable S115 archive before S116.

Non-scope: general backend restructuring, sheet-metal semantic selector
implementation, automatic manufacturing compensation, production SCPF
changes. The initial candidate changes runtime pins and milestone
metadata only; it is not acceptance of 0.57.0.
