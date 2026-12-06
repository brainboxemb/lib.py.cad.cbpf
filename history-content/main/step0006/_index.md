---
title: "step0006"
sidebar:
  exclude: true
---

[History overview](../)

Qualification: **unavailable**

Qualified source: `Unavailable`

[Step design and README](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/69c7c5271c35e685269e29aab4548abb81b7ce4e/README.md)

[Design log](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/69c7c5271c35e685269e29aab4548abb81b7ce4e/design-log.md)

## Model source

Current unqualified source.

### Single box

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/69c7c5271c35e685269e29aab4548abb81b7ce4e/examples/model.py)

```python
from forge import Box

model = Box(60, 40, 10)
```

### Composite intersect

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/69c7c5271c35e685269e29aab4548abb81b7ce4e/examples/composite_intersect/model.py)

```python
from forge import Box

a = Box(60, 40, 10)
b = Box(20, 20, 20).move(x=-5)
c = Box(20, 20, 20).move(x=5)
model = a & (b + c)
```

### Containing intersect

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/69c7c5271c35e685269e29aab4548abb81b7ce4e/examples/containing_intersect/model.py)

```python
from forge import Box

a = Box(60, 40, 10)
b = Box(100, 100, 100)
model = a & b
```

### Cut

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/69c7c5271c35e685269e29aab4548abb81b7ce4e/examples/cut/model.py)

```python
from forge import Box

a = Box(60, 40, 10)
b = Box(20, 10, 20)
model = a - b
```

### Intersect

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/69c7c5271c35e685269e29aab4548abb81b7ce4e/examples/intersect/model.py)

```python
from forge import Box

a = Box(60, 40, 10)
b = Box(20, 10, 20)
model = a & b
```

### Join

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/69c7c5271c35e685269e29aab4548abb81b7ce4e/examples/join/model.py)

```python
from forge import Box

lower = Box(10, 10, 5)
upper = Box(20, 20, 8).move(z=6.5)
model = lower | upper
```

### Move

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/69c7c5271c35e685269e29aab4548abb81b7ce4e/examples/move/model.py)

```python
from forge import Box

model = Box(10, 10, 5).move(x=3, y=-2, z=6.5)
```

### Moved cut

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/69c7c5271c35e685269e29aab4548abb81b7ce4e/examples/moved_cut/model.py)

```python
from forge import Box

a = Box(60, 40, 10)
b = Box(20, 10, 20).move(x=15)
model = a - b
```

### Moved join

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/69c7c5271c35e685269e29aab4548abb81b7ce4e/examples/moved_join/model.py)

```python
from forge import Box

a = Box(10, 10, 5)
b = Box(20, 20, 8).move(z=6.5)
c = Box(10, 10, 5).move(z=13)
model = (a + (b + c)).move(x=2)
```

### Nested cut

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/69c7c5271c35e685269e29aab4548abb81b7ce4e/examples/nested_cut/model.py)

```python
from forge import Box

a = Box(60, 40, 10)
b = Box(20, 20, 5).move(z=7.5)
c = Box(10, 10, 30)
model = (a + b) - c
```

### Overlapping join

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/69c7c5271c35e685269e29aab4548abb81b7ce4e/examples/overlapping_join/model.py)

```python
from forge import Box

model = Box(60, 40, 10) + Box(20, 10, 15)
```

### Triple join

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/69c7c5271c35e685269e29aab4548abb81b7ce4e/examples/triple_join/model.py)

```python
from forge import Box

a = Box(30, 30, 5)
b = Box(20, 20, 8).move(z=6.5)
c = Box(10, 10, 5).move(z=13)
model = a + b + c
```

### Unchanged cut

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/69c7c5271c35e685269e29aab4548abb81b7ce4e/examples/unchanged_cut/model.py)

```python
from forge import Box

a = Box(60, 40, 10)
b = Box(20, 10, 20).move(x=100)
model = a - b
```

### Unsupported sphere

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/69c7c5271c35e685269e29aab4548abb81b7ce4e/examples/unsupported_sphere/model.py)

```python
from forge import Sphere

model = Sphere(10)
```

No qualified evidence is available for this step.
