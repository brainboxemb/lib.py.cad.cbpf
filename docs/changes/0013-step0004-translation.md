# Change 0013 — Step0004 relative translation

Status: maintainer requested 2026-11-30; issue #28. Extends change 0011.
Use production Forge's existing relative move(x=0, y=0, z=0) method.
Do not add an OpenSCAD up() alias or general rotation/anchor/assembly API.

## Example

~~~python
from forge import Box

lower = Box(10, 10, 5)
upper = Box(20, 20, 8).move(z=5)
model = lower | upper
~~~

Current experiment boxes have their XY center and bottom at the origin,
so z=5 places the upper base exactly on the lower top. Production Forge
defaults to a fully centered Box (there the equivalent offset is 6.5).
This is an identified existing discrepancy, not an authorized origin
change. Retain the current origin convention pending maintainer review.

## Design

Shape.move returns TranslationShape, with an immutable TranslationIR
containing the operand ShapeIR and finite XYZ offsets in mm. Preserve
operation order for nested moves and composite operands; no geometry
evaluation or flattening. Do not mutate the source shape. No changes
to Forge, ModelIR or backend implementations. S4 both adapters reject
translation/Join explicitly; S5 executes both together and retains an
overlapping example as well as a face-touching stacked case for proof.

## Acceptance

Unit tests prove positive, negative, zero and mixed offsets, invalid
nonfinite/non-numeric coordinates, composite/nested ordering, and source
immutability. Clean installed integration loads the stacked example,
records typed IR evidence and proves frontend independence. Generated
source API includes move and translation types; concepts link to the
tested example. All four snapshots remain independently qualified;
full native regression executes the inherited single-box examples.
