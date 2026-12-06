---
title: "Primitives 2D"
---


# Modeling API

Snapshot: **step0027**

Qualified source: `cf7b39eb85d8a7e9fad4e6e83d8e5b1ab9dbe28a`

Qualification: **passed**

## Primitives 2D

### Circle2D {#primitives2d-circle}

Create a centered circle independently or in the active sketch. Sketch coordinates are local to the selected plane. Independent objects are reusable values. Sketch-owned entities can be changed only inside their active owner; the sketch freezes on exit. No solid is produced.


```python
Circle2D(*, d)
```

**Usage**

Author one plate sketch.

```python
from forge import Circle2D, Plane, Rectangle2D, Sketch

with Sketch(name="Plate", plane=Plane.XY) as sketch:
    Rectangle2D(60, 40)
    Circle2D(d=8).move(x=-20)
    Circle2D(d=8).move(x=20)

model = sketch
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| d | float | mm | Required | Positive diameter.  |

**Returns:** Circle2D. The authored object.

**Complete examples**

**Plate sketch**

```python
from forge import Circle2D, Plane, Rectangle2D, Sketch

with Sketch(name="Plate", plane=Plane.XY) as sketch:
    Rectangle2D(60, 40)
    Circle2D(d=8).move(x=-20)
    Circle2D(d=8).move(x=20)

model = sketch
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/54a8d0aaaf6962954ef2a45db92034a7a57e2568/step0027/examples/sketch_plate/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/54a8d0aaaf6962954ef2a45db92034a7a57e2568/step0027/examples/sketch_plate/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/54a8d0aaaf6962954ef2a45db92034a7a57e2568/step0027/examples/sketch_plate/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/54a8d0aaaf6962954ef2a45db92034a7a57e2568/step0027/examples/stub_sketch_plate/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/54a8d0aaaf6962954ef2a45db92034a7a57e2568/step0027/api-examples/primitives2d.circle/1.json)

### Polygon2D {#primitives2d-polygon}

Vertices are sketch-local (x, y) or (x, y, radius) tuples. Closure is implicit. A radius rounds the theoretical vertex using a native tangent fillet. Independent radii remain independent dimensions. Each segment and theoretical vertex receives a semantic name. Named tuples label both the vertex and its outgoing edge. Named and unnamed rows may be mixed freely.


```python
Polygon2D(points)
```

**Usage**

Create a polygon and extrude it.

```python
from forge import Polygon2D
model = Polygon2D([("bottom", (0, 0)), (60, 0), (60, 20), (0, 20)]).extrude(10)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| points | Sequence&#91;tuple&#91;float, float&#93; &#124; tuple&#91;float, float, float&#93; &#124; tuple&#91;str, tuple&#91;float, float&#93; &#124; tuple&#91;float, float, float&#93;&#93;&#93; | — | Required | Ordered XY or XY-radius points, optionally named.  |

**Returns:** Polygon2D. The authored closed profile.

**Complete examples**

**Named polygon**

```python
from forge import Polygon2D, Sketch

with Sketch("Outline") as sketch:
    Polygon2D(
        [
            ("bottom", (0, 0)),
            ("right", (60, 0)),
            (60, 20),
            ("inner", (20, 20)),
            (20, 40),
            ("left", (0, 40)),
        ]
    )

model = sketch
```

**Individual native corner radii**

```python
from forge import Polygon2D

model = Polygon2D([(0, 0, 3), (60, 0, 5), (60, 40), (0, 40, 5)]).extrude(10)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/54a8d0aaaf6962954ef2a45db92034a7a57e2568/step0027/examples/polygon/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/54a8d0aaaf6962954ef2a45db92034a7a57e2568/step0027/examples/polygon/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/54a8d0aaaf6962954ef2a45db92034a7a57e2568/step0027/examples/polygon/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/54a8d0aaaf6962954ef2a45db92034a7a57e2568/step0027/examples/stub_polygon/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/54a8d0aaaf6962954ef2a45db92034a7a57e2568/step0027/api-examples/primitives2d.polygon/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/54a8d0aaaf6962954ef2a45db92034a7a57e2568/step0027/api-examples/primitives2d.polygon/2.json)

### Rectangle2D {#primitives2d-rectangle}

Create a centered rectangle independently or in the active sketch. Sketch coordinates are local to the selected plane. Independent objects are reusable values. Sketch-owned entities can be changed only inside their active owner; the sketch freezes on exit. No solid is produced.


```python
Rectangle2D(length, width)
```

**Usage**

Author one plate sketch.

```python
from forge import Circle2D, Plane, Rectangle2D, Sketch

with Sketch(name="Plate", plane=Plane.XY) as sketch:
    Rectangle2D(60, 40)
    Circle2D(d=8).move(x=-20)
    Circle2D(d=8).move(x=20)

model = sketch
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| length | float | mm | Required | Positive local X dimension.  |
| width | float | mm | Required | Positive local Y dimension.  |

**Returns:** Rectangle2D. The authored object.

**Complete examples**

**Plate sketch**

```python
from forge import Circle2D, Plane, Rectangle2D, Sketch

with Sketch(name="Plate", plane=Plane.XY) as sketch:
    Rectangle2D(60, 40)
    Circle2D(d=8).move(x=-20)
    Circle2D(d=8).move(x=20)

model = sketch
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/54a8d0aaaf6962954ef2a45db92034a7a57e2568/step0027/examples/sketch_plate/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/54a8d0aaaf6962954ef2a45db92034a7a57e2568/step0027/examples/sketch_plate/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/54a8d0aaaf6962954ef2a45db92034a7a57e2568/step0027/examples/sketch_plate/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/54a8d0aaaf6962954ef2a45db92034a7a57e2568/step0027/examples/stub_sketch_plate/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/54a8d0aaaf6962954ef2a45db92034a7a57e2568/step0027/api-examples/primitives2d.rectangle/1.json)

### segment_names {#primitives2d-segment-names}

Return semantic names in contour order without a backend.


```python
profile.segment_names()
```

**Usage**

Inspect a polygon's authored names.

```python
from forge import Polygon2D
profile = Polygon2D([(0, 0), (10, 0), (0, 10)])
print(profile.segment_names())
model = profile.extrude(5)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |

**Returns:** tuple&#91;str, ...&#93;. Immutable ordered semantic names.

**Complete examples**

**Named polygon**

```python
from forge import Polygon2D, Sketch

with Sketch("Outline") as sketch:
    Polygon2D(
        [
            ("bottom", (0, 0)),
            ("right", (60, 0)),
            (60, 20),
            ("inner", (20, 20)),
            (20, 40),
            ("left", (0, 40)),
        ]
    )

model = sketch
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/54a8d0aaaf6962954ef2a45db92034a7a57e2568/step0027/examples/polygon/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/54a8d0aaaf6962954ef2a45db92034a7a57e2568/step0027/examples/polygon/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/54a8d0aaaf6962954ef2a45db92034a7a57e2568/step0027/examples/polygon/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/54a8d0aaaf6962954ef2a45db92034a7a57e2568/step0027/examples/stub_polygon/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/54a8d0aaaf6962954ef2a45db92034a7a57e2568/step0027/api-examples/primitives2d.segment-names/1.json)

### vertex_names {#primitives2d-vertex-names}

Return semantic names in contour order without a backend.


```python
profile.vertex_names()
```

**Usage**

Inspect a polygon's authored names.

```python
from forge import Polygon2D
profile = Polygon2D([(0, 0), (10, 0), (0, 10)])
print(profile.vertex_names())
model = profile.extrude(5)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |

**Returns:** tuple&#91;str, ...&#93;. Immutable ordered semantic names.

**Complete examples**

**Named polygon**

```python
from forge import Polygon2D, Sketch

with Sketch("Outline") as sketch:
    Polygon2D(
        [
            ("bottom", (0, 0)),
            ("right", (60, 0)),
            (60, 20),
            ("inner", (20, 20)),
            (20, 40),
            ("left", (0, 40)),
        ]
    )

model = sketch
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/54a8d0aaaf6962954ef2a45db92034a7a57e2568/step0027/examples/polygon/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/54a8d0aaaf6962954ef2a45db92034a7a57e2568/step0027/examples/polygon/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/54a8d0aaaf6962954ef2a45db92034a7a57e2568/step0027/examples/polygon/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/54a8d0aaaf6962954ef2a45db92034a7a57e2568/step0027/examples/stub_polygon/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/54a8d0aaaf6962954ef2a45db92034a7a57e2568/step0027/api-examples/primitives2d.vertex-names/1.json)

<span id="primitives2d-move"></span>

[2D transformations](../transformations/#primitives2d-move)

