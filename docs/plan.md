# Forge DEV plan

This canonical plan on main contains only unfinished work. Completed
qualification history belongs in log.md; live status belongs in GitHub.

## Current work

### Step0018 — Occurrence placement (#96)

S17 qualified in run 46641073672 and merged to dev at 0cd58b2a (PR #95). Permanent dev qualification 46641956689 passed; #93 closed. S18 approved and implemented in PR #98; initial native and integration gates passed, style-only corrections are undergoing qualification. See [change 0041](changes/0041-occurrence-placement.md). Stable CAD promotion remains separate.

### Subsequent conceptual reviews

| Step | Scope |
| --- | --- |
| 0018 | Occurrence placement — translation and rotation; relative vs absolute |
| 0019 | Deferred — occurrence grounding / component unlocking; revisit with joints |
| 0020 | Nested components |
| 0021 (provisional) | Shape-level mirroring — native geometry operation |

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

### Deferred grounding and rigid-group unlocking

Maintainer decision 2026-12-01: no standalone locking implementation now.
SolidCraft 0.50.0 `occurrence.ground` fixes/frees a placement for the
joint solver; SolidCraft 0.52.0 `component.unlock` removes rigid joints
or an imported rigid group from a component's contents, allowing its
parts to move individually. These are different native operations.
Do not expose a generic lock/unlock pair or add a Forge joint solver
without a concrete joint/constraint use case and separate approval.
Keep the existing runtime pin and S18 placement behavior unchanged.
Reserve S19 as deferred; continue with S20 nested components after S18.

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

S18 placement -> S20 nested components (S19 deferred), with review and qualification at each boundary. Work in coherent slices, not one PR per operator. Promote dev to main only at an explicitly reviewed meaningful boundary. S1–S17 are permanently qualified and merged to dev; stable CAD source promotion remains separate.
