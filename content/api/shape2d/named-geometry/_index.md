---
title: "Named Geometry"
---


## Reference {#modeling-api}

Snapshot: **step0124**

Qualified source: `81cc3219be05d4f95b80fdba7dd95b36f6d6d042`

Qualification: **passed (stale)**

### Shape 2D / Named Geometry

#### segments {#shape2d-named-geometry-segments}

Available on authored Polygon2D and Path2D contours; not all Shape2D primitives expose named topology. Ordered read-only mapping. Use .names for the immutable name tuple, or &#91;"name"&#93; for a typed reference. These are authored contour references, not live native topology. A removed edge may no longer be selectable.


```python
profile.segments
```

**Usage**

Inspect named geometry.

```python
from cbpf import Polygon2D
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
from cbpf import Polygon2D, Sketch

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

{{< forge-example-link "main" "examples/polygon/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/893709a3d80ac9c66c8026b145bc4b9347e797e6/step0124/examples/polygon/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/893709a3d80ac9c66c8026b145bc4b9347e797e6/step0124/examples/polygon/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/893709a3d80ac9c66c8026b145bc4b9347e797e6/step0124/examples/polygon/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/893709a3d80ac9c66c8026b145bc4b9347e797e6/step0124/examples/stub_polygon/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/893709a3d80ac9c66c8026b145bc4b9347e797e6/step0124/api-examples/shape2d.named-geometry.segments/1.json)

#### vertices {#shape2d-named-geometry-vertices}

Available on authored Polygon2D and Path2D contours; not all Shape2D primitives expose named topology. Ordered read-only mapping. Use .names for the immutable name tuple, or &#91;"name"&#93; for a typed reference. These are authored contour references, not live native topology. A removed edge may no longer be selectable.


```python
profile.vertices
```

**Usage**

Inspect named geometry.

```python
from cbpf import Polygon2D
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
from cbpf import Polygon2D, Sketch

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

{{< forge-example-link "main" "examples/polygon/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/893709a3d80ac9c66c8026b145bc4b9347e797e6/step0124/examples/polygon/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/893709a3d80ac9c66c8026b145bc4b9347e797e6/step0124/examples/polygon/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/893709a3d80ac9c66c8026b145bc4b9347e797e6/step0124/examples/polygon/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/893709a3d80ac9c66c8026b145bc4b9347e797e6/step0124/examples/stub_polygon/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/893709a3d80ac9c66c8026b145bc4b9347e797e6/step0124/api-examples/shape2d.named-geometry.vertices/1.json)

