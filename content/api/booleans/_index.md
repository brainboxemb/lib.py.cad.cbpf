---
title: "Booleans"
---


## Reference {#modeling-api}

Snapshot: **step0125**

Qualified source: `1a599a41e080ac6e078bf4762c9105ca270216de`

Qualification: **passed**

{{< forge-anchor "forge-api-reference-marker" "" >}}

### Booleans

#### Addition {#booleans-add}

**Operator** — Join solid shapes or apply a placed native feature.

**Usage**

Join two overlapping boxes.

```python
from cbpf import Box

model = Box(20, 20, 10) + Box(10, 10, 20)
```

Apply a native hole.

```python
from cbpf import Box, Hole

plate = Box(60, 40, 10)
model = plate + Hole(r=3).on(plate.top)
```

**Syntax**

```python
a + b
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| a | Shape | — | Required | Left solid receiver.  |
| b | Shape &#124; Hole &#124; PlacedHole &#124; PlasticFeature &#124; PlacedPlasticFeature | — | Required | Right solid or placed native feature; an unplaced feature is rejected.  |

**Returns:** Shape. New authored shape retaining the operation history.

**Behavior and limitations**

For two Shapes, + forms a Boolean union, with the same solid semantics as &#124;. For a placed Hole, + applies the native drilling operation to its receiver; this is not a Boolean union. The hole must be placed before application. Placed Boss, Lip, Rest and SnapFit features also apply directly to the receiver. The entire Hole family is documented under Primitives 3D.

**Complete examples**

**Stack two boxes**

```python
from cbpf import Box

lower = Box(10, 10, 5)
upper = Box(20, 20, 8).move(z=6.5)
model = lower | upper
```

{{< forge-example-link "main" "examples/join/model.py" >}}

**Face-attached native hole**

```python
from cbpf import Box, Hole

plate = Box(60, 40, 10, name="Plate")
model = plate + Hole(d=6).on(plate.top, x=10, y=5)
```

{{< forge-example-link "main" "examples/hole_face/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8e72012fe41babf0142be8413a46d6c1f2ff6afc/current/step0125/examples/join/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8e72012fe41babf0142be8413a46d6c1f2ff6afc/current/step0125/examples/join/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8e72012fe41babf0142be8413a46d6c1f2ff6afc/current/step0125/examples/join/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8e72012fe41babf0142be8413a46d6c1f2ff6afc/current/step0125/examples/stub_join/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8e72012fe41babf0142be8413a46d6c1f2ff6afc/current/step0125/api-examples/booleans.add/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8e72012fe41babf0142be8413a46d6c1f2ff6afc/current/step0125/api-examples/booleans.add/2.json)

#### Cut {#booleans-cut}

**Operator** — Subtract the right solid shape from the left shape.

**Usage**

Cut a rectangular through-hole.

```python
from cbpf import Box

a = Box(60, 40, 10)
b = Box(20, 10, 20)
model = a - b
```

Cut a previously joined shape.

```python
from cbpf import Box

a = Box(60, 40, 10)
b = Box(20, 20, 5).move(z=7.5)
c = Box(10, 10, 30)
model = (a + b) - c
```

**Syntax**

```python
a - b
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| a | Shape | — | Required | Left geometry operand.  |
| b | Shape | — | Required | Right solid shape.  |

**Returns:** Shape. A new composite shape preserving operand order and nesting.

**Behavior and limitations**

Subtract the right shape from the left shape. The operands remain unchanged; the result is a composite Shape. Use parentheses to control the order of mixed Boolean operations.

Current implementation limitation: the S6 Forge SolidCraft backend supports results with one surviving native body and preserved target identity. Empty and split results are outside this step's scope. This is not a permanent API restriction; see design issue #44.

**Complete examples**

**cut**

```python
from cbpf import Box

a = Box(60, 40, 10)
b = Box(20, 10, 20)
model = a - b
```

{{< forge-example-link "main" "examples/cut/model.py" >}}

**moved cut**

```python
from cbpf import Box

a = Box(60, 40, 10)
b = Box(20, 10, 20).move(x=15)
model = a - b
```

{{< forge-example-link "main" "examples/moved_cut/model.py" >}}

**nested cut**

```python
from cbpf import Box

a = Box(60, 40, 10)
b = Box(20, 20, 5).move(z=7.5)
c = Box(10, 10, 30)
model = (a + b) - c
```

{{< forge-example-link "main" "examples/nested_cut/model.py" >}}

**unchanged cut**

```python
from cbpf import Box

a = Box(60, 40, 10)
b = Box(20, 10, 20).move(x=100)
model = a - b
```

{{< forge-example-link "main" "examples/unchanged_cut/model.py" >}}

**round through hole**

```python
from cbpf import Box, Cylinder

model = Box(60, 40, 10) - Cylinder(d=10, h=20)
```

{{< forge-example-link "main" "examples/round_through_hole/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8e72012fe41babf0142be8413a46d6c1f2ff6afc/current/step0125/examples/cut/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8e72012fe41babf0142be8413a46d6c1f2ff6afc/current/step0125/examples/cut/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8e72012fe41babf0142be8413a46d6c1f2ff6afc/current/step0125/examples/cut/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8e72012fe41babf0142be8413a46d6c1f2ff6afc/current/step0125/examples/stub_cut/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8e72012fe41babf0142be8413a46d6c1f2ff6afc/current/step0125/api-examples/booleans.cut/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8e72012fe41babf0142be8413a46d6c1f2ff6afc/current/step0125/api-examples/booleans.cut/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8e72012fe41babf0142be8413a46d6c1f2ff6afc/current/step0125/api-examples/booleans.cut/3.json)
- [Example 4 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8e72012fe41babf0142be8413a46d6c1f2ff6afc/current/step0125/api-examples/booleans.cut/4.json)
- [Example 5 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8e72012fe41babf0142be8413a46d6c1f2ff6afc/current/step0125/api-examples/booleans.cut/5.json)

#### Cut 2D {#booleans-cut2d}

**Operator** — Remove the right planar material from the left.

**Usage**

Compose independent planar material.

```python
from cbpf import Circle2D, Rectangle2D

rectangle = Rectangle2D(60, 40)
circle = Circle2D(d=20)
model = rectangle - circle
```

**Syntax**

```python
a - b
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| a | Shape2D | — | Required | Left planar operand.  |
| b | Shape2D | — | Required | Right planar operand.  |

**Returns:** Shape2D. An independent planar material expression.

**Behavior and limitations**

Remove the right planar material from the left. Use independent 2D values, not an active Sketch context. The operands remain unchanged. S11 preserves the authored Boolean tree; native material realization is deferred to S12 extrusion.

**Complete examples**

**Cut 2D**

```python
from cbpf import Circle2D, Rectangle2D

rectangle = Rectangle2D(60, 40)
circle = Circle2D(d=20)
model = rectangle - circle
```

{{< forge-example-link "main" "examples/cut2d/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8e72012fe41babf0142be8413a46d6c1f2ff6afc/current/step0125/api-examples/booleans.cut2d/1.json)

#### Intersect {#booleans-intersect}

**Operator** — Keep only the geometry shared by both shapes.

**Usage**

Keep the overlap of two boxes.

```python
from cbpf import Box

a = Box(60, 40, 10)
b = Box(20, 10, 20)
model = a & b
```

Intersect with a composite tool.

```python
from cbpf import Box

a = Box(60, 40, 10)
b = Box(20, 20, 20).move(x=-5)
c = Box(20, 20, 20).move(x=5)
model = a & (b + c)
```

**Syntax**

```python
a & b
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| a | Shape | — | Required | Left geometry operand.  |
| b | Shape | — | Required | Right geometry operand.  |

**Returns:** Shape. A new composite shape preserving operand order and nesting.

**Behavior and limitations**

Keep only the geometry shared by both shapes. The operands remain unchanged; the result is a composite Shape. Use parentheses to control the order of mixed Boolean operations.

Current implementation limitation: the S6 Forge SolidCraft backend supports results with one surviving native body and preserved target identity. Empty and split results are outside this step's scope. This is not a permanent API restriction; see design issue #44.

**Complete examples**

**intersect**

```python
from cbpf import Box

a = Box(60, 40, 10)
b = Box(20, 10, 20)
model = a & b
```

{{< forge-example-link "main" "examples/intersect/model.py" >}}

**composite intersect**

```python
from cbpf import Box

a = Box(60, 40, 10)
b = Box(20, 20, 20).move(x=-5)
c = Box(20, 20, 20).move(x=5)
model = a & (b + c)
```

{{< forge-example-link "main" "examples/composite_intersect/model.py" >}}

**containing intersect**

```python
from cbpf import Box

a = Box(60, 40, 10)
b = Box(100, 100, 100)
model = a & b
```

{{< forge-example-link "main" "examples/containing_intersect/model.py" >}}

**curved intersect**

```python
from cbpf import Cylinder, Sphere

model = Cylinder(d=30, h=10) & Sphere(10)
```

{{< forge-example-link "main" "examples/curved_intersect/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8e72012fe41babf0142be8413a46d6c1f2ff6afc/current/step0125/examples/intersect/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8e72012fe41babf0142be8413a46d6c1f2ff6afc/current/step0125/examples/intersect/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8e72012fe41babf0142be8413a46d6c1f2ff6afc/current/step0125/examples/intersect/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8e72012fe41babf0142be8413a46d6c1f2ff6afc/current/step0125/examples/stub_intersect/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8e72012fe41babf0142be8413a46d6c1f2ff6afc/current/step0125/api-examples/booleans.intersect/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8e72012fe41babf0142be8413a46d6c1f2ff6afc/current/step0125/api-examples/booleans.intersect/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8e72012fe41babf0142be8413a46d6c1f2ff6afc/current/step0125/api-examples/booleans.intersect/3.json)
- [Example 4 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8e72012fe41babf0142be8413a46d6c1f2ff6afc/current/step0125/api-examples/booleans.intersect/4.json)

#### Intersect 2D {#booleans-intersect2d}

**Operator** — Retain the planar material shared by both operands.

**Usage**

Compose independent planar material.

```python
from cbpf import Circle2D, Rectangle2D

rectangle = Rectangle2D(60, 40)
circle = Circle2D(d=20)
model = rectangle & circle
```

**Syntax**

```python
a & b
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| a | Shape2D | — | Required | Left planar operand.  |
| b | Shape2D | — | Required | Right planar operand.  |

**Returns:** Shape2D. An independent planar material expression.

**Behavior and limitations**

Retain the planar material shared by both operands. Use independent 2D values, not an active Sketch context. The operands remain unchanged. S11 preserves the authored Boolean tree; native material realization is deferred to S12 extrusion.

**Complete examples**

**Intersect 2D**

```python
from cbpf import Circle2D, Rectangle2D

rectangle = Rectangle2D(60, 40)
circle = Circle2D(d=20)
model = rectangle & circle
```

{{< forge-example-link "main" "examples/intersect2d/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8e72012fe41babf0142be8413a46d6c1f2ff6afc/current/step0125/api-examples/booleans.intersect2d/1.json)

#### Union {#booleans-union}

**Operator** — Combine shapes into a single geometry.

**Usage**

Combine two overlapping boxes.

```python
from cbpf import Box

model = Box(20, 20, 10) + Box(10, 10, 20)
```

Stack two boxes using a relative placement.

```python
from cbpf import Box

lower = Box(10, 10, 5)
upper = Box(20, 20, 8).move(z=6.5)
model = lower + upper
```

Chain three shapes.

```python
from cbpf import Box

a = Box(30, 30, 5)
b = Box(20, 20, 8).move(z=6.5)
c = Box(10, 10, 5).move(z=13)
model = a + b + c
```

**Syntax**

```python
a | b
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| a | Shape | — | Required | Left geometry operand.  |
| b | Shape | — | Required | Right geometry operand.  |

**Returns:** Shape. A new joined shape preserving operand order and nesting.

**Behavior and limitations**

Use &#124; between two Shapes to form a Boolean union. The result is a new composite Shape; neither original operand is changed. The + operator also joins two Shapes, and additionally applies placed hole primitives. The &#124; operator accepts solid operands only.

Chain multiple unions to build one part. Parentheses specify the composition order. The result can be moved like a primitive.

Composite operands retain their Boolean relationships in the native plan. For a + b + c, create a, then join b, then c. For a + (b + c), create b, join c, then join a. The completed right union is the native target in the latter case; the IR retains the authored operand order.

Current implementation limitation: the S8 Forge SolidCraft backend supports connected unions with one surviving native body. Review of empty and multi-body results is tracked in design issue #44. This is not a group of independent objects or an assembly.

**Complete examples**

**Stack two boxes**

```python
from cbpf import Box

lower = Box(10, 10, 5)
upper = Box(20, 20, 8).move(z=6.5)
model = lower | upper
```

{{< forge-example-link "main" "examples/join/model.py" >}}

**Overlapping boxes**

```python
from cbpf import Box

model = Box(60, 40, 10) + Box(20, 10, 15)
```

{{< forge-example-link "main" "examples/overlapping_join/model.py" >}}

**Chain three boxes**

```python
from cbpf import Box

a = Box(30, 30, 5)
b = Box(20, 20, 8).move(z=6.5)
c = Box(10, 10, 5).move(z=13)
model = a + b + c
```

{{< forge-example-link "main" "examples/triple_join/model.py" >}}

**Right-nested union followed by a native body move**

```python
from cbpf import Box

a = Box(30, 30, 5)
b = Box(20, 20, 8).move(z=6.5)
c = Box(10, 10, 5).move(z=13)
model = (a + (b + c)).move(x=2)
```

{{< forge-example-link "main" "examples/moved_join/model.py" >}}

**round boss**

```python
from cbpf import Box, Cylinder

model = Box(60, 40, 10) + Cylinder(d=10, h=20).move(z=10)
```

{{< forge-example-link "main" "examples/round_boss/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8e72012fe41babf0142be8413a46d6c1f2ff6afc/current/step0125/examples/join/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8e72012fe41babf0142be8413a46d6c1f2ff6afc/current/step0125/examples/join/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8e72012fe41babf0142be8413a46d6c1f2ff6afc/current/step0125/examples/join/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8e72012fe41babf0142be8413a46d6c1f2ff6afc/current/step0125/examples/stub_join/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8e72012fe41babf0142be8413a46d6c1f2ff6afc/current/step0125/api-examples/booleans.union/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8e72012fe41babf0142be8413a46d6c1f2ff6afc/current/step0125/api-examples/booleans.union/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8e72012fe41babf0142be8413a46d6c1f2ff6afc/current/step0125/api-examples/booleans.union/3.json)
- [Example 4 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8e72012fe41babf0142be8413a46d6c1f2ff6afc/current/step0125/api-examples/booleans.union/4.json)
- [Example 5 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8e72012fe41babf0142be8413a46d6c1f2ff6afc/current/step0125/api-examples/booleans.union/5.json)

#### Union 2D {#booleans-union2d}

**Operator** — Combine both planar material areas. A contained circle does not create a hole.

**Usage**

Compose independent planar material.

```python
from cbpf import Circle2D, Rectangle2D

rectangle = Rectangle2D(60, 40)
circle = Circle2D(d=20)
model = rectangle + circle
```

**Syntax**

```python
a + b
a | b
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| a | Shape2D | — | Required | Left planar operand.  |
| b | Shape2D | — | Required | Right planar operand.  |

**Returns:** Shape2D. An independent planar material expression.

**Behavior and limitations**

Combine both planar material areas. A contained circle does not create a hole. Use independent 2D values, not an active Sketch context. The operands remain unchanged. S11 preserves the authored Boolean tree; native material realization is deferred to S12 extrusion.

**Complete examples**

**Union 2D**

```python
from cbpf import Circle2D, Rectangle2D

rectangle = Rectangle2D(60, 40)
circle = Circle2D(d=20)
model = rectangle + circle
```

{{< forge-example-link "main" "examples/union2d/model.py" >}}

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | not verified |
| Stub | not verified |

- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/8e72012fe41babf0142be8413a46d6c1f2ff6afc/current/step0125/api-examples/booleans.union2d/1.json)

