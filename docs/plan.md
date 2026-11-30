# Forge DEV plan

This canonical plan on main contains only unfinished work. Completed
qualification history belongs in log.md; live status belongs in GitHub.

## Current work

### Public modeling API and cheatsheet (#30)

S4 geometry and corrections are qualified on dev (PR #25). Complete
the independently defined, categorized modeling contracts in S1–S4
(change 0015), source binding validation and executable contract
examples. Publish readable API Reference and Cheatsheet, separate from
developer internals. Verify candidate and permanent Pages output before
S5. The stable CAD source lane is not being promoted by this tooling
change.

### Step0005 — Relative move and Boolean Join backend execution

After the public API review, document and review move and Join execution
using the existing contract examples on StubBackend and SolidCraft. Prove result identity,
actual native geometry and trace; keep simulated evidence separate.
Prove both overlapping and face-touching stacked boxes, centered XYZ
origin, native body identity, and real geometry. No other Boolean
operation is required in S5.

### Step0006 — Boolean Cut and Intersect

After S5 acceptance, add both remaining basic CSG operations in one
coherent step: A - B (cut/difference) and A & B (intersection).
Reuse the proven frontend/IR/backend path. Test operand order,
nested expressions, native geometry and explicit failure behavior.
No optional fillet radius/segments or new public function aliases.

### Later

Independent objects (REQ-009), transforms, assemblies and other
requirements retain separate proofs. PythonSCAD is a semantic reference,
not a replacement for the existing Forge operator API.

### Focused CI follow-up (#22)

Draft-PR focus has passed live qualification. Verify manual Actions
dispatch step/layer inputs after the workflow is available on main.
The shared PR preview remains full-qualification-only; any extension
to exploratory evidence requires separate review.

## Ordering

S4 public API review -> S5 -> S6, with qualification at each boundary.
Work in coherent slices, not one PR per operator. Promote dev to main
only at an explicitly reviewed meaningful boundary. S1–S4 corrections and S4 geometry intent are qualified on dev; stable
CAD source promotion remains a separately reviewed boundary.
