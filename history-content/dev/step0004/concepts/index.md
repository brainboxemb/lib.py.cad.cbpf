---
title: "Developer Concepts"
---

# API concepts

## Primitives: `forge.Box`

A rectangular solid intent, centered at the origin in X, Y and Z.

Dimensions are in millimeters. Construction does not execute geometry.

Backend execution: observed.

```python
from forge import Box

model = Box(60, 40, 10)
```

[IR evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8fbf5042d66ec66ea0469d86c6c2a5f2aa77f240/step0004/examples/single_box/ir.json)

Stub execution: simulated.

[Simulated trace](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8fbf5042d66ec66ea0469d86c6c2a5f2aa77f240/step0004/examples/stub_single_box/execution.json)

[Execution trace](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8fbf5042d66ec66ea0469d86c6c2a5f2aa77f240/step0004/examples/single_box/execution.json)
[Geometry verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8fbf5042d66ec66ea0469d86c6c2a5f2aa77f240/step0004/examples/single_box/verification.json)

## Diagnostics: `forge.ForgeError`

A failure with a stable code and optional model source location.

Backend execution: not present.

## Backends: `forge.backend.stub.StubBackend`

Simulate supported execution and retain a session-local operation trace.

Backend execution: not present.

Stub execution: simulated.

[Simulated trace](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8fbf5042d66ec66ea0469d86c6c2a5f2aa77f240/step0004/examples/stub_single_box/execution.json)

## Engine: `forge.forge.Forge`

Load model intent and control an optional configured CAD backend.

Backend execution: not present.

## Boolean operations: `forge.frontend.shapes.shape.BooleanShape`

A Boolean Join of two geometry operands in declaration order.

Backend execution: not present.

## Boolean operations: `forge.frontend.shapes.shape.Shape`

A geometry object that can express its backend-neutral intent.

Backend execution: not present.

```python
from forge import Box

lower = Box(10, 10, 5)
upper = Box(20, 20, 8).move(z=6.5)
model = lower | upper
```

[IR evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8fbf5042d66ec66ea0469d86c6c2a5f2aa77f240/step0004/examples/join/ir.json)

## Placement: `forge.frontend.shapes.shape.TranslationShape`

A relative translation of a shape or composite geometry intent.

Backend execution: not present.

```python
from forge import Box

lower = Box(10, 10, 5)
upper = Box(20, 20, 8).move(z=6.5)
model = lower | upper
```

[IR evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8fbf5042d66ec66ea0469d86c6c2a5f2aa77f240/step0004/examples/join/ir.json)

## IR inspection: `forge.ir.BooleanIR`

Ordered binary Boolean intent (Join in this snapshot).

Attributes:
    left: First operand.
    right: Second operand.
    operation: Boolean operation, limited to join in S4.

Backend execution: not present.

## IR inspection: `forge.ir.BoxIR`

Immutable box centered on the XYZ origin, in millimeters.

Attributes:
    length: Positive X dimension.
    width: Positive Y dimension.
    height: Positive Z dimension.

Backend execution: not present.

## IR inspection: `forge.ir.ModelIR`

Ordered immutable collection of model geometry.

Attributes:
    objects: Geometry definitions in declaration order.

Backend execution: not present.

## IR inspection: `forge.ir.TranslationIR`

Translate a geometry operand by finite relative offsets in millimeters.

Attributes:
    shape: Geometry being translated.
    x: Relative X displacement.
    y: Relative Y displacement.
    z: Relative Z displacement.

Backend execution: not present.

