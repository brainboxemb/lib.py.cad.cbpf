---
title: "step0005"
sidebar:
  exclude: true
---

[History overview](../)

Qualification: **unavailable**

Qualified source: `Unavailable`

[Step design and README](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0087a1bf25b8c77b9a39235c3becea3d4647106/README.md)

[Design log](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0087a1bf25b8c77b9a39235c3becea3d4647106/design-log.md)

## Model source

Current unqualified source.

### Single box

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0087a1bf25b8c77b9a39235c3becea3d4647106/examples/model.py)

```python
from forge import Box

model = Box(60, 40, 10)
```

### Join

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0087a1bf25b8c77b9a39235c3becea3d4647106/examples/join/model.py)

```python
from forge import Box

lower = Box(10, 10, 5)
upper = Box(20, 20, 8).move(z=6.5)
model = lower | upper
```

### Move

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0087a1bf25b8c77b9a39235c3becea3d4647106/examples/move/model.py)

```python
from forge import Box

model = Box(10, 10, 5).move(x=3, y=-2, z=6.5)
```

### Moved join

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0087a1bf25b8c77b9a39235c3becea3d4647106/examples/moved_join/model.py)

```python
from forge import Box

a = Box(10, 10, 5)
b = Box(20, 20, 8).move(z=6.5)
c = Box(10, 10, 5).move(z=13)
model = (a + (b + c)).move(x=2)
```

### Overlapping join

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0087a1bf25b8c77b9a39235c3becea3d4647106/examples/overlapping_join/model.py)

```python
from forge import Box

model = Box(60, 40, 10) + Box(20, 10, 15)
```

### Triple join

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0087a1bf25b8c77b9a39235c3becea3d4647106/examples/triple_join/model.py)

```python
from forge import Box

a = Box(30, 30, 5)
b = Box(20, 20, 8).move(z=6.5)
c = Box(10, 10, 5).move(z=13)
model = a + b + c
```

### Unsupported sphere

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0087a1bf25b8c77b9a39235c3becea3d4647106/examples/unsupported_sphere/model.py)

```python
from forge import Sphere

model = Sphere(10)
```

No qualified evidence is available for this step.
