# Change 0143 — Positioned and rotated construction planes (S92)

Refs #291, #297. Roadmap continuation approved 2026-12-04; routine
production parity is covered by the standing approval in AGENTS.md.
Production baseline: brainboxemb/lib.py.solidcraft.forge@538faa7e999b5b40c111d1a7c105bbceb15c7ce5, 
cadlib/src/scpf/frontend/sketch.py (Sketch constructor) and
cadlib/src/scpf/backends/solidcraft/sketch.py (_sketch_plane_frame).
No changes to production.

## Contract and design impact

- Already supported: Sketch(plane=Plane.XY, offset=length), including
  signed symbolic standard-plane offsets. Preserve existing IR and
  right-handed XY/XZ/YZ conventions, particularly XZ normal -Y.
- Restore production Sketch keyword arguments origin=(x,y,z) and
  rotation=(rx,ry,rz) for explicit standard planes. Origin is owner-local
  and may retain length expressions. Fixed finite Euler degrees rotate the
  basis X then Y then Z about the sketch origin. Origin and rotation may
  be combined; nonzero offset may not be combined with either. Face and
  Reference supports retain their existing contract.
- Extend existing SketchIR rather than create a separate manager or
  backend-dependent object. Preserve the serialized legacy form when
  neither new argument is used. Use existing neutral rotation mathematics
  and native sketch.create explicit frame, frame=component. Do not move
  the resulting body to approximate a sketch plane.
- First slice: standalone sketch and finite extrusion, including native
  profile picks. Existing historical cardinal datums may use the exact
  authored basis and origin; unsupported non-cardinal references must
  remain explicit failures. Do not infer native qualification for
  rotated revolve, loft, path pattern, or MitCAD.
- Reusable plane value and arbitrary native mirror (#297) require a
  separate native capability check and public contract review; this
  production-parity slice does not silently choose Plane.rotate syntax.
  #291 already has the offset solution for the consumer's three sketches.

REQ-002/008/010/013/014: retain neutral origin expressions and basis
intent, observe native sketch identity and actual geometry, verify saved
parameter edits without body moves. REQ-015 remains unproven for other
backends. No new dependencies, engine or connector lifecycle.

## Ordered work and evidence

1. Audit qualified offset behavior and production constructor/lowering.
2. Implement the existing production origin/rotation spelling and typed
   neutral validation; guard unsupported compositions explicitly.
3. Add source contract and cheap unit/scripted lowering proof. Add a
   native IR case for an asymmetric rotated, translated sketch with an
   editable origin and extrusion extent; inspect actual plane and bounds
   before and after reopening. Reuse shared fixtures.
4. Qualify focused static/unit/integration/docs and relevant native
   collection; resolve ordinary failures before full exact-head gate.
5. Check native arbitrary plane mirror contract and document separate
   remaining reusable-plane scope. Do not declare #297 or consumer
   acceptance based only on the sketch proof.
6. Reconcile test-track changes at compatible boundary, final exact-head
   acceptance, permanent evidence and immutable archive before advancing
   a dependent modeling step. No acceptance claimed in this design.

Do not reopen #403 unless its recorded trigger occurs.

## Native capability audit

The pinned SolidCraft 0.54.1 reference in tool.cad.reference
(versions/0.54.1/describe/solid.mirror.json) explicitly supports a plane
name/id or an explicit origin/normal or origin/x_dir/y_dir. It follows
length expressions in the origin. No rotation-copy workaround is required
by the documented command. Add one direct native asymmetric box mirror
with independent expected world bounds and save/reopen. This is native
capability evidence only, not public Plane.rotate / Shape.mirror support.
The same reference confirms sketch.create explicit symbolic origin and
component frame.

Cheap qualification 47396817680 passed after registering the new native
module and exact neutral frame dependencies. Initial runs failed before
CAD (unmapped native module and restricted import inventory respectively).
Next gate batches native signed extrusion and construction-plane cases.
