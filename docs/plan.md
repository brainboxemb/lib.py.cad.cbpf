# Forge DEV plan

This canonical plan on main contains only unfinished work. Completed
qualification history belongs in log.md; live status belongs in GitHub.

## Current work

### Step0011 — Sketch (#64)

S10 candidate qualification passed and PR #63 merged to dev at 03dae5f5.
Permanent run 46505816904 and publication still require confirmation.
Review [change 0030](changes/0030-first-class-sketch.md): standalone
Sketch, 2D primitives, separate typed intent and native sketch evidence.
The maintainer approved peer API categories Primitives 2D, Primitives 3D
and Sketch, plus Geometry, Transformations and Booleans. Exact authoring
and execution details require review before implementation.

### Subsequent conceptual reviews

See [next modeling use cases and implementation strategy](design/modeling-next-use-cases.md).
Extrude and region selection follow standalone Sketch. General topology
queries are deferred until an authored-reference gap is demonstrated.
Constraints, patterns/mirror, History folders, explicit composite bounds
anchors, independent bodies/Components and reusable occurrences remain
separate reviews.
Develop each through API, neutral IR, Engine, backend, scripted connector
and native evidence with explicit approval.

### Deferred Boolean result cardinality (#44)

Review zero, one and multiple realized bodies, disconnected solids,
replacement native identities and empty results before independent
objects and Components, or earlier when an example needs them.
S6's single surviving native body constraint is temporary, not a
permanent Shape/IR invariant. See issue #44 and S6 design-log.md.
Each subsequent step's design log must carry this item forward until
resolved or explicitly superseded.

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

S10 qualification -> S11 Sketch -> Extrude/region review -> independent objects and Components, with qualification and review at each boundary.
Work in coherent slices, not one PR per operator. Promote dev to main
only at an explicitly reviewed meaningful boundary. S1–S10 have passed candidate qualification and are merged to dev; stable CAD source promotion remains a separately reviewed boundary.
