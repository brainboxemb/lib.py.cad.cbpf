---
title: "Named Geometry"
---


# Modeling API

Snapshot: **step0136**

Qualified source: `d2e2fbbe5153691ea8a9d0415c1d42a7ca918d69`

Qualification: **Candidate — passed; not an accepted release**

## Shape 2D / Named Geometry

### segments {#shape2d-named-geometry-segments}

Read an ordered, read-only collection of segment names and references from a Polygon2D or Path2D. Other planar primitive types do not necessarily provide this collection.

Use profile.segments.names to list the names, or profile.segments&#91;"name"&#93; to obtain a segment reference for later geometry selection. The reference identifies the original profile segment, not a current SolidCraft edge. A later operation may remove the corresponding edge.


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

**Returns:** NamedReferences&#91;SegmentReference&#93;. A read-only collection of named geometry references.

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

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/examples/polygon/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/examples/polygon/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/examples/polygon/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/examples/stub_polygon/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/api-examples/shape2d.named-geometry.segments/1.json)

### vertices {#shape2d-named-geometry-vertices}

Read an ordered, read-only collection of theoretical vertex names and references from a Polygon2D or Path2D. Other planar primitive types do not necessarily provide this collection.

Use profile.vertices.names to list the names, or profile.vertices&#91;"name"&#93; to obtain a vertex reference for later geometry selection. The reference identifies the original profile vertex before rounding or later solid operations, not a current SolidCraft vertex. A later operation may remove the corresponding edge.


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

**Returns:** NamedReferences&#91;VertexReference&#93;. A read-only collection of named geometry references.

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

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/examples/polygon/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/examples/polygon/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/examples/polygon/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/examples/stub_polygon/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/api-examples/shape2d.named-geometry.vertices/1.json)

