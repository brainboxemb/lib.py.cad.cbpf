# Change 0454 — Semantic revolved edges (S185)

Refs #968/#972, #1127. Functional coverage selected and approved on
2026-12-16. Base DEV f902da01 (S184); verify S184 permanent evidence
and snapshot before Ready. Direct witness #1127 head 87a442fa,
run 50003879932, passed 1/1 (4.34 s backend): a full-turn stepped
annulus has distinct inner and outer end rings and shoulder; an
exact observed outer-ring chamfer retains the inner rim, shoulder,
analytic volume and saved radius/station/chamfer edits.

## Scope and existing owners

Extend existing Edges.from_vertices, between (two adjacent profile
segments), at_start and at_end for full-turn named closed contours
about an in-plane axis. No new selector API. A surviving non-axis
vertex generates a circular edge. A vertex on the axis generates no
circle; reject a missing or ambiguous edge. Full-turn revolves have no
extrusion caps: do not reinterpret from_profile(top/bottom).
Partial turns, removed or interrupted rings and arbitrary profile
face/operation pairs remain outside this initial delivery.

Reuse frontend provenance and name normalization, the existing
NamedPick/ObservedPick and named-edge topology observer, and
EdgeModifierCommand. Capture the original sketch bindings when
executing the standalone revolve. Match the actual circle using its
axial station, radius, circumference, observed points and exact
two-face adjacency; retain the exact persistent edge name for rebind.
Use existing rigid-history transforms and receiver-preserving
feature-pattern history where the original ring survives. No public
numeric picks, generic registry, second executor or geometry kernel.
Only initial binding evaluates existing scalar axis geometry; retain
authored expressions and saved feature dependencies.

## Acceptance

1. Reuse authored selectors without changing existing extrusion,
   sheet or other named selection contracts. Test name ownership,
   axis-degenerate, missing/ambiguous, partial-turn and cap refusal.
2. Public full-turn stepped annulus: shoulder fillet, outer rim
   chamfer, preserved inner rim and saved edits; use independent
   geometric or analytic evidence, including exact surviving circles.
3. Exercise a receiver-preserving cut/pattern before the named
   modifiers and fixed rigid transform; do not broaden unsupported
   histories solely to pass an example. Check actual Star Knob
   composition before claiming catalog-level closure.
4. Update existing API/specification/verification and CHANGELOG.
   Focused tests then full Draft, Ready and permanent evidence.
   No MAIN/runtime change.

## Object-model correction before Ready

The maintainer identified repeated operation-specific selection patches.
The [object model review](../../notes/planning/s185-object-model-review.md)
records the actual class and instance relationships, the three duplicate
history decisions, the proposed common source/path and observation
contracts, and cross-operation reconciliation. This is a design for
review, not an accepted implementation. Preserve the existing four
positive witnesses, do not add more producer-specific patches, and
resolve the common ownership path before Ready. No new public selector
syntax or parked sketch-solver expansion is authorized by this note.

### Revised domain model direction

The maintainer expects generic Shape/composite Shape, generic Operation,
and collections of participating objects and applied operations. The
review now defines this core model before additional profile-selection
interfaces. A Shape exposes its producer and derived ordered operation
history; exact typed operands and output roles remain authoritative.
Reuse ShapeIR, LineageProvider, Operand/Application and existing result
ownership. Do not add a separate mutable timeline or parallel graph.
This revised conceptual design is pending review, not implemented.
