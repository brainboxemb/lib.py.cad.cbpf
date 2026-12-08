---
title: "Plastic"
---


## Reference {#modeling-api}

Snapshot: **step0124**

Qualified source: `be7e40e2573c721c8b01c52f374de479cc5ca1d0`

Qualification: **passed (stale)**

### Plastic

#### Boss {#features-boss}

Target-dependent native feature. Apply a placed feature with + to one receiving body. Absolute support position is literal; dimensions may be symbolic. Use on() for a Boss on the explicit shell inner bottom with literal owner XY coordinates.


```python
Boss(*, d, h, hole_d=None, direction=None)
```

**Usage**

Create a native screw boss.

```python
from cbpf import BOTTOM, Box, Boss

model = Box(50, 40, 8, anchor=BOTTOM) + Boss(d=10, h=8, hole_d=3).at(0, 0, 8)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| d | Scalar | — | Required | d.  |
| h | Scalar | — | Required | h.  |
| hole_d | Scalar &#124; None | — | None | hole d.  |
| direction | XYZ &#124; None | — | None | direction.  |

**Returns:** PlasticFeature. Feature awaiting placement.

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

- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2fd7d4f5e99f6ab0a97e8dc19b510ecbba3def99/step0124/api-examples/features.boss/1.json)

#### Lip {#features-lip}

Target-dependent native feature. Apply a placed feature with + to one receiving body. The absolute support position is literal; dimensions may be symbolic.


```python
Lip(*, width, height)
```

**Usage**

Create a native shell rim lip.

```python
from cbpf import BOTTOM, Box, Lip, Faces

body = Box(50, 40, 20, anchor=BOTTOM).shell(3, open=Faces.TOP)
model = body + Lip(width=2, height=3).at(0, -18.5, 20)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| width | Scalar | — | Required | width.  |
| height | Scalar | — | Required | height.  |

**Returns:** PlasticFeature. Feature awaiting placement.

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

- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2fd7d4f5e99f6ab0a97e8dc19b510ecbba3def99/step0124/api-examples/features.lip/1.json)

#### at {#features-plastic-at}

Literal XYZ point on the actual receiver surface; dimensions remain editable. For the shell inner-bottom Boss placement, use on().


```python
plasticfeature.at(x, y, z)
```

**Usage**

Add a boss.

```python
from cbpf import BOTTOM, Boss, Box
model = Box(50, 40, 8, anchor=BOTTOM) + Boss(d=10, h=8).at(0, 0, 8)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| x | float | — | Required | Support X coordinate in mm.  |
| y | float | — | Required | Support Y coordinate in mm.  |
| z | float | — | Required | Support Z coordinate in mm.  |

**Returns:** PlacedPlasticFeature. Placed feature to apply with +.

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

- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2fd7d4f5e99f6ab0a97e8dc19b510ecbba3def99/step0124/api-examples/features.plastic-at/1.json)

#### on {#features-plastic-on}

Select the exact receiving shell's Faces.INNER_BOTTOM. Literal X and Y are owner XY coordinates; the native floor height and unique face membership are observed at execution. The native support follows saved shell wall edits. Other faces, features and symbolic position coordinates are outside this contract.


```python
plasticfeature.on(target, *, x=0, y=0)
```

**Usage**

Place a screw boss on an enclosure floor.

```python
from cbpf import Boss, Box, Faces

tray = Box(80, 50, 30, name="Tray").shell(2, open=Faces.TOP)
model = tray + Boss(d=6, h=4).on(tray.face(Faces.INNER_BOTTOM), x=10, y=-5)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| target | Face | — | Required | Exact current receiver's inner-bottom Face.  |
| x | float | — | 0 | Literal owner X in mm.  |
| y | float | — | 0 | Literal owner Y in mm.  |

**Returns:** PlacedPlasticFeature. Placed Boss; apply with + to its exact receiver.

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

- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2fd7d4f5e99f6ab0a97e8dc19b510ecbba3def99/step0124/api-examples/features.plastic-on/1.json)

#### Rest {#features-rest}

Target-dependent native feature. Apply a placed feature with + to one receiving body. The absolute support position is literal; dimensions may be symbolic.


```python
Rest(*, width, height, length=None, along=None, direction=None)
```

**Usage**

Create a native support pad.

```python
from cbpf import BOTTOM, Box, Rest

model = Box(60, 60, 3, anchor=BOTTOM) + Rest(width=10, height=4, length=20, along=(1, 0, 0)).at(0, 0, 3)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| width | Scalar | — | Required | width.  |
| height | Scalar | — | Required | height.  |
| length | Scalar &#124; None | — | None | length.  |
| along | XYZ &#124; None | — | None | along.  |
| direction | XYZ &#124; None | — | None | direction.  |

**Returns:** PlasticFeature. Feature awaiting placement.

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

- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2fd7d4f5e99f6ab0a97e8dc19b510ecbba3def99/step0124/api-examples/features.rest/1.json)

#### SnapFit {#features-snap-fit}

Target-dependent native feature. Apply a placed feature with + to one receiving body. The absolute support position is literal; dimensions may be symbolic.


```python
SnapFit(*, length, thickness, width, catch_depth, catch_length, hook, direction=None)
```

**Usage**

Create a native cantilever snap fit.

```python
from cbpf import BOTTOM, Box, SnapFit

model = Box(40, 40, 4, anchor=BOTTOM) + SnapFit(length=15, thickness=1.5, width=6, catch_depth=1, catch_length=3, hook=(1, 0, 0)).at(0, 0, 4)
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

- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2fd7d4f5e99f6ab0a97e8dc19b510ecbba3def99/step0124/api-examples/features.snap-fit/1.json)

