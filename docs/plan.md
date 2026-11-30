# Forge DEV plan

This canonical plan on main contains only unfinished work. Completed
qualification history belongs in log.md; live status belongs in GitHub.

## Current work

### Step0010 — On and Align (#61)

S9 merged to dev at 1b774c82; permanent qualification 46495124522 passed.
The maintainer selected on and align together as the next placement slice.
Review [change 0029](changes/0029-on-and-align.md) and approve the exact
surface-relative positioning contract before implementing an independent
S10 snapshot. Preserve the existing S9 named reference and attach semantics.

### Subsequent conceptual reviews

See [next modeling use cases and implementation strategy](design/modeling-next-use-cases.md).
Topology-dependent faces, explicit composite bounds anchors, independent
bodies/Components and reusable occurrences remain separate reviews.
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

S10 on/align -> face references -> independent objects and Components, with qualification and review at each boundary.
Work in coherent slices, not one PR per operator. Promote dev to main
only at an explicitly reviewed meaningful boundary. S1–S9 have passed candidate qualification and are merged to dev; stable CAD source promotion remains a separately reviewed boundary.
