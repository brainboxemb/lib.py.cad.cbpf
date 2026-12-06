---
title: "API Reference"
---

## Categories

- [Primitives](primitives/)

# Modeling API

Snapshot: **step0003**

Qualified source: `41687293383880a86a73f117eb751a6d1a4ecd41`

Qualification: **passed**

## Primitives

### Box {#primitives-box}

Create a rectangular solid centered on the origin in X, Y and Z.


```python
Box(length, width, height)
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

model = Box(12, 8, 4)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/edc535a6f3f63359e24a684cbc8534080b53c54d/step0003/examples/single_box/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/edc535a6f3f63359e24a684cbc8534080b53c54d/step0003/examples/single_box/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/edc535a6f3f63359e24a684cbc8534080b53c54d/step0003/examples/single_box/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/edc535a6f3f63359e24a684cbc8534080b53c54d/step0003/examples/stub_single_box/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/edc535a6f3f63359e24a684cbc8534080b53c54d/step0003/api-examples/primitives.box/1.json)

