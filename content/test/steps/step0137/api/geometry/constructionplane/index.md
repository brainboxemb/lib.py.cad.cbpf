---
title: "ConstructionPlane"
type: "docs"
---

{{< forge-anchor "forge-api-reference-marker" "" >}}

### ConstructionPlane {#geometry-constructionplane}

**Type:** Value object

Define a reusable plane by translating or rotating one of the standard planes. Create it using Plane.move or Plane.rotate.

**Translation.** Move offsets are measured in millimeters along the owning coordinate system's X, Y and Z axes, not along the rotated plane axes. Successive translations are added.

**Rotation.** Angles are in degrees. Each rotate call applies X, then Y, then Z rotation about the plane's own origin. Successive calls retain their order.

Coordinates and angles may contain parameter expressions. Each call returns a new plane without changing the original, so the same plane definition can be reused for sketches and supported body operations.

```python
ConstructionPlane(base: Plane, moves: tuple[tuple[PlaneArgument, PlaneArgument, PlaneArgument], ...], rotations: tuple[tuple[PlaneArgument, PlaneArgument, PlaneArgument], ...])
```

| Field | Type |
| --- | --- |
| `base` | Plane |
| `moves` | tuple&#91;tuple&#91;PlaneArgument, PlaneArgument, PlaneArgument&#93;, ...&#93; |
| `rotations` | tuple&#91;tuple&#91;PlaneArgument, PlaneArgument, PlaneArgument&#93;, ...&#93; |

```python
ConstructionPlane.move(x: PlaneArgument, y: PlaneArgument, z: PlaneArgument) -> ConstructionPlane
```

Return a translated plane without changing its orientation.

```python
ConstructionPlane.rotate(x: PlaneArgument, y: PlaneArgument, z: PlaneArgument) -> ConstructionPlane
```

Apply X, then Y, then Z about the current plane origin.

Reuse the same plane value for different sketches or a body reflection.

```python
from cbpf import Plane, Parameter

angle_deg = Parameter("angle_deg", 45)
plane = Plane.XZ.move(z=20).rotate(z=angle_deg)
```

