---
title: "step0006"
sidebar:
  exclude: true
---

[History overview](../)

Qualification: **passed**

Qualified source: `41687293383880a86a73f117eb751a6d1a4ecd41`

[Step design and README](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/41687293383880a86a73f117eb751a6d1a4ecd41/step0006/README.md)

[Design log](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/41687293383880a86a73f117eb751a6d1a4ecd41/step0006/design-log.md)

## Model results

### Single box

[![Single box — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/single_box/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/single_box/preview.png)

Geometry verification: **passed**. Volume: 24000.0 mm³. Bodies: 1.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/41687293383880a86a73f117eb751a6d1a4ecd41/step0006/examples/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/single_box/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/single_box/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/single_box/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/single_box/execution.json) · [Session log](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/single_box/session.md) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/single_box/session.json) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/stub_single_box/execution.json)

```python
from forge import Box

model = Box(60, 40, 10)
```

### Composite intersect

[![Composite intersect — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/composite_intersect/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/composite_intersect/preview.png)

Geometry verification: **passed**. Volume: 6000.0 mm³. Bodies: 1.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/41687293383880a86a73f117eb751a6d1a4ecd41/step0006/examples/composite_intersect/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/composite_intersect/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/composite_intersect/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/composite_intersect/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/composite_intersect/execution.json) · [Session log](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/composite_intersect/session.md) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/composite_intersect/session.json) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/stub_composite_intersect/execution.json)

```python
from forge import Box

a = Box(60, 40, 10)
b = Box(20, 20, 20).move(x=-5)
c = Box(20, 20, 20).move(x=5)
model = a & (b + c)
```

### Containing intersect

[![Containing intersect — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/containing_intersect/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/containing_intersect/preview.png)

Geometry verification: **passed**. Volume: 24000.0 mm³. Bodies: 1.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/41687293383880a86a73f117eb751a6d1a4ecd41/step0006/examples/containing_intersect/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/containing_intersect/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/containing_intersect/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/containing_intersect/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/containing_intersect/execution.json) · [Session log](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/containing_intersect/session.md) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/containing_intersect/session.json) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/stub_containing_intersect/execution.json)

```python
from forge import Box

a = Box(60, 40, 10)
b = Box(100, 100, 100)
model = a & b
```

### Cut

[![Cut — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/cut/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/cut/preview.png)

Geometry verification: **passed**. Volume: 22000.0 mm³. Bodies: 1.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/41687293383880a86a73f117eb751a6d1a4ecd41/step0006/examples/cut/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/cut/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/cut/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/cut/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/cut/execution.json) · [Session log](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/cut/session.md) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/cut/session.json) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/stub_cut/execution.json)

```python
from forge import Box

a = Box(60, 40, 10)
b = Box(20, 10, 20)
model = a - b
```

### Intersect

[![Intersect — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/intersect/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/intersect/preview.png)

Geometry verification: **passed**. Volume: 2000.0 mm³. Bodies: 1.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/41687293383880a86a73f117eb751a6d1a4ecd41/step0006/examples/intersect/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/intersect/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/intersect/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/intersect/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/intersect/execution.json) · [Session log](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/intersect/session.md) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/intersect/session.json) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/stub_intersect/execution.json)

```python
from forge import Box

a = Box(60, 40, 10)
b = Box(20, 10, 20)
model = a & b
```

### Join

[![Join — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/join/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/join/preview.png)

Geometry verification: **passed**. Volume: 3700.0 mm³. Bodies: 1.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/41687293383880a86a73f117eb751a6d1a4ecd41/step0006/examples/join/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/join/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/join/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/join/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/join/execution.json) · [Session log](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/join/session.md) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/join/session.json) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/stub_join/execution.json)

```python
from forge import Box

lower = Box(10, 10, 5)
upper = Box(20, 20, 8).move(z=6.5)
model = lower | upper
```

### Move

[![Move — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/move/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/move/preview.png)

Geometry verification: **passed**. Volume: 500.0 mm³. Bodies: 1.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/41687293383880a86a73f117eb751a6d1a4ecd41/step0006/examples/move/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/move/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/move/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/move/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/move/execution.json) · [Session log](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/move/session.md) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/move/session.json) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/stub_move/execution.json)

```python
from forge import Box

model = Box(10, 10, 5).move(x=3, y=-2, z=6.5)
```

### Moved cut

[![Moved cut — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/moved_cut/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/moved_cut/preview.png)

Geometry verification: **passed**. Volume: 22000.0 mm³. Bodies: 1.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/41687293383880a86a73f117eb751a6d1a4ecd41/step0006/examples/moved_cut/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/moved_cut/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/moved_cut/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/moved_cut/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/moved_cut/execution.json) · [Session log](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/moved_cut/session.md) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/moved_cut/session.json) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/stub_moved_cut/execution.json)

```python
from forge import Box

a = Box(60, 40, 10)
b = Box(20, 10, 20).move(x=15)
model = a - b
```

### Moved join

[![Moved join — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/moved_join/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/moved_join/preview.png)

Geometry verification: **passed**. Volume: 4200.0 mm³. Bodies: 1.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/41687293383880a86a73f117eb751a6d1a4ecd41/step0006/examples/moved_join/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/moved_join/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/moved_join/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/moved_join/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/moved_join/execution.json) · [Session log](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/moved_join/session.md) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/moved_join/session.json) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/stub_moved_join/execution.json)

```python
from forge import Box

a = Box(10, 10, 5)
b = Box(20, 20, 8).move(z=6.5)
c = Box(10, 10, 5).move(z=13)
model = (a + (b + c)).move(x=2)
```

### Nested cut

[![Nested cut — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/nested_cut/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/nested_cut/preview.png)

Geometry verification: **passed**. Volume: 24500.0 mm³. Bodies: 1.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/41687293383880a86a73f117eb751a6d1a4ecd41/step0006/examples/nested_cut/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/nested_cut/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/nested_cut/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/nested_cut/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/nested_cut/execution.json) · [Session log](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/nested_cut/session.md) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/nested_cut/session.json) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/stub_nested_cut/execution.json)

```python
from forge import Box

a = Box(60, 40, 10)
b = Box(20, 20, 5).move(z=7.5)
c = Box(10, 10, 30)
model = (a + b) - c
```

### Overlapping join

[![Overlapping join — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/overlapping_join/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/overlapping_join/preview.png)

Geometry verification: **passed**. Volume: 25000.0 mm³. Bodies: 1.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/41687293383880a86a73f117eb751a6d1a4ecd41/step0006/examples/overlapping_join/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/overlapping_join/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/overlapping_join/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/overlapping_join/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/overlapping_join/execution.json) · [Session log](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/overlapping_join/session.md) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/overlapping_join/session.json) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/stub_overlapping_join/execution.json)

```python
from forge import Box

model = Box(60, 40, 10) + Box(20, 10, 15)
```

### Triple join

[![Triple join — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/triple_join/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/triple_join/preview.png)

Geometry verification: **passed**. Volume: 8200.0 mm³. Bodies: 1.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/41687293383880a86a73f117eb751a6d1a4ecd41/step0006/examples/triple_join/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/triple_join/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/triple_join/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/triple_join/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/triple_join/execution.json) · [Session log](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/triple_join/session.md) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/triple_join/session.json) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/stub_triple_join/execution.json)

```python
from forge import Box

a = Box(30, 30, 5)
b = Box(20, 20, 8).move(z=6.5)
c = Box(10, 10, 5).move(z=13)
model = a + b + c
```

### Unchanged cut

[![Unchanged cut — native preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/unchanged_cut/preview.png)](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/unchanged_cut/preview.png)

Geometry verification: **passed**. Volume: 24000.0 mm³. Bodies: 1.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/41687293383880a86a73f117eb751a6d1a4ecd41/step0006/examples/unchanged_cut/model.py) · [Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/unchanged_cut/model.sc) · [Verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/unchanged_cut/verification.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/unchanged_cut/ir.json) · [Execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/unchanged_cut/execution.json) · [Session log](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/unchanged_cut/session.md) · [Session JSON](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/unchanged_cut/session.json) · [Simulated execution](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/stub_unchanged_cut/execution.json)

```python
from forge import Box

a = Box(60, 40, 10)
b = Box(20, 10, 20).move(x=100)
model = a - b
```

### Unsupported sphere

No native geometry verification available.

[Model source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/41687293383880a86a73f117eb751a6d1a4ecd41/step0006/examples/unsupported_sphere/model.py) · [Diagnostic](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/unsupported_sphere/diagnostic.json) · [Exit status](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/unsupported_sphere/exit_status.json)

```python
from forge import Sphere

model = Sphere(10)
```

## Qualification checks

| Gate | Status |
| --- | --- |
| static | passed |
| unit | passed |
| integration | passed |
| docs | passed |
| backend | passed |
| lint | passed  |
| format | passed  |
| dev_env | passed  |
| dev_install | passed  |
| versions | passed  |
| types | passed  |
| architecture | passed  |
| unit | passed  |
| clean_env | passed  |
| clean_install | passed  |
| integration | passed  |
| api_examples | passed  |
| runtime_health | passed  |
| backend | passed  |
| api_generate | passed  |
| api_validate | passed  |
## API documentation

- [API Reference](api/)
- [Cheatsheet](cheatsheet/)
- Specification not yet available for this revision.
- [Developer Reference](reference/)
- [Developer Concepts](concepts/)

## Test results

| Suite | Passed | Failed | Errors | Skipped | Seconds |
| --- | ---: | ---: | ---: | ---: | ---: |
| [backend](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/tests/backend.xml) | 13 | 0 | 0 | 0 | 2.817 |
| [docs](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/tests/docs.xml) | 1 | 0 | 0 | 0 | 0.014 |
| [integration](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/tests/integration.xml) | 5 | 0 | 0 | 0 | 0.221 |
| [static](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/tests/static.xml) | 31 | 0 | 0 | 0 | 1.139 |
| [unit](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/tests/unit.xml) | 91 | 0 | 0 | 0 | 0.217 |

### backend cases

| Test | Status | Seconds |
| --- | --- | ---: |
| tests.backend.test_solidcraft.test_real_solidcraft_shape&#91;single_box-model.py-24000-minimum0-maximum0-1&#93; | passed | 0.202 |
| tests.backend.test_solidcraft.test_real_solidcraft_shape&#91;move-move/model.py-500-minimum1-maximum1-1&#93; | passed | 0.215 |
| tests.backend.test_solidcraft.test_real_solidcraft_shape&#91;join-join/model.py-3700-minimum2-maximum2-2&#93; | passed | 0.196 |
| tests.backend.test_solidcraft.test_real_solidcraft_shape&#91;overlapping_join-overlapping_join/model.py-25000-minimum3-maximum3-2&#93; | passed | 0.194 |
| tests.backend.test_solidcraft.test_real_solidcraft_shape&#91;triple_join-triple_join/model.py-8200-minimum4-maximum4-3&#93; | passed | 0.234 |
| tests.backend.test_solidcraft.test_real_solidcraft_shape&#91;moved_join-moved_join/model.py-4200-minimum5-maximum5-3&#93; | passed | 0.244 |
| tests.backend.test_solidcraft.test_real_solidcraft_shape&#91;cut-cut/model.py-22000-minimum6-maximum6-2&#93; | passed | 0.218 |
| tests.backend.test_solidcraft.test_real_solidcraft_shape&#91;intersect-intersect/model.py-2000-minimum7-maximum7-2&#93; | passed | 0.264 |
| tests.backend.test_solidcraft.test_real_solidcraft_shape&#91;moved_cut-moved_cut/model.py-22000-minimum8-maximum8-2&#93; | passed | 0.179 |
| tests.backend.test_solidcraft.test_real_solidcraft_shape&#91;nested_cut-nested_cut/model.py-24500-minimum9-maximum9-3&#93; | passed | 0.198 |
| tests.backend.test_solidcraft.test_real_solidcraft_shape&#91;composite_intersect-composite_intersect/model.py-6000-minimum10-maximum10-4&#93; | passed | 0.245 |
| tests.backend.test_solidcraft.test_real_solidcraft_shape&#91;unchanged_cut-unchanged_cut/model.py-24000-minimum11-maximum11-2&#93; | passed | 0.216 |
| tests.backend.test_solidcraft.test_real_solidcraft_shape&#91;containing_intersect-containing_intersect/model.py-24000-minimum12-maximum12-2&#93; | passed | 0.184 |

### docs cases

| Test | Status | Seconds |
| --- | --- | ---: |
| tests.integration.test_docs.test_public_api_and_qualified_evidence | passed | 0.001 |

### integration cases

| Test | Status | Seconds |
| --- | --- | ---: |
| tests.integration.test_example.test_real_user_script | passed | 0.036 |
| tests.integration.test_example.test_frontend_import_is_independent | passed | 0.043 |
| tests.integration.test_example.test_unsupported_sphere | passed | 0.068 |
| tests.integration.test_example.test_connector_cli_uses_same_backend | passed | 0.043 |
| tests.integration.test_example.test_scripted_connector_evidence | passed | 0.008 |

### static cases

| Test | Status | Seconds |
| --- | --- | ---: |
| step0006.tests.static.test_architecture.test_layer_dependencies | passed | 0.010 |
| step0006.tests.static.test_architecture.test_public_definitions_precede_private_helpers | passed | 0.006 |
| step0006.tests.static.test_architecture.test_engine_has_no_concrete_geometry_dependency | passed | 0.003 |
| tools.tests.test_checks.test_check_failure_strategy&#91;fail-fast&#93; | passed | 0.009 |
| tools.tests.test_checks.test_check_failure_strategy&#91;continue-on-error&#93; | passed | 0.016 |
| tools.tests.test_checks.test_step_failure_strategy&#91;fail-fast&#93; | passed | 0.001 |
| tools.tests.test_checks.test_step_failure_strategy&#91;continue-on-error&#93; | passed | 0.001 |
| tools.tests.test_documentation.test_backend_evidence_before_docs_directory_exists&#91;execution-1-execution-1-passed-observed&#93; | passed | 0.002 |
| tools.tests.test_documentation.test_backend_evidence_before_docs_directory_exists&#91;execution-1-execution-2-passed-not verified&#93; | passed | 0.002 |
| tools.tests.test_documentation.test_backend_evidence_before_docs_directory_exists&#91;execution-1-execution-1-failed-not verified&#93; | passed | 0.002 |
| tools.tests.test_documentation.test_backend_evidence_before_docs_directory_exists&#91;None-None-passed-not verified&#93; | passed | 0.002 |
| tools.tests.test_documentation.test_stub_evidence_is_not_geometry_verification&#91;stub-1-True-simulated&#93; | passed | 0.002 |
| tools.tests.test_documentation.test_stub_evidence_is_not_geometry_verification&#91;other-True-not verified&#93; | passed | 0.002 |
| tools.tests.test_documentation.test_stub_evidence_is_not_geometry_verification&#91;stub-1-False-not verified&#93; | passed | 0.002 |
| tools.tests.test_modeling_api.test_real_contracts_and_bindings | passed | 0.518 |
| tools.tests.test_modeling_api.test_s4_contract_outputs | passed | 0.006 |
| tools.tests.test_modeling_api.test_contract_signature_mismatch | passed | 0.017 |
| tools.tests.test_modeling_api.test_s5_readable_contract | passed | 0.009 |
| tools.tests.test_modeling_api.test_invalid_expected_fixture&#91;expected_file: ../outside.yml-Expected IR outside examples&#93; | passed | 0.001 |
| tools.tests.test_modeling_api.test_invalid_expected_fixture&#91;expected: {type: model, objects: &#91;&#93;}\n    expected_file: examples/expected-ir.yml-Expected exactly one IR fixture&#93; | passed | 0.001 |
| tools.tests.test_modeling_api.test_s7_geometry_reference | passed | 0.062 |
| tools.tests.test_modeling_api.test_s8_geometry_reference | passed | 0.080 |
| tools.tests.test_pages.test_junit_totals | passed | 0.000 |
| tools.tests.test_pages.test_coverage | passed | 0.000 |
| tools.tests.test_pages_publish.test_publish_generated_branch | passed | 0.172 |
| tools.tests.test_pr_output.test_claim_validation | passed | 0.000 |
| tools.tests.test_pr_output.test_exclusive_claim | passed | 0.000 |
| tools.tests.test_pr_output.test_evidence_revision_and_path_validation | passed | 0.002 |
| tools.tests.test_pr_output.test_replacement_isolated_and_claim_guard | passed | 0.142 |
| tools.tests.test_selection.test_selection | passed | 0.004 |
| tools.tests.test_selection.test_explicit_and_missing_focus | passed | 0.003 |

### unit cases

| Test | Status | Seconds |
| --- | --- | ---: |
| tests.unit.test_backend.test_composite_binds_observed_target | passed | 0.001 |
| tests.unit.test_backend.test_invalid_join_result | passed | 0.001 |
| tests.unit.test_backend.test_lifecycle_and_reopen | passed | 0.001 |
| tests.unit.test_backend.test_unsupported_geometry_does_not_send_commands | passed | 0.000 |
| tests.unit.test_backend.test_missing_runtime | passed | 0.002 |
| tests.unit.test_backend.test_real_session_validates_scripted_responses&#91;not JSON-BACKEND_INVALID_RESPONSE&#93; | passed | 0.001 |
| tests.unit.test_backend.test_real_session_validates_scripted_responses&#91;response1-BACKEND_INVALID_RESPONSE&#93; | passed | 0.001 |
| tests.unit.test_backend.test_real_session_validates_scripted_responses&#91;response2-BACKEND_COMMAND_FAILED&#93; | passed | 0.001 |
| tests.unit.test_backend.test_connector_rejects_unexpected_and_unused_messages | passed | 0.001 |
| tests.unit.test_backend.test_original_error_survives_unused_fixture | passed | 0.001 |
| tests.unit.test_backend.test_invalid_fixture | passed | 0.000 |
| tests.unit.test_backend.test_reject_unexpected_boolean_body_changes | passed | 0.001 |
| tests.unit.test_backend.test_composite_tool_consumes_only_observed_tool | passed | 0.002 |
| tests.unit.test_boolean.test_composite_preserves_order | passed | 0.000 |
| tests.unit.test_boolean.test_invalid_operand_and_direct_ir | passed | 0.001 |
| tests.unit.test_boolean.test_ordered_cut_and_intersection | passed | 0.000 |
| tests.unit.test_box.test_box_intent | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;True-0-Box&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;True-0-BoxIR&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;True-1-Box&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;True-1-BoxIR&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;True-2-Box&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;True-2-BoxIR&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;10-0-Box&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;10-0-BoxIR&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;10-1-Box&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;10-1-BoxIR&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;10-2-Box&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;10-2-BoxIR&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;None-0-Box&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;None-0-BoxIR&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;None-1-Box&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;None-1-BoxIR&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;None-2-Box&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;None-2-BoxIR&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;0-0-Box&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;0-0-BoxIR&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;0-1-Box&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;0-1-BoxIR&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;0-2-Box&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;0-2-BoxIR&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;-1-0-Box&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;-1-0-BoxIR&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;-1-1-Box&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;-1-1-BoxIR&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;-1-2-Box&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;-1-2-BoxIR&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;nan-0-Box&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;nan-0-BoxIR&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;nan-1-Box&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;nan-1-BoxIR&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;nan-2-Box&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;nan-2-BoxIR&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;inf-0-Box&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;inf-0-BoxIR&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;inf-1-Box&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;inf-1-BoxIR&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;inf-2-Box&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;inf-2-BoxIR&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;10000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000-0-Box&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;10000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000-0-BoxIR&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;10000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000-1-Box&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;10000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000-1-BoxIR&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;10000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000-2-Box&#93; | passed | 0.000 |
| tests.unit.test_box.test_invalid_dimensions&#91;10000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000-2-BoxIR&#93; | passed | 0.000 |
| tests.unit.test_commands.test_native_box_command | passed | 0.000 |
| tests.unit.test_loader.test_load_user_dimensions | passed | 0.001 |
| tests.unit.test_loader.test_invalid_result&#91;other = 1-MODEL_MISSING&#93; | passed | 0.001 |
| tests.unit.test_loader.test_invalid_result&#91;model = 1-MODEL_INVALID_TYPE&#93; | passed | 0.001 |
| tests.unit.test_loader.test_invalid_result&#91;model = (-MODEL_SYNTAX_ERROR&#93; | passed | 0.001 |
| tests.unit.test_loader.test_invalid_result&#91;from forge import Sphere-API_SYMBOL_UNAVAILABLE&#93; | passed | 0.002 |
| tests.unit.test_loader.test_invalid_result&#91;from forge import Model-API_SYMBOL_UNAVAILABLE&#93; | passed | 0.001 |
| tests.unit.test_loader.test_invalid_result&#91;raise NameError('custom')-MODEL_EXECUTION_ERROR&#93; | passed | 0.001 |
| tests.unit.test_loader.test_invalid_result&#91;import nonexistent_forge_test_dependency-MODEL_EXECUTION_ERROR&#93; | passed | 0.001 |
| tests.unit.test_loader.test_invalid_result&#91;from forge import Box\nmodel = Box(0, 1, 2)-INVALID_DIMENSION&#93; | passed | 0.001 |
| tests.unit.test_loader.test_missing_file | passed | 0.001 |
| tests.unit.test_loader.test_shape_substitution | passed | 0.001 |
| tests.unit.test_translation.test_box_translation&#91;dimensions0-corner0&#93; | passed | 0.000 |
| tests.unit.test_translation.test_box_translation&#91;dimensions1-corner1&#93; | passed | 0.000 |
| tests.unit.test_translation.test_nested_placement | passed | 0.000 |
| tests.unit.test_translation.test_reject_multiple_objects | passed | 0.000 |
| tests.unit.test_translation.test_composite_tool_is_not_flattened | passed | 0.000 |
| tests.unit.test_translation_intent.test_relative_move_is_immutable&#91;offsets0&#93; | passed | 0.000 |
| tests.unit.test_translation_intent.test_relative_move_is_immutable&#91;offsets1&#93; | passed | 0.000 |
| tests.unit.test_translation_intent.test_relative_move_is_immutable&#91;offsets2&#93; | passed | 0.000 |
| tests.unit.test_translation_intent.test_move_preserves_composition_order | passed | 0.000 |
| tests.unit.test_translation_intent.test_invalid_move&#91;inf&#93; | passed | 0.001 |
| tests.unit.test_translation_intent.test_invalid_move&#91;nan&#93; | passed | 0.000 |
| tests.unit.test_translation_intent.test_invalid_move&#91;True&#93; | passed | 0.000 |
| tests.unit.test_translation_intent.test_invalid_move&#91;2&#93; | passed | 0.000 |
| tests.unit.test_translation_intent.test_invalid_move&#91;10000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000&#93; | passed | 0.000 |

Line coverage: **77.6%**

## Raw evidence

- [api-examples/booleans.cut/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/api-examples/booleans.cut/1.json)
- [api-examples/booleans.cut/2.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/api-examples/booleans.cut/2.json)
- [api-examples/booleans.cut/3.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/api-examples/booleans.cut/3.json)
- [api-examples/booleans.cut/4.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/api-examples/booleans.cut/4.json)
- [api-examples/booleans.intersect/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/api-examples/booleans.intersect/1.json)
- [api-examples/booleans.intersect/2.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/api-examples/booleans.intersect/2.json)
- [api-examples/booleans.intersect/3.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/api-examples/booleans.intersect/3.json)
- [api-examples/booleans.union/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/api-examples/booleans.union/1.json)
- [api-examples/booleans.union/2.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/api-examples/booleans.union/2.json)
- [api-examples/booleans.union/3.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/api-examples/booleans.union/3.json)
- [api-examples/primitives.box/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/api-examples/primitives.box/1.json)
- [api-examples/transformations.move/1.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/api-examples/transformations.move/1.json)
- [docs/api.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/docs/api.json)
- [docs/cheatsheet.md ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/docs/cheatsheet.md)
- [docs/concepts.md ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/docs/concepts.md)
- [docs/modeling.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/docs/modeling.json)
- [docs/modeling.md ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/docs/modeling.md)
- [docs/reference.md ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/docs/reference.md)
- [examples/composite_intersect/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/composite_intersect/execution.json)
- [examples/composite_intersect/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/composite_intersect/ir.json)
- [examples/composite_intersect/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/composite_intersect/model.sc)
- [examples/composite_intersect/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/composite_intersect/preview.png)
- [examples/composite_intersect/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/composite_intersect/session.json)
- [examples/composite_intersect/session.md ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/composite_intersect/session.md)
- [examples/composite_intersect/solidcraft.stderr.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/composite_intersect/solidcraft.stderr.log)
- [examples/composite_intersect/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/composite_intersect/verification.json)
- [examples/containing_intersect/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/containing_intersect/execution.json)
- [examples/containing_intersect/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/containing_intersect/ir.json)
- [examples/containing_intersect/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/containing_intersect/model.sc)
- [examples/containing_intersect/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/containing_intersect/preview.png)
- [examples/containing_intersect/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/containing_intersect/session.json)
- [examples/containing_intersect/session.md ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/containing_intersect/session.md)
- [examples/containing_intersect/solidcraft.stderr.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/containing_intersect/solidcraft.stderr.log)
- [examples/containing_intersect/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/containing_intersect/verification.json)
- [examples/cut/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/cut/execution.json)
- [examples/cut/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/cut/ir.json)
- [examples/cut/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/cut/model.sc)
- [examples/cut/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/cut/preview.png)
- [examples/cut/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/cut/session.json)
- [examples/cut/session.md ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/cut/session.md)
- [examples/cut/solidcraft.stderr.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/cut/solidcraft.stderr.log)
- [examples/cut/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/cut/verification.json)
- [examples/intersect/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/intersect/execution.json)
- [examples/intersect/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/intersect/ir.json)
- [examples/intersect/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/intersect/model.sc)
- [examples/intersect/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/intersect/preview.png)
- [examples/intersect/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/intersect/session.json)
- [examples/intersect/session.md ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/intersect/session.md)
- [examples/intersect/solidcraft.stderr.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/intersect/solidcraft.stderr.log)
- [examples/intersect/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/intersect/verification.json)
- [examples/join/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/join/execution.json)
- [examples/join/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/join/ir.json)
- [examples/join/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/join/model.sc)
- [examples/join/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/join/preview.png)
- [examples/join/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/join/session.json)
- [examples/join/session.md ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/join/session.md)
- [examples/join/solidcraft.stderr.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/join/solidcraft.stderr.log)
- [examples/join/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/join/verification.json)
- [examples/move/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/move/execution.json)
- [examples/move/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/move/ir.json)
- [examples/move/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/move/model.sc)
- [examples/move/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/move/preview.png)
- [examples/move/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/move/session.json)
- [examples/move/session.md ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/move/session.md)
- [examples/move/solidcraft.stderr.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/move/solidcraft.stderr.log)
- [examples/move/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/move/verification.json)
- [examples/moved_cut/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/moved_cut/execution.json)
- [examples/moved_cut/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/moved_cut/ir.json)
- [examples/moved_cut/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/moved_cut/model.sc)
- [examples/moved_cut/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/moved_cut/preview.png)
- [examples/moved_cut/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/moved_cut/session.json)
- [examples/moved_cut/session.md ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/moved_cut/session.md)
- [examples/moved_cut/solidcraft.stderr.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/moved_cut/solidcraft.stderr.log)
- [examples/moved_cut/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/moved_cut/verification.json)
- [examples/moved_join/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/moved_join/execution.json)
- [examples/moved_join/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/moved_join/ir.json)
- [examples/moved_join/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/moved_join/model.sc)
- [examples/moved_join/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/moved_join/preview.png)
- [examples/moved_join/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/moved_join/session.json)
- [examples/moved_join/session.md ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/moved_join/session.md)
- [examples/moved_join/solidcraft.stderr.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/moved_join/solidcraft.stderr.log)
- [examples/moved_join/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/moved_join/verification.json)
- [examples/nested_cut/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/nested_cut/execution.json)
- [examples/nested_cut/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/nested_cut/ir.json)
- [examples/nested_cut/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/nested_cut/model.sc)
- [examples/nested_cut/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/nested_cut/preview.png)
- [examples/nested_cut/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/nested_cut/session.json)
- [examples/nested_cut/session.md ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/nested_cut/session.md)
- [examples/nested_cut/solidcraft.stderr.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/nested_cut/solidcraft.stderr.log)
- [examples/nested_cut/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/nested_cut/verification.json)
- [examples/overlapping_join/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/overlapping_join/execution.json)
- [examples/overlapping_join/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/overlapping_join/ir.json)
- [examples/overlapping_join/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/overlapping_join/model.sc)
- [examples/overlapping_join/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/overlapping_join/preview.png)
- [examples/overlapping_join/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/overlapping_join/session.json)
- [examples/overlapping_join/session.md ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/overlapping_join/session.md)
- [examples/overlapping_join/solidcraft.stderr.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/overlapping_join/solidcraft.stderr.log)
- [examples/overlapping_join/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/overlapping_join/verification.json)
- [examples/single_box/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/single_box/execution.json)
- [examples/single_box/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/single_box/ir.json)
- [examples/single_box/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/single_box/model.sc)
- [examples/single_box/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/single_box/preview.png)
- [examples/single_box/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/single_box/session.json)
- [examples/single_box/session.md ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/single_box/session.md)
- [examples/single_box/solidcraft.stderr.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/single_box/solidcraft.stderr.log)
- [examples/single_box/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/single_box/verification.json)
- [examples/stub_composite_intersect/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/stub_composite_intersect/execution.json)
- [examples/stub_containing_intersect/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/stub_containing_intersect/execution.json)
- [examples/stub_cut/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/stub_cut/execution.json)
- [examples/stub_intersect/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/stub_intersect/execution.json)
- [examples/stub_join/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/stub_join/execution.json)
- [examples/stub_move/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/stub_move/execution.json)
- [examples/stub_moved_cut/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/stub_moved_cut/execution.json)
- [examples/stub_moved_join/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/stub_moved_join/execution.json)
- [examples/stub_nested_cut/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/stub_nested_cut/execution.json)
- [examples/stub_overlapping_join/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/stub_overlapping_join/execution.json)
- [examples/stub_single_box/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/stub_single_box/execution.json)
- [examples/stub_triple_join/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/stub_triple_join/execution.json)
- [examples/stub_unchanged_cut/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/stub_unchanged_cut/execution.json)
- [examples/triple_join/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/triple_join/execution.json)
- [examples/triple_join/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/triple_join/ir.json)
- [examples/triple_join/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/triple_join/model.sc)
- [examples/triple_join/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/triple_join/preview.png)
- [examples/triple_join/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/triple_join/session.json)
- [examples/triple_join/session.md ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/triple_join/session.md)
- [examples/triple_join/solidcraft.stderr.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/triple_join/solidcraft.stderr.log)
- [examples/triple_join/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/triple_join/verification.json)
- [examples/unchanged_cut/execution.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/unchanged_cut/execution.json)
- [examples/unchanged_cut/ir.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/unchanged_cut/ir.json)
- [examples/unchanged_cut/model.sc ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/unchanged_cut/model.sc)
- [examples/unchanged_cut/preview.png ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/unchanged_cut/preview.png)
- [examples/unchanged_cut/session.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/unchanged_cut/session.json)
- [examples/unchanged_cut/session.md ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/unchanged_cut/session.md)
- [examples/unchanged_cut/solidcraft.stderr.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/unchanged_cut/solidcraft.stderr.log)
- [examples/unchanged_cut/verification.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/unchanged_cut/verification.json)
- [examples/unsupported_sphere/diagnostic.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/unsupported_sphere/diagnostic.json)
- [examples/unsupported_sphere/exit_status.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/examples/unsupported_sphere/exit_status.json)
- [logs/api_examples.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/logs/api_examples.log)
- [logs/api_generate.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/logs/api_generate.log)
- [logs/api_validate.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/logs/api_validate.log)
- [logs/architecture.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/logs/architecture.log)
- [logs/backend.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/logs/backend.log)
- [logs/clean_env.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/logs/clean_env.log)
- [logs/clean_install.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/logs/clean_install.log)
- [logs/dev_env.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/logs/dev_env.log)
- [logs/dev_install.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/logs/dev_install.log)
- [logs/format.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/logs/format.log)
- [logs/integration.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/logs/integration.log)
- [logs/lint.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/logs/lint.log)
- [logs/runtime_health.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/logs/runtime_health.log)
- [logs/types.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/logs/types.log)
- [logs/unit.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/logs/unit.log)
- [logs/versions.log ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/logs/versions.log)
- [manifest.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/manifest.json)
- [runtime.json ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/runtime.json)
- [tests/backend.xml ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/tests/backend.xml)
- [tests/coverage.xml ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/tests/coverage.xml)
- [tests/docs.xml ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/tests/docs.xml)
- [tests/integration.xml ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/tests/integration.xml)
- [tests/static.xml ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/tests/static.xml)
- [tests/unit.xml ](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/23bc4e46c5f207f779f69a0185b5bc87d1de3f2f/step0006/tests/unit.xml)
