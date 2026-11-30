# Forge DEV plan

This canonical plan on main contains only unfinished work. Completed
qualification history belongs in log.md; live status belongs in GitHub.

## Current work

### Step0004 — Boolean Join frontend and IR (#23)

Approved revised change 0011: retain production Forge semantics. A + B
(or A | B) creates one Boolean Join intent with ordered nested operands,
not a group of independent objects. Prove the existing Model root,
operator API, typed IR and clean installed example without CAD runtime.
Both backends must reject the new intent explicitly until S5; retain
single-box regression. Review generated API and evidence before S5.

### Step0005 — Boolean Join backend execution

After S4 acceptance, document and review real Join execution using the
same example on StubBackend and SolidCraft. Prove result identity,
actual native geometry and trace; keep simulated evidence separate.
Use an overlapping, non-contained box pair so the result differs
from each operand. No other Boolean operation is required in S5.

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

S4 -> S5 -> S6, with a review and qualification at each snapshot boundary.
Work in coherent slices, not one PR per operator. Promote dev to main
only at an explicitly reviewed meaningful boundary. S2/S3 source and
focused CI are integrated and qualified on dev, not yet promoted to
the stable source lane.
