# Change 0063 — Embedded Connector Support (S39)

Maintainer-approved direction, 2026-12-02 (#174, #187).
Implementation candidate #189; host candidate brainboxemb/tool.cad.forge.plugin#6.
S38 source-first API precedes this step. SolidCraft 0.53 follows successful
integration on the current 0.50.0 runtime.

## Contract

Use the existing SolidCraftBackend and shared backend-independent IR.
Standalone Connector and SolidCraftSession retain their JSON-RPC behavior.
An EmbeddedConnector accepts a synchronous native command callback with
(command: str, args_json: str) -> native JSON text or exception. It is
compatible with the plugin's existing _forge_host.call WIT bridge.
It does not emulate MCP negotiation or launch a process. Normalize actual
native replies at the session boundary only; preserve observed body,
feature, sketch and component identities and the same backend checks.
Record native request/reply/error evidence. The host owns the active
document, transaction/rollback, command allowlist, persistence and UI.
No implicit document creation, clearing, saving or closing.

Keep standalone-only logging, pathlib, subprocess, queues, threads,
temporary files and UUID entropy off the embedded import/execution path.
Use optional logger contract and backend-local execution labels
(embedded-1 etc.) rather than pretend to provide global UUIDs.
Native measure mapping requires host evidence; file save and screenshot
are explicitly unsupported on the initial embedded connector.
Do not bypass host permissions or permit arbitrary user scripts in
the controlled plugin qualification.

## Qualification

Existing full standalone regression gates, independent scripted host
replies and restricted-import tests. Real SolidCraft plugin test with
exact upstream source blobs, no vendored Forge patches, independent
CPython IR equality, actual Box and parameter-box native geometry,
denied command and rollback, package size and sandbox. Keep RustPython
compatibility patches separately identified. Re-pin after upstream
acceptance, then requalify before removing old baseline.
No change to the installed runtime before 0.53 milestone #187.

## Current qualification boundary

S37 equal/asymmetric distances are proven in native tests. Flip
orientation remains unproven on 0.50.0 (#184). Preserve the neutral IR
and public parameter but fail closed on flip=True in the current native
translator rather than silently produce an incorrect bevel. This is a
temporary bounded implementation decision to keep the approved plugin
sequence moving, not a workaround or claim of full chamfer parity.
Re-probe the native orientation on 0.53 before enabling it.
