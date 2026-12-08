---
title: "Shape"
---

Common 3D geometry interface. Primitives and the results of solid modeling operations are shapes.

## Creating geometry

See [primitives](../primitives3d/) for constructors.

## Available operations

| Operation | Syntax | Description |
| --- | --- | --- |
| [chamfer](../features/#features-chamfer) | `shape.chamfer(distance, *, distance2=None, flip=False, edges=Edges.VERTICAL, tangent_chain=False, name=None)` | Bevel selected edges with native equal or unequal setbacks. |
| [fillet](../features/#features-fillet) | `shape.fillet(radius, *, edges=Edges.VERTICAL, tangent_chain=False, name=None)` | Round selected edges with a native exact constant radius. |
| [circular_pattern](../features/#features-shape-circular-pattern) | `shape.circular_pattern(source=None, *, count, angle=360, axis=Axis.Z, alignment='start', reversed=False, feature=None)` | Create a native circular body or feature pattern. |
| [linear_pattern](../features/#features-shape-linear-pattern) | `shape.linear_pattern(source=None, *, count, spacing, direction=Axis.X, alignment='start', reversed=False, feature=None)` | Create a native linear body or feature pattern. |
| [path_pattern](../features/#features-shape-path-pattern) | `shape.path_pattern(source=None, *, path, count, spacing, feature=None)` | Create native copies along an authored contour sketch. |
| [rectangular_pattern](../features/#features-shape-rectangular-pattern) | `shape.rectangular_pattern(source=None, *, count, spacing, plane=Plane.XY, alignment='start', reversed=False, feature=None)` | Create a native rectangular body or feature pattern. |
| [shell](../features/#features-shell) | `shape.shell(thickness, *, open=Faces.TOP)` | Create an inward shell with exact selected open faces. |
| [flange](../sheet-metal/#features-flange) | `shape.flange(*, edges, height, angle=90, height_from=None, position=None, flip=False)` | Add native edge flanges to existing sheet material. |
| [fold](../sheet-metal/#features-fold) | `shape.fold(*, line, angle=90, fixed=None, position='centerline', flip=False)` | Fold existing sheet material along a straight line. |
| [hem](../sheet-metal/#features-hem) | `shape.hem(*, edges, length, gap=None, flip=False)` | Fold native sheet edges back through 180 degrees. |
| [path_flange](../sheet-metal/#features-path-flange) | `shape.path_flange(*, edge, path, radius=None)` | Add a native flange along a completed straight-segment path. |
| [perforate](../sheet-metal/#features-perforate) | `shape.perforate(*, diameter, pitch, margin=None, pattern='staggered')` | Add native sheet manufacturing perforation metadata. |
| [align](../transformations/#transformations-align) | `shape.align(target, child)` | Make two parallel datum planes coincide. |
| [at](../transformations/#transformations-at) | `shape.at(x=0, y=0, z=0, *, anchor=None)` | Place a shape at absolute XYZ coordinates. |
| [attach](../transformations/#transformations-attach) | `shape.attach(target, child)` | Mate two object-owned reference frames. |
| [mirror](../transformations/#transformations-mirror) | `shape.mirror(plane)` | Reflect a shape across a standard or transformed plane. |
| [move](../transformations/#transformations-move) | `shape.move(x=0, y=0, z=0)` | Move a shape by relative XYZ offsets. |
| [on](../transformations/#transformations-on) | `shape.on(target, *, x=0, y=0)` | Place the local bottom on a target datum. |
| [rotate](../transformations/#transformations-rotate) | `shape.rotate(axis, angle) / shape.rotate(*, x=0, y=0, z=0)` | Rotate a body around its authored origin in degrees. |
| [configure](../body/#body-configure) | `shape.configure(*, active, columns, rows, drives=None)` | Attach native editable configurations to a final body. |
| [copy](../body/#body-copy) | `shape.copy(*, name=None)` | Create an independent native copy without rebuilding the source. |
| [face](../body/#body-face) | `shape.face(selector)` | Select an actual planar cardinal or shell-relative surface. |
| [feature_suppress_when](../body/#body-feature-suppress-when) | `shape.feature_suppress_when(source, parameter, *, below)` | Automatically suppress an applied cut below an input threshold. |
| [name](../body/#body-name) | `shape.name` | Read the authored name without consulting a backend. |
| [rename](../body/#body-rename) | `shape.rename(name)` | Change the authored and native body name. |
| [segments](../body/#body-segments) | `shape.segments` | Read authored named segments without a backend. |
| [set](../body/#body-set) | `shape.set(**changes)` | Change existing parameters after native construction. |
| [vertices](../body/#body-vertices) | `shape.vertices` | Read authored named vertices without a backend. |
| [with_appearance](../body/#body-with-appearance) | `shape.with_appearance(color)` | Set an independent final-body display color. |
| [with_material](../body/#body-with-material) | `shape.with_material(name, *, density_g_cm3, color=None)` | Assign a physical material to the final body. |
| [Addition](../booleans/#booleans-add) | `a + b` | Join solid shapes or apply a placed native feature. |
| [Cut](../booleans/#booleans-cut) | `a - b` | Subtract the right solid shape from the left shape. |
| [Intersect](../booleans/#booleans-intersect) | `a &amp; b` | Keep only the geometry shared by both shapes. |
| [Union](../booleans/#booleans-union) | `a &#124; b` | Combine shapes into a single geometry. |
