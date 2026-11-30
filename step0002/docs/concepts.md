# API concepts

## Primitives: `forge.Box`

A rectangular solid intent, centered in XY with its base at Z=0.

Dimensions are in millimeters. Construction does not execute geometry.

Backend execution: observed.

```python
from forge import Box, Model

model = Model(Box(60, 40, 10))
```

[IR evidence](../examples/single_box/ir.json)

[Execution trace](../examples/single_box/execution.json)
[Geometry verification](../examples/single_box/verification.json)

## Diagnostics: `forge.ForgeError`

A failure with a stable code and optional model source location.

Backend execution: not present.

## Models: `forge.Model`

A collection of geometry objects defining one model.

Backend execution: not present.

## Engine: `forge.forge.Forge`

Load model intent and control an optional configured CAD backend.

Backend execution: not present.

## IR inspection: `forge.ir.BoxIR`

Immutable box definition in millimeters.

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
