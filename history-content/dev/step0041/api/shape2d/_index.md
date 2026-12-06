---
title: "Shape2D"
---

Common planar geometry interface. Sketch entities and independent planar values share operations; their ownership semantics can differ.

## Creating geometry

See [primitives](../primitives2d/) for constructors.

## Available operations

| Operation | Syntax | Description |
| --- | --- | --- |
| [extrude](../features/#features-extrude) | `profile.extrude(distance, *, dir=None, name=None)` | Extrude an authored planar source into a solid. |
| [move (2D)](../transformations/#primitives2d-move) | `entity.move(x=0, y=0)` | Move a planar value or an entity inside its owning sketch. |
| [Cut 2D](../booleans/#booleans-cut2d) | `a - b` | Remove the right planar material from the left. |
| [Intersect 2D](../booleans/#booleans-intersect2d) | `a &amp; b` | Retain the planar material shared by both operands. |
| [Union 2D](../booleans/#booleans-union2d) | `a + b / a &#124; b` | Combine both planar material areas. A contained circle does not create a hole. |
