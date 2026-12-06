---
title: "Developer Concepts"
---

# API concepts

## Geometric values: `forge.Anchor`

Select the minimum, midpoint or maximum independently on each XYZ axis.

Backend execution: not present.

## Geometric values: `forge.Axis`

Select the positive X, Y or Z direction in the applicable frame.

Backend execution: not present.

## Primitives: `forge.Box`

A rectangular solid intent, centered by default.

Dimensions are in millimeters. Construction does not execute geometry.

Backend execution: observed.

```python
from forge import Box

model = Box(60, 40, 10)
```

[IR evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c4863b3270e2b104033fbca416cad7b7a2996dc8/step0010/examples/single_box/ir.json)

Stub execution: simulated.

[Simulated trace](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c4863b3270e2b104033fbca416cad7b7a2996dc8/step0010/examples/stub_single_box/execution.json)

[Execution trace](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c4863b3270e2b104033fbca416cad7b7a2996dc8/step0010/examples/single_box/execution.json)
[Geometry verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c4863b3270e2b104033fbca416cad7b7a2996dc8/step0010/examples/single_box/verification.json)

## Primitives: `forge.Cylinder`

A cylinder centered by default, with an oriented bounds anchor.

Backend execution: observed.

```python
from forge import Cylinder, Vector

model = Cylinder(d=10, h=20, axis=Vector(1, 1, 0))
```

[IR evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c4863b3270e2b104033fbca416cad7b7a2996dc8/step0010/examples/cylinder_diagonal/ir.json)

Stub execution: simulated.

[Simulated trace](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c4863b3270e2b104033fbca416cad7b7a2996dc8/step0010/examples/stub_cylinder_diagonal/execution.json)

[Execution trace](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c4863b3270e2b104033fbca416cad7b7a2996dc8/step0010/examples/cylinder_diagonal/execution.json)
[Geometry verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c4863b3270e2b104033fbca416cad7b7a2996dc8/step0010/examples/cylinder_diagonal/verification.json)

## Diagnostics: `forge.ForgeError`

A failure with a stable code and optional model source location.

Backend execution: not present.

## Geometric values: `forge.Reference`

An object-owned named datum; its frame follows the owner snapshot.

Backend execution: not present.

## Primitives: `forge.Sphere`

A sphere centered by default, with a bounds anchor.

Backend execution: observed.

```python
from forge import Sphere

model = Sphere(10)
```

[IR evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c4863b3270e2b104033fbca416cad7b7a2996dc8/step0010/examples/sphere/ir.json)

Stub execution: simulated.

[Simulated trace](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c4863b3270e2b104033fbca416cad7b7a2996dc8/step0010/examples/stub_sphere/execution.json)

[Execution trace](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c4863b3270e2b104033fbca416cad7b7a2996dc8/step0010/examples/sphere/execution.json)
[Geometry verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c4863b3270e2b104033fbca416cad7b7a2996dc8/step0010/examples/sphere/verification.json)

## Geometric values: `forge.Vector`

A finite Cartesian vector retaining its original magnitude.

Components are not angles. A zero vector is valid, but not a direction.

Backend execution: not present.

## Transport: `forge.backend.solidcraft.Connector`

Transport only; no model, command or protocol interpretation.

Backend execution: not present.

## Backends: `forge.backend.solidcraft.SolidCraftBackend`

Own a persistent native session and its supported operations.

Backend execution: not present.

## Transport: `forge.backend.solidcraft.SolidCraftConnector`

Own the native subprocess, stdio and bounded response wait.

Backend execution: not present.

## Transport: `forge.backend.solidcraft.StubConnector`

Replay independently authored request/response exchanges exactly.

Backend execution: not present.

Stub execution: simulated.

[Simulated trace](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c4863b3270e2b104033fbca416cad7b7a2996dc8/step0010/examples/stub_single_box/execution.json)

## Engine: `forge.forge.Forge`

Load model intent and control an optional configured CAD backend.

Backend execution: not present.

## Boolean operations: `forge.frontend.shapes.shape.Shape`

A geometry object with shared placement and composition operations.

Backend execution: observed.

```python
from forge import Box

lower = Box(10, 10, 5)
upper = Box(20, 20, 8).move(z=6.5)
model = lower | upper
```

[IR evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c4863b3270e2b104033fbca416cad7b7a2996dc8/step0010/examples/join/ir.json)

Stub execution: simulated.

[Simulated trace](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c4863b3270e2b104033fbca416cad7b7a2996dc8/step0010/examples/stub_join/execution.json)

[Execution trace](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c4863b3270e2b104033fbca416cad7b7a2996dc8/step0010/examples/join/execution.json)
[Geometry verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c4863b3270e2b104033fbca416cad7b7a2996dc8/step0010/examples/join/verification.json)

## IR inspection: `forge.ir.AlignmentIR`

Align two parallel datum planes without rotating the child.

Backend execution: not present.

## IR inspection: `forge.ir.AttachmentIR`

Position and orient a child primitive using two owned references.

Backend execution: observed.

```python
from forge import Box, Cylinder

box = Box(60, 40, 10)
cyl = Cylinder(d=8, h=20)
model = box + cyl.attach(box.right, cyl.bottom)
```

[IR evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c4863b3270e2b104033fbca416cad7b7a2996dc8/step0010/examples/attach_side/ir.json)

Stub execution: simulated.

[Simulated trace](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c4863b3270e2b104033fbca416cad7b7a2996dc8/step0010/examples/stub_attach_side/execution.json)

[Execution trace](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c4863b3270e2b104033fbca416cad7b7a2996dc8/step0010/examples/attach_side/execution.json)
[Geometry verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c4863b3270e2b104033fbca416cad7b7a2996dc8/step0010/examples/attach_side/verification.json)

## IR inspection: `forge.ir.BodyMoveIR`

An ordered relative translation of a previously constructed body.

Backend execution: observed.

```python
from forge import Box

a = Box(30, 30, 5)
b = Box(20, 20, 8).move(z=6.5)
c = Box(10, 10, 5).move(z=13)
model = (a + (b + c)).move(x=2)
```

[IR evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c4863b3270e2b104033fbca416cad7b7a2996dc8/step0010/examples/moved_join/ir.json)

Stub execution: simulated.

[Simulated trace](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c4863b3270e2b104033fbca416cad7b7a2996dc8/step0010/examples/stub_moved_join/execution.json)

[Execution trace](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c4863b3270e2b104033fbca416cad7b7a2996dc8/step0010/examples/moved_join/execution.json)
[Geometry verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c4863b3270e2b104033fbca416cad7b7a2996dc8/step0010/examples/moved_join/verification.json)

## IR inspection: `forge.ir.BooleanIR`

Composite geometry with an ordered target and tool Shape.

Backend execution: not present.

## IR inspection: `forge.ir.BoxIR`

Immutable box centered on the XYZ origin, in millimeters.

Attributes:
    length: Positive X dimension.
    width: Positive Y dimension.
    height: Positive Z dimension.

Backend execution: not present.

## IR inspection: `forge.ir.CylinderIR`

A centered cylinder with an authored Cartesian axis direction.

Backend execution: not present.

## IR inspection: `forge.ir.ModelIR`

Ordered immutable collection of model geometry.

Attributes:
    objects: Geometry definitions in declaration order.

Backend execution: not present.

## IR inspection: `forge.ir.ShapeIR`

One primitive or composite geometry with local XYZ position.

Backend execution: observed.

```python
from forge import Box

model = Box(10, 10, 5).move(x=3, y=-2, z=6.5)
```

[IR evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c4863b3270e2b104033fbca416cad7b7a2996dc8/step0010/examples/move/ir.json)

Stub execution: simulated.

[Simulated trace](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c4863b3270e2b104033fbca416cad7b7a2996dc8/step0010/examples/stub_move/execution.json)

[Execution trace](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c4863b3270e2b104033fbca416cad7b7a2996dc8/step0010/examples/move/execution.json)
[Geometry verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c4863b3270e2b104033fbca416cad7b7a2996dc8/step0010/examples/move/verification.json)

## IR inspection: `forge.ir.SphereIR`

A centered sphere defined by its positive radius in millimeters.

Backend execution: not present.

