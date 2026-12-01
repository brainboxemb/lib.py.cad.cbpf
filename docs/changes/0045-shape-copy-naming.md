# Change 0045 — Step0021 independent Shape copy and body naming

Status: public direction approved by maintainer 2026-12-01; issue #114.
Prepare implementation after S20's native behavior is established.
Detailed native binding and collision behavior still require evidence.

## Public contract

~~~python
with Component("Assembly"):
    plate = Box(60, 40, 10, name="BasePlate")
    hole = Cylinder(d=8, h=20)
    plate = plate - hole
    plate = plate.rename("LeftPlate")
    right = plate.copy(name="RightPlate").move(x=100)
    assert plate.name == "LeftPlate"
    assert right.name == "RightPlate"
~~~

- Optional keyword name on Box, Cylinder, Sphere and both extrude entry points.
- Shape.name reads authored intent without a backend; proposed None for
  unnamed shapes. Native assigned identity remains backend-owned.
- Shape.rename(name) returns a new handle and replaces the source among
  authored roots. The original Python object is unchanged.
- Shape.copy(*, name=None) creates a native independent body and retains
  the original root. The copy may then be moved, mirrored or cut.
- Component.copy and Occurrence.copy remain linked occurrence operations.
- Standalone Boolean expressions and rename calls continue to register
  the result inside an active authoring context; assignment is required
  only when using the new handle in later Python expressions.
- Prefer preserving the left operand's authored name through Booleans
  and transformations, including S20 native mirror + removal. Do not
  let optimized native join target selection accidentally change naming.

## Backend and IR review

SolidCraft 0.50.0 solid.move(copy=true, body_name=...) and body.rename
are native mechanisms. Verify zero-offset copy and actual returned
identities; no rebuilding the source tree to emulate copy. Reuse an
already realized source only within its owner and while live. The S19/S20
recursive planner currently realizes roots independently; a shared copy
dependency requires explicit ordered identity handling. Do not introduce
a global cache keyed by structural equality: distinct authored shapes
can have identical dimensions. Review copying from a consumed/stale
handle and source reuse after subsequent features.

Proposed collision policy for review: reject ambiguous duplicate
explicit final names within the same owner, allow identical labels
across distinct definitions only if native identity binding is safe.
Validate observed identities rather than guessing auto-suffixed names.
Test unnamed sources and copies, rename to same name, collision, and
name preservation when native Boolean/mirror target identity differs.
No new backend name-query API unless a concrete use case requires it.

## Acceptance

- Backend-free: authored name, constructor/extrude signatures, immutable
  rename, root retention/replacement and owner checks.
- Scripted connector: exactly one source realization, native copy/rename,
  independent observed identities and downstream operations on either.
- Native: asymmetric source with history, independent copy with
  subsequent cut and move; original geometry unchanged; correct final
  names, body count, feature history and save/reopen.
- Compare production Forge at pinned revision and document extensions,
  deferred gaps and any break. Historical steps remain frozen.
- S22 native Shape.rotate is a separate proposed review; no rotation
  implementation in S21.
