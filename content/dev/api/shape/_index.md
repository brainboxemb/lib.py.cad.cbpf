---
title: "Shape"
---

{{< forge-anchor "forge-api-reference-marker" "" >}}

Common 3D geometry interface. Primitives and the results of solid modeling operations are shapes.

## Creating geometry

See [primitives](../primitives3d/) for constructors.

## Available operations

| Operation | Syntax | Description |
| --- | --- | --- |
| [with_material](../materials/#body-with-material) | `shape.with_material(name, *, density_g_cm3, color=None)` | Assign a physical material to a completed body. |
| [chamfer](../features/#features-chamfer) | `shape.chamfer(distance, *, distance2=None, flip=False, edges=Edges.VERTICAL, tangent_chain=False, name=None)` | Bevel selected edges with equal or unequal setbacks. |
| [draft](../features/#features-draft) | `shape.draft(angle_deg, *, faces, neutral_plane, pull=None)` | Tilt selected planar faces around a neutral plane. |
| [fillet](../features/#features-fillet) | `shape.fillet(radius, *, edges=Edges.VERTICAL, tangent_chain=False, name=None)` | Round selected edges with a constant radius. |
| [circular_pattern](../features/#features-shape-circular-pattern) | `shape.circular_pattern(source=None, *, count, angle=360, axis=Axis.Z, alignment='start', reversed=False, feature=None, suppress=None)` | Repeat a body or applied feature around an axis. |
| [linear_pattern](../features/#features-shape-linear-pattern) | `shape.linear_pattern(source=None, *, count=None, spacing=None, extent=None, spacing_list=None, copy_at_end=False, direction=Axis.X, alignment='start', reversed=False, feature=None, suppress=None)` | Repeat a body or applied feature along a straight line. |
| [path_pattern](../features/#features-shape-path-pattern) | `shape.path_pattern(source=None, *, path, count, spacing, feature=None, suppress=None)` | Repeat a body or applied feature along a closed sketch path. |
| [rectangular_pattern](../features/#features-shape-rectangular-pattern) | `shape.rectangular_pattern(source=None, *, count=None, spacing=None, extent=None, spacing_list=None, copy_at_end=False, plane=Plane.XY, alignment='start', reversed=False, feature=None, suppress=None)` | Repeat a body or applied feature in a rectangular grid. |
| [shell](../features/#features-shell) | `shape.shell(thickness, *, open=Faces.TOP)` | Hollow a solid with a constant inward wall thickness. |
| [flange](../sheet-metal/#features-flange) | `shape.flange(*, edges, height, angle=90, height_from=None, position=None, flip=False)` | Add bent flanges along straight edges of a sheet. |
| [fold](../sheet-metal/#features-fold) | `shape.fold(*, line, angle=90, fixed=None, position='centerline', flip=False)` | Bend a sheet along a straight fold line. |
| [hem](../sheet-metal/#features-hem) | `shape.hem(*, edges, length, gap=None, flip=False)` | Fold a straight sheet edge back through 180 degrees. |
| [path_flange](../sheet-metal/#features-path-flange) | `shape.path_flange(*, edge, path, radius=None)` | Add a sheet flange along a connected straight-segment path. |
| [perforate](../sheet-metal/#features-perforate) | `shape.perforate(*, diameter, pitch, margin=None, pattern='staggered')` | Specify a manufacturing perforation pattern on a sheet. |
| [align](../transformations/#transformations-align) | `shape.align(target, child)` | Translate a body until two parallel reference planes coincide. |
| [at](../transformations/#transformations-at) | `shape.at(x=0, y=0, z=0, *, anchor=None)` | Position a body at absolute coordinates. |
| [attach](../transformations/#transformations-attach) | `shape.attach(target, child)` | Position and orient a body using two named references. |
| [mirror](../transformations/#transformations-mirror) | `shape.mirror(plane, *, source=None, feature=None)` | Reflect a body or selected applied features across a plane. |
| [move](../transformations/#transformations-move) | `shape.move(x=0, y=0, z=0)` | Translate a body by relative XYZ distances. |
| [on](../transformations/#transformations-on) | `shape.on(target, *, x=0, y=0)` | Place the bottom of a body on a target reference. |
| [rotate](../transformations/#transformations-rotate) | `shape.rotate(axis, angle) / shape.rotate(*, x=0, y=0, z=0)` | Rotate a body about its local origin. |
| [scale](../transformations/#transformations-scale) | `shape.scale(factor, *, origin=(0, 0, 0))` | Scale material about a fixed or associative point. |
| [split](../transformations/#transformations-split) | `shape.split(plane, *, keep=Keep.BOTH)` | Partition a solid with an owner-local plane. |
| [configure](../body/#body-configure) | `shape.configure(*, active, columns, rows, drives=None)` | Define editable configurations for a completed body. |
| [copy](../body/#body-copy) | `shape.copy(*, name=None)` | Create an independent copy of a body. |
| [face](../body/#body-face) | `shape.face(selector)` | Select a planar face of a body. |
| [feature_suppress_when](../body/#body-feature-suppress-when) | `shape.feature_suppress_when(source, parameter, *, below)` | Suppress an applied cut when an input is below a threshold. |
| [name](../body/#body-name) | `shape.name` | Read the explicitly assigned body name. |
| [rename](../body/#body-rename) | `shape.rename(name)` | Assign a new name to a body. |
| [segments](../body/#body-segments) | `shape.segments` | Read the names and references of original profile segments. |
| [set](../body/#body-set) | `shape.set(**changes)` | Change existing model parameters after geometry is created. |
| [vertices](../body/#body-vertices) | `shape.vertices` | Read the names and references of original profile vertices. |
| [with_appearance](../body/#body-with-appearance) | `shape.with_appearance(color)` | Set the display color of a completed body. |
| [Addition](../booleans/#booleans-add) | `a + b` | Join two solids or apply a placed feature. |
| [Cut](../booleans/#booleans-cut) | `a - b` | Remove the right solid from the left solid. |
| [Intersect](../booleans/#booleans-intersect) | `a &amp; b` | Keep only the overlapping material of two solids. |
| [Union](../booleans/#booleans-union) | `a &#124; b` | Join two solids into one part. |
