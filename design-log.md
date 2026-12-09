# Step0131 — Functional specifications and verification

Change 0334, issue #702. The corrected S130 behavior is accepted and remains
unchanged. Retire the initial repository requirements from current product
traceability; preserve historical records. The functional specification is
leading, with existing API, backend specification, verification and test
links. No new modeling API or framework. Review the Box pilot and actual
SCPF/CBPF behavior before changing any modeling contract. See the change
record for the A01–A06 work plan and acceptance checkpoints.

## Production comparison

Read production SCPF main at 92a32a8d08ae7dd50579a19f72edfaf21c3ce5f9:
`cadlib/src/scpf/frontend/primitives.py`, `shape.py`, `placement.py`,
and `cadlib/tests/frontend/test_primitives.py` and
`cadlib/tests/ir/test_boolean.py`.

| Subject | Preserved concept | Existing difference |
| --- | --- | --- |
| Box | Three dimensions in mm along X, Y, Z; center default, bottom anchor at Z zero; symbolic bounds arithmetic | SCPF calls the Z dimension thickness; CBPF calls it height and accepts an optional name. |
| Boolean operators | Immutable authored shapes, + and \| join, - cut, & intersect, ordered nested expressions | Representation and backend implementation are independent; equivalent intent does not establish identical support for all result shapes. |
| Relative placement | Place supported geometry with respect to another shape and preserve offsets | SCPF takes a target shape, face and offset pair; its feature attachment helper does not accept a Box child. CBPF uses object-owned references and separate x/y offsets and proves the stated Box placement case. |
| Composite top | Use a known receiving shape for subsequent operations | The CBPF proof selects the measured highest planar top for the supported history; it is not evidence that the SCPF placement interface has the same behavior. |

S131 changes documentation and verification, not the public Python
signatures or CAD implementation. Existing differences above are neither
new compatibility breaks nor an instruction to change SCPF. Arbitrary
split-solid operations, general saved reference constraints and successful
empty intersections remain outside this pilot. The separately proposed
test selection simplification is not an implemented architecture change.

## Review and acceptance

Focused measured pilot 48251969276 passed; final source-only correction
48252907883 passed, including all affected infrastructure modules.
Pages 48252907679 passed rendering and browser checks. A06 engineering
review of the existing approved scope is complete; full qualification is
required before integration. Extension beyond the pilot or a change to
test selection policy requires separate approval. See Change 0334.
