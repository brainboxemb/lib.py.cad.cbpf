---
title: "Named Geometry"
---


# Modeling API

Snapshot: **step0066**

Qualified source: `04488fadffb2bac52b591dd6450ae9850ade4bb2`

Qualification: **passed**

## Shape 2D / Named Geometry

### segments {#shape2d-named-geometry-segments}

Available on authored Polygon2D and Path2D contours; not all Shape2D primitives expose named topology. Ordered read-only mapping. Use .names for the immutable name tuple, or &#91;"name"&#93; for a typed reference. These are authored contour references, not live native topology. A removed edge may no longer be selectable.


```python
profile.segments
```

**Usage**

Inspect named geometry.

```python
from forge import Polygon2D
profile = Polygon2D([("a", (0, 0)), ("b", (60, 0)), ("c", (0, 40))])
body = profile.extrude(15)
print(profile.segments.names)
reference = profile.segments["b"]
model = body
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |

**Returns:** NamedReferences&#91;SegmentReference&#93;. Named read-only collection of authored references.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c4863b3270e2b104033fbca416cad7b7a2996dc8/step0066/examples/polygon/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c4863b3270e2b104033fbca416cad7b7a2996dc8/step0066/examples/polygon/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c4863b3270e2b104033fbca416cad7b7a2996dc8/step0066/examples/polygon/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c4863b3270e2b104033fbca416cad7b7a2996dc8/step0066/examples/stub_polygon/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c4863b3270e2b104033fbca416cad7b7a2996dc8/step0066/api-examples/shape2d.named-geometry.segments/1.json)

### vertices {#shape2d-named-geometry-vertices}

Available on authored Polygon2D and Path2D contours; not all Shape2D primitives expose named topology. Ordered read-only mapping. Use .names for the immutable name tuple, or &#91;"name"&#93; for a typed reference. These are authored contour references, not live native topology. A removed edge may no longer be selectable.


```python
profile.vertices
```

**Usage**

Inspect named geometry.

```python
from forge import Polygon2D
profile = Polygon2D([("a", (0, 0)), ("b", (60, 0)), ("c", (0, 40))])
body = profile.extrude(15)
print(profile.vertices.names)
reference = profile.vertices["b"]
model = body
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |

**Returns:** NamedReferences&#91;VertexReference&#93;. Named read-only collection of authored references.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c4863b3270e2b104033fbca416cad7b7a2996dc8/step0066/examples/polygon/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c4863b3270e2b104033fbca416cad7b7a2996dc8/step0066/examples/polygon/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c4863b3270e2b104033fbca416cad7b7a2996dc8/step0066/examples/polygon/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c4863b3270e2b104033fbca416cad7b7a2996dc8/step0066/examples/stub_polygon/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c4863b3270e2b104033fbca416cad7b7a2996dc8/step0066/api-examples/shape2d.named-geometry.vertices/1.json)

