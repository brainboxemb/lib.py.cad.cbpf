# Forge DEV plan

This canonical plan on main contains only unfinished work. Completed
qualification history belongs in log.md; live status belongs in GitHub.

## Current work

### Step0007 — Heterogeneous primitives (#48)

S6 passed full candidate qualification and was merged into dev.
Permanent dev qualification 46448170837 passed.
Review [change 0023](changes/0023-heterogeneous-primitives.md): Cylinder
and Sphere, centered origins and principal and arbitrary vector cylinder axes, mixed Boolean
geometry, same typed path. Axis and Vector scope approved; angle constructors and rotations deferred.
No code generation or interpreted mappings; no changes to older snapshots.

### Next conceptual reviews after the basic Boolean proof

See [next modeling use cases and implementation strategy](design/modeling-next-use-cases.md).
After S7, review semantic
anchors and alignment, topology-dependent face references, and
components/independent bodies followed by reusable occurrences. Develop
each through API, neutral IR, Engine, backend, scripted connector and
native evidence, with separate approval before implementation. Exact
snapshot boundaries and public signatures remain open.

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

S6 permanent qualification -> S7 heterogeneous primitives -> anchor and face references -> independent objects and Components, with qualification and review at each boundary.
Work in coherent slices, not one PR per operator. Promote dev to main
only at an explicitly reviewed meaningful boundary. S1–S5 are qualified on dev; stable CAD source promotion remains a separately reviewed boundary.
