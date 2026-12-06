---
title: "step0004"
sidebar:
  exclude: true
---

[History overview](../)

Qualification: **unavailable**

Qualified source: `Unavailable`

[Step design and README](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/aed1e5aa949ed49aa585da7dcc947f061568234c/README.md)

[Design log](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/aed1e5aa949ed49aa585da7dcc947f061568234c/design-log.md)

## Model source

Current unqualified source.

### Single box

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/aed1e5aa949ed49aa585da7dcc947f061568234c/examples/model.py)

```python
from forge import Box

model = Box(60, 40, 10)
```

### Join

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/aed1e5aa949ed49aa585da7dcc947f061568234c/examples/join/model.py)

```python
from forge import Box

lower = Box(10, 10, 5)
upper = Box(20, 20, 8).move(z=6.5)
model = lower | upper
```

### Overlapping join

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/aed1e5aa949ed49aa585da7dcc947f061568234c/examples/overlapping_join/model.py)

```python
from forge import Box

model = Box(60, 40, 10) + Box(20, 10, 15)
```

### Unsupported sphere

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/aed1e5aa949ed49aa585da7dcc947f061568234c/examples/unsupported_sphere/model.py)

```python
from forge import Sphere

model = Sphere(10)
```

No qualified evidence is available for this step.
