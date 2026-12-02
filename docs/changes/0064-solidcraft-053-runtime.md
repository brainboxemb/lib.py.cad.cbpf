# Change 0064 — SolidCraft 0.53 runtime qualification (S40)

Maintainer-approved sequencing 2026-12-02 (#187): finish source-first
Forge and embedded connector, qualify the actual plugin on 0.50.0,
then upgrade Forge DEV and plugin. This document prepares the upgrade;
it does not change any installed runtime.

## Exact release inputs

- Docker release v0.3.10, versions.env confirms SOLIDCRAFT_VERSION=0.53.0:
  ghcr.io/brainboxemb/cad-solidcraft:v0.3.10. Capture actual image ID,
  repo digest and CLI version in the existing runtime evidence.
- Official v0.53.0 release, Linux x86_64 tar.gz SHA256
  796a5783e4b9875175e9ae690b2ea4605a04f9cfb260b5f3b0ec34aa82fc73d5;
  Windows x64 portable ZIP b99bf2cef63e0e470a744bfe297e3b4ef3279ea6df1148838f4739b295841d27;
  macOS universal CLI ZIP 8d3fa145a293f96ba8fd6a7220b97d41a1924cb4bea50bf5465f94409a67ab5d.
- Official crates/craft-plugin/wit/plugin.wit v0.53.0 Git blob
  94c2dbc0b24f8e84b3ab3fb87a8f7e065c446578; v0.50.0 blob
  a5902d05882c422ff50e769ff9d2d13b218f36d8.
  Textual comparison preserves craft:plugin@0.2.0 and interface signatures;
  documentation of workspace entry/exit hooks changes. Verify host behavior.
- Production Forge compatibility is independently tracked in
  brainboxemb/lib.py.solidcraft.forge#1038. Do not equate image smoke
  tests or production evidence with DEV qualification.

## Qualification boundary

Use a new numeric step0040 because CI discovery only accepts
step followed by four digits. Shift unaccepted feature reservations
by one; accepted snapshots remain immutable. Copy accepted S39;
change only the new step's runtime pin and required compatibility
fixes. Run full focused static/unit/integration/docs/native gates and
retain geometry, identity, parameter edits and save/reopen evidence.
Repeat direct native chamfer flip orientation #184 on 0.53 before
enabling the currently rejected option. Compare exact orientation, not
just volume. Record any newly discovered regression separately.

Plugin #5: re-pin accepted Forge source and official host assets/WIT,
rebuild the WASM component and run the actual packaged component with
the same mandatory test contracts, no local Forge patches. Preserve
manifest sandbox and command allowlist, rollback, diagnostics, native
geometry, IR parity, package-size and save/reopen evidence. Reuse exact
component bytes for the required cross-platform qualification. Do not
silently change RustPython or unrelated CAD role dependencies.

## Readiness at planning

S37, S38 and S39 candidate focused runs 46865697803, 46865702174,
46865713972 succeeded. Plugin run 46865816562 passed 30 real Linux
host cases and 14 controller tests at earlier exact S39 pin af5dfbcb.
Native Box, parameter Box, six independent IR comparisons, rollback
and denied command passed; standalone logging/pathlib are explicitly
unsupported in that guest, not claimed working. Component 14,323,719
bytes. Current S39 pin a4b567d8 adds the fail-closed chamfer boundary
and static/doc fixes; expanded host run 46866581920 is pending.
Accept S37/S38/S39 in order and requalify the final pinned plugin
before switching versions.

## Qualification results — 2026-12-02

Maintainer explicitly authorized DEV upgrade after accepted S39 pin in
the plugin project. Its latest current-host cross-platform qualification
46873204989 passed 38/39 on each platform; the one remaining case is
RustPython syntax/runtime source-location diagnostic parity, not native
model generation. Do not claim a green plugin baseline or waive its
separate acceptance gate.

S40 #193 uses the observed Docker digest
sha256:4176c24f7ee45c0074bad51574efe0a7beced4bf5eb18963414f9c303e1a2550.
Initial runtime-only run 46874027313: 177 native failures caused by
standalone MCP notification/reply interleaving. The standalone session
now traces server notifications separately, consumes valid notification
envelopes until the matching request ID, bounds the count and continues
to reject malformed responses. Embedded transport, frontend, IR and
geometry expectations unchanged. Run 46874819238 passed all 179 native
tests, including real resource notifications; one unit cleanup-order
failure and one formatting failure corrected. Add cross-version
migration test using exact published S39 saved design blob
9321633857e86c7a473c9cce8b5a85cd996b2816. Final gate pending.

Native #194 run 46874865346: both vertical-edge orientation assertions
fail for index and point picks; all 179 other native tests passed.
Upstream v0.53.0 crates/kernel/src/blend.rs lines 1244–1273 and
2466–2487, and crates/kernel/src/blend_smlib.rs lines 410–411 explain
that native flip selects the face leaning most up/down. If both faces
lean alike, the first topological face wins for either direction.
The upstream test explicitly requires that behavior on a vertical
edge. This is native semantics, not an established kernel regression.
Keep fail-closed Forge contract in S40 pending separate review of
deterministic face choice and qualification of native top-side flip.
Official release specifies design format 76; preserve original old
documents when saving migrated copies in 0.53.

Final qualification 46875530619 passed 48 static, 497 unit, 51
integration, 180 native and one documentation test (777 total), lint,
format and mypy. Actual published S39 saved-design migration succeeded,
including edit and save/reopen, with original bytes unchanged. S40 #193
squash merged dev d5eec1513d35057227e54950d51bc641b64a52c4.
The subsequent independent flip probe 46875786785 passed both top-side
index/point orientation cases (181 passed, two vertical swap assertions
failed). Thus the native up/down chooser is confirmed, but Forge retains
the bounded flip rejection until its contract is reviewed.
Plugin project may now pin accepted S40; its separate 0.53 host and
diagnostic qualification remain outstanding. No plugin source edits.
