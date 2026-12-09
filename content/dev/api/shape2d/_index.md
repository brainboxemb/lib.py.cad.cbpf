---
title: "Shape 2D"
---

Common planar geometry interface. Sketch entities and independent planar values share operations; their ownership semantics can differ.

## Creating geometry

See [primitives](../primitives2d/) for constructors.

## Available operations

| Operation | Syntax | Description |
| --- | --- | --- |
| [extrude](../features/#features-extrude) | `profile.extrude(distance, *, dir=None, name=None, taper_deg=0)` | Extrude an authored planar source into a solid. |
| [move](../transformations/#transformations-move2d) | `entity.move(x=0, y=0)` | Move a planar value or an entity inside its owning sketch. |
| [Cut 2D](../booleans/#booleans-cut2d) | `a - b` | Remove the right planar material from the left. |
| [Intersect 2D](../booleans/#booleans-intersect2d) | `a &amp; b` | Retain the planar material shared by both operands. |
| [Union 2D](../booleans/#booleans-union2d) | `a + b / a &#124; b` | Combine both planar material areas. A contained circle does not create a hole. |

- [Named Geometry](named-geometry/)

## Reference {#modeling-api}

Snapshot: **step0132**

Qualified source: `57159194aee570ea6f36e6012c84c253dca4a8fb`

Qualification: **passed (adopted)**

{{< forge-anchor "forge-api-reference-marker" "" >}}

### Shape 2D

#### Contour2D.copy {#shape2d-copy}

**Method** — Create an independent Polygon2D or Path2D contour.

**Usage**

Keep an independent contour.

```python
from cbpf import Polygon2D, Sketch
with Sketch() as sketch:
    seed = Polygon2D([(10, 5), (22, 5), (10, 13)])
    seed.copy().move(x=30)
model = sketch
```

**Syntax**

```python
contour.copy()
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |

**Returns:** Contour2D. New independent Polygon2D or Path2D handle.

**Behavior and limitations**

Creates a new independent authored contour, preserving semantic names, exact arcs, corner radii and symbolic dimensions. Inside an active Sketch, the result is registered as a distinct entity; later movement or reflection of either handle does not change the other. Outside a Sketch, returns a separate planar value. A closed or foreign Sketch cannot be modified.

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

{{< forge-example-link "dev" "examples/contour_copy_mirror/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6262804cc532cfd40dd0d61d08308db5db6e0cce/current/step0132/examples/contour_copy_mirror/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6262804cc532cfd40dd0d61d08308db5db6e0cce/current/step0132/examples/contour_copy_mirror/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6262804cc532cfd40dd0d61d08308db5db6e0cce/current/step0132/examples/contour_copy_mirror/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6262804cc532cfd40dd0d61d08308db5db6e0cce/current/step0132/api-examples/shape2d.copy/1.json)

#### Contour2D.mirror {#shape2d-mirror}

**Method** — Reflect one independent contour in local sketch coordinates.

**Usage**

Keep an independent contour.

```python
from cbpf import Axis, Polygon2D, Sketch
with Sketch() as sketch:
    seed = Polygon2D([(10, 5), (22, 5), (10, 13)])
    seed.copy().mirror(Axis.Y)
model = sketch
```

**Syntax**

```python
contour.mirror(axis)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| axis | [Axis](../geometry/#geometry-axis) | — | Required | Local X or Y reflection line through the origin.  |

**Returns:** Contour2D. The same active sketch handle or a new standalone value.

**Behavior and limitations**

Available on Polygon2D and Path2D. Axis.X reflects Y and Axis.Y reflects X across the respective local origin line. In an active Sketch this changes only the receiver; outside a Sketch it returns a new value. Use copy() first to keep the original unchanged. Unlike sketch.mirror(), this is not a native associative mirror pattern. Shared symbolic dimensions remain editable; exact arcs, radii and names are preserved.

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

{{< forge-example-link "dev" "examples/contour_copy_mirror/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6262804cc532cfd40dd0d61d08308db5db6e0cce/current/step0132/examples/contour_copy_mirror/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6262804cc532cfd40dd0d61d08308db5db6e0cce/current/step0132/examples/contour_copy_mirror/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6262804cc532cfd40dd0d61d08308db5db6e0cce/current/step0132/examples/contour_copy_mirror/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6262804cc532cfd40dd0d61d08308db5db6e0cce/current/step0132/api-examples/shape2d.mirror/1.json)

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6262804cc532cfd40dd0d61d08308db5db6e0cce/current/step0132/examples/polygon/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6262804cc532cfd40dd0d61d08308db5db6e0cce/current/step0132/examples/polygon/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6262804cc532cfd40dd0d61d08308db5db6e0cce/current/step0132/examples/polygon/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6262804cc532cfd40dd0d61d08308db5db6e0cce/current/step0132/examples/stub_polygon/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6262804cc532cfd40dd0d61d08308db5db6e0cce/current/step0132/api-examples/shape2d.named-geometry.segments/1.json)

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6262804cc532cfd40dd0d61d08308db5db6e0cce/current/step0132/examples/polygon/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6262804cc532cfd40dd0d61d08308db5db6e0cce/current/step0132/examples/polygon/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6262804cc532cfd40dd0d61d08308db5db6e0cce/current/step0132/examples/polygon/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6262804cc532cfd40dd0d61d08308db5db6e0cce/current/step0132/examples/stub_polygon/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6262804cc532cfd40dd0d61d08308db5db6e0cce/current/step0132/api-examples/shape2d.named-geometry.vertices/1.json)

