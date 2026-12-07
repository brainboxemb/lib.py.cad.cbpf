---
title: "Components"
---


# Modeling API

Snapshot: **step0015**

Qualified source: `13d9939811b60286574063f3425d51001ceeab21`

Qualification: **passed**

## Components

### Component {#components-component}

Collect local solid roots without implicit Boolean union. One initial occurrence is created at identity placement. Copy, placement, grounding and nesting are deferred.


```python
Component(name)
```

**Usage**

Author a bracket with two independent solids.

```python
from forge import Box, Component, Cylinder

with Component("Bracket"):
    Box(60, 40, 10)
    Cylinder(d=10, h=20).move(x=45)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| name | str | — | Required | User-facing component name.  |

**Returns:** Component. The authored component definition.

**Complete examples**

**Component context**

```python
from forge import Box, Component, Cylinder

with Component("Bracket"):
    Box(60, 40, 10)
    Cylinder(d=10, h=20).move(x=45)

Box(10, 10, 10).move(x=-50)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8fbf5042d66ec66ea0469d86c6c2a5f2aa77f240/step0015/examples/component_context/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8fbf5042d66ec66ea0469d86c6c2a5f2aa77f240/step0015/examples/component_context/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8fbf5042d66ec66ea0469d86c6c2a5f2aa77f240/step0015/api-examples/components.component/1.json)

