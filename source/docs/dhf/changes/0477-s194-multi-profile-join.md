# Change Request 0477 — Join the complete extruded sketch to one body

Issue #440; S0194. Maintainer approval 2027-01-01: solve the Split Clamp Block failure, retain one sketch and one symmetric extrusion, and test multiple extrusion results separately in CBF.

## Problem and scope

The ordinary finite detached join of three disconnected circle regions attempts to create a scalar temporary tool. SolidCraft returns three bodies and CBPF refuses. The user intends all three regions to join the same existing stock. The prior reference-extent route already applies one extrusion directly to the receiver.

```python
with Sketch("Ribs", plane=Plane.XZ) as ribs:
    Circle2D(d=4).move(x=-20, y=8)
    Circle2D(d=4).move(x=-20, y=0)
    Circle2D(d=4).move(x=-20, y=-8)
body = body + ribs.extrude(40, dir=Direction.BOTH)
```

## Design and impact

R1–R6 closure remains accepted. This is a bounded functional correction to the existing applied operation planner, not a new architecture package. The neutral Boolean and Extrude intents already carry the exact receiver and sketch. The planner already binds eligible detached multi-region cuts, reference-ended joins and repeat-source joins to that receiver. Generalize the existing detached finite multi-region cut branch to ordinary joins without duplicating its checks. Keep sheet-specific cuts separate in the existing condition. Use the existing operation field and emitter; no geometry-type whitelist or special handling of circles. Preserve separate named, moved, copied and single-profile tools, existing pattern constraints and all result ownership checks.

The observable change is that one unnamed, unshifted, non-copied sketch extrusion with multiple closed regions may join one receiver directly. A join still must result in the one intended receiving body. Standalone extrusion yielding several independent bodies is a distinct result-cardinality contract; do not silently flatten it into one body. It is not implemented by this correction. Record separate follow-up coverage for it. No public signature or IR change, runtime upgrade, MitCAD expansion or MAIN promotion.

## Acceptance

- Plan a detached multi-region join with a symbolic symmetric distance, default selection and explicit point selection. Exactly one extrusion bound to the receiver, no separate tool or Combine. Existing cut and independent-tool controls remain.
- Execute neutral IR with three disjoint circles half embedded in a rectangular block. Verify one closed body, independent volume, bounds, all three cylindrical surfaces and exactly one applied extrusion. Save/reopen, edit diameter and length independently and restore.
- Complete the normal full primary, Extended, permanent and immutable snapshot acceptance for S0194. Catalog #693 can then be checked against its unchanged model and dimensions using the accepted dependency. Do not claim standalone multi-body support from a successful join.
- Production Forge compatibility: retain the existing sketch extrusion/Boolean spelling and single-receiver contract; no source migration. General independent multi-body result identity and downstream reuse remain deferred here.

## Implementation order

Record scope; update shared planner and existing tests; update public API limits and verification records; run focused and full checks; review exact source and integrate through /merge only after acceptance.
