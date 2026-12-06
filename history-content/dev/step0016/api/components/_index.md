---
title: "Components"
---


# Modeling API

Snapshot: **step0016**

Qualified source: `e0619ddf7d8ab61764667cd92916ce2cf86dd238`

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
| SolidCraft | observed |
| Stub | not verified |

- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c4dd1f16a31ca8152e53e0938e3dca1e8b2fad8c/step0016/examples/component_context/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c4dd1f16a31ca8152e53e0938e3dca1e8b2fad8c/step0016/examples/component_context/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c4dd1f16a31ca8152e53e0938e3dca1e8b2fad8c/step0016/api-examples/components.component/1.json)

### component {#components-decorator}

Decorate a class with build(). Calling the decorated class authors a fresh Component. Return None for independent roots or the single locally authored final Shape. Ordinary Python constructor arguments are not native CAD parameters.


```python
component(cls)
```

**Usage**

Declare and author a bracket.

```python
from forge import Box, component

@component
class Bracket:
    def build(self):
        return Box(60, 40, 10)

Bracket()
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| cls | type | — | Required | Model class with build().  |

**Returns:** Component. The decorator returns a factory; calling it returns a completed Component.

**Complete examples**

**Component decorator**

```python
from forge import Box, Cylinder, component


@component
class Bracket:
    def build(self):
        Box(60, 40, 10)
        Cylinder(d=10, h=20).move(x=45)


Bracket()
Box(10, 10, 10).move(x=-50)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c4dd1f16a31ca8152e53e0938e3dca1e8b2fad8c/step0016/examples/component_decorator/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c4dd1f16a31ca8152e53e0938e3dca1e8b2fad8c/step0016/examples/component_decorator/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/c4dd1f16a31ca8152e53e0938e3dca1e8b2fad8c/step0016/api-examples/components.decorator/1.json)

