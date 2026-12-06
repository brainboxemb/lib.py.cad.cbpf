---
title: "Shape"
---

Common 3D geometry interface. Primitives and the results of solid modeling operations are shapes.

## Creating geometry

See [primitives](../primitives3d/) for constructors.

## Available operations

| Operation | Syntax | Description |
| --- | --- | --- |
| [move](../transformations/#transformations-move) | `shape.move(x=0, y=0, z=0)` | Translate a shape by relative XYZ offsets without modifying the original. |
| [Union](../booleans/#booleans-union) | `a + b / a &#124; b` | Join two shapes into one Boolean union intent, not a group of independent objects. |
