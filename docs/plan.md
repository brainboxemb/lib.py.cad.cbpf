# Forge DEV plan

This canonical plan on main contains only unfinished work. Completed
qualification history belongs in log.md; live status belongs in GitHub.

## Current work

### Step0019 — Nested components (#100)

S18 permanently qualified in run 46645493211, dev 08685dfe; #96 closed.
S19 proposed nested context contract: [change 0042](changes/0042-nested-components.md).
Maintainer approved nested authoring plus naming API; implement and qualify in S19.
Stable CAD promotion remains separate.

### Subsequent conceptual reviews

| Step | Scope |
| --- | --- |
| 0019 | Nested components — design review (#100) |
| 0020 (provisional) | Shape-level mirroring — native geometry operation |
| 0021 (provisional) | Shape copy and body names — native independent body copy |

The ordering after the decorator is provisional. The S15 native schema review is recorded in change 0037; retain that evidence for future joint and grounding reviews. See [next modeling use cases](design/modeling-next-use-cases.md).
S18 must distinguish definition-local geometry from occurrence poses and
prove that copy inherits the source pose. Review mirroring alongside S18,
but qualify it separately after rigid placement and hierarchy: a reflection
changes handedness (determinant -1) and is not an ordinary rigid rotation.
SolidCraft 0.50.0 exposes solid.mirror and sketch.mirror; MitCAD 0.77.0
exposes mirror feature and sketch.mirror. Occurrence placement is strictly rigid; neither Component.mirror nor
Occurrence.mirror is in scope. To create left/right component variants,
author the reflected geometry inside a separate component definition using
a native shape mirror feature. Do not emulate mirroring through placement,
implicit deep copy or a synthetic component reflection layer. Maintainer
confirmed this limitation on 2026-12-01; no separate component mirror step. Constraints, patterns,
History folders, composite bounds anchors and topology remain separate reviews.

### Shape and Sketch naming/copy

Maintainer approved consistent naming and Shape copy. Separate focused
proof from nesting: Box/Cylinder/Sphere optional name=, extrude result
name=, Shape.copy(*, name=None), preserving independent body semantics.
Native SolidCraft solid.move(copy=true, body_name=...) and body.rename
support this; prove history and source retention, not synthetic rebuild.
Shape transformations return a new handle as before (use assignment or
chaining); no linked body instances. Review name propagation through
Boolean results and move/extrude, independent root selection and native
name collisions before implementing. Sketch already accepts a name
(Sketch(name="Profile")); native sketch.copy/paste is clipboard geometry
copy, not a linked occurrence or whole-sketch copy. Keep Sketch naming
unchanged and defer sketch/entity copying until concrete use cases.
No extra instance() API or variable-name inference.

### Deferred grounding and rigid-group unlocking

Maintainer decision 2026-12-01: no standalone locking implementation now.
SolidCraft 0.50.0 `occurrence.ground` fixes/frees a placement for the
joint solver; SolidCraft 0.52.0 `component.unlock` removes rigid joints
or an imported rigid group from a component's contents, allowing its
parts to move individually. These are different native operations.
Do not expose a generic lock/unlock pair or add a Forge joint solver
without a concrete joint/constraint use case and separate approval.
Keep the existing runtime pin and S18 placement behavior unchanged.
Locking has no reserved step number; review with future joints and constraints.
The next unimplemented steps are renumbered consecutively: S19 nested
components and S20 shape-level mirroring. Accepted S1–S18 are unchanged.

### Deferred Boolean result cardinality (#44)

S13 qualified independent roots, native split cut and save/reopen.
SolidCraft explicitly rejects empty intersection. Preserve this failure;
no kernel emulation. Downstream operations on multi-body or empty results
remain unsupported. Keep #44 open and carry the limitation forward until
broader Boolean support is needed and qualified.

### Deferred catalog implementation strategy

Keep direct typed code for now. Compare handwritten code, generation,
interpreted declarative mappings and hybrid approaches when the basic
modeling semantics are clear and a catalog of roughly ten shapes makes
repetition measurable. No generator or mapping interpreter yet.

### Later

Further transforms, parameters, configurations, assemblies and other
requirements retain separate proofs. PythonSCAD is a semantic reference,
not a replacement for the existing Forge operator API.

### Focused CI follow-up (#22)

Draft-PR focus has passed live qualification. Verify manual Actions
dispatch step/layer inputs after the workflow is available on main.
The shared PR preview remains full-qualification-only; any extension
to exploratory evidence requires separate review.

## Ordering

S19 nested components and occurrence names -> S20 shape mirroring -> S21 Shape copy and body names, with review and qualification at each boundary. Work in coherent slices, not one PR per operator. Promote dev to main only at an explicitly reviewed meaningful boundary. S1–S18 are permanently qualified and merged to dev; stable CAD source promotion remains separate.
