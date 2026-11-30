# Change 0023 — Heterogeneous primitive geometry (S7)

Status: PROPOSED, 2026-11-30, issue #48. Await approval of public
signatures and scope before implementation. This is UC4 from
[modeling-next-use-cases.md](../design/modeling-next-use-cases.md).
S6 is merged to dev; its permanent qualification is the entry gate.
Preserve all earlier snapshots. No new architecture layer.

## Public API

Proposed centered primitives, following the production Forge constructor
names and default origin:

~~~python
from forge import Axis, Box, Cylinder, Sphere

cylinder = Cylinder(d=10, h=20)
horizontal = Cylinder(d=10, h=20, axis=Axis.X)
sphere = Sphere(10)

model = Box(60, 40, 10) - cylinder
~~~

Cylinder accepts keyword-only d (diameter in mm), h (axial height
in mm), axis (Axis.X/Y/Z, default Z). Sphere accepts radius in mm,
not diameter. Axis is an auxiliary value type, not a shape constructor.
Both are centered in all three axes. Explicit anchor, arbitrary direction,
rotation, taper and rounding remain outside S7. The old Box signature
and every existing Shape operation remain unchanged.

Source inspection: production Forge main frontend/primitives.py defines
Cylinder(*, d, h, axis=Axis.Z, anchor=Anchor.CENTER) and
Sphere(radius, *, anchor=Anchor.CENTER). S7 deliberately implements
a subset, not the complete production contract.

## Frontend and IR

~~~python
class Axis(str, Enum):
    X = "x"
    Y = "y"
    Z = "z"

@dataclass(frozen=True)
class CylinderIR:
    diameter: float
    height: float
    axis: Axis = Axis.Z

@dataclass(frozen=True)
class SphereIR:
    radius: float

class Cylinder(Shape):
    def __init__(self, *, d: float, h: float, axis: Axis = Axis.Z):
        super().__init__(ShapeIR(CylinderIR(d, h, axis)))

class Sphere(Shape):
    def __init__(self, radius: float):
        super().__init__(ShapeIR(SphereIR(radius)))
~~~

Pseudocode omits validation and serialization for brevity. Axis is
backend-neutral. IR validates positive finite dimensions (reject bool)
and valid axes, even for direct IR construction. Share only proven
repeated validation if useful; do not introduce a general GeometryIR
base, registry or generated code. Extend the existing ShapeIR geometry
union; common placement and BooleanIR stay as in S6.

For the cut above:

~~~yaml
type: model
objects:
  - position: [0, 0, 0]
    geometry:
      type: boolean
      operation: cut
      left:
        position: [0, 0, 0]
        geometry: {type: box, length: 60, width: 40, height: 10}
      right:
        position: [0, 0, 0]
        geometry: {type: cylinder, diameter: 10, height: 20, axis: z}
~~~

## Native lowering

Keep the existing ordered plan and observed identity binding. A primitive
may be a BoxIR, CylinderIR or SphereIR; a BooleanIR still follows the
existing recursion. A small explicit primitive dispatch constructs its
typed native command, shared by new/join/cut/intersect. Avoid copying
Boolean traversal for each primitive. A composite tool is still lowered
independently when needed. Forge, Session and Connector require no
primitive-specific behavior.

SolidCraft 0.50.0 describes solid.cylinder (diameter/height, base, axis)
and solid.sphere (radius, center), both with operation and targets.
Sources: tool.cad.reference/reference/solidcraft/versions/0.50.0/describe/
solid.cylinder.json and solid.sphere.json. These are command schemas,
not runtime qualification.

Cylinder base is world center minus half the height along the selected
axis. Sphere center is the accumulated position. For the example cut:

~~~text
solid.box(length=60, width=40, height=10,
          corner=[-30,-20,-5], operation=new, body_name=Box)
=> observe target identity

solid.cylinder(diameter=10, height=20, axis=Z,
               base=[0,0,-10], operation=cut, targets=[observed target])
=> observe surviving result
~~~

The native body name request is not a prediction of the returned identity.
Temporary command names may be allocated deterministically, as in S6.
Keep the single-result limitation explicit, not a universal Shape
invariant (issue #44).

## Concrete acceptance cases

All dimensions and positions below are millimeters. Analytic volumes
are independent expected values, not captured from the backend.

| Example | Model | Expected volume (mm³) | Bounds min -> max |
| --- | --- | --- | --- |
| Cylinder Z | Cylinder(d=10,h=20) | 500π | (-5,-5,-10) -> (5,5,10) |
| Cylinder X | Cylinder(d=10,h=20,axis=Axis.X) | 500π | (-10,-5,-5) -> (10,5,5) |
| Cylinder Y | Cylinder(d=10,h=20,axis=Axis.Y) | 500π | (-5,-10,-5) -> (5,10,5) |
| Sphere | Sphere(10) | 4000π/3 | (-10,-10,-10) -> (10,10,10) |
| Moved sphere | Sphere(10).move(x=3,y=-2,z=6) | 4000π/3 | (-7,-12,-4) -> (13,8,16) |
| Round through-hole | Box(60,40,10) - Cylinder(d=10,h=20) | 24000 - 250π | (-30,-20,-5) -> (30,20,5) |
| Round boss | Box(60,40,10) + Cylinder(d=10,h=20).move(z=10) | 24000 + 375π | (-30,-20,-5) -> (30,20,20) |
| Mixed intersection | Cylinder(d=30,h=10) & Sphere(10) | 2750π/3 | (-10,-10,-5) -> (10,10,5) |

The boss overlaps the plate by 5 mm; no reliance on tangency.
The mixed intersection is the central spherical slab from z=-5 to +5.

Prove all cases through the real public model.py, expected IR fixture,
scripted connector fixture, actual native commands and native geometry.
Check one closed body and observed result identity, analytic volume,
bounds, screenshot and session log. Investigate actual curved-solid
measurement precision before choosing a justified tolerance; keep
existing box regression tolerances. Test invalid dimensions/axis and
immutable placement/composition. Replace the unsupported Sphere example
in S7 with Cone or another actually unavailable primitive; keep earlier
steps unchanged. The public API reference should expose Axis values as
an auxiliary type, not a constructor; validate the real signatures and
examples. Do not create a general type metadata system.

## Impact and deferred review

REQ-001/002/010/011/024/025/027: heterogeneous geometry through the same
typed path and connector substitution; no new execution subsystem.
Carry S6-L01/#44 and S6-L03 (placement versus history) forward into S7's
design log. S6-L02's Box-only constraint is resolved only on successful
S7 qualification. Anchors are the next proposed conceptual case; faces
and Components remain separate reviews. Reconsider code generation or
declarative mappings only when repetition is demonstrated across a
larger primitive catalog. No implementation authorized by this proposal.
