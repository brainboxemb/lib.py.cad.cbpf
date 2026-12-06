---
title: "Components"
---


# Modeling API

Snapshot: **step0017**

Qualified source: `0cd58b2aa993829e6e5e1d47d47b01cd6b1e6b08`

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
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3428bcbe74c5ea97e72257cc3a0b42f885c81bf5/step0017/examples/component_context/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3428bcbe74c5ea97e72257cc3a0b42f885c81bf5/step0017/examples/component_context/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3428bcbe74c5ea97e72257cc3a0b42f885c81bf5/step0017/examples/component_context/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3428bcbe74c5ea97e72257cc3a0b42f885c81bf5/step0017/examples/stub_component_context/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3428bcbe74c5ea97e72257cc3a0b42f885c81bf5/step0017/api-examples/components.component/1.json)

### copy {#components-copy}

Create a separate placement sharing the existing component definition. The source occurrence pose is inherited; no geometry is rebuilt. Translation and rotation are deferred to S18.


```python
component.copy()
```

**Usage**

Create linked copies.

```python
from forge import Box, Component

with Component("Plate") as plate:
    Box(60, 40, 10)

second = plate.copy()
third = second.copy()
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |

**Returns:** Occurrence. The new linked placement.

**Complete examples**

**Linked component copy**

```python
from forge import Box, Component

with Component("Plate") as plate:
    Box(60, 40, 10)

second = plate.copy()
third = second.copy()
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3428bcbe74c5ea97e72257cc3a0b42f885c81bf5/step0017/examples/linked_copy/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3428bcbe74c5ea97e72257cc3a0b42f885c81bf5/step0017/examples/linked_copy/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3428bcbe74c5ea97e72257cc3a0b42f885c81bf5/step0017/examples/linked_copy/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3428bcbe74c5ea97e72257cc3a0b42f885c81bf5/step0017/examples/stub_linked_copy/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3428bcbe74c5ea97e72257cc3a0b42f885c81bf5/step0017/api-examples/components.copy/1.json)

### copy {#components-copy-occurrence}

Create a separate placement sharing the existing component definition. The source occurrence pose is inherited; no geometry is rebuilt. Translation and rotation are deferred to S18.


```python
occurrence.copy()
```

**Usage**

Create linked copies.

```python
from forge import Box, Component

with Component("Plate") as plate:
    Box(60, 40, 10)

second = plate.copy()
third = second.copy()
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |

**Returns:** Occurrence. The new linked placement.

**Complete examples**

**Linked component copy**

```python
from forge import Box, Component

with Component("Plate") as plate:
    Box(60, 40, 10)

second = plate.copy()
third = second.copy()
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3428bcbe74c5ea97e72257cc3a0b42f885c81bf5/step0017/examples/linked_copy/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3428bcbe74c5ea97e72257cc3a0b42f885c81bf5/step0017/examples/linked_copy/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3428bcbe74c5ea97e72257cc3a0b42f885c81bf5/step0017/examples/linked_copy/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3428bcbe74c5ea97e72257cc3a0b42f885c81bf5/step0017/examples/stub_linked_copy/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3428bcbe74c5ea97e72257cc3a0b42f885c81bf5/step0017/api-examples/components.copy-occurrence/1.json)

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
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3428bcbe74c5ea97e72257cc3a0b42f885c81bf5/step0017/examples/component_decorator/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3428bcbe74c5ea97e72257cc3a0b42f885c81bf5/step0017/examples/component_decorator/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3428bcbe74c5ea97e72257cc3a0b42f885c81bf5/step0017/examples/component_decorator/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3428bcbe74c5ea97e72257cc3a0b42f885c81bf5/step0017/examples/stub_component_decorator/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3428bcbe74c5ea97e72257cc3a0b42f885c81bf5/step0017/api-examples/components.decorator/1.json)

