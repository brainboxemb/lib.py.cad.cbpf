---
title: "Developer Concepts"
---

# API concepts

## Primitives: `forge.Box`

A rectangular solid intent, centered in XY with its base at Z=0.

Dimensions are in millimeters. Construction does not execute geometry.

Backend execution: not present in this step.

```python
from forge import Box, Model

model = Model(Box(60, 40, 10))
```

[IR evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/d9d503a05281b7ac4a011c5f49c17fc66fbb4ec4/step0001/examples/single_box/ir.json)

## Diagnostics: `forge.ForgeError`

A failure with a stable code and optional model source location.

Backend execution: not present in this step.

## Models: `forge.Model`

A collection of geometry objects defining one model.

Backend execution: not present in this step.

## Engine: `forge.engine.ForgeEngine`

Load CAD model files independently of concrete geometry or backend.

Backend execution: not present in this step.

## IR inspection: `forge.ir.BoxIR`

Immutable box definition in millimeters.

Attributes:
    length: Positive X dimension.
    width: Positive Y dimension.
    height: Positive Z dimension.

Backend execution: not present in this step.

## IR inspection: `forge.ir.ModelIR`

Ordered immutable collection of model geometry.

Attributes:
    objects: Geometry definitions in declaration order.

Backend execution: not present in this step.

