# Change 0260 — Native sheet-metal components (#413)

Maintainer correction and approval, 2026-12-06: S112 is the native
sheet component consumer blocker, not #574. S111 accepted source
75fdccac, snapshot 575ea086; catalog #5 / #84 and latch #85 / #86.
The original rail component at 19f2417d failed before native execution
with INVALID_BODY_COPY. The standalone rail 6aa68969 passed native
47685865969 including exact independent STEP, saved edits and reopen.
Latch Hook standalone 47687782274 also passed. No consumer workaround.

## Design and ordered work

1. Preserve existing public Shape/Component/@component/Assembly and neutral
   sheet history. Allow exactly one previously supported linear sheet
   receiver in a component definition; allow such definitions and linked
   occurrences in ordinary assemblies. Preserve standalone behavior and
   reject raw mixed sheet roots, unsupported body operations and sheet
   configurations. Do not remove the linear-history gate.
2. Reuse component activation, native body and feature identity binding,
   owner validation and deferred occurrence copying/placement. Verify sheet
   creation is in the actual active definition even when the requested
   body name is returned. Native sheet rules are document-wide: retain the
   authored name where free; allocate a separate collision-free physical
   rule for another component when necessary, without changing an existing
   rule or merging numeric-equal but independently editable rules. Bind
   the exact allocated name in sheet.flange; no implicit active-rule fallback.
3. Add pure plan and rule collision tests, and native neutral-IR assembly
   coverage with two independent sheet definitions, a linked copy,
   physical cut/fold, independent bounds, volume, rule and ownership,
   saved parameter changes and reopen. Existing standalone tests stay
   intact. Public authoring and actual consumer acceptance follow through
   the existing qualification mechanism.
4. Qualify exact-head primary and permanent build, archive S112; actual
   MountingRailM8 and Latch qualification is a separate consumer gate.
   Do not claim completion until native evidence establishes ownership,
   history and placement. If native creation itself ignores active component,
   diagnose and preserve the fail-closed boundary instead of converting
   the sheet to an ordinary solid.

Production parity baseline 538faa7e999b5b40c111d1a7c105bbceb15c7ce5.
No new public API or IR serialization, no new CAD operation, no changes
to production Forge, #574, test infrastructure or historical snapshots.
