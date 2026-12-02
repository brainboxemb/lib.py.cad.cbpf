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
