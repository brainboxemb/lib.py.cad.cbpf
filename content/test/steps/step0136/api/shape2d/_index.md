---
title: "Shape 2D"
---

Common planar geometry interface. Sketch entities and independent planar values share operations; their ownership semantics can differ.

## Creating geometry

See [primitives](../primitives2d/) for constructors.

## Available operations

| Operation | Syntax | Description |
| --- | --- | --- |
| [extrude](../features/#features-extrude) | `profile.extrude(distance, *, dir=None, name=None, taper_deg=0)` | Extrude a planar profile to create a solid. |
| [move](../transformations/#transformations-move2d) | `entity.move(x=0, y=0)` | Translate a planar profile within its sketch plane. |
| [Cut 2D](../booleans/#booleans-cut2d) | `a - b` | Subtract one planar region from another. |
| [Intersect 2D](../booleans/#booleans-intersect2d) | `a &amp; b` | Keep only the overlapping area of two planar profiles. |
| [Union 2D](../booleans/#booleans-union2d) | `a + b / a &#124; b` | Combine the material areas of two planar profiles. |

- [Named Geometry](named-geometry/)

# Modeling API

Snapshot: **step0136**

Qualified source: `d2e2fbbe5153691ea8a9d0415c1d42a7ca918d69`

Qualification: **Candidate — passed; not an accepted release**

## Shape 2D

### copy {#shape2d-copy}

Copy a Polygon2D or Path2D profile. The copy preserves the named vertices and segments, circular arcs, corner radii and parameter expressions of the original.

Inside an active sketch, the copy is added as a separate entity. Moving or reflecting either contour does not change the other. Outside a sketch, the result is a separate planar profile.

A contour belonging to a sketch can be copied only while that same sketch is active.


```python
contour.copy()
```

**Usage**

Keep an independent contour.

```python
from cbpf import Polygon2D, Sketch
with Sketch() as sketch:
    seed = Polygon2D([(10, 5), (22, 5), (10, 13)])
    seed.copy().move(x=30)
model = sketch
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |

**Returns:** Contour2D. A new independent closed contour.

**Complete examples**

**Independent rounded contours**

```python
from cbpf import Axis, Polygon2D, Sketch

with Sketch("Independent contours") as sketch:
    seed = Polygon2D(
        [("a", (10, 5, 2)), ("b", (22, 5)), ("c", (22, 13)), ("d", (10, 13))]
    )
    seed.copy().move(x=30)
    seed.copy().mirror(Axis.Y)
    seed.move(y=10)

model = sketch
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/examples/contour_copy_mirror/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/examples/contour_copy_mirror/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/examples/contour_copy_mirror/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/api-examples/shape2d.copy/1.json)

### mirror {#shape2d-mirror}

Reflect a Polygon2D or Path2D profile across a line through the local origin. Axis.X reverses the Y coordinates; Axis.Y reverses the X coordinates. Segment names, circular arcs, corner radii and parameter relationships are preserved.

**Inside a sketch.** The operation changes the selected contour and returns the same entity. Copy the contour first if the original should remain unchanged.

**Outside a sketch.** The operation returns a new independent planar profile.

Unlike Sketch.mirror, this method does not create a symmetry-constrained pattern. The reflected contour and the original can be changed independently.


```python
contour.mirror(axis)
```

**Usage**

Keep an independent contour.

```python
from cbpf import Axis, Polygon2D, Sketch
with Sketch() as sketch:
    seed = Polygon2D([(10, 5), (22, 5), (10, 13)])
    seed.copy().mirror(Axis.Y)
model = sketch
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| axis | [Axis](../geometry/#geometry-axis) | — | Required | Local X or Y reflection line through the origin.  |

**Returns:** Contour2D. The modified sketch entity or a new independent profile.

**Complete examples**

**Independent rounded contours**

```python
from cbpf import Axis, Polygon2D, Sketch

with Sketch("Independent contours") as sketch:
    seed = Polygon2D(
        [("a", (10, 5, 2)), ("b", (22, 5)), ("c", (22, 13)), ("d", (10, 13))]
    )
    seed.copy().move(x=30)
    seed.copy().mirror(Axis.Y)
    seed.move(y=10)

model = sketch
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/examples/contour_copy_mirror/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/examples/contour_copy_mirror/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/examples/contour_copy_mirror/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3e26c99b5d847e80abc0d7ef908a1968e558c7ee/step0136/api-examples/shape2d.mirror/1.json)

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

