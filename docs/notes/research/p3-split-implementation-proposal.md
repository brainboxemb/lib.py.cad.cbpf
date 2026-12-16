# P3e — Proposed first split implementation

Review preparation only. S164 #1041 is the active product milestone. No
new step number, public signature or product change is authorized by this
note. Rebase the implementation plan onto the accepted S164 revision after
its permanent test and archive.

## 1. Public behavior for review

Use the existing material authoring type and plane representation:

```python
from cbpf import Anchor, Box, Parameter, Plane

section_mm = Parameter("section_mm", 7, unit="mm")
stock = Box(20, 8, 6, anchor=Anchor.BOTTOM).move(x=10)
model = stock.split(Plane.YZ.move(x=section_mm))
```

Proposed signature: `Shape.split(plane: Plane | ConstructionPlane) -> Shape`.

The complete partition is one authored material result. With the example
above it contains two closed bodies of 336 and 624 mm³ at the initial
position. The plane and stock dimensions remain editable. A concave
stock may produce more than two bodies; the count can change on valid
saved edits. The result is not a tuple, list, component or occurrence
collection. Do not treat either side as a singleton merely because the
initial partition happens to contain two pieces.

The first candidate is a terminal result: display/export the partition
as a whole, including unrelated independent roots and component-local
definitions where measured evidence permits. No index, per-piece body
name, side selector, chained transform, pattern or Boolean is approved.
An invalid saved edit where the plane misses the stock reports the
existing engine feature error; restoring an intersecting plane must
recover the partition. No rebuild or synthetic cutting geometry.

Follow-up review can introduce oriented half-space selection with the
existing plane normal. Each side must have its own set semantics; a
single-body consumer is only valid for a proven scalar side. The
original-body versus sole-created-body rule is an adapter observation,
not the frontend's definition of a positive or negative side.

## 2. Compatibility and architecture

Pinned production SCPF
[0baee90c](https://github.com/brainboxemb/lib.py.cad.scpf/tree/0baee90cba948910821673293c2c58b8c58673f5/cadlib/src/scpf):
the Shape public methods, frontend operations, body and operations IR,
operation normalizer, SolidCraft features and operations were inspected.
None of these owners expose a Split or Scale operation. This is a new
CBPF extension, not routine parity. No production changes, consumer
migration, or alterations of existing mirror/Boolean/pattern signatures.

Candidate source inspected at S164 Ready head
[a1b4ea1f](https://github.com/brainboxemb/lib.py.cad.cbpf/tree/a1b4ea1f31e387f56f96746d48d9629069c5d18a):

- **Authoring:** reuse `Shape` and the existing owner registration,
  replacing one current root after validation. Reject independent reuse
  of the consumed source in the same model; preserve other roots and
  avoid implicitly copying a body that was meant to be split.
- **IR:** one immutable split operation containing the exact source
  `ShapeIR` and existing `Plane | ConstructionPlaneIR`. Its lineage is
  a material partition boundary. It has no engine feature ID or names
  and no chosen single-body origin. Keep result cardinality separate
  from operation identity; do not extend the occurrence producer type.
- **Planning:** reuse the existing dependency scheduler. A split
  consumes one stable scalar material result and produces a terminal
  material collection with its own result role. Validate all owner,
  exclusivity, configuration and presentation restrictions before any
  commands. Never infer eligibility from initial observed body count.
- **Plane:** standard or translated/literally rotated plane through the
  existing construction-plane intent. The current `plane_commands`
  and observed feature binding already preserve editable rotations
  for mirror. Verify the same exact plane-feature dependency for split
  before promising symbolic angle support. Reuse those operations,
  not a competing plane construction system.
- **Adapter:** bind one observed source name in its owner and the
  exact plane. Require one managed split feature; the measured command
  retains the source name on its positive half-space and adds the
  other pieces. Validate the complete inventory, exact transition and
  body membership independently before committing the material ledger.
  The partition may contain two or more pieces, not a fixed pair.
  All created names must be distinct from live/completed bodies.
  Unselected bodies and ownership in other components must be unchanged.
- **Execution:** `BodyExecution.record(identities, consumed=(target,),
  feature=...)` can represent a partition directly, with no second
  ledger or per-piece authored roots. Existing scalar and complete-set
  demands remain distinct. The final planned roots must account for
  every live result. Reuse the S163 independent owner inventory
  observation/validation mechanism; factor only the common operation
  if needed, retaining fixed-participant cut criteria.

The assembly executor builds definitions before linked copies and
captured placements. This is important: owner-local geometry can be
authored before a source occurrence has a nonidentity placement.
The pinned engine maps explicit world points/planes to the selected
body frame when it is already placed. A world-space command contract
is not an argument for storing world coordinates or backend transforms
in neutral IR. Preserve the existing realization order.

## 3. Ordered work packages (pending review)

| Package | Acceptance evidence |
| --- | --- |
| Public/neutral | One current root replaced, plane length/angle roles preserved, exact source and unrelated roots; no implicit side selection; invalid/cross-owner/reused sources refused. |
| Source/compiler | Explicit terminal model and implicit independent roots, model bytes/file equivalence, source serialization and parameter dependencies. |
| Plan/translation | Exact stable scalar input; terminal collection output independent of observed count; unsupported consumers rejected before CAD changes; other adapter refuses the unsupported operation explicitly. |
| Result validation | Managed feature, only expected receiver changes, exact created/retained material and owner inventory; reject missing/foreign/duplicate effects and malformed feature without committing ledger. |
| Root geometry | Standard and oblique plane, parameter edits and reopen, separate witness, exact volume/bounds, two-body and concave three-body partition; invalid plane edit and recovery. |
| Component geometry | Definition-local partition with two linked occurrences, source placement and height changes, preserved shared definition membership and occurrence poses. |
| Angle support | Exact observed construction plane dependency, independently clipped polygon areas and bounds after angle/position edits; saved replay. |
| Regression | Complete-set patterns, scalar geometry, joint cuts, body copies, existing plane consumers and S164 occurrence patterns all unchanged. |

## 4. Review boundary

The next product step may begin only after S164 owner-authorized merge,
permanent evidence and archive. Decide whether this terminal Split
signature and bounded initial scope are the desired public contract.
Further side selection, Scale, and CNC relief are separate reviewed
extensions. Keep the unverified cases and direct-engine counterexamples
in the P3 research branches; do not lower acceptance criteria to
accommodate a particular backend.
