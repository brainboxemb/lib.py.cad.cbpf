---
title: "Single hole family"
sidebar:
  exclude: true
excludeSearch: true
---

Create a simple blind or through-all hole.

Snapshot **step0136** · passed (adopted)

[API reference](../../../api/) · [Expected behavior](#expected-behavior) · [Verification evidence](#verification-evidence)

## hole_simple

```python
from cbpf import Box, Hole, Vector

model = Box(60, 40, 10, name="Plate") + Hole(d=6, direction=Vector(0, 0, -1)).at(
    0, 0, 5
)
```

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1b7f5666b7e8fd58fe09234bfb4f0c759b1790a3/current/step0136/examples/hole_simple/model.sc) · [Geometry verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1b7f5666b7e8fd58fe09234bfb4f0c759b1790a3/current/step0136/examples/hole_simple/verification.json) · [Native session trace](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1b7f5666b7e8fd58fe09234bfb4f0c759b1790a3/current/step0136/examples/hole_simple/session.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1b7f5666b7e8fd58fe09234bfb4f0c759b1790a3/current/step0136/examples/hole_simple/ir.json) · [Execution evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1b7f5666b7e8fd58fe09234bfb4f0c759b1790a3/current/step0136/examples/hole_simple/execution.json)

![Native model preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/1b7f5666b7e8fd58fe09234bfb4f0c759b1790a3/current/step0136/examples/hole_simple/preview.png)

## Expected behavior

| Behavior | What Forge must do |
| --- | --- |
| {{< forge-anchor "spec-drill-direction" "Direction" >}} | For absolute entry placement, each Hole constructor shall accept a negative principal axis expression and produce the same owner-local drilling direction as the corresponding negative unit Vector. Positive Axis directions remain unchanged. |
| {{< forge-anchor "spec-drill-size" "Size" >}} | Require exactly one radius/diameter input for each applicable drill or recess dimension, with positive physical size. Standard threaded drill may omit both drill inputs. Equivalent radii and diameters retain the same intent and parameter dependencies. |
| {{< forge-anchor "spec-drill-extent" "Extent" >}} | Default to through-all when both extent inputs are absent; through_all=True omits blind depth. A positive blind depth is equivalent to explicit through_all=False. Reject missing, contradictory or invalid extent arguments. |
| {{< forge-anchor "spec-drill-apply" "Apply" >}} | The four constructors are public primitives3d operations awaiting placement, not independent bodies. Apply a placed single hole with plus to its exact material receiver, retaining its original identity and name. |
| {{< forge-anchor "spec-drill-entry" "Entry" >}} | Absolute entry uses owner-local XYZ on the actual receiver surface. An omitted direction is resolved inward on a unique actual planar face interior at initial native execution. Reject undefined or ambiguous entries. |
| {{< forge-anchor "spec-drill-face" "Face" >}} | Face-relative placement retains the exact receiving snapshot and local offsets; equal but distinct receivers are invalid. Explicit faces and supported cardinal references use their authored frame and follow upstream geometry. |
| {{< forge-anchor "spec-drill-options" "Options" >}} | Support simple, cylindrical counterbore, conical countersink and native standard tapped holes. Standard threaded holes are cosmetic unless modeled. This bounded family does not independently qualify the modeled groove, runout or advanced thread options. |
| {{< forge-anchor "spec-drill-edit" "Edit" >}} | Preserve authored symbolic drill dimensions and supported entry expressions in saved native designs; face-attached drilling follows supported upstream height changes. Independent saved CAD edits do not rerun Forge's initial entry guard. |

{{< forge-details "API definition — signatures, parameters and examples" >}}

[Standalone API Reference](../../../api/)

## API definition

Snapshot: **step0136**

Qualified source: `e6170fe8351a8926e1112b30fa2ced9cfa86abe0`

Qualification: **passed (adopted)**

### Primitives 3D

#### Hole {#primitives3d-hole}

Create a simple blind or through-all hole. A hole is a target-dependent operation, not a standalone solid. Place the entry and apply using + to the receiving body. Absolute entry must lie on its actual surface. Specify exactly one of each radius/diameter pair. Omit depth and through_all for a through-all hole, or specify through_all=True. A blind hole needs a positive depth.


```python
Hole(*, d=None, r=None, depth=None, through_all=None, direction=None)
```

**Usage**

Drill the named plate.

```python
from cbpf import Box, Hole, Vector

model = Box(60, 40, 10, name="Plate") + Hole(
    d=6, direction=Vector(0, 0, -1)
).at(0, 0, 5)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| d | Scalar &#124; None | — | None | Drill diameter in mm; alternative to r.  |
| r | Scalar &#124; None | — | None | Drill radius in mm; alternative to d.  |
| depth | Scalar &#124; None | — | None | Positive blind drill depth in mm.  |
| through_all | bool &#124; None | — | None | True for through-all. Omit both extent arguments for through-all; False requires a positive depth. Do not combine True with depth.  |
| direction | [Axis](../../../api/geometry/#geometry-axis) &#124; [Vector](../../../api/geometry/#geometry-vector) &#124; None | — | None | Optional drilling direction. If omitted, the receiving surface determines the inward direction at execution.  |

**Returns:** Hole. A hole operation awaiting placement.

**Complete examples**

**hole_simple**

```python
from cbpf import Box, Hole, Vector

model = Box(60, 40, 10, name="Plate") + Hole(d=6, direction=Vector(0, 0, -1)).at(
    0, 0, 5
)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1b7f5666b7e8fd58fe09234bfb4f0c759b1790a3/current/step0136/examples/hole_simple/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1b7f5666b7e8fd58fe09234bfb4f0c759b1790a3/current/step0136/examples/hole_simple/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1b7f5666b7e8fd58fe09234bfb4f0c759b1790a3/current/step0136/examples/hole_simple/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1b7f5666b7e8fd58fe09234bfb4f0c759b1790a3/current/step0136/api-examples/primitives3d.hole/1.json)

#### CounterboreHole {#primitives3d-counterbore-hole}

Create a cylindrical head recess above the drill. A hole is a target-dependent operation, not a standalone solid. Place the entry and apply using + to the receiving body. Absolute entry must lie on its actual surface. Specify exactly one of each radius/diameter pair. Omit depth and through_all for a through-all hole, or specify through_all=True. A blind hole needs a positive depth.


```python
CounterboreHole(*, d=None, r=None, counterbore_d=None, counterbore_r=None, counterbore_depth, depth=None, through_all=None, direction=None)
```

**Usage**

Drill the named plate.

```python
from cbpf import Box, CounterboreHole, Vector

model = Box(60, 40, 10, name="Plate") + CounterboreHole(
    d=6, counterbore_d=12, counterbore_depth=3, direction=Vector(0, 0, -1)
).at(0, 0, 5)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| d | Scalar &#124; None | — | None | Drill diameter in mm; alternative to r.  |
| r | Scalar &#124; None | — | None | Drill radius in mm; alternative to d.  |
| counterbore_d | Scalar &#124; None | — | None | Recess diameter in mm; alternative to counterbore_r.  |
| counterbore_r | Scalar &#124; None | — | None | Recess radius in mm; alternative to counterbore_d.  |
| counterbore_depth | Scalar | — | Required | Recess depth in mm.  |
| depth | Scalar &#124; None | — | None | Positive blind drill depth in mm.  |
| through_all | bool &#124; None | — | None | True for through-all. Omit both extent arguments for through-all; False requires a positive depth. Do not combine True with depth.  |
| direction | [Axis](../../../api/geometry/#geometry-axis) &#124; [Vector](../../../api/geometry/#geometry-vector) &#124; None | — | None | Optional drilling direction. If omitted, the receiving surface determines the inward direction at execution.  |

**Returns:** Hole. A hole operation awaiting placement.

**Complete examples**

**hole_counterbore**

```python
from cbpf import Box, CounterboreHole, Vector

model = Box(60, 40, 10, name="Plate") + CounterboreHole(
    d=6, counterbore_d=12, counterbore_depth=3, direction=Vector(0, 0, -1)
).at(0, 0, 5)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1b7f5666b7e8fd58fe09234bfb4f0c759b1790a3/current/step0136/examples/hole_counterbore/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1b7f5666b7e8fd58fe09234bfb4f0c759b1790a3/current/step0136/examples/hole_counterbore/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1b7f5666b7e8fd58fe09234bfb4f0c759b1790a3/current/step0136/examples/hole_counterbore/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1b7f5666b7e8fd58fe09234bfb4f0c759b1790a3/current/step0136/api-examples/primitives3d.counterbore-hole/1.json)

#### CountersinkHole {#primitives3d-countersink-hole}

Create a conical head recess above the drill. A hole is a target-dependent operation, not a standalone solid. Place the entry and apply using + to the receiving body. Absolute entry must lie on its actual surface. Specify exactly one of each radius/diameter pair. Omit depth and through_all for a through-all hole, or specify through_all=True. A blind hole needs a positive depth.


```python
CountersinkHole(*, d=None, r=None, countersink_d=None, countersink_r=None, countersink_angle=90, depth=None, through_all=None, direction=None)
```

**Usage**

Drill the named plate.

```python
from cbpf import Box, CountersinkHole, Vector

model = Box(60, 40, 10, name="Plate") + CountersinkHole(
    d=6, countersink_d=12, direction=Vector(0, 0, -1)
).at(0, 0, 5)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| d | Scalar &#124; None | — | None | Drill diameter in mm; alternative to r.  |
| r | Scalar &#124; None | — | None | Drill radius in mm; alternative to d.  |
| countersink_d | Scalar &#124; None | — | None | Recess diameter in mm; alternative to countersink_r.  |
| countersink_r | Scalar &#124; None | — | None | Recess radius in mm; alternative to countersink_d.  |
| countersink_angle | Scalar | — | 90 | Included angle in degrees.  |
| depth | Scalar &#124; None | — | None | Positive blind drill depth in mm.  |
| through_all | bool &#124; None | — | None | True for through-all. Omit both extent arguments for through-all; False requires a positive depth. Do not combine True with depth.  |
| direction | [Axis](../../../api/geometry/#geometry-axis) &#124; [Vector](../../../api/geometry/#geometry-vector) &#124; None | — | None | Optional drilling direction. If omitted, the receiving surface determines the inward direction at execution.  |

**Returns:** Hole. A hole operation awaiting placement.

**Complete examples**

**hole_countersink**

```python
from cbpf import Box, CountersinkHole, Vector

model = Box(60, 40, 10, name="Plate") + CountersinkHole(
    d=6, countersink_d=12, direction=Vector(0, 0, -1)
).at(0, 0, 5)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1b7f5666b7e8fd58fe09234bfb4f0c759b1790a3/current/step0136/examples/hole_countersink/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1b7f5666b7e8fd58fe09234bfb4f0c759b1790a3/current/step0136/examples/hole_countersink/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1b7f5666b7e8fd58fe09234bfb4f0c759b1790a3/current/step0136/examples/hole_countersink/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1b7f5666b7e8fd58fe09234bfb4f0c759b1790a3/current/step0136/api-examples/primitives3d.countersink-hole/1.json)

#### ThreadedHole {#primitives3d-threaded-hole}

Create a native tapped hole; cosmetic unless modeled. A hole is a target-dependent operation, not a standalone solid. Place the entry and apply using + to the receiving body. Absolute entry must lie on its actual surface. Specify exactly one of each radius/diameter pair, or omit both for the standard drill. Omit depth and through_all for a through-all hole, or specify through_all=True. A blind hole needs a positive depth.


```python
ThreadedHole(*, thread, d=None, r=None, depth=None, through_all=None, direction=None, hand='right', thread_depth=None, modeled=False, ease_out=None)
```

**Usage**

Drill the named plate.

```python
from cbpf import Box, ThreadedHole, Vector

model = Box(60, 40, 10, name="Plate") + ThreadedHole(
    thread="M6", direction=Vector(0, 0, -1)
).at(0, 0, 5)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| thread | str | — | Required | Native standard designation.  |
| d | Scalar &#124; None | — | None | Drill diameter in mm; alternative to r.  |
| r | Scalar &#124; None | — | None | Drill radius in mm; alternative to d.  |
| depth | Scalar &#124; None | — | None | Positive blind drill depth in mm.  |
| through_all | bool &#124; None | — | None | True for through-all. Omit both extent arguments for through-all; False requires a positive depth. Do not combine True with depth.  |
| direction | [Axis](../../../api/geometry/#geometry-axis) &#124; [Vector](../../../api/geometry/#geometry-vector) &#124; None | — | None | Optional drilling direction. If omitted, the receiving surface determines the inward direction at execution.  |
| hand | Literal&#91;'right', 'left'&#93; | — | right | Thread handedness.  |
| thread_depth | Scalar &#124; None | — | None | Optional independent thread depth in mm.  |
| modeled | bool | — | False | Cut a physical thread groove.  |
| ease_out | Scalar &#124; Literal&#91;'standard', 'short'&#93; &#124; None | — | None | Modeled groove runout length or standard option.  |

**Returns:** Hole. A hole operation awaiting placement.

**Complete examples**

**hole_threaded**

```python
from cbpf import Box, ThreadedHole, Vector

model = Box(60, 40, 10, name="Plate") + ThreadedHole(
    thread="M6", direction=Vector(0, 0, -1)
).at(0, 0, 5)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1b7f5666b7e8fd58fe09234bfb4f0c759b1790a3/current/step0136/examples/hole_threaded/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1b7f5666b7e8fd58fe09234bfb4f0c759b1790a3/current/step0136/examples/hole_threaded/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1b7f5666b7e8fd58fe09234bfb4f0c759b1790a3/current/step0136/examples/hole_threaded/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1b7f5666b7e8fd58fe09234bfb4f0c759b1790a3/current/step0136/api-examples/primitives3d.threaded-hole/1.json)

#### at {#primitives3d-hole-at}

Return a placed hole operation at the XYZ point in receiver-owner coordinates. The point must lie on the actual receiving surface. When direction is omitted, the CAD backend resolves the inward surface normal. Native through-all depth starts at this entry. Initial inferred-direction execution requires one actual planar face interior. Missing or ambiguous edge/corner entries fail explicitly. Native saved-design edits retain original coordinate expressions; Forge's initial query guard is not rerun by independent CAD edits.


```python
hole.at(x, y, z)
```

**Usage**

Drill a centered plate.

```python
from cbpf import Box, Hole

model = Box(60, 40, 10) + Hole(d=6, through_all=True).at(0, 0, 5)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| x | Scalar | — | Required | Absolute entry X in mm.  |
| y | Scalar | — | Required | Absolute entry Y in mm.  |
| z | Scalar | — | Required | Absolute entry Z in mm.  |

**Returns:** PlacedHole. Placed operation; apply it using + to a Shape.

**Complete examples**

**Absolute entry**

```python
from cbpf import Box, Hole, Vector

model = Box(60, 40, 10, name="Plate") + Hole(d=6, direction=Vector(0, 0, -1)).at(
    0, 0, 5
)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1b7f5666b7e8fd58fe09234bfb4f0c759b1790a3/current/step0136/examples/hole_simple/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1b7f5666b7e8fd58fe09234bfb4f0c759b1790a3/current/step0136/examples/hole_simple/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1b7f5666b7e8fd58fe09234bfb4f0c759b1790a3/current/step0136/examples/hole_simple/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1b7f5666b7e8fd58fe09234bfb4f0c759b1790a3/current/step0136/api-examples/primitives3d.hole-at/1.json)

#### on {#primitives3d-hole-on}

Select the exact receiver's Face, or its unambiguous cardinal datum. Offsets x and y are local to the attached native face sketch. By default drill into the face; an explicit direction is passed to the native single hole. The sketch point follows upstream face and parameter changes. A local TOP datum on a composed receiver selects the unique highest outward planar support in its authored local direction, as observed by the backend. Explicit Face selection still requires a unique normal match. Equal-height highest faces, missing support and different receiver snapshots are rejected. Independent sketches on Plane.XY support local top and bottom after positive or negative extrusion. The selected outward cap determines the inward drilling direction, not the sign of the extrusion. A bottom face has reversed local Y relative to XY; use y=-world_y for a matching point on an unshifted XY extrusion. Other extrusion planes and general rotated local references remain unqualified. Keep the placed Hole in a variable to use it directly as a pattern source.


```python
hole.on(target, *, x=0, y=0)
```

**Usage**

Drill a plate using a face-relative entry.

```python
from cbpf import Box, Hole
plate = Box(60, 40, 10)
hole = Hole(d=6).on(plate.top, x=10, y=5)
plate = plate + hole
```

Countersink the underside of an independent extruded plate.

```python
from cbpf import CountersinkHole, Plane, Rectangle2D, Sketch

with Sketch("Profile", plane=Plane.XY) as sketch:
    Rectangle2D(60, 40)

plate = sketch.extrude(-5)
plate = plate + CountersinkHole(
    d=5.5, countersink_d=10.5, countersink_angle=90, through_all=True
).on(plate.bottom, x=10, y=-5)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| target | Face &#124; [Reference](../../../api/geometry/#geometry-reference) | — | Required | Exact receiver face or cardinal datum.  |
| x | Scalar | — | 0 | Face-local X offset in mm.  |
| y | Scalar | — | 0 | Face-local Y offset in mm.  |

**Returns:** PlacedHole. Placed operation; apply it using + to the exact receiver.

**Complete examples**

**Face hole**

```python
from cbpf import Box, Hole

plate = Box(60, 40, 10, name="Plate")
model = plate + Hole(d=6).on(plate.top, x=10, y=5)
```

**Countersink on negative extrusion bottom**

```python
from cbpf import CountersinkHole, Plane, Rectangle2D, Sketch

with Sketch("Profile", plane=Plane.XY) as sketch:
    Rectangle2D(60, 40)

plate = sketch.extrude(-5, name="Plate")
model = plate + CountersinkHole(
    d=5.5, countersink_d=10.5, countersink_angle=90, through_all=True
).on(plate.bottom, x=10, y=-5)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1b7f5666b7e8fd58fe09234bfb4f0c759b1790a3/current/step0136/examples/hole_face/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1b7f5666b7e8fd58fe09234bfb4f0c759b1790a3/current/step0136/examples/hole_face/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1b7f5666b7e8fd58fe09234bfb4f0c759b1790a3/current/step0136/examples/hole_face/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1b7f5666b7e8fd58fe09234bfb4f0c759b1790a3/current/step0136/api-examples/primitives3d.hole-on/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1b7f5666b7e8fd58fe09234bfb4f0c759b1790a3/current/step0136/api-examples/primitives3d.hole-on/2.json)


{{< /forge-details >}}

{{< forge-details "Backend specification — how the contract is realized" >}}

#### solidcraft · Wire {#bks-sc-drill-wire}

Lower a placed hole to native solid.hole on the bound target. Normalize explicit direction; omit unspecified direction and through-all depth. Preserve option-specific fields and omitted standard drill diameter.

Realizes: [`SPEC-DRILL-APPLY`](#spec-drill-apply), [`SPEC-DRILL-EXTENT`](#spec-drill-extent), [`SPEC-DRILL-OPTIONS`](#spec-drill-options), [`SPEC-DRILL-ENTRY`](#spec-drill-entry)

#### solidcraft · Guard {#bks-sc-drill-guard}

For inferred absolute entry use observed planar candidates and actual ray intersection identity; fail on no hit or ambiguous edge/corner rather than relying on nominal bounds.

Realizes: [`SPEC-DRILL-ENTRY`](#spec-drill-entry)

#### solidcraft · Geometry {#bks-sc-drill-geometry}

The five documented basic hole examples remove the independent expected volume from a closed named receiver. A supported rotated explicit face affects only its own body.

Realizes: [`SPEC-DRILL-OPTIONS`](#spec-drill-options), [`SPEC-DRILL-FACE`](#spec-drill-face)

#### solidcraft · Edit {#bks-sc-drill-edit}

Retain native editable diameter, absolute entry and supported attached-face geometry across the qualified parameter changes.

Realizes: [`SPEC-DRILL-EDIT`](#spec-drill-edit), [`SPEC-DRILL-EXTENT`](#spec-drill-extent), [`SPEC-DRILL-FACE`](#spec-drill-face)

#### solidcraft · Pattern {#bks-sc-drill-pattern}

Retain a legacy named single-hole seed and its parameter expression; the qualified linear pattern reproduces exact hole centers for both absolute and face placement. Other pattern contracts remain in solid-patterns.

Realizes: [`SPEC-DRILL-APPLY`](#spec-drill-apply), [`SPEC-DRILL-EDIT`](#spec-drill-edit)

{{< /forge-details >}}

## Verification evidence

**23 verification obligations** · 8 functional specifications · 5 backend specifications

Snapshot: **step0136** · Qualification: **passed (adopted)**

Qualified source: `e6170fe8351a8926e1112b30fa2ced9cfa86abe0`

Expand a check to see its acceptance criteria, test implementation and observed cases. A declared test is not evidence that it passed or that its assertions are sufficient.

Native runtime: solidcraft-cli 0.57.0.

[Full verification matrix](../../verification-matrix/)

{{< forge-record "ver-drill-signed-axis" "Signed axis" "Frontend unit" "ok" "3 passed" >}}

Compare all four Hole constructors using each negative principal axis and the corresponding explicit Vector.

**Acceptance criteria**

- The placed hole direction equals the independently specified negative unit XYZ tuple.
- The negative axis and explicit Vector constructors produce equal drilling intent.

Verification ID: `VER-DRILL-SIGNED-AXIS`

Verifies: [`SPEC-DRILL-DIRECTION`](#spec-drill-direction)

Owner: unit.frontend

Test: **[TEST-DRILL-SIGNED-AXIS](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e6170fe8351a8926e1112b30fa2ced9cfa86abe0/tests/unit/frontend/test_signed_axis.py#L48)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_signed_axis.py::test_signed_hole_direction&#91;X-expected0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1b7f5666b7e8fd58fe09234bfb4f0c759b1790a3/current/step0136/tests/unit.xml) |
| tests/unit/frontend/test_signed_axis.py::test_signed_hole_direction&#91;Y-expected1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1b7f5666b7e8fd58fe09234bfb4f0c759b1790a3/current/step0136/tests/unit.xml) |
| tests/unit/frontend/test_signed_axis.py::test_signed_hole_direction&#91;Z-expected2&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1b7f5666b7e8fd58fe09234bfb4f0c759b1790a3/current/step0136/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-drill-plan" "Plan" "Source integration" "ok" "2 passed" >}}

Lower explicit absolute blind and through-all holes on a named plate.

**Acceptance criteria**

- Two plan steps; exact native target, normalized direction, position and diameter; depth only for blind; original receiver identity and name retained.

Verification ID: `VER-DRILL-PLAN`

Verifies: [`SPEC-DRILL-APPLY`](#spec-drill-apply), [`SPEC-DRILL-EXTENT`](#spec-drill-extent), [`BKS-SC-DRILL-WIRE`](#bks-sc-drill-wire)

Owner: integration.source

Test: **[TEST-DRILL-PLAN](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e6170fe8351a8926e1112b30fa2ced9cfa86abe0/tests/integration/source/test_hole_translation.py#L22)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/source/test_hole_translation.py::test_native_hole_plan&#91;4&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1b7f5666b7e8fd58fe09234bfb4f0c759b1790a3/current/step0136/tests/integration.xml) |
| tests/integration/source/test_hole_translation.py::test_native_hole_plan&#91;None&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1b7f5666b7e8fd58fe09234bfb4f0c759b1790a3/current/step0136/tests/integration.xml) |

{{< /forge-record >}}

{{< forge-record "ver-drill-parameter" "Parameter" "Source integration" "ok" "1 passed" >}}

Author a parameterized hole inside a named feature and pattern it.

**Acceptance criteria**

- Named diameter parameter and feature label survive; native diameter is the parameter expression.

Verification ID: `VER-DRILL-PARAMETER`

Verifies: [`SPEC-DRILL-EDIT`](#spec-drill-edit), [`BKS-SC-DRILL-PATTERN`](#bks-sc-drill-pattern)

Owner: integration.source

Test: **[TEST-DRILL-PARAMETER](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e6170fe8351a8926e1112b30fa2ced9cfa86abe0/tests/integration/source/test_hole_translation.py#L51)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/source/test_hole_translation.py::test_parameter_and_named_hole | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1b7f5666b7e8fd58fe09234bfb4f0c759b1790a3/current/step0136/tests/integration.xml) |

{{< /forge-record >}}

{{< forge-record "ver-drill-bad-diameter" "Bad diameter" "Frontend unit" "ok" "3 passed" >}}

Try zero, negative and boolean diameter.

**Acceptance criteria**

- Each raises ForgeError.

Verification ID: `VER-DRILL-BAD-DIAMETER`

Verifies: [`SPEC-DRILL-SIZE`](#spec-drill-size)

Owner: unit.frontend

Test: **[TEST-DRILL-BAD-DIAMETER](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e6170fe8351a8926e1112b30fa2ced9cfa86abe0/tests/unit/frontend/test_hole_validation.py#L21)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_hole_validation.py::test_invalid_hole_diameter&#91;-1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1b7f5666b7e8fd58fe09234bfb4f0c759b1790a3/current/step0136/tests/unit.xml) |
| tests/unit/frontend/test_hole_validation.py::test_invalid_hole_diameter&#91;0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1b7f5666b7e8fd58fe09234bfb4f0c759b1790a3/current/step0136/tests/unit.xml) |
| tests/unit/frontend/test_hole_validation.py::test_invalid_hole_diameter&#91;True&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1b7f5666b7e8fd58fe09234bfb4f0c759b1790a3/current/step0136/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-drill-placement" "Placement" "Source integration" "ok" "1 passed" >}}

Attempt application before placement, then lower a placed through-all hole with omitted direction.

**Acceptance criteria**

- Unplaced operation fails; neutral direction is absent, native depth and direction fields are omitted, and the target is retained.

Verification ID: `VER-DRILL-PLACEMENT`

Verifies: [`SPEC-DRILL-APPLY`](#spec-drill-apply), [`SPEC-DRILL-ENTRY`](#spec-drill-entry), [`BKS-SC-DRILL-WIRE`](#bks-sc-drill-wire)

Owner: integration.source

Test: **[TEST-DRILL-PLACEMENT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e6170fe8351a8926e1112b30fa2ced9cfa86abe0/tests/integration/source/test_hole_translation.py#L72)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/source/test_hole_translation.py::test_hole_requires_placement_but_direction_can_be_unresolved | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1b7f5666b7e8fd58fe09234bfb4f0c759b1790a3/current/step0136/tests/integration.xml) |

{{< /forge-record >}}

{{< forge-record "ver-drill-options" "Options" "Source integration" "ok" "3 passed" >}}

Lower counterbore, countersink and standard cosmetic threaded holes.

**Acceptance criteria**

- Exact expected recess sizes/depth/angle and thread designation, handedness, modeled flag and depth; standard threaded hole omits drill diameter.

Verification ID: `VER-DRILL-OPTIONS`

Verifies: [`SPEC-DRILL-OPTIONS`](#spec-drill-options), [`BKS-SC-DRILL-WIRE`](#bks-sc-drill-wire)

Owner: integration.source

Test: **[TEST-DRILL-OPTIONS](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e6170fe8351a8926e1112b30fa2ced9cfa86abe0/tests/integration/source/test_hole_translation.py#L112)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/source/test_hole_translation.py::test_native_hole_options&#91;hole0-expected0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1b7f5666b7e8fd58fe09234bfb4f0c759b1790a3/current/step0136/tests/integration.xml) |
| tests/integration/source/test_hole_translation.py::test_native_hole_options&#91;hole1-expected1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1b7f5666b7e8fd58fe09234bfb4f0c759b1790a3/current/step0136/tests/integration.xml) |
| tests/integration/source/test_hole_translation.py::test_native_hole_options&#91;hole2-expected2&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1b7f5666b7e8fd58fe09234bfb4f0c759b1790a3/current/step0136/tests/integration.xml) |

{{< /forge-record >}}

{{< forge-record "ver-drill-face-owner" "Face owner" "Source integration" "ok" "1 passed" >}}

Attach a hole to a plate datum and try applying it to an equal but distinct plate.

**Acceptance criteria**

- Native plan retains the exact original face owner; distinct receiver fails.

Verification ID: `VER-DRILL-FACE-OWNER`

Verifies: [`SPEC-DRILL-FACE`](#spec-drill-face)

Owner: integration.source

Test: **[TEST-DRILL-FACE-OWNER](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e6170fe8351a8926e1112b30fa2ced9cfa86abe0/tests/integration/source/test_hole_translation.py#L129)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/source/test_hole_translation.py::test_face_hole_receiver_identity | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1b7f5666b7e8fd58fe09234bfb4f0c759b1790a3/current/step0136/tests/integration.xml) |

{{< /forge-record >}}

{{< forge-record "ver-drill-radius" "Radius" "Frontend unit" "ok" "1 passed" >}}

Compare equivalent radius and diameter inputs for all four kinds, including a symbolic radius.

**Acceptance criteria**

- All equivalent constructors agree; standard threaded diameter is absent; the only driving parameter is the authored radius and evaluated diameter is twice its value.

Verification ID: `VER-DRILL-RADIUS`

Verifies: [`SPEC-DRILL-SIZE`](#spec-drill-size), [`SPEC-DRILL-EDIT`](#spec-drill-edit)

Owner: unit.frontend

Test: **[TEST-DRILL-RADIUS](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e6170fe8351a8926e1112b30fa2ced9cfa86abe0/tests/unit/frontend/test_hole_validation.py#L31)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_hole_validation.py::test_radius_alternatives_and_symbolic_identity | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1b7f5666b7e8fd58fe09234bfb4f0c759b1790a3/current/step0136/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-drill-bad-size" "Bad size" "Frontend unit" "ok" "7 passed" >}}

Try seven missing, conflicting or boolean radius/diameter requests.

**Acceptance criteria**

- Each raises ForgeError.

Verification ID: `VER-DRILL-BAD-SIZE`

Verifies: [`SPEC-DRILL-SIZE`](#spec-drill-size)

Owner: unit.frontend

Test: **[TEST-DRILL-BAD-SIZE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e6170fe8351a8926e1112b30fa2ced9cfa86abe0/tests/unit/frontend/test_hole_validation.py#L73)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_hole_validation.py::test_invalid_radius_alternatives&#91;CounterboreHole-kwargs3&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1b7f5666b7e8fd58fe09234bfb4f0c759b1790a3/current/step0136/tests/unit.xml) |
| tests/unit/frontend/test_hole_validation.py::test_invalid_radius_alternatives&#91;CounterboreHole-kwargs4&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1b7f5666b7e8fd58fe09234bfb4f0c759b1790a3/current/step0136/tests/unit.xml) |
| tests/unit/frontend/test_hole_validation.py::test_invalid_radius_alternatives&#91;CountersinkHole-kwargs5&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1b7f5666b7e8fd58fe09234bfb4f0c759b1790a3/current/step0136/tests/unit.xml) |
| tests/unit/frontend/test_hole_validation.py::test_invalid_radius_alternatives&#91;Hole-kwargs0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1b7f5666b7e8fd58fe09234bfb4f0c759b1790a3/current/step0136/tests/unit.xml) |
| tests/unit/frontend/test_hole_validation.py::test_invalid_radius_alternatives&#91;Hole-kwargs1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1b7f5666b7e8fd58fe09234bfb4f0c759b1790a3/current/step0136/tests/unit.xml) |
| tests/unit/frontend/test_hole_validation.py::test_invalid_radius_alternatives&#91;Hole-kwargs2&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1b7f5666b7e8fd58fe09234bfb4f0c759b1790a3/current/step0136/tests/unit.xml) |
| tests/unit/frontend/test_hole_validation.py::test_invalid_radius_alternatives&#91;ThreadedHole-kwargs6&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1b7f5666b7e8fd58fe09234bfb4f0c759b1790a3/current/step0136/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-drill-after-fillet" "After fillet" "Frontend unit" "ok" "1 passed" >}}

Place a hole on the filleted receiver's top datum and apply using plus, minus or union operator.

**Acceptance criteria**

- The exact current receiver and local datum identity survive; minus and pipe are rejected.

Verification ID: `VER-DRILL-AFTER-FILLET`

Verifies: [`SPEC-DRILL-APPLY`](#spec-drill-apply), [`SPEC-DRILL-FACE`](#spec-drill-face)

Owner: unit.frontend

Test: **[TEST-DRILL-AFTER-FILLET](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e6170fe8351a8926e1112b30fa2ced9cfa86abe0/tests/unit/frontend/test_hole_validation.py#L83)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_hole_validation.py::test_hole_application_after_fillet_preserves_exact_receiver | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1b7f5666b7e8fd58fe09234bfb4f0c759b1790a3/current/step0136/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-drill-api-owner" "Api owner" "Frontend unit" "ok" "1 passed" >}}

Inspect all four public constructors.

**Acceptance criteria**

- Each is exported by frontend.primitives3d and implemented in its hole module.

Verification ID: `VER-DRILL-API-OWNER`

Verifies: [`SPEC-DRILL-APPLY`](#spec-drill-apply)

Owner: unit.frontend

Test: **[TEST-DRILL-API-OWNER](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e6170fe8351a8926e1112b30fa2ced9cfa86abe0/tests/unit/frontend/test_hole_validation.py#L103)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_hole_validation.py::test_hole_family_is_owned_by_primitives3d | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1b7f5666b7e8fd58fe09234bfb4f0c759b1790a3/current/step0136/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-drill-extent" "Extent" "Frontend unit" "ok" "4 passed" >}}

Compare default and explicit extent forms across all four hole families.

**Acceptance criteria**

- Default equals through-all; depth equals explicit through_all=False; contradictory, missing, nonboolean and nonpositive depth forms fail.

Verification ID: `VER-DRILL-EXTENT`

Verifies: [`SPEC-DRILL-EXTENT`](#spec-drill-extent)

Owner: unit.frontend

Test: **[TEST-DRILL-EXTENT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e6170fe8351a8926e1112b30fa2ced9cfa86abe0/tests/unit/frontend/test_hole_validation.py#L125)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_hole_validation.py::test_extent_contract_across_hole_family&#91;CounterboreHole-options1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1b7f5666b7e8fd58fe09234bfb4f0c759b1790a3/current/step0136/tests/unit.xml) |
| tests/unit/frontend/test_hole_validation.py::test_extent_contract_across_hole_family&#91;CountersinkHole-options2&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1b7f5666b7e8fd58fe09234bfb4f0c759b1790a3/current/step0136/tests/unit.xml) |
| tests/unit/frontend/test_hole_validation.py::test_extent_contract_across_hole_family&#91;Hole-options0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1b7f5666b7e8fd58fe09234bfb4f0c759b1790a3/current/step0136/tests/unit.xml) |
| tests/unit/frontend/test_hole_validation.py::test_extent_contract_across_hole_family&#91;ThreadedHole-options3&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1b7f5666b7e8fd58fe09234bfb4f0c759b1790a3/current/step0136/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-drill-entry-interior" "Entry interior" "Backend unit" "ok" "1 passed" >}}

Supply an exact planar-face interior hit, then mark the hit as an edge.

**Acceptance criteria**

- One candidate ray; the interior hit validates and the edge fails as ambiguous.

Verification ID: `VER-DRILL-ENTRY-INTERIOR`

Verifies: [`BKS-SC-DRILL-GUARD`](#bks-sc-drill-guard)

Owner: unit.backend

Test: **[TEST-DRILL-ENTRY-INTERIOR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e6170fe8351a8926e1112b30fa2ced9cfa86abe0/tests/unit/backend/test_hole_entry.py#L10)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/test_hole_entry.py::test_native_entry_requires_observed_face_interior | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1b7f5666b7e8fd58fe09234bfb4f0c759b1790a3/current/step0136/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-drill-entry-missing" "Entry missing" "Backend unit" "ok" "1 passed" >}}

Supply a planar candidate but no ray intersection.

**Acceptance criteria**

- Reject with HOLE_ENTRY_NOT_FOUND.

Verification ID: `VER-DRILL-ENTRY-MISSING`

Verifies: [`BKS-SC-DRILL-GUARD`](#bks-sc-drill-guard)

Owner: unit.backend

Test: **[TEST-DRILL-ENTRY-MISSING](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e6170fe8351a8926e1112b30fa2ced9cfa86abe0/tests/unit/backend/test_hole_entry.py#L33)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/test_hole_entry.py::test_native_entry_rejects_missing_actual_intersection | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1b7f5666b7e8fd58fe09234bfb4f0c759b1790a3/current/step0136/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-drill-entry-rays" "Entry rays" "Backend unit" "ok" "1 passed" >}}

Compare a point on one observed plane and another on two planes.

**Acceptance criteria**

- The exact single ray and two-candidate count agree.

Verification ID: `VER-DRILL-ENTRY-RAYS`

Verifies: [`BKS-SC-DRILL-GUARD`](#bks-sc-drill-guard)

Owner: unit.backend

Test: **[TEST-DRILL-ENTRY-RAYS](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e6170fe8351a8926e1112b30fa2ced9cfa86abe0/tests/unit/backend/test_hole_entry.py#L50)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/test_hole_entry.py::test_entry_rays_only_use_observed_planes_at_requested_point | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1b7f5666b7e8fd58fe09234bfb4f0c759b1790a3/current/step0136/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-drill-normal-native" "Normal native" "Forge native" "ok" "4 passed" >}}

Drill four absolute entries on unrotated and rotated plates without an explicit direction.

**Acceptance criteria**

- One closed body has independent through-hole volume; native target is Plate and depth and direction remain omitted.

Verification ID: `VER-DRILL-NORMAL-NATIVE`

Verifies: [`SPEC-DRILL-ENTRY`](#spec-drill-entry), [`BKS-SC-DRILL-GUARD`](#bks-sc-drill-guard), [`BKS-SC-DRILL-WIRE`](#bks-sc-drill-wire)

Owner: integration.forge

Test: **[TEST-DRILL-NORMAL-NATIVE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e6170fe8351a8926e1112b30fa2ced9cfa86abe0/tests/integration/forge/test_hole_inferred_direction_native.py#L16)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_hole_inferred_direction_native.py::test_inward_native_normal&#91;0-entry0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1b7f5666b7e8fd58fe09234bfb4f0c759b1790a3/current/step0136/native-workers/worker-4/tests/backend.xml) |
| tests/integration/forge/test_hole_inferred_direction_native.py::test_inward_native_normal&#91;0-entry1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1b7f5666b7e8fd58fe09234bfb4f0c759b1790a3/current/step0136/native-workers/worker-4/tests/backend.xml) |
| tests/integration/forge/test_hole_inferred_direction_native.py::test_inward_native_normal&#91;90-entry2&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1b7f5666b7e8fd58fe09234bfb4f0c759b1790a3/current/step0136/native-workers/worker-4/tests/backend.xml) |
| tests/integration/forge/test_hole_inferred_direction_native.py::test_inward_native_normal&#91;90-entry3&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1b7f5666b7e8fd58fe09234bfb4f0c759b1790a3/current/step0136/native-workers/worker-4/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-drill-bad-entry-native" "Bad entry native" "Forge native" "ok" "3 passed" >}}

Drill an off-body, edge and corner entry with omitted direction.

**Acceptance criteria**

- All three requests fail in backend_execution.

Verification ID: `VER-DRILL-BAD-ENTRY-NATIVE`

Verifies: [`SPEC-DRILL-ENTRY`](#spec-drill-entry), [`BKS-SC-DRILL-GUARD`](#bks-sc-drill-guard)

Owner: integration.forge

Test: **[TEST-DRILL-BAD-ENTRY-NATIVE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e6170fe8351a8926e1112b30fa2ced9cfa86abe0/tests/integration/forge/test_hole_inferred_direction_native.py#L40)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_hole_inferred_direction_native.py::test_undefined_or_ambiguous_native_normal_fails_closed&#91;entry0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1b7f5666b7e8fd58fe09234bfb4f0c759b1790a3/current/step0136/native-workers/worker-4/tests/backend.xml) |
| tests/integration/forge/test_hole_inferred_direction_native.py::test_undefined_or_ambiguous_native_normal_fails_closed&#91;entry1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1b7f5666b7e8fd58fe09234bfb4f0c759b1790a3/current/step0136/native-workers/worker-4/tests/backend.xml) |
| tests/integration/forge/test_hole_inferred_direction_native.py::test_undefined_or_ambiguous_native_normal_fails_closed&#91;entry2&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1b7f5666b7e8fd58fe09234bfb4f0c759b1790a3/current/step0136/native-workers/worker-4/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-drill-absolute-edit" "Absolute edit" "Forge native" "ok" "1 passed" >}}

Save and reopen a through-hole with symbolic absolute coordinates, then edit height and entry X.

**Acceptance criteria**

- Native position retains both expressions and omits direction; both edits succeed, closed volume and measured radius-three cylinder center agree.

Verification ID: `VER-DRILL-ABSOLUTE-EDIT`

Verifies: [`SPEC-DRILL-EDIT`](#spec-drill-edit), [`BKS-SC-DRILL-EDIT`](#bks-sc-drill-edit)

Owner: integration.forge

Test: **[TEST-DRILL-ABSOLUTE-EDIT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e6170fe8351a8926e1112b30fa2ced9cfa86abe0/tests/integration/forge/test_hole_inferred_direction_native.py#L59)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_hole_inferred_direction_native.py::test_symbolic_absolute_entry_keeps_native_expression_after_reopen | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1b7f5666b7e8fd58fe09234bfb4f0c759b1790a3/current/step0136/native-workers/worker-4/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-drill-depth-edit" "Depth edit" "Forge native" "ok" "2 passed" >}}

Execute blind and through-all drilling from the composite receiver's actual top and reopen for diameter change.

**Acceptance criteria**

- Original closed named receiver has independent removed volume for depth four or 22; native solid.hole is used and edited volume matches diameter eight.

Verification ID: `VER-DRILL-DEPTH-EDIT`

Verifies: [`SPEC-DRILL-EXTENT`](#spec-drill-extent), [`SPEC-DRILL-EDIT`](#spec-drill-edit), [`BKS-SC-DRILL-EDIT`](#bks-sc-drill-edit)

Owner: integration.forge

Test: **[TEST-DRILL-DEPTH-EDIT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e6170fe8351a8926e1112b30fa2ced9cfa86abe0/tests/integration/forge/test_hole_native.py#L16)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_hole_native.py::test_native_hole&#91;4&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1b7f5666b7e8fd58fe09234bfb4f0c759b1790a3/current/step0136/native-workers/worker-3/tests/backend.xml) |
| tests/integration/forge/test_hole_native.py::test_native_hole&#91;None&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1b7f5666b7e8fd58fe09234bfb4f0c759b1790a3/current/step0136/native-workers/worker-3/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-drill-variants" "Variants" "Forge native" "ok" "5 passed" >}}

Execute five canonical simple, counterbore, countersink, cosmetic threaded and face examples.

**Acceptance criteria**

- Exact committed IR, one closed named plate, independent analytic removed volume and saved model/preview/trace evidence.

Verification ID: `VER-DRILL-VARIANTS`

Verifies: [`SPEC-DRILL-OPTIONS`](#spec-drill-options), [`BKS-SC-DRILL-GEOMETRY`](#bks-sc-drill-geometry)

Owner: integration.forge

Test: **[TEST-DRILL-VARIANTS](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e6170fe8351a8926e1112b30fa2ced9cfa86abe0/tests/integration/forge/test_hole_native.py#L56)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_hole_native.py::test_native_hole_variants&#91;counterbore&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1b7f5666b7e8fd58fe09234bfb4f0c759b1790a3/current/step0136/native-workers/worker-3/tests/backend.xml) |
| tests/integration/forge/test_hole_native.py::test_native_hole_variants&#91;countersink&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1b7f5666b7e8fd58fe09234bfb4f0c759b1790a3/current/step0136/native-workers/worker-3/tests/backend.xml) |
| tests/integration/forge/test_hole_native.py::test_native_hole_variants&#91;face&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1b7f5666b7e8fd58fe09234bfb4f0c759b1790a3/current/step0136/native-workers/worker-3/tests/backend.xml) |
| tests/integration/forge/test_hole_native.py::test_native_hole_variants&#91;simple&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1b7f5666b7e8fd58fe09234bfb4f0c759b1790a3/current/step0136/native-workers/worker-3/tests/backend.xml) |
| tests/integration/forge/test_hole_native.py::test_native_hole_variants&#91;threaded&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1b7f5666b7e8fd58fe09234bfb4f0c759b1790a3/current/step0136/native-workers/worker-3/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-drill-face-edit" "Face edit" "Forge native" "ok" "1 passed" >}}

Drill a face-attached blind hole and edit receiver height in the active design.

**Acceptance criteria**

- The height change succeeds and both analytic volumes retain the fixed blind removal.

Verification ID: `VER-DRILL-FACE-EDIT`

Verifies: [`SPEC-DRILL-FACE`](#spec-drill-face), [`SPEC-DRILL-EDIT`](#spec-drill-edit), [`BKS-SC-DRILL-EDIT`](#bks-sc-drill-edit)

Owner: integration.forge

Test: **[TEST-DRILL-FACE-EDIT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e6170fe8351a8926e1112b30fa2ced9cfa86abe0/tests/integration/forge/test_hole_native.py#L91)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_hole_native.py::test_face_hole_follows_upstream_height | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1b7f5666b7e8fd58fe09234bfb4f0c759b1790a3/current/step0136/native-workers/worker-3/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-drill-pattern" "Pattern" "Forge native" "ok" "2 passed" >}}

Pattern an absolute or face-attached named hole in a plate.

**Acceptance criteria**

- One closed named plate has independently expected volume and exactly three radius-three cylinder centers at -20, 0 and 20; saved design retained.

Verification ID: `VER-DRILL-PATTERN`

Verifies: [`BKS-SC-DRILL-PATTERN`](#bks-sc-drill-pattern)

Owner: integration.forge

Test: **[TEST-DRILL-PATTERN](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e6170fe8351a8926e1112b30fa2ced9cfa86abe0/tests/integration/forge/test_hole_native.py#L116)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_hole_native.py::test_named_hole_pattern&#91;absolute&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1b7f5666b7e8fd58fe09234bfb4f0c759b1790a3/current/step0136/native-workers/worker-3/tests/backend.xml) |
| tests/integration/forge/test_hole_native.py::test_named_hole_pattern&#91;face&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1b7f5666b7e8fd58fe09234bfb4f0c759b1790a3/current/step0136/native-workers/worker-3/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-drill-target-native" "Target native" "Forge native" "ok" "1 passed" >}}

Drill a rotated plate's right face beside an independent neighbor.

**Acceptance criteria**

- Only the plate loses the analytic hole volume, the neighbor retains its full volume and all bodies are closed.

Verification ID: `VER-DRILL-TARGET-NATIVE`

Verifies: [`SPEC-DRILL-FACE`](#spec-drill-face), [`BKS-SC-DRILL-GEOMETRY`](#bks-sc-drill-geometry)

Owner: integration.forge

Test: **[TEST-DRILL-TARGET-NATIVE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e6170fe8351a8926e1112b30fa2ced9cfa86abe0/tests/integration/forge/test_hole_native.py#L151)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_hole_native.py::test_rotated_face_hole_and_independent_target | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1b7f5666b7e8fd58fe09234bfb4f0c759b1790a3/current/step0136/native-workers/worker-3/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-details "Controlled specification references" >}}

| Identity | Contract | Refines / realizes |
| --- | --- | --- |
| [`SPEC-DRILL-DIRECTION`](#spec-drill-direction) | Direction | — |
| [`SPEC-DRILL-SIZE`](#spec-drill-size) | Size | — |
| [`SPEC-DRILL-EXTENT`](#spec-drill-extent) | Extent | — |
| [`SPEC-DRILL-APPLY`](#spec-drill-apply) | Apply | — |
| [`SPEC-DRILL-ENTRY`](#spec-drill-entry) | Entry | — |
| [`SPEC-DRILL-FACE`](#spec-drill-face) | Face | — |
| [`SPEC-DRILL-OPTIONS`](#spec-drill-options) | Options | — |
| [`SPEC-DRILL-EDIT`](#spec-drill-edit) | Edit | — |
| [`BKS-SC-DRILL-WIRE`](#bks-sc-drill-wire) | Wire | [`SPEC-DRILL-APPLY`](#spec-drill-apply), [`SPEC-DRILL-EXTENT`](#spec-drill-extent), [`SPEC-DRILL-OPTIONS`](#spec-drill-options), [`SPEC-DRILL-ENTRY`](#spec-drill-entry) |
| [`BKS-SC-DRILL-GUARD`](#bks-sc-drill-guard) | Guard | [`SPEC-DRILL-ENTRY`](#spec-drill-entry) |
| [`BKS-SC-DRILL-GEOMETRY`](#bks-sc-drill-geometry) | Geometry | [`SPEC-DRILL-OPTIONS`](#spec-drill-options), [`SPEC-DRILL-FACE`](#spec-drill-face) |
| [`BKS-SC-DRILL-EDIT`](#bks-sc-drill-edit) | Edit | [`SPEC-DRILL-EDIT`](#spec-drill-edit), [`SPEC-DRILL-EXTENT`](#spec-drill-extent), [`SPEC-DRILL-FACE`](#spec-drill-face) |
| [`BKS-SC-DRILL-PATTERN`](#bks-sc-drill-pattern) | Pattern | [`SPEC-DRILL-APPLY`](#spec-drill-apply), [`SPEC-DRILL-EDIT`](#spec-drill-edit) |

{{< /forge-details >}}

