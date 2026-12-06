---
title: "Shape"
---

Common 3D geometry interface. Primitives and the results of solid modeling operations are shapes.

## Creating geometry

See [primitives](../primitives3d/) for constructors.

## Available operations

| Operation | Syntax | Description |
| --- | --- | --- |
| [at](../transformations/#transformations-at) | `shape.at(x=0, y=0, z=0, *, anchor=None)` | Place a shape at absolute XYZ coordinates. |
| [move](../transformations/#transformations-move) | `shape.move(x=0, y=0, z=0)` | Move a shape by relative XYZ offsets. |
| [Cut](../booleans/#booleans-cut) | `a - b` | Subtract the right shape from the left shape. |
| [Intersect](../booleans/#booleans-intersect) | `a &amp; b` | Keep only the geometry shared by both shapes. |
| [Union](../booleans/#booleans-union) | `a + b / a &#124; b` | Combine shapes into a single geometry. |
