# Forge DEV plan

This canonical plan on main contains only unfinished work. Completed
qualification history belongs in log.md; live status belongs in GitHub.

## Current work

### Step0021 — Independent body copy and naming (#114)

Public contract approved in [change 0045](changes/0045-shape-copy-naming.md).
Candidate PR #116. All five qualification layers passed run 46672602375;
additional native edge cases are being qualified. Native mirror history
reserves removed body names, requiring explicit safe rename/mirror
lowering. Follow-up #122 records the unsupported cross-group copy
dependency boundary; reject rather than rebuild. Stable CAD promotion
remains separate.

### Subsequent conceptual reviews

| Step | Scope |
| --- | --- |
| 0021 | Shape copy and body names — native independent body copy (#114) |
| 0022 (provisional) | Shape rotation — native geometry, not occurrence placement (#120) |
| 0023 (provisional) | Topology-dependent face reference (#121) |
| 0024 (provisional) | Face-attached sketch and native cut proof (#121) |

Review [S22 rotation](changes/0046-shape-rotation.md) and [topology/attached sketch preparation](design/topology-and-attached-sketch.md) while S21 qualifies. Neither proposal authorizes implementation. Subsequent numbering is provisional. The S15 native schema review is recorded in change 0037; retain that evidence for future joint and grounding reviews. See [next modeling use cases](design/modeling-next-use-cases.md).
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

Maintainer approved consistent naming, Shape copy, name getter and rename.
See [change 0045](changes/0045-shape-copy-naming.md) (#114). Separate focused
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

### Sketch patterns and extrusion profile selection (#103)

Review together with native sketch patterns, not in S19. MFT acceptance:
one seed circle, associative rectangular grid (e.g. 9 x 7 at 76 mm),
extrude/cut all hole profiles except selected grid positions, or select
only a subset. Keep `profiles=` terminology consistent with SolidCraft.
Candidate API (not final): `sketch.extrude(-15, profiles=pattern.exclude([(0, 0), (8, 6)]))`
and `pattern.select([...])`. Indices are pattern-local, zero-based, not
physical pick coordinates. Do not duplicate pitch calculations or
individually author the circles. Investigate native pattern instance
identity, curve-to-profile binding, survival on pitch/count edits,
selection of exact regions and face-attached cuts. Preserve existing
production Forge profile selection functionality; do not blindly copy
the exact_regions boolean into the new public API. Qualify against
real MFT geometry, native history, hole locations/count and volume.
No new step number until pattern review is scheduled.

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

S21 copy and naming -> S22 Shape rotation -> topology references and attached sketches (provisional). Review and qualify at each boundary. Work in coherent slices, not one PR per operator. Promote dev to main only at an explicitly reviewed meaningful boundary. S1–S20 are permanently qualified and merged to dev; stable CAD source promotion remains separate.
