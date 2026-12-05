# Step0099 — document-wide assembly realization (#487)

Controlled [Change 0202](docs/dhf/changes/0202-assembly-execution-planning.md), PR #491. Accepted baseline S98: 3ae10e9d; snapshot b0564bcb. S99 is a candidate until governed merge and permanent qualification.

## Decisions and production comparison

Production Forge v0.27.0, pinned 1d9881646f95a57124f08dee5126a8f66c441a10, cadlib/src/scpf/assembly.py, creates definitions and linked copies before later placement; numeric copies may receive direct translation. Preserve DEV's established Component/Occurrence construction, copy-time parent-local position/rotation, relative and absolute placements, and qualified symbolic first placement. No public signature or IR wire change. Extend DEV's internal realization to three document-wide phases: all definitions, dependency-ordered linked copies, captured placements. Neutral planning preserves authored pose and source identity; native binding stays adapter-owned. Verify observed definition body membership and parent/occurrence identity before and after placements. No geometry substitute or mirror-specific exception. No change to production Forge.

Deferred: explicit factory instance(), immutable material/appearance variants (#489), additional editable copy semantics, joints, sheet metal. Current Mitcad support is unchanged. The new planner is not proof of unqualified backend capabilities.

## Evidence and risk

Compact native box/mirror/copy matrix, nested sketch mirror/extrude and rotated copy-of-copy verify actual native identity, volume, bounds, saved reopen and applicable parameter edits. Focused a446f415 / 47550342614 green (102 native). Independent catalog diagnostic 47550441446 green with original interleaved code across all four HUB75 variants; consumer migration and publishing independent. No full catalog in Forge CI. Required full S99 primary gate and permanent archive remain pending.
