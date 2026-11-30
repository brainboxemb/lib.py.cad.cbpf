# API concepts

## Primitives: `forge.Box`

A rectangular solid intent, centered in XY with its base at Z=0.

Dimensions are in millimeters. Construction does not execute geometry.

Backend execution: not present in this step.

```python
from forge import Box

model = Box(60, 40, 10)
```

[IR evidence](../examples/single_box/ir.json)

## Engine: `forge.engine.ForgeEngine`

Load CAD model files independently of any backend.

Backend execution: not present in this step.

## IR inspection: `forge.ir.BoxIR`

Immutable box definition in millimeters.

Attributes:
    length: Positive X dimension.
    width: Positive Y dimension.
    height: Positive Z dimension.

Backend execution: not present in this step.
