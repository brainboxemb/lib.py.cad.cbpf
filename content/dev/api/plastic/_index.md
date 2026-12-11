---
title: "Plastic"
---


## Reference {#modeling-api}

Step: **step0137** · Qualification: **passed (adopted)**

Source revision: `b53c1d8db3cbbf7697685a9c7db4e7e1a3c08f56`

{{< forge-anchor "forge-api-reference-marker" "" >}}

### Standalone calls {#plastic--standalone-calls}

#### Boss {#features-boss}

**Function** — Create a cylindrical screw boss on an existing body.

**Usage**

```python
from cbpf import BOTTOM, Box, Boss

model = Box(50, 40, 8, anchor=BOTTOM) + Boss(d=10, h=8, hole_d=3).at(0, 0, 8)
```

**Syntax**

```python
Boss(*, d, h, hole_d=None, direction=None)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| d | Scalar | — | Required | Positive outside boss diameter in mm.  |
| h | Scalar | — | Required | Positive boss height in mm.  |
| hole_d | Scalar &#124; None | — | None | Optional positive blind-bore diameter in mm; smaller than d.  |
| direction | XYZ &#124; None | — | None | Optional nonzero XYZ vector defining feature direction.  |

**Returns:** PlasticFeature. Feature definition awaiting placement on a receiving body.

**Behavior and limitations**

Create a cylindrical support with a positive outside diameter and height in millimeters. Supply hole_d to form a blind screw bore. Its diameter must be positive and smaller than d. The optional direction specifies the boss axis as a nonzero XYZ vector.

**Placement.** The result is a feature definition, not an independent solid. Place it with at(x, y, z) on the receiving surface and apply it to that body with +. For a boss on the inner bottom face of a shell, use on() with the actual face reference. The placement coordinates must be fixed numbers; dimensions may depend on parameters.

{{< forge-details "Complete examples" >}}

**Create a cylindrical screw boss on an existing body.**

```python
from cbpf import BOTTOM, Box, Boss

model = Box(50, 40, 8, anchor=BOTTOM) + Boss(d=10, h=8, hole_d=3).at(0, 0, 8)
```

{{< /forge-details >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/api-examples/features.boss/1.json)

{{< /forge-details >}}

#### Lip {#features-lip}

**Function** — Create a lip along the opening rim of a shell.

**Usage**

```python
from cbpf import BOTTOM, Box, Lip, Faces

body = Box(50, 40, 20, anchor=BOTTOM).shell(3, open=Faces.TOP)
model = body + Lip(width=2, height=3).at(0, -18.5, 20)
```

**Syntax**

```python
Lip(*, width, height)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| width | Scalar | — | Required | Positive feature width in mm.  |
| height | Scalar | — | Required | Positive feature height in mm.  |

**Returns:** PlasticFeature. Feature definition awaiting placement on a receiving body.

**Behavior and limitations**

Add a band to an actual shell opening rim. Width and height are positive dimensions in millimeters and may depend on parameters.

Place the feature with at(x, y, z) at a fixed point on the receiving rim. Apply it to that body with +. This is a feature of the receiving shell, not a separate solid to position or combine independently.

{{< forge-details "Complete examples" >}}

**Create a lip along the opening rim of a shell.**

```python
from cbpf import BOTTOM, Box, Lip, Faces

body = Box(50, 40, 20, anchor=BOTTOM).shell(3, open=Faces.TOP)
model = body + Lip(width=2, height=3).at(0, -18.5, 20)
```

{{< /forge-details >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/api-examples/features.lip/1.json)

{{< /forge-details >}}

#### Rest {#features-rest}

**Function** — Create a round or elongated support pad on an existing body.

**Usage**

```python
from cbpf import BOTTOM, Box, Rest

model = Box(60, 60, 3, anchor=BOTTOM) + Rest(width=10, height=4, length=20, along=(1, 0, 0)).at(0, 0, 3)
```

**Syntax**

```python
Rest(*, width, height, length=None, along=None, direction=None)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| width | Scalar | — | Required | Positive feature width in mm.  |
| height | Scalar | — | Required | Positive feature height in mm.  |
| length | Scalar &#124; None | — | None | Optional positive length in mm for an elongated pad.  |
| along | XYZ &#124; None | — | None | Optional nonzero XYZ vector defining the longitudinal direction.  |
| direction | XYZ &#124; None | — | None | Optional nonzero XYZ vector defining feature direction.  |

**Returns:** PlasticFeature. Feature definition awaiting placement on a receiving body.

**Behavior and limitations**

Create a support pad with positive width and height in millimeters. Supply length for an elongated pad. The optional along and direction arguments are nonzero XYZ vectors specifying orientation along the support and its growth direction.

Place the feature with at(x, y, z) at a fixed point on the receiving surface. Apply it to that body with +. Dimensions may depend on parameters; the placement point must be fixed.

{{< forge-details "Complete examples" >}}

**Create a round or elongated support pad on an existing body.**

```python
from cbpf import BOTTOM, Box, Rest

model = Box(60, 60, 3, anchor=BOTTOM) + Rest(width=10, height=4, length=20, along=(1, 0, 0)).at(0, 0, 3)
```

{{< /forge-details >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/api-examples/features.rest/1.json)

{{< /forge-details >}}

#### SnapFit {#features-snap-fit}

**Function** — Create a cantilever snap fit with a directed hook.

**Usage**

```python
from cbpf import BOTTOM, Box, SnapFit

model = Box(40, 40, 4, anchor=BOTTOM) + SnapFit(length=15, thickness=1.5, width=6, catch_depth=1, catch_length=3, hook=(1, 0, 0)).at(0, 0, 4)
```

**Syntax**

```python
SnapFit(*, length, thickness, width, catch_depth, catch_length, hook, direction=None)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| length | Scalar | — | Required | Positive length in mm.  |
| thickness | Scalar | — | Required | Positive arm thickness in mm.  |
| width | Scalar | — | Required | Positive feature width in mm.  |
| catch_depth | Scalar | — | Required | Positive catch depth in mm.  |
| catch_length | Scalar | — | Required | Positive catch length in mm; shorter than the arm.  |
| hook | XYZ | — | Required | Nonzero XYZ vector defining the hook direction.  |
| direction | XYZ &#124; None | — | None | Optional nonzero XYZ vector defining feature direction.  |

**Returns:** PlasticFeature. Feature definition awaiting placement on a receiving body.

**Behavior and limitations**

Define a cantilever arm by its positive length, thickness and width in millimeters. Catch depth and catch length define the hook dimensions and must be positive. Catch length must be shorter than the arm.

The hook is a nonzero XYZ vector specifying its direction. If the optional feature direction is supplied, the two vectors must be perpendicular.

Place the feature with at(x, y, z) at a fixed point on the receiving surface and apply it to that body with +. Dimensions may depend on parameters; the placement coordinates must be fixed.

{{< forge-details "Complete examples" >}}

**Create a cantilever snap fit with a directed hook.**

```python
from cbpf import BOTTOM, Box, SnapFit

model = Box(40, 40, 4, anchor=BOTTOM) + SnapFit(length=15, thickness=1.5, width=6, catch_depth=1, catch_length=3, hook=(1, 0, 0)).at(0, 0, 4)
```

{{< /forge-details >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/api-examples/features.snap-fit/1.json)

{{< /forge-details >}}

### Methods and operators {#plastic--methods-and-operators}

#### PlasticFeature.at {#features-plastic-at}

**Method** — Place a plastic feature at a point on the receiving surface.

**Usage**

Add a boss.

```python
from cbpf import BOTTOM, Boss, Box
model = Box(50, 40, 8, anchor=BOTTOM) + Boss(d=10, h=8).at(0, 0, 8)
```

**Syntax**

```python
plasticfeature.at(x, y, z)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| x | float | — | Required | Fixed X coordinate in the owning component in mm.  |
| y | float | — | Required | Fixed Y coordinate in the owning component in mm.  |
| z | float | — | Required | Fixed Z coordinate in the owning component in mm.  |

**Returns:** PlacedPlasticFeature. Placed feature to apply to its receiving body with +.

**Behavior and limitations**

Specify a fixed XYZ point in millimeters in the owning component's coordinate system. The point must lie on the actual receiving surface. The returned feature is ready to apply with + to the receiving body; it is not an independent solid.

Feature dimensions may depend on parameters even though the position is fixed. For a screw boss that follows the inner bottom of a shell, use on() instead.

{{< forge-details "Complete examples" >}}

**Add a boss.**

```python
from cbpf import BOTTOM, Boss, Box
model = Box(50, 40, 8, anchor=BOTTOM) + Boss(d=10, h=8).at(0, 0, 8)
```

{{< /forge-details >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/api-examples/features.plastic-at/1.json)

{{< /forge-details >}}

#### PlasticFeature.on {#features-plastic-on}

**Method** — Place a screw boss on the inner bottom face of a shell.

**Usage**

Place a screw boss on an enclosure floor.

```python
from cbpf import Boss, Box, Faces

tray = Box(80, 50, 30, name="Tray").shell(2, open=Faces.TOP)
model = tray + Boss(d=6, h=4).on(tray.face(Faces.INNER_BOTTOM), x=10, y=-5)
```

**Syntax**

```python
plasticfeature.on(target, *, x=0, y=0)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| target | Face | — | Required | Actual inner-bottom face of the receiving shell.  |
| x | float | — | 0 | Fixed X coordinate in the owning component in mm.  |
| y | float | — | 0 | Fixed Y coordinate in the owning component in mm.  |

**Returns:** PlacedPlasticFeature. Placed feature to apply to its receiving body with +.

**Behavior and limitations**

Use the actual Faces.INNER_BOTTOM reference of the receiving shell. The fixed X and Y coordinates in millimeters are measured in the owning component's XY coordinate system, not relative to the center of the face.

SolidCraft determines the height of the inner floor and checks that the point belongs to the selected face. The boss follows the floor when the saved shell wall thickness is edited.

Apply the placed boss with + to the same shell from which the face was obtained. Only Boss with its default or positive Z direction is supported here. Other faces, feature types and parameter-dependent placement coordinates are not supported.

{{< forge-details "Complete examples" >}}

**Face-relative boss**

```python
from cbpf import Boss, Box, Faces

tray = Box(80, 50, 30, name="Tray").shell(2, open=Faces.TOP)
model = tray + Boss(d=6, h=4).on(tray.face(Faces.INNER_BOTTOM), x=10, y=-5)
```

{{< /forge-details >}}

{{< forge-details "Support and verification" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/api-examples/features.plastic-on/1.json)

{{< /forge-details >}}

