---
title: "Plastic"
---


## Reference {#modeling-api}

Snapshot: **step0132**

Qualified source: `53cd6b814ff175502c0eef64117025acab0606ea`

Qualification: **passed (adopted)**

{{< forge-anchor "forge-api-reference-marker" "" >}}

### Plastic — Standalone calls

#### Boss {#features-boss}

**Function** — Create a native screw boss.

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
| d | Scalar | — | Required | d.  |
| h | Scalar | — | Required | h.  |
| hole_d | Scalar &#124; None | — | None | hole d.  |
| direction | XYZ &#124; None | — | None | direction.  |

**Returns:** PlasticFeature. Feature awaiting placement.

**Behavior and limitations**

Target-dependent native feature. Apply a placed feature with + to one receiving body. Absolute support position is literal; dimensions may be symbolic. Use on() for a Boss on the explicit shell inner bottom with literal owner XY coordinates.

**Complete examples**

**Create a native screw boss.**

```python
from cbpf import BOTTOM, Box, Boss

model = Box(50, 40, 8, anchor=BOTTOM) + Boss(d=10, h=8, hole_d=3).at(0, 0, 8)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c263d567f3269a343766e1d3527499cefc9584fd/current/step0132/api-examples/features.boss/1.json)

#### Lip {#features-lip}

**Function** — Create a native shell rim lip.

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
| width | Scalar | — | Required | width.  |
| height | Scalar | — | Required | height.  |

**Returns:** PlasticFeature. Feature awaiting placement.

**Behavior and limitations**

Target-dependent native feature. Apply a placed feature with + to one receiving body. The absolute support position is literal; dimensions may be symbolic.

**Complete examples**

**Create a native shell rim lip.**

```python
from cbpf import BOTTOM, Box, Lip, Faces

body = Box(50, 40, 20, anchor=BOTTOM).shell(3, open=Faces.TOP)
model = body + Lip(width=2, height=3).at(0, -18.5, 20)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c263d567f3269a343766e1d3527499cefc9584fd/current/step0132/api-examples/features.lip/1.json)

#### Rest {#features-rest}

**Function** — Create a native support pad.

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
| width | Scalar | — | Required | width.  |
| height | Scalar | — | Required | height.  |
| length | Scalar &#124; None | — | None | length.  |
| along | XYZ &#124; None | — | None | along.  |
| direction | XYZ &#124; None | — | None | direction.  |

**Returns:** PlasticFeature. Feature awaiting placement.

**Behavior and limitations**

Target-dependent native feature. Apply a placed feature with + to one receiving body. The absolute support position is literal; dimensions may be symbolic.

**Complete examples**

**Create a native support pad.**

```python
from cbpf import BOTTOM, Box, Rest

model = Box(60, 60, 3, anchor=BOTTOM) + Rest(width=10, height=4, length=20, along=(1, 0, 0)).at(0, 0, 3)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c263d567f3269a343766e1d3527499cefc9584fd/current/step0132/api-examples/features.rest/1.json)

#### SnapFit {#features-snap-fit}

**Function** — Create a native cantilever snap fit.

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
| length | Scalar | — | Required | length.  |
| thickness | Scalar | — | Required | thickness.  |
| width | Scalar | — | Required | width.  |
| catch_depth | Scalar | — | Required | catch depth.  |
| catch_length | Scalar | — | Required | catch length.  |
| hook | XYZ | — | Required | hook.  |
| direction | XYZ &#124; None | — | None | direction.  |

**Returns:** PlasticFeature. Feature awaiting placement.

**Behavior and limitations**

Target-dependent native feature. Apply a placed feature with + to one receiving body. The absolute support position is literal; dimensions may be symbolic.

**Complete examples**

**Create a native cantilever snap fit.**

```python
from cbpf import BOTTOM, Box, SnapFit

model = Box(40, 40, 4, anchor=BOTTOM) + SnapFit(length=15, thickness=1.5, width=6, catch_depth=1, catch_length=3, hook=(1, 0, 0)).at(0, 0, 4)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c263d567f3269a343766e1d3527499cefc9584fd/current/step0132/api-examples/features.snap-fit/1.json)

### Plastic — Methods and operators

#### PlasticFeature.at {#features-plastic-at}

**Method** — Place a plastic feature on its receiver.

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
| x | float | — | Required | Support X coordinate in mm.  |
| y | float | — | Required | Support Y coordinate in mm.  |
| z | float | — | Required | Support Z coordinate in mm.  |

**Returns:** PlacedPlasticFeature. Placed feature to apply with +.

**Behavior and limitations**

Literal XYZ point on the actual receiver surface; dimensions remain editable. For the shell inner-bottom Boss placement, use on().

**Complete examples**

**Add a boss.**

```python
from cbpf import BOTTOM, Boss, Box
model = Box(50, 40, 8, anchor=BOTTOM) + Boss(d=10, h=8).at(0, 0, 8)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c263d567f3269a343766e1d3527499cefc9584fd/current/step0132/api-examples/features.plastic-at/1.json)

#### PlasticFeature.on {#features-plastic-on}

**Method** — Place a native Boss on the exact shell inner bottom.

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
| target | Face | — | Required | Exact current receiver's inner-bottom Face.  |
| x | float | — | 0 | Literal owner X in mm.  |
| y | float | — | 0 | Literal owner Y in mm.  |

**Returns:** PlacedPlasticFeature. Placed Boss; apply with + to its exact receiver.

**Behavior and limitations**

Select the exact receiving shell's Faces.INNER_BOTTOM. Literal X and Y are owner XY coordinates; the native floor height and unique face membership are observed at execution. The native support follows saved shell wall edits. Other faces, features and symbolic position coordinates are outside this contract.

**Complete examples**

**Face-relative boss**

```python
from cbpf import Boss, Box, Faces

tray = Box(80, 50, 30, name="Tray").shell(2, open=Faces.TOP)
model = tray + Boss(d=6, h=4).on(tray.face(Faces.INNER_BOTTOM), x=10, y=-5)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c263d567f3269a343766e1d3527499cefc9584fd/current/step0132/api-examples/features.plastic-on/1.json)

