---
title: "Plane"
type: "docs"
---

{{< forge-anchor "forge-api-reference-marker" "" >}}

### Plane {#geometry-plane}

**Type:** Enum

Choose a standard right-handed coordinate system for a sketch. Sketch X and Y coordinates are measured within this plane. The normal is perpendicular to the plane and determines the positive extrusion direction.

For Plane.XZ, local X follows the owning X axis and local Y follows the owning Z axis. Its positive normal therefore points along negative Y of the owning coordinate system. Right and Up follow the local X and Y directions, independently of the camera.

Use move and rotate to derive a reusable construction plane from a standard plane.

| Member | Value | Meaning |
| --- | --- | --- |
| `Plane.XY` | XY | Local X = owning +X; local Y = owning +Y; normal = owning +Z. |
| `Plane.XZ` | XZ | Local X = owning +X; local Y = owning +Z; normal = owning -Y. |
| `Plane.YZ` | YZ | Local X = owning +Y; local Y = owning +Z; normal = owning +X. |

```python
Plane.move(x: PlaneArgument, y: PlaneArgument, z: PlaneArgument) -> ConstructionPlane
```

Return a plane translated along the owning XYZ axes in mm.

```python
Plane.rotate(x: PlaneArgument, y: PlaneArgument, z: PlaneArgument) -> ConstructionPlane
```

Return a plane rotated in degrees about its own origin.

Use a standard right-handed sketch plane.

```python
from cbpf import Plane, Sketch

with Sketch(plane=Plane.XZ) as sketch:
    pass
```

Right and Up follow the positive named axes, not camera orientation. Positive XZ extrusion runs toward negative Y in the owning coordinate system; use BOTH for symmetric width.

```python
from cbpf import Close, Direction, Path2D, Plane, Right, Sketch, Start, Up
with Sketch(plane=Plane.XZ) as sketch:
    Path2D([Start(0, 0), Right(20), Up(10), Close()])
model = sketch.extrude(8, dir=Direction.BOTH)
```

Reuse a translated and rotated plane.

```python
from cbpf import Parameter, Plane, Rectangle2D, Sketch

angle_deg = Parameter("angle_deg", 30)
plane = Plane.XY.move(z=20).rotate(x=angle_deg)
with Sketch("Tilted", plane=plane) as sketch:
    Rectangle2D(40, 20)
model = sketch.extrude(3)
```

