---
title: "step0007"
sidebar:
  exclude: true
---

[History overview](../)

Qualification: **unavailable**

Qualified source: `Unavailable`

[Step design and README](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/451b15cc962634f0216235f89ab084e22877ba6c/README.md)

[Design log](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/451b15cc962634f0216235f89ab084e22877ba6c/design-log.md)

## Model source

Current unqualified source.

### Single box

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/451b15cc962634f0216235f89ab084e22877ba6c/examples/model.py)

```python
from forge import Box

model = Box(60, 40, 10)
```

### Composite intersect

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/451b15cc962634f0216235f89ab084e22877ba6c/examples/composite_intersect/model.py)

```python
from forge import Box

a = Box(60, 40, 10)
b = Box(20, 20, 20).move(x=-5)
c = Box(20, 20, 20).move(x=5)
model = a & (b + c)
```

### Containing intersect

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/451b15cc962634f0216235f89ab084e22877ba6c/examples/containing_intersect/model.py)

```python
from forge import Box

a = Box(60, 40, 10)
b = Box(100, 100, 100)
model = a & b
```

### Curved intersect

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/451b15cc962634f0216235f89ab084e22877ba6c/examples/curved_intersect/model.py)

```python
from forge import Cylinder, Sphere

model = Cylinder(d=30, h=10) & Sphere(10)
```

### Cut

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/451b15cc962634f0216235f89ab084e22877ba6c/examples/cut/model.py)

```python
from forge import Box

a = Box(60, 40, 10)
b = Box(20, 10, 20)
model = a - b
```

### Cylinder arbitrary

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/451b15cc962634f0216235f89ab084e22877ba6c/examples/cylinder_arbitrary/model.py)

```python
from forge import Cylinder, Vector

model = Cylinder(d=10, h=20, axis=Vector(1, 2, 3))
```

### Cylinder diagonal

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/451b15cc962634f0216235f89ab084e22877ba6c/examples/cylinder_diagonal/model.py)

```python
from forge import Cylinder, Vector

model = Cylinder(d=10, h=20, axis=Vector(1, 1, 0))
```

### Cylinder negative

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/451b15cc962634f0216235f89ab084e22877ba6c/examples/cylinder_negative/model.py)

```python
from forge import Cylinder, Vector

model = Cylinder(d=10, h=20, axis=Vector(0, 0, -1))
```

### Cylinder scaled

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/451b15cc962634f0216235f89ab084e22877ba6c/examples/cylinder_scaled/model.py)

```python
from forge import Cylinder, Vector

model = Cylinder(d=10, h=20, axis=Vector(2, 2, 0))
```

### Cylinder x

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/451b15cc962634f0216235f89ab084e22877ba6c/examples/cylinder_x/model.py)

```python
from forge import Axis, Cylinder

model = Cylinder(d=10, h=20, axis=Axis.X)
```

### Cylinder y

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/451b15cc962634f0216235f89ab084e22877ba6c/examples/cylinder_y/model.py)

```python
from forge import Axis, Cylinder

model = Cylinder(d=10, h=20, axis=Axis.Y)
```

### Cylinder z

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/451b15cc962634f0216235f89ab084e22877ba6c/examples/cylinder_z/model.py)

```python
from forge import Cylinder

model = Cylinder(d=10, h=20)
```

### Intersect

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/451b15cc962634f0216235f89ab084e22877ba6c/examples/intersect/model.py)

```python
from forge import Box

a = Box(60, 40, 10)
b = Box(20, 10, 20)
model = a & b
```

### Join

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/451b15cc962634f0216235f89ab084e22877ba6c/examples/join/model.py)

```python
from forge import Box

lower = Box(10, 10, 5)
upper = Box(20, 20, 8).move(z=6.5)
model = lower | upper
```

### Move

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/451b15cc962634f0216235f89ab084e22877ba6c/examples/move/model.py)

```python
from forge import Box

model = Box(10, 10, 5).move(x=3, y=-2, z=6.5)
```

### Moved cut

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/451b15cc962634f0216235f89ab084e22877ba6c/examples/moved_cut/model.py)

```python
from forge import Box

a = Box(60, 40, 10)
b = Box(20, 10, 20).move(x=15)
model = a - b
```

### Moved join

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/451b15cc962634f0216235f89ab084e22877ba6c/examples/moved_join/model.py)

```python
from forge import Box

a = Box(30, 30, 5)
b = Box(20, 20, 8).move(z=6.5)
c = Box(10, 10, 5).move(z=13)
model = (a + (b + c)).move(x=2)
```

### Moved sphere

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/451b15cc962634f0216235f89ab084e22877ba6c/examples/moved_sphere/model.py)

```python
from forge import Sphere

model = Sphere(10).move(x=3, y=-2, z=6)
```

### Nested cut

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/451b15cc962634f0216235f89ab084e22877ba6c/examples/nested_cut/model.py)

```python
from forge import Box

a = Box(60, 40, 10)
b = Box(20, 20, 5).move(z=7.5)
c = Box(10, 10, 30)
model = (a + b) - c
```

### Overlapping join

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/451b15cc962634f0216235f89ab084e22877ba6c/examples/overlapping_join/model.py)

```python
from forge import Box

model = Box(60, 40, 10) + Box(20, 10, 15)
```

### Round boss

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/451b15cc962634f0216235f89ab084e22877ba6c/examples/round_boss/model.py)

```python
from forge import Box, Cylinder

model = Box(60, 40, 10) + Cylinder(d=10, h=20).move(z=10)
```

### Round through hole

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/451b15cc962634f0216235f89ab084e22877ba6c/examples/round_through_hole/model.py)

```python
from forge import Box, Cylinder

model = Box(60, 40, 10) - Cylinder(d=10, h=20)
```

### Sphere

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/451b15cc962634f0216235f89ab084e22877ba6c/examples/sphere/model.py)

```python
from forge import Sphere

model = Sphere(10)
```

### Triple join

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/451b15cc962634f0216235f89ab084e22877ba6c/examples/triple_join/model.py)

```python
from forge import Box

a = Box(30, 30, 5)
b = Box(20, 20, 8).move(z=6.5)
c = Box(10, 10, 5).move(z=13)
model = a + b + c
```

### Unchanged cut

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/451b15cc962634f0216235f89ab084e22877ba6c/examples/unchanged_cut/model.py)

```python
from forge import Box

a = Box(60, 40, 10)
b = Box(20, 10, 20).move(x=100)
model = a - b
```

### Unsupported cone

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/451b15cc962634f0216235f89ab084e22877ba6c/examples/unsupported_cone/model.py)

```python
from forge import Cone

model = Cone(d=10, h=20)
```

No qualified evidence is available for this step.
