# Forge DEV plan

This canonical plan on main contains only unfinished work. Completed
qualification history belongs in log.md; live status belongs in GitHub.

## Current work

### Step0005 — Common Shape and connector substitution (#33, #36)

Implement the approved [three-use-case design](design/shape-ir-backend.md)
in a new independently installable S5 snapshot (PR #35). Changes 0016,
0017 and 0018 cover common immutable ShapeIR, geometric placement,
ordered composites, readable API usage and the real SolidCraft backend
with native or scripted line connector. Preserve S1–S4. Qualify centered
and translated boxes, overlapping and touching unions, chained and
translated composites; compare independent wire fixtures and observed
native geometry. Distinguish simulated and native evidence. Complete
candidate and permanent Pages verification before S6. No public
Component, explicit history move, or generic CSG expansion yet.

### Step0006 — Boolean Cut and Intersect

After S5 acceptance, add both remaining basic CSG operations in one
coherent step: A - B (cut/difference) and A & B (intersection).
Reuse the proven frontend/IR/backend path. Test operand order,
nested expressions, native geometry and explicit failure behavior.
No optional fillet radius/segments or new public function aliases.

### Next conceptual reviews after the basic Boolean proof

See [next modeling use cases and implementation strategy](design/modeling-next-use-cases.md).
Review heterogeneous primitives (e.g. cylinder and sphere), semantic
anchors and alignment, topology-dependent face references, and
components/independent bodies followed by reusable occurrences. Develop
each through API, neutral IR, Engine, backend, scripted connector and
native evidence, with separate approval before implementation. Exact
snapshot boundaries and public signatures remain open.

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

S5 composition and connector qualification -> S6, with qualification at each boundary.
Work in coherent slices, not one PR per operator. Promote dev to main
only at an explicitly reviewed meaningful boundary. S1–S4 corrections and S4 geometry intent are qualified on dev; stable
CAD source promotion remains a separately reviewed boundary.
