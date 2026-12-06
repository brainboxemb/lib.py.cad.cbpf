---
title: "Components"
---


# Modeling API

Snapshot: **step0018**

Qualified source: `08685dfe9014e1661b47fbc77018fd8606fd74ae`

Qualification: **passed**

## Components

### at {#components-at-component}

Set the absolute origin; preserve orientation unless explicitly supplied. The component definition remains unchanged; returns the same handle.


```python
component.at(x=0, y=0, z=0, *, rotation=None)
```

**Usage**

Place linked occurrences independently.

```python
from forge import Box, Component

with Component("Bracket") as bracket:
    Box(60, 40, 10).move(x=10)

early = bracket.copy()
bracket.move(x=-100).rotate(z=90)
right = bracket.copy()
right.move(x=200)
right.rotate(x=90)
right.at(x=120, rotation=(0, 0, 0))
bracket.at(x=-120)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| x | float | mm | 0 | X coordinate.  |
| y | float | mm | 0 | Y coordinate.  |
| z | float | mm | 0 | Z coordinate.  |
| rotation | tuple&#91;float, float, float&#93; &#124; None | — | None | Absolute XYZ degrees or preserve orientation.  |

**Returns:** Component. The same placement handle.

**Complete examples**

**Ordered occurrence placement**

```python
from forge import Box, Component

with Component("Bracket") as bracket:
    Box(60, 40, 10).move(x=10)

early = bracket.copy()
bracket.move(x=-100).rotate(z=90)
right = bracket.copy()
right.move(x=200)
right.rotate(x=90)
right.at(x=120, rotation=(0, 0, 0))
bracket.at(x=-120)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3428bcbe74c5ea97e72257cc3a0b42f885c81bf5/step0018/examples/occurrence_placement/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3428bcbe74c5ea97e72257cc3a0b42f885c81bf5/step0018/examples/occurrence_placement/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3428bcbe74c5ea97e72257cc3a0b42f885c81bf5/step0018/examples/occurrence_placement/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3428bcbe74c5ea97e72257cc3a0b42f885c81bf5/step0018/examples/stub_occurrence_placement/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3428bcbe74c5ea97e72257cc3a0b42f885c81bf5/step0018/api-examples/components.at-component/1.json)

### at {#components-at-occurrence}

Set the absolute origin; preserve orientation unless explicitly supplied. The component definition remains unchanged; returns the same handle.


```python
occurrence.at(x=0, y=0, z=0, *, rotation=None)
```

**Usage**

Place linked occurrences independently.

```python
from forge import Box, Component

with Component("Bracket") as bracket:
    Box(60, 40, 10).move(x=10)

early = bracket.copy()
bracket.move(x=-100).rotate(z=90)
right = bracket.copy()
right.move(x=200)
right.rotate(x=90)
right.at(x=120, rotation=(0, 0, 0))
bracket.at(x=-120)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| x | float | mm | 0 | X coordinate.  |
| y | float | mm | 0 | Y coordinate.  |
| z | float | mm | 0 | Z coordinate.  |
| rotation | tuple&#91;float, float, float&#93; &#124; None | — | None | Absolute XYZ degrees or preserve orientation.  |

**Returns:** Occurrence. The same placement handle.

**Complete examples**

**Ordered occurrence placement**

```python
from forge import Box, Component

with Component("Bracket") as bracket:
    Box(60, 40, 10).move(x=10)

early = bracket.copy()
bracket.move(x=-100).rotate(z=90)
right = bracket.copy()
right.move(x=200)
right.rotate(x=90)
right.at(x=120, rotation=(0, 0, 0))
bracket.at(x=-120)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3428bcbe74c5ea97e72257cc3a0b42f885c81bf5/step0018/examples/occurrence_placement/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3428bcbe74c5ea97e72257cc3a0b42f885c81bf5/step0018/examples/occurrence_placement/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3428bcbe74c5ea97e72257cc3a0b42f885c81bf5/step0018/examples/occurrence_placement/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3428bcbe74c5ea97e72257cc3a0b42f885c81bf5/step0018/examples/stub_occurrence_placement/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3428bcbe74c5ea97e72257cc3a0b42f885c81bf5/step0018/api-examples/components.at-occurrence/1.json)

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3428bcbe74c5ea97e72257cc3a0b42f885c81bf5/step0018/examples/component_context/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3428bcbe74c5ea97e72257cc3a0b42f885c81bf5/step0018/examples/component_context/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3428bcbe74c5ea97e72257cc3a0b42f885c81bf5/step0018/examples/component_context/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3428bcbe74c5ea97e72257cc3a0b42f885c81bf5/step0018/examples/stub_component_context/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3428bcbe74c5ea97e72257cc3a0b42f885c81bf5/step0018/api-examples/components.component/1.json)

### copy {#components-copy}

Create a separate placement sharing the existing component definition. The source occurrence pose is inherited; no geometry is rebuilt. Subsequent placement changes are independent.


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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3428bcbe74c5ea97e72257cc3a0b42f885c81bf5/step0018/examples/linked_copy/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3428bcbe74c5ea97e72257cc3a0b42f885c81bf5/step0018/examples/linked_copy/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3428bcbe74c5ea97e72257cc3a0b42f885c81bf5/step0018/examples/linked_copy/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3428bcbe74c5ea97e72257cc3a0b42f885c81bf5/step0018/examples/stub_linked_copy/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3428bcbe74c5ea97e72257cc3a0b42f885c81bf5/step0018/api-examples/components.copy/1.json)

### copy {#components-copy-occurrence}

Create a separate placement sharing the existing component definition. The source occurrence pose is inherited; no geometry is rebuilt. Subsequent placement changes are independent.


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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3428bcbe74c5ea97e72257cc3a0b42f885c81bf5/step0018/examples/linked_copy/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3428bcbe74c5ea97e72257cc3a0b42f885c81bf5/step0018/examples/linked_copy/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3428bcbe74c5ea97e72257cc3a0b42f885c81bf5/step0018/examples/linked_copy/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3428bcbe74c5ea97e72257cc3a0b42f885c81bf5/step0018/examples/stub_linked_copy/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3428bcbe74c5ea97e72257cc3a0b42f885c81bf5/step0018/api-examples/components.copy-occurrence/1.json)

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3428bcbe74c5ea97e72257cc3a0b42f885c81bf5/step0018/examples/component_decorator/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3428bcbe74c5ea97e72257cc3a0b42f885c81bf5/step0018/examples/component_decorator/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3428bcbe74c5ea97e72257cc3a0b42f885c81bf5/step0018/examples/component_decorator/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3428bcbe74c5ea97e72257cc3a0b42f885c81bf5/step0018/examples/stub_component_decorator/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3428bcbe74c5ea97e72257cc3a0b42f885c81bf5/step0018/api-examples/components.decorator/1.json)

### move {#components-move-component}

Translate the same occurrence in parent axes, in mm. The component definition remains unchanged; returns the same handle.


```python
component.move(x=0, y=0, z=0)
```

**Usage**

Place linked occurrences independently.

```python
from forge import Box, Component

with Component("Bracket") as bracket:
    Box(60, 40, 10).move(x=10)

early = bracket.copy()
bracket.move(x=-100).rotate(z=90)
right = bracket.copy()
right.move(x=200)
right.rotate(x=90)
right.at(x=120, rotation=(0, 0, 0))
bracket.at(x=-120)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| x | float | mm | 0 | X coordinate.  |
| y | float | mm | 0 | Y coordinate.  |
| z | float | mm | 0 | Z coordinate.  |

**Returns:** Component. The same placement handle.

**Complete examples**

**Ordered occurrence placement**

```python
from forge import Box, Component

with Component("Bracket") as bracket:
    Box(60, 40, 10).move(x=10)

early = bracket.copy()
bracket.move(x=-100).rotate(z=90)
right = bracket.copy()
right.move(x=200)
right.rotate(x=90)
right.at(x=120, rotation=(0, 0, 0))
bracket.at(x=-120)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3428bcbe74c5ea97e72257cc3a0b42f885c81bf5/step0018/examples/occurrence_placement/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3428bcbe74c5ea97e72257cc3a0b42f885c81bf5/step0018/examples/occurrence_placement/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3428bcbe74c5ea97e72257cc3a0b42f885c81bf5/step0018/examples/occurrence_placement/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3428bcbe74c5ea97e72257cc3a0b42f885c81bf5/step0018/examples/stub_occurrence_placement/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3428bcbe74c5ea97e72257cc3a0b42f885c81bf5/step0018/api-examples/components.move-component/1.json)

### move {#components-move-occurrence}

Translate the same occurrence in parent axes, in mm. The component definition remains unchanged; returns the same handle.


```python
occurrence.move(x=0, y=0, z=0)
```

**Usage**

Place linked occurrences independently.

```python
from forge import Box, Component

with Component("Bracket") as bracket:
    Box(60, 40, 10).move(x=10)

early = bracket.copy()
bracket.move(x=-100).rotate(z=90)
right = bracket.copy()
right.move(x=200)
right.rotate(x=90)
right.at(x=120, rotation=(0, 0, 0))
bracket.at(x=-120)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| x | float | mm | 0 | X coordinate.  |
| y | float | mm | 0 | Y coordinate.  |
| z | float | mm | 0 | Z coordinate.  |

**Returns:** Occurrence. The same placement handle.

**Complete examples**

**Ordered occurrence placement**

```python
from forge import Box, Component

with Component("Bracket") as bracket:
    Box(60, 40, 10).move(x=10)

early = bracket.copy()
bracket.move(x=-100).rotate(z=90)
right = bracket.copy()
right.move(x=200)
right.rotate(x=90)
right.at(x=120, rotation=(0, 0, 0))
bracket.at(x=-120)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3428bcbe74c5ea97e72257cc3a0b42f885c81bf5/step0018/examples/occurrence_placement/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3428bcbe74c5ea97e72257cc3a0b42f885c81bf5/step0018/examples/occurrence_placement/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3428bcbe74c5ea97e72257cc3a0b42f885c81bf5/step0018/examples/occurrence_placement/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3428bcbe74c5ea97e72257cc3a0b42f885c81bf5/step0018/examples/stub_occurrence_placement/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3428bcbe74c5ea97e72257cc3a0b42f885c81bf5/step0018/api-examples/components.move-occurrence/1.json)

### rotate {#components-rotate-component}

Rotate about its own origin in parent X, Y, Z order, in degrees. The component definition remains unchanged; returns the same handle.


```python
component.rotate(x=0, y=0, z=0)
```

**Usage**

Place linked occurrences independently.

```python
from forge import Box, Component

with Component("Bracket") as bracket:
    Box(60, 40, 10).move(x=10)

early = bracket.copy()
bracket.move(x=-100).rotate(z=90)
right = bracket.copy()
right.move(x=200)
right.rotate(x=90)
right.at(x=120, rotation=(0, 0, 0))
bracket.at(x=-120)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| x | float | deg | 0 | X angle.  |
| y | float | deg | 0 | Y angle.  |
| z | float | deg | 0 | Z angle.  |

**Returns:** Component. The same placement handle.

**Complete examples**

**Ordered occurrence placement**

```python
from forge import Box, Component

with Component("Bracket") as bracket:
    Box(60, 40, 10).move(x=10)

early = bracket.copy()
bracket.move(x=-100).rotate(z=90)
right = bracket.copy()
right.move(x=200)
right.rotate(x=90)
right.at(x=120, rotation=(0, 0, 0))
bracket.at(x=-120)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3428bcbe74c5ea97e72257cc3a0b42f885c81bf5/step0018/examples/occurrence_placement/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3428bcbe74c5ea97e72257cc3a0b42f885c81bf5/step0018/examples/occurrence_placement/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3428bcbe74c5ea97e72257cc3a0b42f885c81bf5/step0018/examples/occurrence_placement/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3428bcbe74c5ea97e72257cc3a0b42f885c81bf5/step0018/examples/stub_occurrence_placement/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3428bcbe74c5ea97e72257cc3a0b42f885c81bf5/step0018/api-examples/components.rotate-component/1.json)

### rotate {#components-rotate-occurrence}

Rotate about its own origin in parent X, Y, Z order, in degrees. The component definition remains unchanged; returns the same handle.


```python
occurrence.rotate(x=0, y=0, z=0)
```

**Usage**

Place linked occurrences independently.

```python
from forge import Box, Component

with Component("Bracket") as bracket:
    Box(60, 40, 10).move(x=10)

early = bracket.copy()
bracket.move(x=-100).rotate(z=90)
right = bracket.copy()
right.move(x=200)
right.rotate(x=90)
right.at(x=120, rotation=(0, 0, 0))
bracket.at(x=-120)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| x | float | deg | 0 | X angle.  |
| y | float | deg | 0 | Y angle.  |
| z | float | deg | 0 | Z angle.  |

**Returns:** Occurrence. The same placement handle.

**Complete examples**

**Ordered occurrence placement**

```python
from forge import Box, Component

with Component("Bracket") as bracket:
    Box(60, 40, 10).move(x=10)

early = bracket.copy()
bracket.move(x=-100).rotate(z=90)
right = bracket.copy()
right.move(x=200)
right.rotate(x=90)
right.at(x=120, rotation=(0, 0, 0))
bracket.at(x=-120)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3428bcbe74c5ea97e72257cc3a0b42f885c81bf5/step0018/examples/occurrence_placement/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3428bcbe74c5ea97e72257cc3a0b42f885c81bf5/step0018/examples/occurrence_placement/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3428bcbe74c5ea97e72257cc3a0b42f885c81bf5/step0018/examples/occurrence_placement/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3428bcbe74c5ea97e72257cc3a0b42f885c81bf5/step0018/examples/stub_occurrence_placement/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/3428bcbe74c5ea97e72257cc3a0b42f885c81bf5/step0018/api-examples/components.rotate-occurrence/1.json)

