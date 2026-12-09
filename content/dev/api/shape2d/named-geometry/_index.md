---
title: "Named Geometry"
---


## Reference {#modeling-api}

Snapshot: **step0136**

Qualified source: `e6170fe8351a8926e1112b30fa2ced9cfa86abe0`

Qualification: **passed (adopted)**

{{< forge-anchor "forge-api-reference-marker" "" >}}

### Shape 2D / Named Geometry

#### Contour2D.segments {#shape2d-named-geometry-segments}

**Property** — Read authored named segments without a backend.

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

**Syntax**

```python
profile.segments
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |

**Returns:** NamedReferences&#91;SegmentReference&#93;. Named read-only collection of authored references.

**Behavior and limitations**

Available on authored Polygon2D and Path2D contours; not all Shape2D primitives expose named topology. Ordered read-only mapping. Use .names for the immutable name tuple, or &#91;"name"&#93; for a typed reference. These are authored contour references, not live native topology. A removed edge may no longer be selectable.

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

{{< forge-example-link "dev" "examples/polygon/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1b7f5666b7e8fd58fe09234bfb4f0c759b1790a3/current/step0136/examples/polygon/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1b7f5666b7e8fd58fe09234bfb4f0c759b1790a3/current/step0136/examples/polygon/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1b7f5666b7e8fd58fe09234bfb4f0c759b1790a3/current/step0136/examples/polygon/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1b7f5666b7e8fd58fe09234bfb4f0c759b1790a3/current/step0136/examples/stub_polygon/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1b7f5666b7e8fd58fe09234bfb4f0c759b1790a3/current/step0136/api-examples/shape2d.named-geometry.segments/1.json)

#### Contour2D.vertices {#shape2d-named-geometry-vertices}

**Property** — Read authored named vertices without a backend.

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

**Syntax**

```python
profile.vertices
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |

**Returns:** NamedReferences&#91;VertexReference&#93;. Named read-only collection of authored references.

**Behavior and limitations**

Available on authored Polygon2D and Path2D contours; not all Shape2D primitives expose named topology. Ordered read-only mapping. Use .names for the immutable name tuple, or &#91;"name"&#93; for a typed reference. These are authored contour references, not live native topology. A removed edge may no longer be selectable.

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

{{< forge-example-link "dev" "examples/polygon/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1b7f5666b7e8fd58fe09234bfb4f0c759b1790a3/current/step0136/examples/polygon/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1b7f5666b7e8fd58fe09234bfb4f0c759b1790a3/current/step0136/examples/polygon/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1b7f5666b7e8fd58fe09234bfb4f0c759b1790a3/current/step0136/examples/polygon/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1b7f5666b7e8fd58fe09234bfb4f0c759b1790a3/current/step0136/examples/stub_polygon/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1b7f5666b7e8fd58fe09234bfb4f0c759b1790a3/current/step0136/api-examples/shape2d.named-geometry.vertices/1.json)

