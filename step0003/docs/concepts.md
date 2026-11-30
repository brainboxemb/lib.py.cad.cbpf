# API concepts

## Primitives: `forge.Box`

A rectangular solid intent, centered at the origin in X, Y and Z.

Dimensions are in millimeters. Construction does not execute geometry.

Backend execution: observed.

```python
from forge import Box

model = Box(60, 40, 10)
```

[IR evidence](../examples/single_box/ir.json)

Stub execution: simulated.

[Simulated trace](../examples/stub_single_box/execution.json)

[Execution trace](../examples/single_box/execution.json)
[Geometry verification](../examples/single_box/verification.json)

## Diagnostics: `forge.ForgeError`

A failure with a stable code and optional model source location.

Backend execution: not present.

## Backends: `forge.backend.stub.StubBackend`

Simulate supported execution and retain a session-local operation trace.

Backend execution: not present.

Stub execution: simulated.

[Simulated trace](../examples/stub_single_box/execution.json)

## Engine: `forge.forge.Forge`

Load model intent and control an optional configured CAD backend.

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
