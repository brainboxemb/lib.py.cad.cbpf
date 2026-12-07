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

[IR evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8fbf5042d66ec66ea0469d86c6c2a5f2aa77f240/step0002/examples/single_box/ir.json)

[Execution trace](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8fbf5042d66ec66ea0469d86c6c2a5f2aa77f240/step0002/examples/single_box/execution.json)
[Geometry verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8fbf5042d66ec66ea0469d86c6c2a5f2aa77f240/step0002/examples/single_box/verification.json)

## Diagnostics: `forge.ForgeError`

A failure with a stable code and optional model source location.

Backend execution: not present.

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

