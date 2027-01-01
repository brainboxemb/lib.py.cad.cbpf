# Change Request 0475 — Mirror a complete joined-and-cut feature group

Issue #475; S0192. Catalog consumer #676/#677. Approved scope: finish the
requested catalog model without changing its construction.

## Problem and intended behavior

The inclined clevis uses two applied joins followed by a communicating bore
cut. The designer selects all three operations in one feature mirror.

```python
body = body + ear_join
body = body + boss_join
body = body - bore_cut
body = body.mirror(Plane.YZ, source=[ear_join, boss_join, bore_cut])
```

S0191 rejects this group before execution. The direct SolidCraft 0.79 probe
of the actual first arm (catalog run 53146123095) sends a single mirror of
three observed Combine feature names and passes the original complete
model and five saved-parameter tests. The result is one body. The
restriction is in CBPF source admission, not a demonstrated engine limit.

## Design and impact

R5/R6 are accepted; this is a bounded functional correction to the same
geometry-independent repeat source and planned span owners, not a new
architecture workstream. Preserve the existing public API, neutral IR,
material identities, frontend selection and exact source references.

The existing shared `allows_repeat_selection` accepts a dependent join
followed by a complete cut/modifier chain but rejects another intervening
join. The existing `validate_repeat_sources` permits one explicitly
validated consuming command, not a complete group of consuming commands.
No change is required to individual Extrude translators, the feature
executor or the result ledger. Introduce a predicate for the complete
receiver-history suffix of joins followed by cuts, for the measured YZ
feature mirror; use it in the existing source policy and span validation.
Require a nonempty join and cut segment, each selected relation exactly
once and no gaps. Each selected operation must resolve to one command on
the same consecutive receiver chain; the last is the mirror receiver.
A tool-consuming member must be a Combine command with the matching
join/cut operation. Generalize the existing validated consuming-index
argument to a set of indices, keeping earlier one-member paths
equivalent. Existing direct applied commands may participate when they
meet the same target and operation checks. No geometry class whitelist,
new feature wrapper, alternate copied-body construction or pattern-mode
expansion. Keep other mirror planes and unmeasured selection combinations
outside the expanded consuming-group admission.

## Acceptance

- Unit plan tests prove ordered source identities, exact target chain,
  multiple consuming commands, and rejection of a gap or missing join/cut
  dependency. Existing negative and unrelated pattern tests remain intact.
- Backend integration consumes neutral IR for two offset joins and a bore
  cut. Verify one receiver, one mirror command, exact selected feature names,
  independent volume and two bore locations, saved edits and reopen.
- The complete Inclined Clevis Bracket in catalog #677 passes its unchanged
  independent geometry/parameter contract on this candidate. No direct
  command wrapper in the real model.
- Full primary and Extended tests and the normal DEV acceptance/snapshot.
- Drawing style #1197 is separate. Do not expand MitCAD or promote MAIN.

The geometry producer is deliberately not a decision input for this
operation: source admission is based on actual applied join/cut relations
and command target/tool bindings. The direct probe establishes the exact
consuming group capability on SolidCraft 0.79.0; it does not establish
arbitrary disconnected or partially selected feature histories.
