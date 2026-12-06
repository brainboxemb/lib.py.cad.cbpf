---
title: "Primitives"
---


# Modeling API

Snapshot: **step0005**

Qualified source: `41687293383880a86a73f117eb751a6d1a4ecd41`

Qualification: **passed**

## Primitives

### Box {#primitives-box}

Create a rectangular solid with length along X, width along Y and height along Z. All dimensions are in millimeters.

The origin is at the center in all three axes. Dimensions must be finite and strictly positive.


```python
Box(length, width, height)
```

**Usage**

Create a 60 by 40 mm plate, 10 mm thick.

```python
from forge import Box

model = Box(60, 40, 10)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| length | float | mm | Required | Dimension along X. Finite and positive. |
| width | float | mm | Required | Dimension along Y. Finite and positive. |
| height | float | mm | Required | Dimension along Z. Finite and positive. |

**Returns:** Shape. A new solid shape; no backend is executed during construction.

**Complete examples**

**Simple box**

```python
from forge import Box

model = Box(60, 40, 10)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0005/examples/single_box/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0005/examples/single_box/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0005/examples/single_box/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0005/examples/stub_single_box/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f395b81195ef7b191d8b3ed72b0868869b1b9fa2/step0005/api-examples/primitives.box/1.json)

