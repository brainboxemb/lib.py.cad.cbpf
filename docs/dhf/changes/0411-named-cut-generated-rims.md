# Change 0411 — Named cut-generated rims (S145)

Status: accepted on DEV at `dc60c1e3`. Ready and permanent primary
qualification and immutable snapshot passed. See the
[final review](../history/reviews/step0145-named-cut-generated-rims.md). Baseline DEV S144
`c42ce8f2511f1aede7ba1f2fbddbf3a4b3e641ab`.
Implementation started only after S144 permanent primary 48974374287 and exact-tree snapshot 081deef8 were verified.
Refs #752, #946 and #947.

## Objective

Use the existing semantic operation selector for a named direct
face-attached sketch cut. The current implementation recognizes named
holes and edge modifiers but not an ordinary named sketch cut.
Do not add another selector, registry, geometry fallback or IR format.

```python
from cbpf import Box, Edges, Faces, Hole, Plane, Sketch, SlotCenterToCenter2D, feature

board = Box(200, 120, 10)
board = board + Hole(d=5).on(board.top)
with Sketch("Clamp slot", plane=board.face(Faces.TOP)) as slot:
    SlotCenterToCenter2D((20, 15), (40, 15), 8)
tool = slot.extrude(through_all=True)
with feature("Slot"):
    cut = board - tool
finished = cut.chamfer(0.5, edges=Edges.from_operation("Slot", faces=(Faces.TOP,)))
pair = finished.linear_pattern([tool, finished], count=2, spacing=35)
upper = pair.mirror(Plane.YZ, source=[tool, finished, pair])
model = upper.mirror(Plane.XZ, source=[tool, finished, pair, upper])
```

## Contract

- Existing neutral CUT lineage admits the unsuppressed feature name.
  Keep exact receiver identity and reject duplicate, missing, suppressed
  or independent body history.
- Backend plan binds the observed named target-bound extrusion cut.
  Other unsupported physical cut families are not implied.
- Reuse the existing before/after generated-face observation and
  adjacent-face edge selector. Select all four exact upper-rim edges;
  exclude unrelated holes, lower rim and outer boundary.
- Keep existing Hole, modifier, and named-profile selection contracts.
  No public signature or IR serialization change.

## Verification

Unit: immediate and earlier named cut, both fillet and chamfer;
unknown, duplicate, suppressed, copied receiver. Controlled topology:
four exact upper-edge indices, stale/missing face and ambiguous top.

Measured: one slot with unrelated bore, then the eight-slot composition
above. One closed plate, exact station sets, independent volumes,
cylindrical walls, conical surfaces and straight sloping sides, unchanged
lower rims. For each stadium slot r=4, L=20, t=thickness, c=chamfer:
volume removed = (2*r*L+pi*r^2)*t+c^2*(L+pi*(r+c/3)).
Check saved thickness, pitch and chamfer edits, restore and reopen.
No fixed coordinate picks in the authored modifier.

Keep this reference change independently deliverable. Integrated actual
Simple MFT and Flex Bench Dog catalog verification follows separately
after acceptance (proposed S146); no catalog migration or stable
promotion in this step. The earlier S145 integrated-consumer target
is split to avoid holding DEV for a separate reference change.

Research baseline and exact catalog oracle:
`docs/notes/research/s145-consumer-verification-draft.md` in #948,
revision 1c877d3ec79230ed5afe2a74db8568ad4b82d80c.

## Fillet parity

The owner requested measured fillet parity, not merely shared unit
selection. Parameterize the existing one-slot and eight-slot geometry
witnesses over chamfer and fillet. Use independent fillet cross-section
area A=c²(1−π/4), first moment M=c³(5/6−π/4), and removed volume
(2L+2πr)A+2πM. Check original wall and expanded upper arc lengths,
quarter-torus blend areas, unchanged lower and unrelated hole rims, and
saved size, thickness and pitch edits. The existing named-operation
policy remains restricted to holes and direct face-attached sketch
extrusion cuts; do not admit an arbitrary named boolean cut simply
because its lineage is CUT. The old negative box-cutter case remains.
