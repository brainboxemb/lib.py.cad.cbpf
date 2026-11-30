# Forge DEV plan

This canonical plan on main contains only unfinished work. Completed
qualification history belongs in log.md; live status belongs in GitHub.

## Current work

### Step0009 — Oriented object references and attachment (#56)

S8 passed full candidate qualification and was merged into dev at
97d9db66fd603cc7e5ebfc27fafbff14d6130274. Permanent qualification
46479576859 passed. See the [accepted S8 design log](https://github.com/brainboxemb/lib.py.cad.forge.DEV/blob/97d9db66fd603cc7e5ebfc27fafbff14d6130274/step0008/design-log.md).

The approved candidate is PR #58: named object references and oriented
attachment, e.g. cyl.attach(box.right, cyl.bottom). The child retains its
object-local datums as it turns; Anchor still selects world bounds.
Attachment and Boolean operations remain separate. Full qualification
and permanent publication are required. Persistent native attachment
constraints are not established; review them with native topology and
parametric dependencies. Geometry source layout and Pages fixes are
tracked in #53 (PRs #59 and #60).

### Subsequent conceptual reviews

See [next modeling use cases and implementation strategy](design/modeling-next-use-cases.md).
Topology-dependent faces, explicit composite bounds anchors, independent
bodies/Components, alignment and reusable occurrences remain separate reviews.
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

S9 attachment qualification -> face references -> independent objects and Components, with qualification and review at each boundary.
Work in coherent slices, not one PR per operator. Promote dev to main
only at an explicitly reviewed meaningful boundary. S1–S8 have passed candidate qualification and are merged to dev; stable CAD source promotion remains a separately reviewed boundary.
