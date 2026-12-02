# Step0034 — Exact profile selection (candidate)

Approved changes 0053/0054: function-root binding and numeric snapshot naming. Candidate based on accepted S30; see design-log.md
for qualification evidence and limitations. Simple model scripts now retain
native editable scalar dependencies in planar geometry, contour radii,
extrusions and solid/planar transformations.

```python
from forge import Circle2D, Rectangle2D, Sketch

width_cm = 6
depth_mm = 40
height_mm = 10
hole_mm = 8
offset_mm = -10

with Sketch("Plate") as sketch:
    Rectangle2D(width_cm, depth_mm)
    Circle2D(d=hole_mm).move(x=offset_mm)

sketch.extrude(height_mm)
```

Declared units are retained in the native parameter table. Numeric
declarations use their authored unit; arithmetic and num() use canonical
millimeters/degrees. CADMath provides min/max/sqrt/abs/round/floor/atan
with typed neutral functions; see the executable parameter_math example.
Native radius edits hold theoretical sharp corners without freezing
symbolic coordinates, preserving observed curve identity.

Symbolic extrusion interval bounds, symbolic anchors and origin-dependent
placement/rotation after an earlier symbolic move, general parametric
planar Boolean containment, standalone face sketches remain deferred. Automatic local component
publication remains deferred; explicit shared/local names are supported. CADMath sqrt/round/floor currently
require unitless inputs; atan returns degrees. No new backend protocol.
Final acceptance requires all current-head qualification gates.

`num()` replaces `pv()` without an alias in this snapshot. Ordinary
arithmetic, half(), midpoint() and cadmath remain symbolic. Use num() only
when a concrete Python number is intended. It does not mutate its input.
A public assignment such as `snapshot_mm = num(width_mm)` can declare a
new independent parameter. Use `_snapshot` or an uppercase constant for
an ordinary Python local instead.

## Function-based models

```python
from forge import Box


def plate(width_mm=60, depth_mm=40, height_mm=10):
    return Box(width_mm, depth_mm, height_mm)


model = plate(width_mm=80)
```

Only an explicit module-level `model = local_function(...)` selects a plain
local function root. The loader binds the original Python signature once,
including defaults and overrides. Public numeric arguments are editable;
ordinary helper calls and local assignments remain Python. Existing symbolic
Parameter inputs retain identity. Bare calls, decorated/imported functions
and class factories retain prior behavior. Variadic roots are rejected.


## Component models

```python
from forge import Box, component


@component
class Plate:
    width_mm = 60
    depth_mm = 40
    height_mm = 10

    def build(self):
        return Box(self.width_mm, self.depth_mm, self.height_mm)


model = Plate(width_mm=80)
```

The existing normal constructor form remains supported. An explicitly
selected local @component root exposes reachable public numeric inputs.
Ordinary component calls keep their numeric defaults fixed; parent symbolic
inputs retain their identity. Publish a distinct child-local value using
an explicit named Parameter, e.g. Parameter("left__depth_mm", 40).
A linked copy shares its source definition and parameters. Distinct names
must be globally unique in the document. Automatic include=/alias/wildcard
publication and body-only class roots remain separate review items.

## Sketch patterns

```python
from forge import Axis, Circle2D, Plane, Sketch

with Sketch(plane=Plane.XZ) as sketch:
    seed = Circle2D(d=20)
    grid = sketch.rectangular_pattern(
        seed, count=(9, 7), spacing=76, alignment="center",
        suppress=[(0, 0), (8, 6)],
    )
```

The sketch defines the plane; no direction2 or plane argument is needed.
Use spacing=(76, 80) for unequal pitch. A one-direction row instead uses
`sketch.linear_pattern(seed, count=5, spacing=40, direction=Axis.X)`.
Counts include the original. Alignment may be shared or a pair.
Linear and rectangular patterns share native lowering.


Use one sketch-owned seed and linear_pattern(), rectangular_pattern(),
circular_pattern() or mirror() in its active Sketch. Counts include the original. The result
can be a source for another operation in the same sketch. Native all-profile
extrusion follows the pattern; chaining binds the initial source curves and
new source instances are not implicitly added to a later copy operation.
Counts and pitch/angle remain editable. Like-dimension division can produce
unitless counts. Generated rectangular circle instances can be suppressed with suppress=[(i,j), ...].
Indices increase along local X/Y at the initial count. Seed
suppression is rejected because native new copies inherit seed construction.
Deleted and recreated instances lose suppression; surviving IDs retain it.
Circular suppression and chaining suppressed grids remain deferred.

## Exact profile selection

With nested closed regions, `sketch.extrude(10, profiles=[(x, y)])`
selects the exact native material region containing a fixed sketch-local
point. It is not a region of interest or a search radius.

For a centered 60 x 40 rectangle and diameter-8 circle:

| profiles | Material |
| --- | --- |
| `[(-20, 0)]` | Plate with a hole |
| `[(0, 0)]` | Only the circular disk |
| `[(-20, 0), (0, 0)]` | Entire rectangle without a hole |

See the three `profile_points_*` executable examples and native previews.

For a single-circle rectangular grid, `grid.select([(0, 0)])` and
`grid.exclude([(0, 0)])` select an initial set of observed native curves.
Use `profiles=None` to retain the original default. These selections are
not dynamic suppression: newly generated curves are not selected, and
deleting selected identities can invalidate native history.

## S35 candidate

Body patterns are terminal multi-body results; feature patterns reference one named cut. Path uses an existing closed unrounded contour sketch; open path authoring and instance suppression remain deferred. See change 0058/0059.
