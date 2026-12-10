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

## First upgrade qualification and temporary diagnostic

Run 47778765629, job 146492332191: 1517 unit, 93 source integration,
417 tooling (13 skipped), 502 native passes (131 + 174 + 197), five
native failures. All five originate at sketch.text with the identical
rejection of "DejaVu Sans Bold". Two shell attachment cases, two text
edit cases and the documented Text2D example fail. The downstream
documentation evidence check correctly rejects the unverified cases.
Do not change the default font or geometric expectations.

Source comparison: 0.57.0 crates/sketch/src/fonts.rs now checks path
scope when enumerating installed fonts and reading cached names/data.
crates/io/src/vfs.rs installs a special font-read grant only for
Windows installed font directories; the CBPF headless CLI grants only
the model workspace. Native docs/mcp.md still says installed font
families work. This suggests a Linux scoped installed-font lookup
regression, not five unrelated modeling regressions. Confirm with a
temporary independent probe in the existing Text2D test using the
same authored IR and original independent geometry check, adding only
/usr/share/fonts to the path scope of its non-root, network-isolated
CI container. Keep the original default-scope case and assertions
unchanged and still gating. Retain the actual diagnostic wire trace.
Remove this probe before acceptance; do not broaden the production
connector's filesystem access or use --allow-any-path as a workaround.
Determine whether a host-authorized narrowly scoped font resource or
an upstream correction is needed after observing the result.

## Confirmed diagnosis and scoped compatibility repair

Run 47785140695, job 146513387161: the diagnostic reported
"S115 FONT SCOPE PROBE passed: original font and geometry". The five
original default-scope cases still failed as expected; the temporary
probe is removed from this candidate. This is a confirmed Linux MCP
path-scope regression. Preserve the existing model/IR font name, native
geometry oracle, saved edit assertions and all original tests.

Use the existing native CLI allow-path facility through an explicitly
host-configured path list, CBPF_SOLIDCRAFT_ALLOWED_PATHS. No extra roots
are granted by default; no model-level permission option and no
allow-any-path. The immutable managed Docker qualification policy
declares only /usr/share/fonts (the non-root container user cannot
write the system-installed fonts). The native CLI grants general file
access within supplied roots, not a font-only/read-only permission;
only trusted hosts may set this variable. Do not opt in writable or
untrusted roots. Record the path policy in native batch evidence,
isolate ambient settings and restore them after the batch. Host and
catalog launchers outside this managed runner must explicitly adopt
the appropriate policy or use an upstream Linux font-read fix.
No broad host filesystem access is enabled by default.

Maintainer priority update 2026-12-07: S116 is actual folded Mounting
Rail M8 and linked MFT assembly completion (#594), then the architecture
audit (#597), then semantic sheet edge selection (#595).

Run 47786438486 stopped before native execution: the new connector's
stdlib os import was not registered in the precise architecture allowlist,
and the new unit test lacked the required Given/When/Then documentation.
Register the intentional connector dependency and correct the test docstring;
retain all architecture and verification checks unchanged otherwise.

## Drawing API implementation decision

Maintainer requested the drawing option with the 0.57 upgrade and
approved continuation after the proposed bool API. Use
Component.with_drawing(tangent_edges: bool | None = None) and
DrawingView(tangent_edges: bool | None = None), keeping omitted settings
out of old IR and native requests. Explicit booleans map to show/hide.
A view-specific tangent override must not detach other linked display
settings. Add exact API descriptions, neutral validation/serialization,
and a native rounded-plate witness against real sheet line hits at
silhouettes and tangent transitions. No geometry changes or replacement
of the existing drawing qualification. Confirm projected view inheritance
and both false/true overrides through actual native results.
