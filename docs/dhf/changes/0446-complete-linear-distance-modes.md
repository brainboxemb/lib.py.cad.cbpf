# Change 0446 — Complete linear distance modes (S177)

Refs #947/#948, P4; approved 2026-12-15 15:15 UTC subject to
direct SolidCraft UI mapping. Pinned SolidCraft 0.61.0 documentation
at 4779e45a confirms all four Distance Type choices and Copy at the
end in the solid and sketch Rectangular Pattern tools:
docs/feature-patterns.md, docs/sketch-patterns.md and
docs/book/command-guides/solid.pattern.rectangular.md.

## Classification

Functional parity, not a new architecture milestone. The maintainer's
15:30 UTC clarification prioritizes consistent object semantics and code
quality over feature catalogue completeness. Complete this approved bounded
candidate; further distance modes are not an automatic priority. Reuse
existing audit obligations, without starting another architecture program.

## Objective and public contract

Expose the two remaining one-direction distance choices using the existing
Shape.linear_pattern and Sketch.linear_pattern methods. No new CAD
operation or custom geometric construction. Existing count/spacing and
count/extent signatures and behavior remain compatible.

```python
body.linear_pattern(count=5, spacing_list=[10, 20, 30])
body.linear_pattern(spacing=30, extent=80)
body.linear_pattern(spacing=30, extent=80, copy_at_end=True)
```

The same keywords apply to the sketch method with its existing source.
Quantity includes the original. Gaps cycle from the original (0, 10, 30,
60, 70 in the first example); spacing and extent yield 0, 30, 60 or
0, 30, 60, 80 with the optional end copy. Center reaches half the
extent on each side for spacing/extent. Positive finite list gaps and
derived-count distances; retain signed legacy sketch spacing.
Reject other combinations, pitch beyond available reach, duplicate end
copies, and initial cardinalities outside 1–500. Check unused list gaps
as well. Preserve scalar expressions in the SolidCraft feature.
The optional end copy is allowed only with spacing and extent.

## Design and limits

Keep BodyPatternIR and RectangularPatternIR. Extend the existing shared
distance calculation for initial positions and quantity; use one result
for expected copy cardinality, profile selection and omission validation.
Preserve existing ownership, planning, command/result accounting and
execution. Send authored quantities directly to SolidCraft's count_list
or spacing_extent modes; no frozen offset command, synthesized count
parameter, geometric loop, operation hierarchy or separate executor.
Match observed nonuniform sketch positions to initial indices.
Qualify existing applied Shape omission against logical slot persistence
with the four distance choices; retain restrictions on body omission,
sketch auto_suppress (count/spacing only), source kinds and fixed
initial profile selection. No new public sketch omission API.
Rectangular two-direction, circular, path and occurrence behavior remain
unchanged. No production SCPF parity or runtime change.

## Ordered acceptance

1. Record approved change on the issue and this change record, then
   implement the shared neutral distance calculation and existing owners.
   Preserve legacy serialized fields and exact original wire expressions.
2. Update frontend, command lowering, initial grid binding, profile
   selection and empty applied-repeat classification at their current
   owning boundaries. Add independent station, invalid input, unit,
   cardinality, ownership and compatibility tests.
3. Qualify through existing adapter paths using the bounded direct
   SolidCraft evidence in #1096 (60 cases, run 49571586659), including
   saved edits, exact cut positions, volume, and observed source identity.
   Do not copy all exploratory tests to the permanent suite.
4. Update public API/specifications, examples and changelog, advance
   active step, run focused then full existing qualification; review
   actual reuse and behavior. Exact Ready gate, controlled DEV merge,
   permanent qualification and exact immutable archive before dependent
   product milestones. MAIN remains separate.
