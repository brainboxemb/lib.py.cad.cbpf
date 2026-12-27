---
title: "Solid body and feature patterns"
sidebar:
  exclude: true
excludeSearch: true
---

Repeat a body or applied feature along a straight line.

Snapshot **step0188** · passed

[API reference](../../../api/) · [Expected behavior](#expected-behavior) · [Verification evidence](#verification-evidence)

## linear pattern

```python
from cbpf import Axis, Box

count_count = 4
pitch_mm = 30

seed = Box(10, 6, 4)
model = seed.linear_pattern(count=count_count, spacing=pitch_mm, direction=Axis.X)
```

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/examples/shape_pattern_linear/model.sc) · [Geometry verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/examples/shape_pattern_linear/verification.json) · [Saved-edit trace](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/examples/shape_pattern_linear/reopen-session.json) · [Native session trace](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/examples/shape_pattern_linear/session.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/examples/shape_pattern_linear/ir.json) · [Execution evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/examples/shape_pattern_linear/execution.json)

![Native model preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/examples/shape_pattern_linear/preview.png)

## Expected behavior

| Behavior | What Forge must do |
| --- | --- |
| {{< forge-anchor "spec-solpat-body" "Body" >}} | Omitting the feature source copies the entire body as distinct bodies forming a material set, including the original in the count. The set is not a single-body operand even when it has only one current member. |
| {{< forge-anchor "spec-solpat-placement" "Placement" >}} | Preserve the original and arrange linear, rectangular and circular copies with authored direction or plane, alignment and reversal. Linear and rectangular count-spacing pitches are finite, signed and nonzero; negative pitch reverses physical travel independently of authored reversal. Circular copies use the authored axis through the owner origin. |
| {{< forge-anchor "spec-solpat-path" "Path" >}} | A path pattern uses a completed principal-plane sketch with one unrounded closed Polygon2D or Path2D contour in authored order. Copies keep identical orientation. |
| {{< forge-anchor "spec-solpat-source" "Source" >}} | Select one or more distinct previously applied material cuts, joins or exact fillet or chamfer results on the current receiver. Use the authored operand, exact applied result or completed named Feature handle; all resolve the same exact receiver operations. Reject unrelated equal objects, unapplied or multiply applied sources, and sources across independent body boundaries. Shell, sheet forming, intersection, transforms and independent body repetition results are not eligible seeds. Selection does not imply backend support. |
| {{< forge-anchor "spec-solpat-composed" "Composed" >}} | A selected unnamed union of relatively moved Cylinder and Cone cutters supports standalone rectangular feature patterns as an ordered set of applied cuts. In explicit groups, retain its entire span when repeating the cut and associated operations. |
| {{< forge-anchor "spec-solpat-edit" "Edit" >}} | Supported native patterns retain authored parameter expressions and update the body or applied feature geometry after saved count, pitch and source dimension edits. |
| {{< forge-anchor "spec-solpat-additive" "Additive" >}} | Repeat a supported previously joined additive tool as a feature on the same receiver, without requiring a named feature context or native identity from the author. Backend capability limits are explicit. |
| {{< forge-anchor "spec-solpat-count-one" "Count one" >}} | Linear and rectangular pattern quantities include the original. One original with zero added copies retains editable native pattern intent; zero original-inclusive quantity remains invalid.  |
| {{< forge-anchor "spec-solpat-modifier" "Modifier" >}} | Repeat the exact immediate fillet or chamfer result on one receiver in a supported pattern of corresponding existing edges, without repeating the earlier operations that created them. |
| {{< forge-anchor "spec-solpat-group" "Group" >}} | Select a sequence of distinct previously applied operations on the exact receiver. Repeat only those operations in their original timeline order regardless of selection order. Preserve existing single-source behavior and reject duplicate, ambiguous, unrelated and empty source sequences. |
| {{< forge-anchor "spec-solpat-omission" "Omission" >}} | Omit complete non-original instances of a solid feature pattern. Use distinct in-range zero-based initial positions. Use grid pairs for rectangular patterns, ascending authored-axis distance for linear patterns, ascending signed unwrapped angle for circular patterns and increasing travel distance for path patterns. Preserve the original and retain omitted logical steps after saved count changes and restoration. Body and sheet omission are excluded. |
| {{< forge-anchor "spec-solpat-rim" "Rim" >}} | Select the top rim of an unsuppressed named through hole with Edges.from_operation and Faces.TOP on the same receiver. Exclude unrelated holes and the outer boundary; reject missing, ambiguous or suppressed source names. A feature pattern may intervene if the original rim survives; an independent body pattern remains a boundary. |
| {{< forge-anchor "spec-solpat-recursive" "Recursive" >}} | An applied feature pattern or feature mirror result may be selected as one exact operation on the same receiver. It denotes only its generated members, not its original sources. Include original operations explicitly when required; preserve original-inclusive quantities, omitted members, owner continuity and symbolic dependencies. An initially empty generated set remains an editable repeat, without implicitly repeating the seed. |
| {{< forge-anchor "spec-solpat-span" "Span" >}} | An explicitly selected logical operation may contribute multiple ordered applied features to one group. Preserve every selected member in timeline order on the exact receiver. Reject unsupported native feature spans, independent bodies, and missing or overlapping spans. A complete selected receiver-bound join followed by cuts and optional modifiers supports rectangular pattern and feature mirror; the original geometry producer does not determine group eligibility. |
| {{< forge-anchor "spec-cut-rim" "Rim" >}} | An unsuppressed named direct sketch-extrusion cut on the same receiver can be referenced by Edges.from_operation and Faces.TOP. Select its exact generated upper boundary and exclude unrelated and lower edges. Reject missing, duplicate, suppressed, stale and independent history. |
| {{< forge-anchor "spec-draft-repeat-join" "Repeat join" >}} | Repeat the immediate consuming join of one supported direct drafted tool as a linear feature row on the exact receiver, retaining editable original-inclusive count and pitch. First scope is start alignment, unreversed and without omission. |
| {{< forge-anchor "spec-solpat-complete-set" "Complete set" >}} | A supported ordinary repeat of an earlier body-pattern result consumes that complete material set, including its original and generated bodies. Retain every current source member and add its requested copies, with original-inclusive quantities and editable source membership. Keep the authored ordinary material source distinct from selected applied features. Reject unsupported set operations, incomplete or stale results and independent uses of consumed operands rather than substituting a body. |
| {{< forge-anchor "spec-solpat-linear-extent" "Linear extent" >}} | A linear body or applied-feature pattern accepts one positive total extent instead of spacing. Count remains original-inclusive and editable, including one. Retain both authored scalar expressions, exact source, fixed original position, alignment and reversal. The extent is the first-to-last station distance when there is more than one instance. Reject conflicting or missing distance inputs; applied feature omission uses initial physical positions. |
| {{< forge-anchor "spec-solpat-linear-distances" "Linear distances" >}} | A linear body or applied-feature row accepts count with a cyclic positive spacing list, or spacing and extent without count, optionally adding the exact end station. Preserve expressions and original placement; count includes the original and all end copies, at most 500 initially. Center uses half the extent on each side; reject pitch exceeding reach, invalid or unused gaps and conflicting inputs. Existing feature omission uses initial physical positions and retains the logical slots. |
| {{< forge-anchor "spec-solpat-rectangular-distances" "Rectangular distances" >}} | A rectangular pattern accepts any of the four linear distance choices independently for each direction. Keep original-inclusive quantities, a total initial limit of 500, expressions, alignment and reversal. Refuse conflicting or missing direction inputs before mutation. Applied omission retains the logical pair across count and distance edits. |

{{< forge-details "API definition — signatures, parameters and examples" >}}

[Standalone API Reference](../../../api/)

## API definition

Snapshot: **step0188**

Qualified source: `e0e844959be2e56ce48051c6abbd6fec15f11880`

Qualification: **passed**

### Features

#### linear_pattern {#features-shape-linear-pattern}

**Body or feature.** Omit source to repeat the whole body as separate bodies. To repeat a cut, supply the original placed Hole or cutter that was applied to the body. A named Feature context is not required. The optional feature argument selects a completed named operation instead; do not combine it with source.

**Distance choices.** Count includes the original and must evaluate to an integer from 1 to 500. A count of one keeps the editable original. Choose one of these forms:

- count and spacing: a signed nonzero center-to-center pitch. - count and extent: a positive total first-to-last distance. - count and spacing_list: a cyclic list of positive gaps, starting again from the original on each side. - spacing and extent: a positive pitch and positive total span, with the count derived from them. Set copy_at_end=True to add the exact end position when the span is not divisible by the pitch.

Distances are in millimeters and may be parameter expressions. Negative spacing is supported only with ordinary count and spacing. In centered alignment, derived spacing uses half the total span on each side. The pitch must fit within the available span; the resulting count includes any end copies.

**Alignment.** Use start, center or end to place the original within the pattern without moving it. Reversal changes the direction of the copies and the side containing the extra copy for an even centered count.

**Applied modifiers and groups.** Repeat an immediate fillet or chamfer on corresponding existing edges, or supply a sequence of distinct applied sources to repeat selected operations together in their original order. Each selected operation must retain its complete supported feature span on the same body. An explicitly grouped unnamed union of placed cylinder or cone cutters retains every cut command.

**Omitting instances.** Use suppress to omit zero-based initial positions in ascending order along the authored direction. Alignment, reversal and the initial spacing sign determine the original's index. For a centered five-instance row, suppress=&#91;0, 4&#93; leaves the middle three positions. The original cannot be omitted. Excluded steps remain excluded when restored after a saved count reduction. Distance edits can move the omitted logical position; a newly created endpoint is not automatically omitted. Duplicate and out-of-range indices are invalid.

**Recursive composition.** A preceding applied feature pattern or feature mirror can itself be selected as one source. Only its generated members are repeated. Include the original cut and modifier explicitly to repeat them as well. Independent body repetitions remain excluded.

**Applied joins.** Immediately after joining a tool, supply that tool as source. SolidCraft has been verified with direct box and cylinder joins, finite straight or rounded closed Path2D sketch extrusions, and centered rows of direct two-section Loft joins and cuts. Center alignment keeps the original fixed; the extra instance in an even row is on the positive side unless reversed. For a separately realized tool, including a supported drafted tool or moved extrusion, repeat the consuming join on the receiver, not the independent tool. Separate-tool joins support a start-aligned, unreversed row without omissions.

**Limitations.** Arbitrary histories, copied bodies, unsupported composite tool types and body or sheet omission are not supported. Earlier additive joins across an uninterrupted material-application history are admitted by exact native feature identity; intervening body transforms remain excluded. Boss patterns and unmeasured combinations are not qualified. Other source and option combinations require verification.


```python
shape.linear_pattern(source=None, *, count=None, spacing=None, extent=None, spacing_list=None, copy_at_end=False, direction=Axis.X, alignment='start', reversed=False, feature=None, suppress=None)
```

**Usage**

Repeat a hole along a row, leaving two empty positions.

```python
from cbpf import Box, Hole

plate = Box(100, 80, 10)
hole = Hole(d=8).on(plate.top)
plate = plate + hole
model = plate.linear_pattern(
    hole, count=5, spacing=18, alignment="center", suppress=[0, 4]
)
```

Repeat a previously applied cutter directly.

```python
from cbpf import Box, Cylinder

plate = Box(200, 80, 10)
cutter = Cylinder(d=8, h=20).move(x=-60)
plate = plate - cutter
plate = plate.linear_pattern(cutter, count=4, spacing=30)
```

Repeat a drafted additive tool on the same stock.

```python
from cbpf import Axis, Box, Faces, Plane

stock = Box(44, 60, 12).move(z=6)
key = Box(20, 8, 6).move(x=12, y=-15, z=14)
key = key.draft(
    3, faces=(Faces.FRONT, Faces.BACK),
    neutral_plane=Plane.YZ.move(x=2), pull=Axis.X,
)
stock = stock + key
model = stock.linear_pattern(key, count=3, spacing=15, direction=Axis.Y)
```

Pattern a body.

```python
from cbpf import Axis, Box

count_count = 4
pitch_mm = 30

seed = Box(10, 6, 4)
seed = seed.linear_pattern(count=count_count, spacing=pitch_mm, direction=Axis.X)
```

Distribute four bodies over a fixed span of 90 mm.

```python
from cbpf import Box

model = Box(10, 6, 4).linear_pattern(count=4, extent=90)
```

Repeat five bodies with a cyclic list of gaps.

```python
from cbpf import Box

model = Box(4, 3, 2).linear_pattern(count=5, spacing_list=[10, 20, 30])
```

Fit copies in 80 mm, including a final copy at 80 mm.

```python
from cbpf import Box

model = Box(4, 3, 2).linear_pattern(
    spacing=30, extent=80, copy_at_end=True
)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| source | Shape3D &#124; PlacedHole &#124; PlacedPlasticFeature &#124; Sequence&#91;Shape3D &#124; PlacedHole &#124; PlacedPlasticFeature&#93; &#124; None | — | None | Previously applied tool, exact operation result or sequence of distinct sources; omit to repeat the whole body.  |
| count | Scalar &#124; None | — | None | Number including the original; omit only with spacing and extent.  |
| spacing | Scalar &#124; None | — | None | Signed nonzero pitch with count; positive pitch with extent, in mm.  |
| extent | Scalar &#124; None | — | None | Positive total first-to-last distance in mm.  |
| spacing_list | list&#91;Scalar&#93; &#124; None | — | None | Positive cyclic gaps in mm with count.  |
| copy_at_end | bool | — | False | Add the exact end position with spacing and extent.  |
| direction | [Axis](../../../api/geometry/#geometry-axis) &#124; [Vector](../../../api/geometry/#geometry-vector) | — | Axis.X | Direction in the owning component.  |
| alignment | str | — | start | Start (default), center or end position of the original.  |
| reversed | bool | — | False | Reverse direction.  |
| feature | Feature &#124; None | — | None | Optional completed named Feature reference; mutually exclusive with source.  |
| suppress | list&#91;int&#93; &#124; None | — | None | Initial zero-based feature positions to omit.  |

**Returns:** Shape3D. Pattern result.

**Complete examples**

**linear pattern**

```python
from cbpf import Axis, Box

count_count = 4
pitch_mm = 30

seed = Box(10, 6, 4)
model = seed.linear_pattern(count=count_count, spacing=pitch_mm, direction=Axis.X)
```

**Named cut pattern**

```python
from cbpf import Axis, Box, Cylinder, feature

count_count = 4
pitch_mm = 30

plate = Box(200, 80, 10)
cutter = Cylinder(d=8, h=20).move(x=-60)
with feature("hole") as hole:
    plate = plate - cutter

model = plate.linear_pattern(
    feature=hole, count=count_count, spacing=pitch_mm, direction=Axis.X
)
```

**Linear pattern with fixed extent**

```python
from cbpf import Axis, Box

count_count = 4
extent_mm = 90

seed = Box(10, 6, 4)
model = seed.linear_pattern(count=count_count, extent=extent_mm, direction=Axis.X)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/examples/shape_pattern_linear/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/examples/shape_pattern_linear/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/examples/shape_pattern_linear/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/api-examples/features.shape-linear-pattern/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/api-examples/features.shape-linear-pattern/2.json)
- [Example 3 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/api-examples/features.shape-linear-pattern/3.json)

#### rectangular_pattern {#features-shape-rectangular-pattern}

**Body or feature.** Omit source to repeat the whole body as separate bodies. To repeat a cut, supply the original placed Hole or cutter that was applied to the body. A named Feature context is not required. The optional feature argument selects a completed named operation instead; do not combine it with source. An eligible applied additive tool may also be selected.

**Ordinary Boolean tool.** Repeat an unnamed, unannotated and unshared cylinder without a source argument, then use the pattern as the right operand of a join or cut. Literal placement and parameter-dependent relative moves are supported with start alignment, no reversal and no omissions. Symbolic placement requires the default XY directions. A positive one-sided extrusion of a literal rectangle or concentric annulus on the exact receiver face may likewise be joined using the default XY grid; attached cutting patterns and other profile types are excluded. Other ordinary body sets are not Boolean operands. See circular_pattern for the supported complete-set repeat.

**Grid.** The two directions follow the named axes of plane. A count of one introduces no additional copies along that axis.

**Distance choices.** Each direction independently accepts count and signed nonzero spacing, count and positive extent, count and a cyclic list of positive gaps, or positive spacing and extent without count. Use None in a pair for an input that does not apply to that axis. A scalar spacing broadcasts to both axes. With spacing and extent, copy_at_end adds the exact endpoint if the pitch does not divide the span. Centered directions use half the span on each side for spacing and extent, and restart cyclic gaps at the original on both sides. Negative spacing reverses travel independently of reversal in the count and spacing form. All distances are in millimeters and may be expressions. Each count includes the original and the initial product must not exceed 500.

**Alignment.** Use start, center or end to place the original within the pattern without moving it. Reversal changes the direction of the copies and the side containing the extra copy for an even centered count. Alignment and reversal can be set independently for the two axes.

**Supported additive features.** The immediate direct join of a cylinder or a sketch extrusion attached to an actual face can be repeated without creating temporary tool bodies. The planner also accepts immediate receiver-bound box and detached finite sketch extrusion joins; the measured grid cases are cylinder and face-attached sketch extrusion. A complete explicitly selected receiver-bound join followed by cuts and optional modifiers can also be repeated; measured dependent groups use cylinder, box and detached extrusion joins. An immediate join grouped with an earlier selected cut uses the same command-span contract. Unrelated intervening operations remain excluded. Separate-tool consuming joins are limited to the supported linear row.

An immediate join of an exclusive unnamed and unannotated cylinder placed by parameter-dependent relative moves may be repeated by selecting that exact applied tool. This case requires a singular source, default XY grid, start alignment, no reversal and no omissions. Count one remains editable. Grouped or named selection of the moved tool is outside this applied-feature extension.

**Supported cutting features.** In addition to holes and direct cuts, an unnamed union of relatively moved Cylinder and Cone cutters can be applied as ordered cuts and repeated together, retaining parameter-dependent placement, dimensions, counts and pitches. Other compound tools have not been verified. A direct cut of multiple profiles in one sketch can be repeated on the original flat sheet before folding; use separate closed regions in that sketch for disjoint openings.

**Applied modifiers and groups.** An immediate fillet or chamfer result can be repeated on corresponding existing edges. Supply a sequence of distinct applied sources to repeat selected operations together in their original timeline order. Each selected operation must retain its complete supported feature span on the same body. An explicitly grouped unnamed union of placed cylinder or cone cutters retains every cut command. The additive restrictions above also apply to groups.

**Omitting instances.** Use suppress with a list of zero-based (i, j) indices in the initial grid, increasing along the authored axes regardless of pitch sign or reversal. The original seed cannot be omitted. Exclusions retain their logical offsets from the original across saved count edits; an inactive excluded slot remains omitted when restored. The indices are not a dynamic complement of a changing grid.

**Recursive composition.** A preceding applied feature pattern or feature mirror can itself be selected as one source. Only its generated members are repeated. Include the original cut and modifier explicitly to repeat them as well. Independent body repetitions remain excluded.

**Limitations.** Instance omission requires a feature pattern on an ordinary solid. Body and sheet omissions, arbitrary histories, copied bodies and unsupported composite tool types are not qualified. Boss patterns are not supported; no substitute geometry is created.


```python
shape.rectangular_pattern(source=None, *, count=None, spacing=None, extent=None, spacing_list=None, copy_at_end=False, plane=Plane.XY, alignment='start', reversed=False, feature=None, suppress=None)
```

**Usage**

Repeat an applied hole directly without a feature context.

```python
from cbpf import Box, Hole

plate = Box(100, 60, 10)
hole = Hole(d=8, through_all=True).on(plate.top, x=-35, y=-15)
plate = plate + hole
plate = plate.rectangular_pattern(hole, count=(2, 2), spacing=(70, 30))
```

Repeat a hole and its entry bevel together, omitting one grid position.

```python
from cbpf import Box, Edges, Faces, Hole, feature

plate = Box(100, 80, 10)
hole = Hole(d=8).on(plate.top)
with feature("Bore"):
    plate = plate + hole
beveled = plate.chamfer(
    0.5, edges=Edges.from_operation("Bore", faces=(Faces.TOP,))
)
model = beveled.rectangular_pattern(
    [hole, beveled], count=(3, 3), spacing=20,
    alignment="center", suppress=[(0, 0)],
)
```

Repeat a reusable composed tapered blind cutter.

```python
from cbpf import Anchor, Axis, Box, Cone, Cylinder, Plane

plate = Box(100, 10, 40)
hole = Cylinder(d=3, h=1.5, axis=Axis.Y, anchor=Anchor.FRONT) + Cone(
    d=3, top_d=2, h=0.5, axis=Axis.Y, anchor=Anchor.FRONT
).move(y=1.5)
bore = hole.move(x=-30, y=-5, z=-10)
plate = plate - bore
plate = plate.rectangular_pattern(
    bore, count=(3, 2), spacing=20, plane=Plane.XZ
)
```

Repeat a joined annular sketch extrusion.

```python
from cbpf import Anchor, Box, Circle2D, Faces, Sketch

plate = Box(100, 60, 2, anchor=Anchor.BOTTOM)
with Sketch("Post", plane=plate.face(Faces.TOP)) as sketch:
    Circle2D(d=6).move(x=-20, y=-10)
    Circle2D(d=2.5).move(x=-20, y=-10)
post = sketch.extrude(4)
plate = plate + post
plate = plate.rectangular_pattern(post, count=(2, 2), spacing=(40, 20))
```

Pattern a body.

```python
from cbpf import Box, Plane

count_count = 4
pitch_mm = 30

seed = Box(10, 6, 4)
seed = seed.rectangular_pattern(
    count=(count_count, 2), spacing=(pitch_mm, 20), plane=Plane.XY
)
```

Use different distance choices in two directions.

```python
from cbpf import Box

model = Box(4, 3, 2).rectangular_pattern(
    count=(5, None), spacing=(None, 30),
    spacing_list=([10, 20, 30], None),
    extent=(None, 80), copy_at_end=(False, True),
)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| source | Shape3D &#124; PlacedHole &#124; PlacedPlasticFeature &#124; Sequence&#91;Shape3D &#124; PlacedHole &#124; PlacedPlasticFeature&#93; &#124; None | — | None | Previously applied tool, exact operation result or sequence of distinct sources; omit to repeat the whole body.  |
| count | tuple&#91;Scalar &#124; None, Scalar &#124; None&#93; &#124; None | — | None | Original-inclusive counts; None for a derived-count direction.  |
| spacing | Scalar &#124; tuple&#91;Scalar &#124; None, Scalar &#124; None&#93; &#124; None | — | None | Shared pitch or independent pitches in mm.  |
| extent | tuple&#91;Scalar &#124; None, Scalar &#124; None&#93; &#124; None | — | None | Independent total spans in mm.  |
| spacing_list | tuple&#91;list&#91;Scalar&#93; &#124; None, list&#91;Scalar&#93; &#124; None&#93; &#124; None | — | None | Independent cyclic gap lists in mm.  |
| copy_at_end | bool &#124; tuple&#91;bool, bool&#93; | — | False | Add exact endpoints to spacing and extent directions.  |
| plane | [Plane](../../../api/geometry/#geometry-plane) | — | Plane.XY | Grid plane in the owning component.  |
| alignment | str &#124; tuple&#91;str, str&#93; | — | start | Start (default), center or end position of the original.  |
| reversed | bool &#124; tuple&#91;bool, bool&#93; | — | False | Reverse direction.  |
| feature | Feature &#124; None | — | None | Optional completed named Feature reference; mutually exclusive with source.  |
| suppress | list&#91;tuple&#91;int, int&#93;&#93; &#124; None | — | None | Initial physical grid positions to omit.  |

**Returns:** Shape3D. Pattern result.

**Complete examples**

**rectangular pattern**

```python
from cbpf import Box, Plane

count_count = 4
pitch_mm = 30

seed = Box(10, 6, 4)
model = seed.rectangular_pattern(
    count=(count_count, 2), spacing=(pitch_mm, 20), plane=Plane.XY
)
```

**Direct consumer Plate**

```python
from cbpf import Anchor, Box, Edges, Hole, half

length_mm = 100
width_mm = 60
thickness_mm = 10
fillet_mm = 2

hole_diameter_mm = 8
hole_spacing_x_mm = 70
hole_spacing_y_mm = 30

body = Box(length_mm, width_mm, thickness_mm, anchor=Anchor.BOTTOM)
body = body.fillet(fillet_mm, edges=Edges.VERTICAL)

hole = Hole(d=hole_diameter_mm, through_all=True).on(
    body.top,
    x=-half(hole_spacing_x_mm),
    y=-half(hole_spacing_y_mm),
)
body = body + hole
body = body.rectangular_pattern(
    hole,
    count=(2, 2),
    spacing=(hole_spacing_x_mm, hole_spacing_y_mm),
)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/examples/consumer_plate/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/examples/consumer_plate/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/examples/consumer_plate/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/api-examples/features.shape-rectangular-pattern/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/api-examples/features.shape-rectangular-pattern/2.json)

#### circular_pattern {#features-shape-circular-pattern}

**Body or feature.** Omit source to repeat the whole body as separate bodies. To repeat a cut, supply the original placed Hole or cutter that was applied to the body. A named Feature context is not required. The optional feature argument selects a completed named operation instead; do not combine it with source.

**Count and angle.** Count includes the original and must evaluate to an integer from 2 to 500. Angle is a nonzero signed angular extent with magnitude at most 360 degrees. The axis passes through the origin of the owning component.

**Alignment.** Use start, center or end to place the original within the pattern without moving it. Reversal changes the direction of the copies and the side containing the extra copy for an even centered count.

**Applied modifiers and groups.** Repeat an immediate fillet or chamfer on corresponding existing edges. Supply a sequence of distinct applied sources to repeat selected operations together in their original timeline order. Each selected operation must retain its complete supported feature span on the same body. An explicitly grouped unnamed union of placed cylinder or cone cutters retains every cut command.

**Omitting instances.** Use suppress to omit zero-based initial positions in ascending signed angular order, without wrapping angles at 360 degrees. A negative angle or reversal changes the order. The angular pitch is angle/count for a full circle and angle/(count-1) for a partial circle. The original cannot be omitted. Excluded steps remain excluded when restored after a saved count reduction. Pitch or angle edits can move the corresponding position. Duplicate and out-of-range indices are invalid.

**Complete body sets.** An ordinary rectangular pattern result can be repeated as a whole by omitting source. The supported SolidCraft combination is a root-level rectangular set followed by a circular repeat about Axis.Z with start alignment and no reversal or omission. The outer count and signed angle may be literal or parameter-driven. The two pattern results must be unnamed and unannotated, and the producer and seed cannot also be used independently. All original and generated grid bodies participate, even when the initial grid count is one. The source grid counts, pitches, seed dimensions, outer count and angle remain editable after saving. Other set operations are not supported.

**Recursive composition.** A preceding applied feature pattern or feature mirror can itself be selected as one source. Only its generated members are repeated. Include the original cut and modifier explicitly to repeat them as well. Independent body repetitions remain excluded as applied-feature sources.

**Applied joins.** Select the tool immediately after joining it to the receiver. A direct cylinder join has been verified in this mode, including saved count and angle edits. Other direct join geometries are not yet measured in this mode. Separate-tool consuming joins remain limited to the supported linear row.

**Limitations.** Arbitrary histories, copied bodies, unsupported composite tool types, body or sheet omission, earlier or grouped additive joins and Boss patterns are not qualified.


```python
shape.circular_pattern(source=None, *, count, angle=360, axis=Axis.Z, alignment='start', reversed=False, feature=None, suppress=None)
```

**Usage**

Repeat a hole around an axis, leaving one empty position.

```python
from cbpf import Box, Hole

plate = Box(100, 100, 10)
hole = Hole(d=8).on(plate.top, x=25)
plate = plate + hole
model = plate.circular_pattern(hole, count=4, suppress=[2])
```

Pattern a body.

```python
from cbpf import Axis, Box

count_count = 4
angle_deg = 360

seed = Box(10, 6, 4).move(x=30)
seed = seed.circular_pattern(count=count_count, angle=angle_deg, axis=Axis.Z)
```

Repeat a rectangular body set as a whole.

```python
from cbpf import Box

seed = Box(6, 6, 6).move(x=20, y=5)
grid = seed.rectangular_pattern(count=(2, 2), spacing=(10, 10))
model = grid.circular_pattern(count=2, angle=360)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| source | Shape3D &#124; PlacedHole &#124; PlacedPlasticFeature &#124; Sequence&#91;Shape3D &#124; PlacedHole &#124; PlacedPlasticFeature&#93; &#124; None | — | None | Previously applied tool, exact operation result or sequence of distinct sources; omit to repeat the whole body or a supported complete body set.  |
| count | Scalar | — | Required | Number of instances including the original.  |
| angle | Scalar | — | 360 | Angular extent in degrees.  |
| axis | [Axis](../../../api/geometry/#geometry-axis) &#124; [Vector](../../../api/geometry/#geometry-vector) | — | Axis.Z | Axis through owner origin.  |
| alignment | str | — | start | Start (default), center or end position of the original.  |
| reversed | bool | — | False | Reverse direction.  |
| feature | Feature &#124; None | — | None | Optional completed named Feature reference; mutually exclusive with source.  |
| suppress | list&#91;int&#93; &#124; None | — | None | Initial zero-based feature positions to omit.  |

**Returns:** Shape3D. Pattern result.

**Complete examples**

**circular pattern**

```python
from cbpf import Axis, Box

count_count = 4
angle_deg = 360

seed = Box(10, 6, 4).move(x=30)
model = seed.circular_pattern(count=count_count, angle=angle_deg, axis=Axis.Z)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/examples/shape_pattern_circular/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/examples/shape_pattern_circular/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/examples/shape_pattern_circular/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/api-examples/features.shape-circular-pattern/1.json)

#### path_pattern {#features-shape-path-pattern}

**Body or feature.** Omit source to repeat the whole body as separate bodies. To repeat a cut, supply the original placed Hole or cutter that was applied to the body. A named Feature context is not required. The optional feature argument selects a completed named operation instead; do not combine it with source.

**Path.** Supply a completed sketch on a principal plane containing exactly one closed Polygon2D or Path2D contour without corner rounding, explicit origin, rotation or sketch patterns. Its curves are followed in definition order. All copies retain the original orientation.

**Count and pitch.** Count includes the original and must evaluate to an integer from 2 to 500. Spacing is a positive distance in millimeters measured along the path.

**Applied modifiers and groups.** Repeat an immediate fillet or chamfer on corresponding existing edges, or supply a sequence of distinct applied sources to repeat selected operations together in their original order. Each selected operation must retain its complete supported feature span on the same body. An explicitly grouped unnamed union of placed cylinder or cone cutters retains every cut command.

**Omitting instances.** Use suppress to omit zero-based positions in increasing travel distance from the original station. For a closed path, distances continue in the same order when the path returns to its starting point. The original cannot be omitted. Excluded steps remain excluded when restored after a saved count reduction. Pitch or angle edits can move the corresponding position. Duplicate and out-of-range indices are invalid.

**Recursive composition.** A preceding applied feature pattern or feature mirror can itself be selected as one source. Only its generated members are repeated. Include the original cut and modifier explicitly to repeat them as well. Independent body repetitions remain excluded.

**Applied joins.** Select the tool immediately after joining it to the receiver. A direct cylinder join has been verified in this mode, including saved count and pitch edits. Other direct join geometries are not yet measured in this mode. Separate-tool consuming joins remain limited to the supported linear row.

**Limitations.** Open paths and other orientation modes are not supported. Arbitrary histories, unsupported composite tool types, body or sheet omission, earlier or grouped additive joins and Boss patterns are not qualified.


```python
shape.path_pattern(source=None, *, path, count, spacing, feature=None, suppress=None)
```

**Usage**

Repeat a hole along a turning path, leaving one empty position.

```python
from cbpf import Box, Hole, Polygon2D, Sketch

plate = Box(100, 100, 10)
hole = Hole(d=8).on(plate.top)
plate = plate + hole
with Sketch("Guide") as path:
    Polygon2D([(0, 0), (20, 0), (20, 30), (0, 30)])
model = plate.path_pattern(hole, path=path, count=4, spacing=20, suppress=[1])
```

Repeat a body along a closed path.

```python
from cbpf import Box, Polygon2D, Sketch

count_count = 4
pitch_mm = 30

with Sketch("Path") as path:
    Polygon2D([(0, 0), (120, 0), (120, 60), (0, 60)])

seed = Box(10, 6, 4)
seed = seed.path_pattern(path=path, count=count_count, spacing=pitch_mm)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| source | Shape3D &#124; PlacedHole &#124; PlacedPlasticFeature &#124; Sequence&#91;Shape3D &#124; PlacedHole &#124; PlacedPlasticFeature&#93; &#124; None | — | None | Previously applied tool, exact operation result or sequence of distinct sources; omit to repeat the whole body.  |
| path | Sketch | — | Required | Completed one-contour path sketch.  |
| count | Scalar | — | Required | Number of instances including the original.  |
| spacing | Scalar | — | Required | Pitch along the path in mm.  |
| feature | Feature &#124; None | — | None | Optional completed named Feature reference; mutually exclusive with source.  |
| suppress | list&#91;int&#93; &#124; None | — | None | Initial zero-based feature positions to omit.  |

**Returns:** Shape3D. The repeated bodies or features.

**Complete examples**

**Closed contour pattern**

```python
from cbpf import Box, Polygon2D, Sketch

count_count = 4
pitch_mm = 30

with Sketch("Path") as path:
    Polygon2D([(0, 0), (120, 0), (120, 60), (0, 60)])

seed = Box(10, 6, 4)
model = seed.path_pattern(path=path, count=count_count, spacing=pitch_mm)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/examples/shape_pattern_path/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/examples/shape_pattern_path/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/examples/shape_pattern_path/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/api-examples/features.shape-path-pattern/1.json)

#### feature {#features-feature}

Use feature as a context manager to assign a name to exactly one supported operation, such as a Box, cut or revolve join. It returns a Feature reference, not a separate body. Contexts cannot be nested or reused.

**Configurations.** Use the completed Feature as a configuration column. A named Box may be used when it is the component's sole direct body. A completed component also exposes its named features through feature(name).

**Initial state.** Set suppressed=True for a cut that should initially be inactive. Its operation remains in the model so it can be restored. Initial suppression is available only for cuts.

For feature patterns, prefer passing the original applied hole or cutter directly rather than introducing a name solely for repetition.


```python
feature(name, *, suppressed=False)
```

**Usage**

Give one applied cut a stable authored history label.

```python
from cbpf import Box, Cylinder, feature

body = Box(40, 30, 10)
cutter = Cylinder(d=8, h=20)
with feature("installed"):
    body = body - cutter
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| name | str | — | Required | Owner-local feature label.  |
| suppressed | bool | — | False | Initial suppression state for cuts.  |

**Returns:** Feature. A reference to the named modeling operation.

**Complete examples**

**Legacy named cut pattern**

```python
from cbpf import Axis, Box, Cylinder, feature

count_count = 4
pitch_mm = 30

plate = Box(200, 80, 10)
cutter = Cylinder(d=8, h=20).move(x=-60)
with feature("hole") as hole:
    plate = plate - cutter

model = plate.linear_pattern(
    feature=hole, count=count_count, spacing=pitch_mm, direction=Axis.X
)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/examples/shape_pattern_feature/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/examples/shape_pattern_feature/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/examples/shape_pattern_feature/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/api-examples/features.feature/1.json)


{{< /forge-details >}}

{{< forge-details "Backend specification — how the contract is realized" >}}

#### solidcraft · Body {#bks-sc-solpat-body}

Use native solid pattern commands on the observed original body, lower neutral alignment to the native vocabulary and preserve the authored path curve order.

Realizes: [`SPEC-SOLPAT-BODY`](#spec-solpat-body), [`SPEC-SOLPAT-PLACEMENT`](#spec-solpat-placement), [`SPEC-SOLPAT-PATH`](#spec-solpat-path)

#### solidcraft · Feature {#bks-sc-solpat-feature}

Bind observed native applied feature identities instead of body identities or newly constructed equal tools. Do not expand copies into separate authored cuts.

Realizes: [`SPEC-SOLPAT-SOURCE`](#spec-solpat-source), [`SPEC-SOLPAT-EDIT`](#spec-solpat-edit)

#### solidcraft · Composed {#bks-sc-solpat-composed}

Lower the supported composed cutter to direct ordered primitive cuts on the same body, bind distinct observed feature IDs together and preserve symbolic relative placement and grid dimensions.

Realizes: [`SPEC-SOLPAT-COMPOSED`](#spec-solpat-composed), [`SPEC-SOLPAT-EDIT`](#spec-solpat-edit)

#### solidcraft · Additive {#bks-sc-solpat-additive}

Bind the exact applied join on an uninterrupted material-application history to its observed SolidCraft feature identity. Source admission uses authored relation and exact native span rather than the tool geometry class. A direct receiver-bound command needs no independent tool. An immediate consuming Combine join with an independent tool is admitted only for the start-aligned, unreversed linear row without omissions. Measured cases include direct cylinder joins in all four pattern modes, face-attached extrusion grids, direct box and finite detached closed Path2D extrusion rows, and separately moved or drafted tool rows. Centered two-section Loft joins and cuts are also measured in linear rows. Earlier joins across body transforms, Boss patterns and unmeasured combinations are not qualified.

Realizes: [`SPEC-SOLPAT-ADDITIVE`](#spec-solpat-additive), [`SPEC-SOLPAT-EDIT`](#spec-solpat-edit)

#### solidcraft · Count one {#bks-sc-solpat-count-one}

Emit the native rectangular pattern even for one original, preserve the exact body or feature source, and retain native feature identity and parameter recomputation. 

Realizes: [`SPEC-SOLPAT-COUNT-ONE`](#spec-solpat-count-one)

#### solidcraft · Modifier {#bks-sc-solpat-modifier}

Bind the observed feature identity of one immediate target-bound edge modifier to the requested feature pattern. Do not copy the receiver or include an earlier hole pattern implicitly.

Realizes: [`SPEC-SOLPAT-MODIFIER`](#spec-solpat-modifier), [`SPEC-SOLPAT-EDIT`](#spec-solpat-edit)

#### solidcraft · Group {#bks-sc-solpat-group}

Bind the distinct observed feature identities of the selected target-bound operations in native timeline order to one pattern. The grouped scope retains the complete supported applied span; each command must be target-bound, with no independent tool. Rectangular groups admit an immediate target-bound join or a join with its complete explicitly selected dependent cut/modifier suffix. Geometry producer type is not an admission criterion. Other group modes retain their existing restrictions.

Realizes: [`SPEC-SOLPAT-GROUP`](#spec-solpat-group), [`SPEC-SOLPAT-EDIT`](#spec-solpat-edit)

#### solidcraft · Omission {#bks-sc-solpat-omission}

Translate initial positions to original-inclusive SolidCraft copy numbers through the alignment and reversal order, including circular angle sign and path travel order. Use the existing skip field. Let SolidCraft retain the excluded logical steps and omit complete feature groups; do not generate individual copies in Python.

Realizes: [`SPEC-SOLPAT-OMISSION`](#spec-solpat-omission), [`SPEC-SOLPAT-EDIT`](#spec-solpat-edit)

#### solidcraft · Rim {#bks-sc-solpat-rim}

Use the existing observed operation face provenance and exact adjacent top face to bind the named hole rim. Do not select by fixed coordinates or include unrelated edges.

Realizes: [`SPEC-SOLPAT-RIM`](#spec-solpat-rim)

#### solidcraft · Recursive {#bks-sc-solpat-recursive}

Bind each earlier same-receiver feature repeat as its own observed history feature, in exact timeline order. Use the existing feature-span plan and execution ledger. Never substitute its original seed, replay separate cutters or treat independent body results as applied features.

Realizes: [`SPEC-SOLPAT-RECURSIVE`](#spec-solpat-recursive), [`SPEC-SOLPAT-EDIT`](#spec-solpat-edit), [`SPEC-SOLPAT-OMISSION`](#spec-solpat-omission)

#### solidcraft · Span {#bks-sc-solpat-span}

Flatten only the existing exact logical-source spans, sort distinct feature-producing command indices on the receiver spine, and bind their observed feature names. Preserve the supported primitive-union cut lowering. For rectangular pattern and feature mirror admit a direct receiver-bound join followed by a cut and explicitly selected intervening operations; retain rejection of partial dependent groups, unsupported tools and unrelated transforms. For the consuming-cut row mirror, validate the exact Combine cut and its own immediate default linear row, not the geometry of the consumed tool.

Realizes: [`SPEC-SOLPAT-SPAN`](#spec-solpat-span), [`SPEC-SOLPAT-COMPOSED`](#spec-solpat-composed), [`SPEC-SOLPAT-EDIT`](#spec-solpat-edit)

#### solidcraft · Rim {#bks-sc-cut-rim}

Bind the exact target-bound named extrusion command and reuse the existing observed generated faces and adjacent cardinal cap selection. Do not select by fixed coordinate picks or create duplicate geometry.

Realizes: [`SPEC-CUT-RIM`](#spec-cut-rim)

#### solidcraft · Repeat join {#bks-sc-draft-repeat-join}

Bind the exact observed consuming Combine feature of one immediate joined drafted box or named straight contour extrusion to the linear feature pattern; require one live material receiver and preserve consumed-tool validation. Do not select the standalone Draft or reconstruct copies.

Realizes: [`SPEC-DRAFT-REPEAT-JOIN`](#spec-draft-repeat-join), [`SPEC-SOLPAT-EDIT`](#spec-solpat-edit), [`SPEC-SOLPAT-COUNT-ONE`](#spec-solpat-count-one)

#### solidcraft · Complete set {#bks-sc-solpat-complete-set}

First supported scope is an ordinary root-owned rectangular body pattern followed by an ordinary circular pattern with literal or symbolic count and signed angular extent, positive Z axis, start alignment and no reversal or omission. Both pattern results must be unnamed and unannotated, with exclusive authored use of the producer and its seed. Bind the exact observed producer feature, not an enumerated body-name snapshot. Validate the complete current operand and exact document inventory, transfer retained members to the new result, and preserve unrelated bodies, components and historical feature identity. Other set consumers remain unsupported.

Realizes: [`SPEC-SOLPAT-COMPLETE-SET`](#spec-solpat-complete-set), [`SPEC-SOLPAT-EDIT`](#spec-solpat-edit)

#### solidcraft · Linear extent {#bks-sc-solpat-linear-extent}

Emit the existing rectangular pattern with count_extent and the authored count and extent expressions. Use exact observed body or applied feature identity and existing result-cardinality validation. Do not compute a fixed command pitch or replay individual copies in Python.

Realizes: [`SPEC-SOLPAT-LINEAR-EXTENT`](#spec-solpat-linear-extent)

#### solidcraft · Linear distances {#bks-sc-solpat-linear-distances}

Use the existing rectangular pattern with count_list or spacing_extent and authored expression fields, including copy_at_end when requested. Bind the exact existing source, validate initial quantity, and use the existing logical skip conversion. SolidCraft recomputes membership.

Realizes: [`SPEC-SOLPAT-LINEAR-DISTANCES`](#spec-solpat-linear-distances), [`SPEC-SOLPAT-OMISSION`](#spec-solpat-omission)

#### solidcraft · Rectangular distances {#bks-sc-solpat-rectangular-distances}

Lower each direction through the same rectangular command field owner. Retain authored expressions, omit derived count fields and use initial cardinality and logical pair mapping with the existing source and skip.

Realizes: [`SPEC-SOLPAT-RECTANGULAR-DISTANCES`](#spec-solpat-rectangular-distances), [`SPEC-SOLPAT-OMISSION`](#spec-solpat-omission)

{{< /forge-details >}}

## Verification evidence

**81 verification obligations** · 20 functional specifications · 17 backend specifications

Snapshot: **step0188** · Qualification: **passed**

Qualified source: `e0e844959be2e56ce48051c6abbd6fec15f11880`

Expand a check to see its acceptance criteria, test implementation and observed cases. A declared test is not evidence that it passed or that its assertions are sufficient.

Native runtime: solidcraft-cli 0.74.0.

[Full verification matrix](../../verification-matrix/)

{{< forge-record "ver-config-frontend-suppression" "Preserve initially suppressed features" "Frontend unit" "ok" "1 passed" >}}

Construct one initially suppressed named cut.

**Acceptance criteria**

- The exact cut remains the feature target.
- The neutral history retains and serializes the suppression flag.

Verification ID: `VER-CONFIG-FRONTEND-SUPPRESSION`

Verifies: `SPEC-CONFIG-SUPPRESSION`, `features.feature`

Owner: unit.frontend

Test: **[TEST-CONFIG-FRONTEND-SUPPRESSION](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/unit/frontend/test_configuration.py#L62)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_configuration.py::test_initial_suppression_preserves_named_cut | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-config-source-component-box" "Preserve independent creation feature handles" "Source integration" "ok" "4 passed" >}}

Compile the display model and compare exact owner paths and four rows.

**Acceptance criteria**

- Both distinct named Box targets retain their exact component owner paths.
- The four boolean rows and active row match the authored intent.
- Reject root Box and dependent Box creation targets and initially suppressed Boxes.

Verification ID: `VER-CONFIG-SOURCE-COMPONENT-BOX`

Verifies: `SPEC-CONFIG-COMPONENT-BOX`, `features.feature`, `components.configure`

Owner: integration.source

Test: **[TEST-CONFIG-SOURCE-COMPONENT-BOX](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/integration/source/test_configuration_source.py#L428)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/source/test_configuration_source.py::test_independent_box_creation_columns | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/integration.xml) |

Test: **[TEST-CONFIG-SOURCE-INVALID-COMPONENT-BOX](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/integration/source/test_configuration_source.py#L467)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/source/test_configuration_source.py::test_creation_feature_rejects_unqualified_targets&#91;with Component("Part") as model:\n    with feature("Body") as box:\n        body = Box(80, 2, 50)\n    body - Box(4, 4, 4)\nmodel.configure(active="Off", columns=(box,), rows={"Off": (True,)})-INVALID_CONFIGURATION&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/integration.xml) |
| tests/integration/source/test_configuration_source.py::test_creation_feature_rejects_unqualified_targets&#91;with feature("Body") as box:\n    model = Box(80, 2, 50)\nmodel.configure(active="Off", columns=(box,), rows={"Off": (True,)})-INVALID_CONFIGURATION&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/integration.xml) |
| tests/integration/source/test_configuration_source.py::test_creation_feature_rejects_unqualified_targets&#91;with feature("Body", suppressed=True):\n    model = Box(80, 2, 50)-INVALID_FEATURE&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/integration.xml) |

{{< /forge-record >}}

{{< forge-record "ver-solpat-grid-plane" "Grid plane" "Legacy unit" "ok" "1 passed" >}}

Lower a 3 by 2 rectangular body grid on XZ.

**Acceptance criteria**

- Native first and second directions are X and Z and second count is two.

Verification ID: `VER-SOLPAT-GRID-PLANE`

Verifies: [`SPEC-SOLPAT-PLACEMENT`](#spec-solpat-placement), [`BKS-SC-SOLPAT-BODY`](#bks-sc-solpat-body)

Owner: unit.legacy

Test: **[TEST-SOLPAT-GRID-PLANE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/unit/test_shape_patterns.py#L10)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/test_shape_patterns.py::test_grid_plane_and_count | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-solpat-named-cut" "Named cut" "Legacy unit" "ok" "1 passed" >}}

Lower a named Boolean cut and bind the observed feature.

**Acceptance criteria**

- The named plan step and feature index are retained; the native features field contains the observed cut and no bodies field.

Verification ID: `VER-SOLPAT-NAMED-CUT`

Verifies: [`SPEC-SOLPAT-SOURCE`](#spec-solpat-source), [`BKS-SC-SOLPAT-FEATURE`](#bks-sc-solpat-feature)

Owner: unit.legacy

Test: **[TEST-SOLPAT-NAMED-CUT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/unit/test_shape_patterns.py#L22)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/test_shape_patterns.py::test_named_cut_is_distinct_from_body | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-solpat-foreign-feature" "Foreign feature" "Frontend unit" "ok" "1 passed" >}}

Pattern an unrelated named cut on a different body.

**Acceptance criteria**

- ForgeError is raised.

Verification ID: `VER-SOLPAT-FOREIGN-FEATURE`

Verifies: [`SPEC-SOLPAT-SOURCE`](#spec-solpat-source)

Owner: unit.frontend

Test: **[TEST-SOLPAT-FOREIGN-FEATURE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/unit/frontend/test_solid_pattern_validation.py#L9)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_solid_pattern_validation.py::test_wrong_feature_owner | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-solpat-empty-feature" "Empty feature" "Frontend unit" "ok" "1 passed" >}}

Author an empty named feature context.

**Acceptance criteria**

- ForgeError is raised.

Verification ID: `VER-SOLPAT-EMPTY-FEATURE`

Verifies: [`SPEC-SOLPAT-SOURCE`](#spec-solpat-source)

Owner: unit.frontend

Test: **[TEST-SOLPAT-EMPTY-FEATURE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/unit/frontend/test_solid_pattern_validation.py#L23)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_solid_pattern_validation.py::test_empty_feature | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-solpat-terminal-body" "Terminal body" "Legacy unit" "ok" "1 passed" >}}

Try translating a move after a linear whole-body pattern.

**Acceptance criteria**

- ForgeError is raised.

Verification ID: `VER-SOLPAT-TERMINAL-BODY`

Verifies: [`SPEC-SOLPAT-BODY`](#spec-solpat-body)

Owner: unit.legacy

Test: **[TEST-SOLPAT-TERMINAL-BODY](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/unit/test_shape_patterns.py#L37)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/test_shape_patterns.py::test_terminal_body_pattern | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-solpat-alignment" "Alignment" "Legacy unit" "ok" "3 passed" >}}

Lower three public alignments for linear, rectangular and circular patterns.

**Acceptance criteria**

- Neutral alignment is preserved in IR; native alignment agrees with the independent expected vocabulary, including the second grid alignment.

Verification ID: `VER-SOLPAT-ALIGNMENT`

Verifies: [`SPEC-SOLPAT-PLACEMENT`](#spec-solpat-placement), [`BKS-SC-SOLPAT-BODY`](#bks-sc-solpat-body)

Owner: unit.legacy

Test: **[TEST-SOLPAT-ALIGNMENT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/unit/test_shape_patterns.py#L47)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/test_shape_patterns.py::test_solid_alignment_is_neutral_until_native_lowering&#91;center-center&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/test_shape_patterns.py::test_solid_alignment_is_neutral_until_native_lowering&#91;end-left&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/test_shape_patterns.py::test_solid_alignment_is_neutral_until_native_lowering&#91;start-right&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-solpat-invalid-alignment" "Invalid alignment" "Frontend unit" "ok" "3 passed" >}}

Author three invalid alignment values.

**Acceptance criteria**

- Each raises ForgeError.

Verification ID: `VER-SOLPAT-INVALID-ALIGNMENT`

Verifies: [`SPEC-SOLPAT-PLACEMENT`](#spec-solpat-placement)

Owner: unit.frontend

Test: **[TEST-SOLPAT-INVALID-ALIGNMENT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/unit/frontend/test_solid_pattern_validation.py#L37)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_solid_pattern_validation.py::test_old_solid_alignment_is_rejected&#91;invalid&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/frontend/test_solid_pattern_validation.py::test_old_solid_alignment_is_rejected&#91;left&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/frontend/test_solid_pattern_validation.py::test_old_solid_alignment_is_rejected&#91;right&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-solpat-exact-hole" "Exact hole" "Legacy unit" "ok" "1 passed" >}}

Select the applied Hole and try a separately authored equal Hole.

**Acceptance criteria**

- The exact operation and plan index are retained without a named feature; equal but distinct operand is rejected.

Verification ID: `VER-SOLPAT-EXACT-HOLE`

Verifies: [`SPEC-SOLPAT-SOURCE`](#spec-solpat-source), [`BKS-SC-SOLPAT-FEATURE`](#bks-sc-solpat-feature)

Owner: unit.legacy

Test: **[TEST-SOLPAT-EXACT-HOLE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/unit/test_direct_pattern_sources.py#L10)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/test_direct_pattern_sources.py::test_exact_hole_not_geometrically_equal_new_operand | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-solpat-earlier-cut" "Earlier cut" "Legacy unit" "ok" "1 passed" >}}

Select the first cutter or its cut result after a second cut.

**Acceptance criteria**

- Both resolve the original first cut and mark only its plan step.

Verification ID: `VER-SOLPAT-EARLIER-CUT`

Verifies: [`SPEC-SOLPAT-SOURCE`](#spec-solpat-source)

Owner: unit.legacy

Test: **[TEST-SOLPAT-EARLIER-CUT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/unit/test_direct_pattern_sources.py#L29)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/test_direct_pattern_sources.py::test_earlier_cut_not_last_operation_and_explicit_cut_result | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-solpat-extrude-cut" "Extrude cut" "Legacy unit" "ok" "1 passed" >}}

Select an applied attached through-all sketch extrusion.

**Acceptance criteria**

- The three-step plan identifies the applied extrusion as the pattern source.

Verification ID: `VER-SOLPAT-EXTRUDE-CUT`

Verifies: [`SPEC-SOLPAT-SOURCE`](#spec-solpat-source), [`BKS-SC-SOLPAT-FEATURE`](#bks-sc-solpat-feature)

Owner: unit.legacy

Test: **[TEST-SOLPAT-EXTRUDE-CUT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/unit/test_direct_pattern_sources.py#L46)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/test_direct_pattern_sources.py::test_attached_through_all_extrude_is_applied_operation_not_tool_body | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-solpat-all-kinds" "All kinds" "Legacy unit" "ok" "4 passed" >}}

Author linear, rectangular, circular and path patterns of the same applied Hole.

**Acceptance criteria**

- Each plan binds the same exact applied feature step.

Verification ID: `VER-SOLPAT-ALL-KINDS`

Verifies: [`SPEC-SOLPAT-SOURCE`](#spec-solpat-source)

Owner: unit.legacy

Test: **[TEST-SOLPAT-ALL-KINDS](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/unit/test_direct_pattern_sources.py#L61)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/test_direct_pattern_sources.py::test_all_patterns_accept_same_applied_source&#91;circular&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/test_direct_pattern_sources.py::test_all_patterns_accept_same_applied_source&#91;linear&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/test_direct_pattern_sources.py::test_all_patterns_accept_same_applied_source&#91;path&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/test_direct_pattern_sources.py::test_all_patterns_accept_same_applied_source&#91;rectangular&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-solpat-invalid-sources" "Invalid sources" "Frontend unit" "ok" "1 passed" >}}

Request patterns of unapplied, unrelated and repeatedly applied tools or Holes.

**Acceptance criteria**

- Every request raises ForgeError with the expected exactly-one-applied-cut diagnostic.

Verification ID: `VER-SOLPAT-INVALID-SOURCES`

Verifies: [`SPEC-SOLPAT-SOURCE`](#spec-solpat-source)

Owner: unit.frontend

Test: **[TEST-SOLPAT-INVALID-SOURCES](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/unit/frontend/test_solid_pattern_validation.py#L59)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_solid_pattern_validation.py::test_unapplied_unrelated_and_multiply_applied_source_are_rejected | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-solpat-composed-binding" "Composed binding" "Source integration" "ok" "1 passed" >}}

Lower a placed Cylinder/Cone union and bind the observed primitive features.

**Acceptance criteria**

- Both ordered cuts have exact expected bases and one target; two distinct IDs bind and duplicate IDs are rejected.

Verification ID: `VER-SOLPAT-COMPOSED-BINDING`

Verifies: [`BKS-SC-SOLPAT-COMPOSED`](#bks-sc-solpat-composed)

Owner: integration.source

Test: **[TEST-SOLPAT-COMPOSED-BINDING](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/integration/source/test_composed_cut_pattern.py#L11)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/source/test_composed_cut_pattern.py::test_composed_cut_binds_ordered_observed_features | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/integration.xml) |

{{< /forge-record >}}

{{< forge-record "ver-solpat-composed-symbolic" "Composed symbolic" "Source integration" "ok" "1 passed" >}}

Translate a symbolic placed composed cutter.

**Acceptance criteria**

- Both native base expressions retain depth, and the cone offset and cylinder height retain the straight-length expression.

Verification ID: `VER-SOLPAT-COMPOSED-SYMBOLIC`

Verifies: [`BKS-SC-SOLPAT-COMPOSED`](#bks-sc-solpat-composed), [`SPEC-SOLPAT-EDIT`](#spec-solpat-edit)

Owner: integration.source

Test: **[TEST-SOLPAT-COMPOSED-SYMBOLIC](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/integration/source/test_composed_cut_pattern.py#L47)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/source/test_composed_cut_pattern.py::test_symbolic_placed_composed_cut_retains_offsets | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/integration.xml) |

{{< /forge-record >}}

{{< forge-record "ver-solpat-composed-scope" "Composed scope" "Source integration" "ok" "1 passed" >}}

Translate an unpatterned cut, circular composed pattern and mixed Boolean tool.

**Acceptance criteria**

- Unpatterned cut retains native Combine; circular composed and mixed Boolean cases fail early.

Verification ID: `VER-SOLPAT-COMPOSED-SCOPE`

Verifies: [`SPEC-SOLPAT-COMPOSED`](#spec-solpat-composed)

Owner: integration.source

Test: **[TEST-SOLPAT-COMPOSED-SCOPE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/integration/source/test_composed_cut_pattern.py#L81)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/source/test_composed_cut_pattern.py::test_composed_cut_scope_does_not_change_other_booleans | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/integration.xml) |

{{< /forge-record >}}

{{< forge-record "ver-solpat-native-examples" "Native examples" "Forge native" "ok" "5 passed" >}}

Execute five documented body and feature examples and reopen for count or pitch edits.

**Acceptance criteria**

- Expected IR agrees; body count, closed volumes and linear/rectangular centers are exact; full-circle centers agree at four and six evenly spaced angular positions, with unchanged radius; named feature hole centers and volume are exact; path centers and 10 x 6 x 4 axis-aligned bounds agree at both pitches, including after the turn.

Verification ID: `VER-SOLPAT-NATIVE-EXAMPLES`

Verifies: [`SPEC-SOLPAT-BODY`](#spec-solpat-body), [`SPEC-SOLPAT-PLACEMENT`](#spec-solpat-placement), [`SPEC-SOLPAT-PATH`](#spec-solpat-path), [`SPEC-SOLPAT-EDIT`](#spec-solpat-edit)

Owner: integration.forge

Test: **[TEST-SOLPAT-NATIVE-EXAMPLES](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/integration/forge/test_shape_patterns_native.py#L17)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_shape_patterns_native.py::test_shape_pattern&#91;circular&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-1/tests/backend.xml) |
| tests/integration/forge/test_shape_patterns_native.py::test_shape_pattern&#91;feature&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-1/tests/backend.xml) |
| tests/integration/forge/test_shape_patterns_native.py::test_shape_pattern&#91;linear&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-1/tests/backend.xml) |
| tests/integration/forge/test_shape_patterns_native.py::test_shape_pattern&#91;path&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-1/tests/backend.xml) |
| tests/integration/forge/test_shape_patterns_native.py::test_shape_pattern&#91;rectangular&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-1/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-solpat-native-direct-hole" "Native direct hole" "Forge native" "ok" "3 passed" >}}

Apply one Hole then execute linear, circular and path feature patterns.

**Acceptance criteria**

- One closed body has independent expected volume and hole centers, one native seed Hole and one pattern feature source, not a bodies source.

Verification ID: `VER-SOLPAT-NATIVE-DIRECT-HOLE`

Verifies: [`SPEC-SOLPAT-SOURCE`](#spec-solpat-source), [`BKS-SC-SOLPAT-FEATURE`](#bks-sc-solpat-feature)

Owner: integration.forge

Test: **[TEST-SOLPAT-NATIVE-DIRECT-HOLE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/integration/forge/test_direct_hole_pattern_native.py#L15)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_direct_hole_pattern_native.py::test_direct_hole_pattern_native&#91;circular&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-1/tests/backend.xml) |
| tests/integration/forge/test_direct_hole_pattern_native.py::test_direct_hole_pattern_native&#91;linear&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-1/tests/backend.xml) |
| tests/integration/forge/test_direct_hole_pattern_native.py::test_direct_hole_pattern_native&#91;path&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-1/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-solpat-native-vent" "Native vent" "Forge native" "ok" "1 passed" >}}

Execute a rectangular feature pattern of a through-all vent and reopen for eight saved edits.

**Acceptance criteria**

- One sketch, extrusion and one native pattern seed are observed; exact cut boundaries, body volume and bounds agree across all edits.

Verification ID: `VER-SOLPAT-NATIVE-VENT`

Verifies: [`BKS-SC-SOLPAT-FEATURE`](#bks-sc-solpat-feature), [`SPEC-SOLPAT-EDIT`](#spec-solpat-edit)

Owner: integration.forge

Test: **[TEST-SOLPAT-NATIVE-VENT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/integration/forge/test_direct_vent_pattern_native.py#L39)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_direct_vent_pattern_native.py::test_direct_vent_pattern_native | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-4/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-solpat-native-composed" "Native composed" "Forge native" "ok" "1 passed" >}}

Execute four rectangular patterns of a reusable composed cutter and edit saved size, depth, pitch and lane.

**Acceptance criteria**

- One closed plate retains independent bounds, volume, cylindrical and conical positions and flat floors; eight distinct feature names and symbolic grid expressions are observed.

Verification ID: `VER-SOLPAT-NATIVE-COMPOSED`

Verifies: [`SPEC-SOLPAT-COMPOSED`](#spec-solpat-composed), [`BKS-SC-SOLPAT-COMPOSED`](#bks-sc-solpat-composed), [`SPEC-SOLPAT-EDIT`](#spec-solpat-edit)

Owner: integration.forge

Test: **[TEST-SOLPAT-NATIVE-COMPOSED](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/integration/forge/test_composed_cut_pattern_native.py#L50)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_composed_cut_pattern_native.py::test_composed_cut_pattern_saved_edits | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-2/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-solpat-native-plate" "Native plate" "Legacy native" "ok" "1 passed" >}}

Execute the documented rectangular Hole-pattern plate and change thickness and both pitches after reopening.

**Acceptance criteria**

- Expected IR, parameter table, exact body bounds, material volume and four hole centers agree; one native Hole and one rectangular pattern are observed.

Verification ID: `VER-SOLPAT-NATIVE-PLATE`

Verifies: [`SPEC-SOLPAT-SOURCE`](#spec-solpat-source), [`SPEC-SOLPAT-EDIT`](#spec-solpat-edit)

Owner: native.legacy

Test: **[TEST-SOLPAT-NATIVE-PLATE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/native_legacy/test_consumer_plate_native.py#L16)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/native_legacy/test_consumer_plate_native.py::test_consumer_plate_native | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-1/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-solpat-native-linear-alignment" "Native linear alignment" "Legacy native" "ok" "1 passed" >}}

Execute six native body pattern rows with odd/even counts, alignment and reversal.

**Acceptance criteria**

- Exact center set and count, closed body volumes and all six original named centers match independent expectations.

Verification ID: `VER-SOLPAT-NATIVE-LINEAR-ALIGNMENT`

Verifies: [`SPEC-SOLPAT-BODY`](#spec-solpat-body), [`SPEC-SOLPAT-PLACEMENT`](#spec-solpat-placement)

Owner: native.legacy

Test: **[TEST-SOLPAT-NATIVE-LINEAR-ALIGNMENT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/native_legacy/test_pattern_alignment_native.py#L198)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/native_legacy/test_pattern_alignment_native.py::test_solid_alignment_matrix | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-4/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-solpat-circular-phase" "Circular phase" "Forge native" "ok" "1 passed" >}}

Measure all native circular body centers for a nontrivial partial angular extent and alignment.

**Acceptance criteria**

- Exact angular positions, original placement and reversal are independently verified; existing radius-only circular body examples do not prove this.

Verification ID: `VER-SOLPAT-CIRCULAR-PHASE`

Verifies: [`SPEC-SOLPAT-PLACEMENT`](#spec-solpat-placement)

Owner: integration.forge

Test: **[TEST-SOLPAT-CIRCULAR-PHASE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/integration/forge/test_shape_patterns_native.py#L127)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_shape_patterns_native.py::test_partial_circular_body_phase | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-1/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-solpat-path-orientation" "Path orientation" "Forge native" "ok" "1 passed" >}}

Measure asymmetric body orientation along a path with a turn before and after a pitch edit.

**Acceptance criteria**

- Each copy has the original orientation and exact centers; existing center and volume checks do not prove orientation independently.

Verification ID: `VER-SOLPAT-PATH-ORIENTATION`

Verifies: [`SPEC-SOLPAT-PATH`](#spec-solpat-path)

Owner: integration.forge

Test: **[TEST-SOLPAT-PATH-ORIENTATION](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/integration/forge/test_shape_patterns_native.py#L174)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_shape_patterns_native.py::test_asymmetric_path_orientation | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-1/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-solpat-generic-source" "Generic source" "Frontend unit" "ok" "20 passed" >}}

Select an applied additive tool, placed Boss, earlier cut, fillet or chamfer result with each public pattern mode.

**Acceptance criteria**

- The neutral offset identifies the exact applied result; no legacy cut index or label is fabricated.

Verification ID: `VER-SOLPAT-GENERIC-SOURCE`

Verifies: [`SPEC-SOLPAT-SOURCE`](#spec-solpat-source)

Owner: unit.frontend

Test: **[TEST-SOLPAT-GENERIC-SOURCE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/unit/frontend/test_generic_pattern_source.py#L15)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_generic_pattern_source.py::test_new_source_selection_keeps_exact_receiver_operation&#91;additive-circular&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/frontend/test_generic_pattern_source.py::test_new_source_selection_keeps_exact_receiver_operation&#91;additive-linear&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/frontend/test_generic_pattern_source.py::test_new_source_selection_keeps_exact_receiver_operation&#91;additive-path&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/frontend/test_generic_pattern_source.py::test_new_source_selection_keeps_exact_receiver_operation&#91;additive-rectangular&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/frontend/test_generic_pattern_source.py::test_new_source_selection_keeps_exact_receiver_operation&#91;boss-circular&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/frontend/test_generic_pattern_source.py::test_new_source_selection_keeps_exact_receiver_operation&#91;boss-linear&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/frontend/test_generic_pattern_source.py::test_new_source_selection_keeps_exact_receiver_operation&#91;boss-path&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/frontend/test_generic_pattern_source.py::test_new_source_selection_keeps_exact_receiver_operation&#91;boss-rectangular&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/frontend/test_generic_pattern_source.py::test_new_source_selection_keeps_exact_receiver_operation&#91;chamfer-circular&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/frontend/test_generic_pattern_source.py::test_new_source_selection_keeps_exact_receiver_operation&#91;chamfer-linear&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/frontend/test_generic_pattern_source.py::test_new_source_selection_keeps_exact_receiver_operation&#91;chamfer-path&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/frontend/test_generic_pattern_source.py::test_new_source_selection_keeps_exact_receiver_operation&#91;chamfer-rectangular&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/frontend/test_generic_pattern_source.py::test_new_source_selection_keeps_exact_receiver_operation&#91;earlier-cut-circular&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/frontend/test_generic_pattern_source.py::test_new_source_selection_keeps_exact_receiver_operation&#91;earlier-cut-linear&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/frontend/test_generic_pattern_source.py::test_new_source_selection_keeps_exact_receiver_operation&#91;earlier-cut-path&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/frontend/test_generic_pattern_source.py::test_new_source_selection_keeps_exact_receiver_operation&#91;earlier-cut-rectangular&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/frontend/test_generic_pattern_source.py::test_new_source_selection_keeps_exact_receiver_operation&#91;fillet-circular&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/frontend/test_generic_pattern_source.py::test_new_source_selection_keeps_exact_receiver_operation&#91;fillet-linear&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/frontend/test_generic_pattern_source.py::test_new_source_selection_keeps_exact_receiver_operation&#91;fillet-path&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/frontend/test_generic_pattern_source.py::test_new_source_selection_keeps_exact_receiver_operation&#91;fillet-rectangular&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-solpat-modifier-scope" "Modifier scope" "Backend unit" "ok" "2 passed" >}}

Plan an earlier exact applied fillet or chamfer after an intervening body move.

**Acceptance criteria**

- The selected result identity is exact; unsupported earlier-operation realization raises BACKEND_UNSUPPORTED_OPERATION in backend translation.

Verification ID: `VER-SOLPAT-MODIFIER-SCOPE`

Verifies: [`SPEC-SOLPAT-SOURCE`](#spec-solpat-source)

Owner: unit.backend

Test: **[TEST-SOLPAT-MODIFIER-SCOPE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/unit/backend/solidcraft/test_unqualified_pattern_sources.py#L58)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_unqualified_pattern_sources.py::test_modifier_source_is_identified_but_not_realized&#91;chamfer&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_unqualified_pattern_sources.py::test_modifier_source_is_identified_but_not_realized&#91;fillet&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-solpat-additive-scope" "Additive scope" "Backend unit" "ok" "24 passed" >}}

Plan exact immediate direct joins and a separate-tool consuming join; check unsupported earlier cylinder and Boss selectors.

**Acceptance criteria**

- Direct box, cylinder, sketch and Loft joins bind exactly one receiver-bound command with no independent tool across the four pattern modes. Pattern and mirror share selected-operation demand.
- An immediate default linear row of a separate tool selects the consuming Combine, not the tool creation.
- Earlier cylinder after a move and Boss raise BACKEND_UNSUPPORTED_OPERATION before SolidCraft execution.

Verification ID: `VER-SOLPAT-ADDITIVE-SCOPE`

Verifies: [`BKS-SC-SOLPAT-ADDITIVE`](#bks-sc-solpat-additive)

Owner: unit.backend

Test: **[TEST-SOLPAT-ADDITIVE-PLAN](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/unit/backend/solidcraft/test_applied_pattern_plans.py#L105)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_applied_pattern_plans.py::test_additive_pattern_binds_one_native_join&#91;box-circular&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_applied_pattern_plans.py::test_additive_pattern_binds_one_native_join&#91;box-linear&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_applied_pattern_plans.py::test_additive_pattern_binds_one_native_join&#91;box-path&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_applied_pattern_plans.py::test_additive_pattern_binds_one_native_join&#91;box-rectangular&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_applied_pattern_plans.py::test_additive_pattern_binds_one_native_join&#91;cylinder-circular&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_applied_pattern_plans.py::test_additive_pattern_binds_one_native_join&#91;cylinder-linear&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_applied_pattern_plans.py::test_additive_pattern_binds_one_native_join&#91;cylinder-path&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_applied_pattern_plans.py::test_additive_pattern_binds_one_native_join&#91;cylinder-rectangular&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_applied_pattern_plans.py::test_additive_pattern_binds_one_native_join&#91;detached-circular&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_applied_pattern_plans.py::test_additive_pattern_binds_one_native_join&#91;detached-linear&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_applied_pattern_plans.py::test_additive_pattern_binds_one_native_join&#91;detached-path&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_applied_pattern_plans.py::test_additive_pattern_binds_one_native_join&#91;detached-rectangular&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_applied_pattern_plans.py::test_additive_pattern_binds_one_native_join&#91;extrude-circular&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_applied_pattern_plans.py::test_additive_pattern_binds_one_native_join&#91;extrude-linear&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_applied_pattern_plans.py::test_additive_pattern_binds_one_native_join&#91;extrude-path&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_applied_pattern_plans.py::test_additive_pattern_binds_one_native_join&#91;extrude-rectangular&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_applied_pattern_plans.py::test_additive_pattern_binds_one_native_join&#91;loft-circular&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_applied_pattern_plans.py::test_additive_pattern_binds_one_native_join&#91;loft-linear&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_applied_pattern_plans.py::test_additive_pattern_binds_one_native_join&#91;loft-path&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_applied_pattern_plans.py::test_additive_pattern_binds_one_native_join&#91;loft-rectangular&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |

Test: **[TEST-SOLPAT-ADDITIVE-DEMAND](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/unit/backend/solidcraft/test_applied_pattern_plans.py#L187)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_applied_pattern_plans.py::test_selected_join_demand_is_shared_by_pattern_and_mirror | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |

Test: **[TEST-SOLPAT-CONSUMING-JOIN](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/unit/backend/solidcraft/test_applied_pattern_plans.py#L217)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_applied_pattern_plans.py::test_separate_tool_pattern_binds_consuming_join | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |

Test: **[TEST-SOLPAT-ADDITIVE-SCOPE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/unit/backend/solidcraft/test_unqualified_pattern_sources.py#L21)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_unqualified_pattern_sources.py::test_new_selector_fails_closed_before_native_lowering&#91;boss&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_unqualified_pattern_sources.py::test_new_selector_fails_closed_before_native_lowering&#91;earlier-cylinder&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-solpat-native-additive" "Native additive" "Forge native" "ok" "4 passed" >}}

Repeat a direct cylinder, rectangle extrusion, plate annulus and rounded shell inner-floor annulus; reopen and independently edit height and both pitches, plus shell wall thickness.

**Acceptance criteria**

- One native target-bound join and one pattern use the exact observed seed name, not body copies or combine; one closed receiver has exact independent volume, bounds and four stations including blind annular bores; saved edits regenerate and restore.

Verification ID: `VER-SOLPAT-NATIVE-ADDITIVE`

Verifies: [`SPEC-SOLPAT-ADDITIVE`](#spec-solpat-additive), [`BKS-SC-SOLPAT-ADDITIVE`](#bks-sc-solpat-additive), [`SPEC-SOLPAT-EDIT`](#spec-solpat-edit)

Owner: integration.forge

Test: **[TEST-SOLPAT-NATIVE-ADDITIVE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/integration/forge/test_applied_additive_pattern_native.py#L62)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_applied_additive_pattern_native.py::test_applied_additive_pattern_native&#91;annulus&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-2/tests/backend.xml) |
| tests/integration/forge/test_applied_additive_pattern_native.py::test_applied_additive_pattern_native&#91;cylinder&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-2/tests/backend.xml) |
| tests/integration/forge/test_applied_additive_pattern_native.py::test_applied_additive_pattern_native&#91;extrude&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-2/tests/backend.xml) |
| tests/integration/forge/test_applied_additive_pattern_native.py::test_applied_additive_pattern_native&#91;tray-annulus&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-2/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-solpat-additive-row-edit" "Additive row edit" "Forge native" "ok" "7 passed" >}}

Repeat a box, cylinder, straight and rounded closed Path2D on an offset YZ plane, and a separately moved extrusion in a linear row. Also repeat a direct Loft join and cut in a centered row. Reopen, edit count and pitch, and restore.

**Acceptance criteria**

- One closed receiver has independently calculated volume and bounds, with the correct measured station heights after each edit.
- Direct joins create no tool body or Combine; the moved extrusion selects its consuming Combine. The pattern selects one applied feature, not a body set.

Verification ID: `VER-SOLPAT-ADDITIVE-ROW-EDIT`

Verifies: [`SPEC-SOLPAT-ADDITIVE`](#spec-solpat-additive), [`BKS-SC-SOLPAT-ADDITIVE`](#bks-sc-solpat-additive), [`SPEC-SOLPAT-EDIT`](#spec-solpat-edit)

Owner: integration.forge

Test: **[TEST-SOLPAT-ADDITIVE-ROW-EDIT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/integration/forge/test_applied_additive_pattern_native.py#L280)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_applied_additive_pattern_native.py::test_applied_additive_row_saved_edits&#91;box&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-2/tests/backend.xml) |
| tests/integration/forge/test_applied_additive_pattern_native.py::test_applied_additive_row_saved_edits&#91;combine&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-2/tests/backend.xml) |
| tests/integration/forge/test_applied_additive_pattern_native.py::test_applied_additive_row_saved_edits&#91;cylinder&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-2/tests/backend.xml) |
| tests/integration/forge/test_applied_additive_pattern_native.py::test_applied_additive_row_saved_edits&#91;key&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-2/tests/backend.xml) |
| tests/integration/forge/test_applied_additive_pattern_native.py::test_applied_additive_row_saved_edits&#91;rounded-key&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-2/tests/backend.xml) |

Test: **[TEST-SOLPAT-LOFT-ROW-EDIT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/integration/forge/test_applied_additive_pattern_native.py#L516)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_applied_additive_pattern_native.py::test_applied_loft_centered_row_saved_edits&#91;cut&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-2/tests/backend.xml) |
| tests/integration/forge/test_applied_additive_pattern_native.py::test_applied_loft_centered_row_saved_edits&#91;join&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-2/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-solpat-additive-modes-edit" "Additive modes edit" "Forge native" "ok" "3 passed" >}}

Repeat a direct cylinder join in a grid, around an axis and along a turning path; reopen, edit count and pitch or angle, and restore.

**Acceptance criteria**

- One closed receiver has the independent analytic volume, bounds and expected cylinder centers at every edit.
- Each repeat binds the exact observed applied join feature, not a body set.

Verification ID: `VER-SOLPAT-ADDITIVE-MODES-EDIT`

Verifies: [`SPEC-SOLPAT-ADDITIVE`](#spec-solpat-additive), [`BKS-SC-SOLPAT-ADDITIVE`](#bks-sc-solpat-additive), [`SPEC-SOLPAT-EDIT`](#spec-solpat-edit)

Owner: integration.forge

Test: **[TEST-SOLPAT-ADDITIVE-MODES-EDIT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/integration/forge/test_applied_additive_pattern_native.py#L407)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_applied_additive_pattern_native.py::test_applied_additive_modes_saved_edits&#91;circular&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-2/tests/backend.xml) |
| tests/integration/forge/test_applied_additive_pattern_native.py::test_applied_additive_modes_saved_edits&#91;path&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-2/tests/backend.xml) |
| tests/integration/forge/test_applied_additive_pattern_native.py::test_applied_additive_modes_saved_edits&#91;rectangular&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-2/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-solpat-result-effect" "Result effect" "Backend unit" "ok" "2 passed" >}}

Validate independent native observations for a three-count body or feature pattern.

**Acceptance criteria**

- Body mode retains the receiver plus two new identities; feature mode retains one receiver; wrong cardinality is rejected in both modes.

Verification ID: `VER-SOLPAT-RESULT-EFFECT`

Verifies: [`BKS-SC-SOLPAT-BODY`](#bks-sc-solpat-body), [`BKS-SC-SOLPAT-FEATURE`](#bks-sc-solpat-feature)

Owner: unit.backend

Test: **[TEST-SOLPAT-RESULT-EFFECT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/unit/backend/solidcraft/test_native_result_contracts.py#L253)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_native_result_contracts.py::test_pattern_result_cardinality_is_defined_by_its_actual_source_mode&#91;feature_sources0-created0-expected0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_native_result_contracts.py::test_pattern_result_cardinality_is_defined_by_its_actual_source_mode&#91;feature_sources1-created1-expected1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-solpat-count-one-edit" "Count one edit" "SolidCraft native" "ok" "10 passed" >}}

Execute linear and rectangular patterns of a body or direct applied cut at count one and with initially negative pitch; save, reopen and edit count and pitch sign.

**Acceptance criteria**

- One SolidCraft pattern uses the named count expression and the exact body or cut source.
- Independent bounds, centers, closed volumes and original identity agree for 1 to 2 to 1.
- The SolidCraft pattern feature keeps its name after saved edits and reopen.
- Negative initial pitch and sign edits preserve the authored reversal, original identity, measured positions and logical feature omission when count is reduced and restored.

Verification ID: `VER-SOLPAT-COUNT-ONE-EDIT`

Verifies: [`SPEC-SOLPAT-COUNT-ONE`](#spec-solpat-count-one), [`BKS-SC-SOLPAT-COUNT-ONE`](#bks-sc-solpat-count-one)

Owner: integration.backend.solidcraft

Test: **[TEST-SOLPAT-COUNT-ONE-EDIT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/integration/backend/solidcraft/test_adapter_pattern.py#L21)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_pattern.py::test_adapter_pattern_one_original_saved_edits&#91;False-linear&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-3/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_pattern.py::test_adapter_pattern_one_original_saved_edits&#91;False-rectangular&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-3/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_pattern.py::test_adapter_pattern_one_original_saved_edits&#91;True-linear&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-3/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_pattern.py::test_adapter_pattern_one_original_saved_edits&#91;True-rectangular&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-3/tests/backend.xml) |

Test: **[TEST-SOLPAT-SIGNED-SPACING-EDIT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/integration/backend/solidcraft/test_adapter_pattern.py#L127)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_pattern.py::test_adapter_signed_spacing_saved_edits&#91;False-center_reversed&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-3/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_pattern.py::test_adapter_signed_spacing_saved_edits&#91;False-grid&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-3/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_pattern.py::test_adapter_signed_spacing_saved_edits&#91;False-start&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-3/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_pattern.py::test_adapter_signed_spacing_saved_edits&#91;True-center_reversed&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-3/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_pattern.py::test_adapter_signed_spacing_saved_edits&#91;True-grid&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-3/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_pattern.py::test_adapter_signed_spacing_saved_edits&#91;True-start&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-3/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-solpat-modifier-plan" "Modifier plan" "Backend unit" "ok" "2 passed" >}}

Plan a rectangular pattern of an exact applied fillet or chamfer after a cut grid.

**Acceptance criteria**

- The single selected feature is the immediate modifier command, not the preceding cut, its pattern or the whole body.

Verification ID: `VER-SOLPAT-MODIFIER-PLAN`

Verifies: [`SPEC-SOLPAT-SOURCE`](#spec-solpat-source), [`BKS-SC-SOLPAT-FEATURE`](#bks-sc-solpat-feature)

Owner: unit.backend

Test: **[TEST-SOLPAT-MODIFIER-PLAN](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/unit/backend/solidcraft/test_applied_pattern_plans.py#L242)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_applied_pattern_plans.py::test_modifier_pattern_binds_exact_feature&#91;chamfer&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_applied_pattern_plans.py::test_modifier_pattern_binds_exact_feature&#91;fillet&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-solpat-modifier-edit" "Modifier edit" "SolidCraft native" "ok" "2 passed" >}}

Repeat a top rim chamfer or fillet on four existing circular holes and edit the saved thickness, diameter, pitches and modifier size.

**Acceptance criteria**

- One closed plate retains the four exact bore stations, independent analytic volume, four modified top rims, sharp lower rims and unchanged outside bounds.
- One hole, one modifier and two feature patterns are observed; the second pattern selects only the modifier, not the hole or body.
- All saved edits, restoration and reopen agree with the independent geometry.

Verification ID: `VER-SOLPAT-MODIFIER-EDIT`

Verifies: [`SPEC-SOLPAT-MODIFIER`](#spec-solpat-modifier), [`BKS-SC-SOLPAT-MODIFIER`](#bks-sc-solpat-modifier), [`SPEC-SOLPAT-EDIT`](#spec-solpat-edit)

Owner: integration.backend.solidcraft

Test: **[TEST-SOLPAT-MODIFIER-EDIT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/integration/backend/solidcraft/test_adapter_feature_pattern.py#L19)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_feature_pattern.py::test_adapter_modifier_pattern_saved_edits&#91;chamfer&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-3/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_feature_pattern.py::test_adapter_modifier_pattern_saved_edits&#91;fillet&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-3/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-solpat-group-identity" "Group identity" "Frontend unit" "ok" "8 passed" >}}

Select an applied hole and two modifiers in both orders with all four pattern methods.

**Acceptance criteria**

- Exact receiver snapshots and canonical timeline offsets agree regardless of source order; singular selectors are not fabricated.

Verification ID: `VER-SOLPAT-GROUP-IDENTITY`

Verifies: [`SPEC-SOLPAT-GROUP`](#spec-solpat-group)

Owner: unit.frontend

Test: **[TEST-SOLPAT-GROUP-IDENTITY](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/unit/frontend/test_generic_pattern_source.py#L176)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_generic_pattern_source.py::test_grouped_sources_keep_exact_timeline_order&#91;False-circular&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/frontend/test_generic_pattern_source.py::test_grouped_sources_keep_exact_timeline_order&#91;False-linear&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/frontend/test_generic_pattern_source.py::test_grouped_sources_keep_exact_timeline_order&#91;False-path&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/frontend/test_generic_pattern_source.py::test_grouped_sources_keep_exact_timeline_order&#91;False-rectangular&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/frontend/test_generic_pattern_source.py::test_grouped_sources_keep_exact_timeline_order&#91;True-circular&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/frontend/test_generic_pattern_source.py::test_grouped_sources_keep_exact_timeline_order&#91;True-linear&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/frontend/test_generic_pattern_source.py::test_grouped_sources_keep_exact_timeline_order&#91;True-path&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/frontend/test_generic_pattern_source.py::test_grouped_sources_keep_exact_timeline_order&#91;True-rectangular&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-solpat-group-invalid" "Group invalid" "Frontend unit" "ok" "4 passed" >}}

Select empty, duplicate, aliased or unapplied group sources.

**Acceptance criteria**

- Invalid source identity raises a model-definition error before a new root is registered.

Verification ID: `VER-SOLPAT-GROUP-INVALID`

Verifies: [`SPEC-SOLPAT-GROUP`](#spec-solpat-group)

Owner: unit.frontend

Test: **[TEST-SOLPAT-GROUP-INVALID](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/unit/frontend/test_generic_pattern_source.py#L209)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_generic_pattern_source.py::test_invalid_group_rejected_before_registration&#91;alias&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/frontend/test_generic_pattern_source.py::test_invalid_group_rejected_before_registration&#91;duplicate&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/frontend/test_generic_pattern_source.py::test_invalid_group_rejected_before_registration&#91;empty&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/frontend/test_generic_pattern_source.py::test_invalid_group_rejected_before_registration&#91;unapplied&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-solpat-group-rectangular" "Group rectangular" "SolidCraft native" "ok" "2 passed" >}}

Repeat a hole with its top chamfer or fillet; edit saved pitches, diameter, thickness and modifier size.

**Acceptance criteria**

- One rectangular pattern uses the two observed feature names in timeline order, not a body source.
- Four exact bores have modified top rims, sharp lower rims, independent analytic volume and unchanged outside bounds through saved edits.

Verification ID: `VER-SOLPAT-GROUP-RECTANGULAR`

Verifies: [`SPEC-SOLPAT-GROUP`](#spec-solpat-group), [`BKS-SC-SOLPAT-GROUP`](#bks-sc-solpat-group), [`SPEC-SOLPAT-EDIT`](#spec-solpat-edit)

Owner: integration.backend.solidcraft

Test: **[TEST-SOLPAT-GROUP-RECTANGULAR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/integration/backend/solidcraft/test_adapter_feature_pattern.py#L35)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_feature_pattern.py::test_adapter_grouped_pattern_saved_edits&#91;chamfer&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-3/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_feature_pattern.py::test_adapter_grouped_pattern_saved_edits&#91;fillet&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-3/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-solpat-group-circular" "Group circular" "Forge native" "ok" "2 passed" >}}

Port the SolidCraft disc-with-two-chamfers witness to public CBPF, selecting three operations in both orders and editing count and dimensions.

**Acceptance criteria**

- One native circular pattern repeats the hole and both chamfers in timeline order on one closed disc.
- Analytic volume, exact bore centers and wall areas, two cones at each station and outside bounds agree through saved edits.

Verification ID: `VER-SOLPAT-GROUP-CIRCULAR`

Verifies: [`SPEC-SOLPAT-GROUP`](#spec-solpat-group), [`BKS-SC-SOLPAT-GROUP`](#bks-sc-solpat-group), [`SPEC-SOLPAT-EDIT`](#spec-solpat-edit)

Owner: integration.forge

Test: **[TEST-SOLPAT-GROUP-CIRCULAR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/integration/forge/test_direct_hole_pattern_native.py#L59)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_direct_hole_pattern_native.py::test_circular_hole_and_two_chamfers&#91;False&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-1/tests/backend.xml) |
| tests/integration/forge/test_direct_hole_pattern_native.py::test_circular_hole_and_two_chamfers&#91;True&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-1/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-solpat-omission-invalid" "Omission invalid" "Frontend unit" "ok" "13 passed" >}}

Try to omit the original in every mode, including reversed and mixed grid axes and signed circular angles.

**Acceptance criteria**

- Every seed omission raises INVALID_SHAPE_PATTERN in model definition. Duplicates, invalid indices and body omission remain explicit failures.

Verification ID: `VER-SOLPAT-OMISSION-INVALID`

Verifies: [`SPEC-SOLPAT-OMISSION`](#spec-solpat-omission)

Owner: unit.frontend

Test: **[TEST-SOLPAT-OMISSION-INVALID](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/unit/frontend/test_solid_pattern_validation.py#L92)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_solid_pattern_validation.py::test_feature_grid_cannot_omit_original&#91;count0-start-False-original0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/frontend/test_solid_pattern_validation.py::test_feature_grid_cannot_omit_original&#91;count1-start-True-original1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/frontend/test_solid_pattern_validation.py::test_feature_grid_cannot_omit_original&#91;count2-end-False-original2&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/frontend/test_solid_pattern_validation.py::test_feature_grid_cannot_omit_original&#91;count3-end-True-original3&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/frontend/test_solid_pattern_validation.py::test_feature_grid_cannot_omit_original&#91;count4-center-False-original4&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/frontend/test_solid_pattern_validation.py::test_feature_grid_cannot_omit_original&#91;count5-center-True-original5&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/frontend/test_solid_pattern_validation.py::test_feature_grid_cannot_omit_original&#91;count6-alignment6-reverse6-original6&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/frontend/test_solid_pattern_validation.py::test_feature_grid_cannot_omit_original&#91;count7-center-False-original7&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |

Test: **[TEST-SOLPAT-ROW-OMISSION-INVALID](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/unit/frontend/test_solid_pattern_validation.py#L151)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_solid_pattern_validation.py::test_row_omission_rejects_seed_and_invalid_indices&#91;circular-center-True--120-1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/frontend/test_solid_pattern_validation.py::test_row_omission_rejects_seed_and_invalid_indices&#91;circular-start-False--360-3&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/frontend/test_solid_pattern_validation.py::test_row_omission_rejects_seed_and_invalid_indices&#91;linear-center-True-360-2&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/frontend/test_solid_pattern_validation.py::test_row_omission_rejects_seed_and_invalid_indices&#91;linear-start-False-360-0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/frontend/test_solid_pattern_validation.py::test_row_omission_rejects_seed_and_invalid_indices&#91;path-start-False-360-0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-solpat-omission-edit" "Omission edit" "Forge native" "ok" "6 passed" >}}

Omit two complete instances of a rectangular hole or hole-plus-chamfer pattern in start, mixed and centered/reversed grids; save, reopen, shrink both counts, edit both pitches and restore.

**Acceptance criteria**

- Initial native skip slots match independently derived physical positions, including reversed and even-centered axes.
- One closed plate has the exact surviving bore and optional bevel stations, independent volume and unchanged outside bounds after every edit and reopen.
- An inactive exclusion is restored at its original logical offset when the count increases, without moving or modifying other instances.

Verification ID: `VER-SOLPAT-OMISSION-EDIT`

Verifies: [`SPEC-SOLPAT-OMISSION`](#spec-solpat-omission), [`BKS-SC-SOLPAT-OMISSION`](#bks-sc-solpat-omission), [`SPEC-SOLPAT-EDIT`](#spec-solpat-edit)

Owner: integration.forge

Test: **[TEST-SOLPAT-OMISSION-EDIT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/integration/forge/test_direct_hole_pattern_native.py#L204)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_direct_hole_pattern_native.py::test_feature_grid_omission_saved_edits&#91;False-center&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-1/tests/backend.xml) |
| tests/integration/forge/test_direct_hole_pattern_native.py::test_feature_grid_omission_saved_edits&#91;False-mixed&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-1/tests/backend.xml) |
| tests/integration/forge/test_direct_hole_pattern_native.py::test_feature_grid_omission_saved_edits&#91;False-start&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-1/tests/backend.xml) |
| tests/integration/forge/test_direct_hole_pattern_native.py::test_feature_grid_omission_saved_edits&#91;True-center&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-1/tests/backend.xml) |
| tests/integration/forge/test_direct_hole_pattern_native.py::test_feature_grid_omission_saved_edits&#91;True-mixed&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-1/tests/backend.xml) |
| tests/integration/forge/test_direct_hole_pattern_native.py::test_feature_grid_omission_saved_edits&#91;True-start&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-1/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-solpat-alternative-cut" "Alternative cut" "Forge native" "ok" "2 passed" >}}

Repeat a countersunk hole or positioned subtractive revolve in a rectangular grid and edit saved placement, pitches and radius.

**Acceptance criteria**

- One closed receiver has four exact bore centers, independent volume, cylindrical wall areas and unchanged bounds.
- Countersink cones occur only at the four expected stations, with independently derived apex heights and adjustable recess size.
- One target-bound native seed and one feature pattern are used, not separate bodies or combines.

Verification ID: `VER-SOLPAT-ALTERNATIVE-CUT`

Verifies: [`SPEC-SOLPAT-SOURCE`](#spec-solpat-source), [`BKS-SC-SOLPAT-FEATURE`](#bks-sc-solpat-feature), [`SPEC-SOLPAT-EDIT`](#spec-solpat-edit)

Owner: integration.forge

Test: **[TEST-SOLPAT-ALTERNATIVE-CUT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/integration/forge/test_direct_hole_pattern_native.py#L333)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_direct_hole_pattern_native.py::test_alternative_rectangular_cut_saved_edits&#91;countersink&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-1/tests/backend.xml) |
| tests/integration/forge/test_direct_hole_pattern_native.py::test_alternative_rectangular_cut_saved_edits&#91;revolve&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-1/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-solpat-rim-edit" "Rim edit" "Forge native" "ok" "1 passed" >}}

Select a named hole's top rim in the presence of an unrelated hole, then repeat the hole and bevel and edit saved parameters.

**Acceptance criteria**

- Exactly one seed rim is selected; four beveled bores and one unchanged unrelated bore have exact positions, radii, surface areas and independent volume.
- Saved placement, diameter, thickness, pitch and bevel edits preserve the selected rim geometry and outside bounds.

Verification ID: `VER-SOLPAT-RIM-EDIT`

Verifies: [`SPEC-SOLPAT-RIM`](#spec-solpat-rim), [`BKS-SC-SOLPAT-RIM`](#bks-sc-solpat-rim), [`SPEC-SOLPAT-EDIT`](#spec-solpat-edit)

Owner: integration.forge

Test: **[TEST-SOLPAT-RIM-EDIT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/integration/forge/test_direct_hole_pattern_native.py#L461)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_direct_hole_pattern_native.py::test_semantic_hole_rim_group_saved_edits | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-1/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-solpat-worktop" "Worktop" "integration.extended" "pending" "1 omitted" >}}

Construct a worktop-size plate with 51 beveled dog holes, eight slots and four corner chamfers; save, reopen and edit dimensions.

**Acceptance criteria**

- One closed receiver has exact independent volume, bounds, 51 cylindrical bores with top bevels, 51 corresponding conical faces and 16 unchanged semicircular slot caps.
- One Hole and one rim modifier are repeated together; the twelve reserved diagonal grid positions are omitted, and the slot and corner features remain separate.
- Saved thickness, bore diameter, bevel and pitch edits preserve these measurements.

Verification ID: `VER-SOLPAT-WORKTOP`

Verifies: [`SPEC-SOLPAT-RIM`](#spec-solpat-rim), [`SPEC-SOLPAT-GROUP`](#spec-solpat-group), [`SPEC-SOLPAT-OMISSION`](#spec-solpat-omission), [`SPEC-SOLPAT-EDIT`](#spec-solpat-edit)

Owner: integration.extended

Test: **[TEST-SOLPAT-WORKTOP](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/integration/extended/test_worktop_feature_pattern_native.py#L9)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/extended/test_worktop_feature_pattern_native.py::test_worktop_group_and_slot_geometry | omitted |

{{< /forge-record >}}

{{< forge-record "ver-solpat-modes-edit" "Modes edit" "Forge native" "ok" "12 passed" >}}

Repeat a hole and its bevel or round, together or as a separate modifier pattern, along a line, around an axis and along a turning path. Select the original rim by its named hole and edit saved parameters.

**Acceptance criteria**

- One closed receiver has exact bore locations and independently calculated modified volume, sharp lower rims and enlarged upper rims for every station.
- Feature group and modifier-only patterns retain exactly their intended source identities, including after count or pitch edits.
- No fixed point picks, repeated Python cuts or body copies are used.

Verification ID: `VER-SOLPAT-MODES-EDIT`

Verifies: [`SPEC-SOLPAT-SOURCE`](#spec-solpat-source), [`SPEC-SOLPAT-MODIFIER`](#spec-solpat-modifier), [`SPEC-SOLPAT-GROUP`](#spec-solpat-group), [`SPEC-SOLPAT-RIM`](#spec-solpat-rim), [`BKS-SC-SOLPAT-MODIFIER`](#bks-sc-solpat-modifier), [`BKS-SC-SOLPAT-GROUP`](#bks-sc-solpat-group), [`SPEC-SOLPAT-EDIT`](#spec-solpat-edit)

Owner: integration.forge

Test: **[TEST-SOLPAT-MODES-EDIT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/integration/forge/test_modifier_pattern_modes_native.py#L14)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_modifier_pattern_modes_native.py::test_modifier_modes_saved_edits&#91;False-chamfer-circular&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-3/tests/backend.xml) |
| tests/integration/forge/test_modifier_pattern_modes_native.py::test_modifier_modes_saved_edits&#91;False-chamfer-linear&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-3/tests/backend.xml) |
| tests/integration/forge/test_modifier_pattern_modes_native.py::test_modifier_modes_saved_edits&#91;False-chamfer-path&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-3/tests/backend.xml) |
| tests/integration/forge/test_modifier_pattern_modes_native.py::test_modifier_modes_saved_edits&#91;False-fillet-circular&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-3/tests/backend.xml) |
| tests/integration/forge/test_modifier_pattern_modes_native.py::test_modifier_modes_saved_edits&#91;False-fillet-linear&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-3/tests/backend.xml) |
| tests/integration/forge/test_modifier_pattern_modes_native.py::test_modifier_modes_saved_edits&#91;False-fillet-path&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-3/tests/backend.xml) |
| tests/integration/forge/test_modifier_pattern_modes_native.py::test_modifier_modes_saved_edits&#91;True-chamfer-circular&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-3/tests/backend.xml) |
| tests/integration/forge/test_modifier_pattern_modes_native.py::test_modifier_modes_saved_edits&#91;True-chamfer-linear&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-3/tests/backend.xml) |
| tests/integration/forge/test_modifier_pattern_modes_native.py::test_modifier_modes_saved_edits&#91;True-chamfer-path&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-3/tests/backend.xml) |
| tests/integration/forge/test_modifier_pattern_modes_native.py::test_modifier_modes_saved_edits&#91;True-fillet-circular&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-3/tests/backend.xml) |
| tests/integration/forge/test_modifier_pattern_modes_native.py::test_modifier_modes_saved_edits&#91;True-fillet-linear&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-3/tests/backend.xml) |
| tests/integration/forge/test_modifier_pattern_modes_native.py::test_modifier_modes_saved_edits&#91;True-fillet-path&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-3/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-solpat-group-scope" "Group scope" "Backend unit" "ok" "5 passed" >}}

Plan grouped sources containing a direct join or a multi-command cut.

**Acceptance criteria**

- A non-rectangular additive group, incomplete earlier join group or unsupported composite tool is rejected during backend translation.
- An immediate rectangular box or cylinder join and earlier direct cut bind two distinct target-bound commands in timeline order. This criterion verifies command planning, not measured geometry.

Verification ID: `VER-SOLPAT-GROUP-SCOPE`

Verifies: [`BKS-SC-SOLPAT-GROUP`](#bks-sc-solpat-group), [`BKS-SC-SOLPAT-ADDITIVE`](#bks-sc-solpat-additive)

Owner: unit.backend

Test: **[TEST-SOLPAT-GROUP-ADDITIVE-PLAN](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/unit/backend/solidcraft/test_applied_pattern_plans.py#L292)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_applied_pattern_plans.py::test_group_binds_supported_immediate_join&#91;box&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_applied_pattern_plans.py::test_group_binds_supported_immediate_join&#91;cylinder&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |

Test: **[TEST-SOLPAT-GROUP-ADDITIVE-SCOPE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/unit/backend/solidcraft/test_unqualified_pattern_sources.py#L83)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_unqualified_pattern_sources.py::test_group_cannot_bypass_additive_scope&#91;earlier-cylinder&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_unqualified_pattern_sources.py::test_group_cannot_bypass_additive_scope&#91;linear-cylinder&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |

Test: **[TEST-SOLPAT-GROUP-COMPOSED-SCOPE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/unit/backend/solidcraft/test_unqualified_pattern_sources.py#L124)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_unqualified_pattern_sources.py::test_group_rejects_unsupported_composite_tool | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-solpat-row-omission-edit" "Row omission edit" "Forge native" "ok" "8 passed" >}}

Repeat a single hole or hole with entry chamfer using centered reversed linear, negative full circular, reversed partial circular and closed turning path patterns. Omit two positions and save, reopen, reduce and restore count, and edit pitch or angle.

**Acceptance criteria**

- One closed plate has the exact surviving bore centers, independent volume and unchanged outside bounds.
- Each group retains the complete bore and chamfer or omits both; single-hole patterns retain sharp rims.
- SolidCraft receives the expected copy numbers and retains excluded steps across saved edits and reopen.

Verification ID: `VER-SOLPAT-ROW-OMISSION-EDIT`

Verifies: [`SPEC-SOLPAT-OMISSION`](#spec-solpat-omission), [`BKS-SC-SOLPAT-OMISSION`](#bks-sc-solpat-omission), [`SPEC-SOLPAT-EDIT`](#spec-solpat-edit)

Owner: integration.forge

Test: **[TEST-SOLPAT-ROW-OMISSION-EDIT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/integration/forge/test_modifier_pattern_modes_native.py#L158)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_modifier_pattern_modes_native.py::test_row_omission_saved_edits&#91;False-closed-path&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-3/tests/backend.xml) |
| tests/integration/forge/test_modifier_pattern_modes_native.py::test_row_omission_saved_edits&#91;False-full-circle&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-3/tests/backend.xml) |
| tests/integration/forge/test_modifier_pattern_modes_native.py::test_row_omission_saved_edits&#91;False-partial-circle&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-3/tests/backend.xml) |
| tests/integration/forge/test_modifier_pattern_modes_native.py::test_row_omission_saved_edits&#91;False-row&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-3/tests/backend.xml) |
| tests/integration/forge/test_modifier_pattern_modes_native.py::test_row_omission_saved_edits&#91;True-closed-path&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-3/tests/backend.xml) |
| tests/integration/forge/test_modifier_pattern_modes_native.py::test_row_omission_saved_edits&#91;True-full-circle&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-3/tests/backend.xml) |
| tests/integration/forge/test_modifier_pattern_modes_native.py::test_row_omission_saved_edits&#91;True-partial-circle&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-3/tests/backend.xml) |
| tests/integration/forge/test_modifier_pattern_modes_native.py::test_row_omission_saved_edits&#91;True-row&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-3/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-solpat-omission-plan" "Omission plan" "Backend unit" "ok" "10 passed" >}}

Translate neutral feature patterns with fixed initial omission indices in all four modes.

**Acceptance criteria**

- The expected original-inclusive copy numbers agree for alignment, reversal, signed angular ordering and path travel order. The original is never excluded.

Verification ID: `VER-SOLPAT-OMISSION-PLAN`

Verifies: [`BKS-SC-SOLPAT-OMISSION`](#bks-sc-solpat-omission)

Owner: unit.backend

Test: **[TEST-SOLPAT-OMISSION-PLAN](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/unit/backend/solidcraft/test_applied_pattern_plans.py#L351)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_applied_pattern_plans.py::test_pattern_omission_command_numbers&#91;circular-4-center-True--120-indices7-slots7&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_applied_pattern_plans.py::test_pattern_omission_command_numbers&#91;circular-4-start-False--360-indices4-slots4&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_applied_pattern_plans.py::test_pattern_omission_command_numbers&#91;circular-4-start-False-360-indices3-slots3&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_applied_pattern_plans.py::test_pattern_omission_command_numbers&#91;circular-5-center-False-120-indices5-slots5&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_applied_pattern_plans.py::test_pattern_omission_command_numbers&#91;circular-5-center-True-120-indices6-slots6&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_applied_pattern_plans.py::test_pattern_omission_command_numbers&#91;linear-4-center-True-360-indices1-slots1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_applied_pattern_plans.py::test_pattern_omission_command_numbers&#91;linear-4-end-True-360-indices2-slots2&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_applied_pattern_plans.py::test_pattern_omission_command_numbers&#91;linear-5-center-False-360-indices0-slots0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_applied_pattern_plans.py::test_pattern_omission_command_numbers&#91;path-4-start-False-360-indices8-slots8&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_applied_pattern_plans.py::test_pattern_omission_command_numbers&#91;rectangular-4-center-True-360-indices9-slots9&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-solpat-sheet-omission" "Sheet omission" "Backend unit" "ok" "1 passed" >}}

Plan an ordinary rectangular sheet cut pattern with and without an omitted position.

**Acceptance criteria**

- The existing sheet cut pattern generates a plan on the same sheet; the omission is rejected before CAD execution.

Verification ID: `VER-SOLPAT-SHEET-OMISSION`

Verifies: [`SPEC-SOLPAT-OMISSION`](#spec-solpat-omission)

Owner: unit.backend

Test: **[TEST-SOLPAT-SHEET-OMISSION](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/unit/backend/solidcraft/test_applied_pattern_plans.py#L407)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_applied_pattern_plans.py::test_sheet_feature_pattern_rejects_omission_before_execution | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-solpat-recursive-ir" "Recursive ir" "Frontend unit" "ok" "8 passed" >}}

Select an earlier same-body pattern or mirror through each public pattern mode.

**Acceptance criteria**

- One exact prior repeat snapshot and canonical operation offset are retained; its seed is not substituted.

Verification ID: `VER-SOLPAT-RECURSIVE-IR`

Verifies: [`SPEC-SOLPAT-RECURSIVE`](#spec-solpat-recursive), [`SPEC-SOLPAT-GROUP`](#spec-solpat-group)

Owner: unit.frontend

Test: **[TEST-SOLPAT-RECURSIVE-IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/unit/frontend/test_recursive_feature_composition.py#L22)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_recursive_feature_composition.py::test_recursive_pattern_selects_exact_repeat&#91;circular-mirror&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/frontend/test_recursive_feature_composition.py::test_recursive_pattern_selects_exact_repeat&#91;circular-pattern&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/frontend/test_recursive_feature_composition.py::test_recursive_pattern_selects_exact_repeat&#91;linear-mirror&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/frontend/test_recursive_feature_composition.py::test_recursive_pattern_selects_exact_repeat&#91;linear-pattern&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/frontend/test_recursive_feature_composition.py::test_recursive_pattern_selects_exact_repeat&#91;path-mirror&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/frontend/test_recursive_feature_composition.py::test_recursive_pattern_selects_exact_repeat&#91;path-pattern&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/frontend/test_recursive_feature_composition.py::test_recursive_pattern_selects_exact_repeat&#91;rectangular-mirror&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/frontend/test_recursive_feature_composition.py::test_recursive_pattern_selects_exact_repeat&#91;rectangular-pattern&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-solpat-recursive-members" "Recursive members" "Frontend unit" "ok" "4 passed" >}}

Select copies alone or explicitly include the original cut and modifier.

**Acceptance criteria**

- Exact original and repeat membership is represented by distinct timeline-ordered references.

Verification ID: `VER-SOLPAT-RECURSIVE-MEMBERS`

Verifies: [`SPEC-SOLPAT-RECURSIVE`](#spec-solpat-recursive)

Owner: unit.frontend

Test: **[TEST-SOLPAT-RECURSIVE-MEMBERS](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/unit/frontend/test_recursive_feature_composition.py#L61)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_recursive_feature_composition.py::test_recursive_mirror_membership_is_explicit&#91;False-mirror&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/frontend/test_recursive_feature_composition.py::test_recursive_mirror_membership_is_explicit&#91;False-pattern&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/frontend/test_recursive_feature_composition.py::test_recursive_mirror_membership_is_explicit&#91;True-mirror&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/frontend/test_recursive_feature_composition.py::test_recursive_mirror_membership_is_explicit&#91;True-pattern&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-solpat-recursive-plan" "Recursive plan" "Backend unit" "ok" "4 passed" >}}

Plan a repeat of an earlier pattern or mirror.

**Acceptance criteria**

- The prior repeat command is the single exact source on the receiver, with no tool bodies or implicit seed.

Verification ID: `VER-SOLPAT-RECURSIVE-PLAN`

Verifies: [`BKS-SC-SOLPAT-RECURSIVE`](#bks-sc-solpat-recursive)

Owner: unit.backend

Test: **[TEST-SOLPAT-RECURSIVE-PLAN](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/unit/backend/solidcraft/test_applied_pattern_plans.py#L453)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_applied_pattern_plans.py::test_recursive_repeat_plan_binds_prior_command&#91;mirror-mirror&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_applied_pattern_plans.py::test_recursive_repeat_plan_binds_prior_command&#91;mirror-pattern&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_applied_pattern_plans.py::test_recursive_repeat_plan_binds_prior_command&#91;pattern-mirror&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_applied_pattern_plans.py::test_recursive_repeat_plan_binds_prior_command&#91;pattern-pattern&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-solpat-recursive-response" "Recursive response" "Backend unit" "ok" "6 passed" >}}

Execute recursively selected repeats with independently controlled feature replies.

**Acceptance criteria**

- The observed repeat name is used; malformed identity or name is rejected before the next operation. Simulated evidence only.

Verification ID: `VER-SOLPAT-RECURSIVE-RESPONSE`

Verifies: [`BKS-SC-SOLPAT-RECURSIVE`](#bks-sc-solpat-recursive)

Owner: unit.backend

Test: **[TEST-SOLPAT-RECURSIVE-RESPONSE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/unit/backend/solidcraft/test_feature_mirror_response.py#L131)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_feature_mirror_response.py::test_recursive_mirror_binds_observed_repeat_name&#91;None-mirror&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_feature_mirror_response.py::test_recursive_mirror_binds_observed_repeat_name&#91;None-pattern&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_feature_mirror_response.py::test_recursive_mirror_binds_observed_repeat_name&#91;id-mirror&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_feature_mirror_response.py::test_recursive_mirror_binds_observed_repeat_name&#91;id-pattern&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_feature_mirror_response.py::test_recursive_mirror_binds_observed_repeat_name&#91;name-mirror&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_feature_mirror_response.py::test_recursive_mirror_binds_observed_repeat_name&#91;name-pattern&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-solpat-recursive-geometry" "Recursive geometry" "SolidCraft native" "ok" "10 passed" >}}

Repeat a finished bore through nested pattern and mirror combinations, including an omitted member, and edit saved dimensions.

**Acceptance criteria**

- Exact independent bore stations, one closed receiver, bounds, volume and enlarged upper rims with sharp lower rims agree after execution, reopen and parameter edits. One seed hole remains; no extra tool or body removal is generated.

Verification ID: `VER-SOLPAT-RECURSIVE-GEOMETRY`

Verifies: [`SPEC-SOLPAT-RECURSIVE`](#spec-solpat-recursive), [`BKS-SC-SOLPAT-RECURSIVE`](#bks-sc-solpat-recursive)

Owner: integration.backend.solidcraft

Test: **[TEST-SOLPAT-RECURSIVE-GEOMETRY](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/integration/backend/solidcraft/test_adapter_feature_pattern.py#L166)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_feature_pattern.py::test_adapter_recursive_feature_group&#91;circular&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-3/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_feature_pattern.py::test_adapter_recursive_feature_group&#91;complete&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-3/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_feature_pattern.py::test_adapter_recursive_feature_group&#91;linear&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-3/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_feature_pattern.py::test_adapter_recursive_feature_group&#91;mirror-copies&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-3/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_feature_pattern.py::test_adapter_recursive_feature_group&#91;mirror-mirror&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-3/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_feature_pattern.py::test_adapter_recursive_feature_group&#91;mirror-seed&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-3/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_feature_pattern.py::test_adapter_recursive_feature_group&#91;path&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-3/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_feature_pattern.py::test_adapter_recursive_feature_group&#91;pattern-mirror&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-3/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_feature_pattern.py::test_adapter_recursive_feature_group&#91;rectangular&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-3/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_feature_pattern.py::test_adapter_recursive_feature_group&#91;suppressed&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-3/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-solpat-recursive-empty" "Recursive empty" "SolidCraft native" "ok" "4 passed" >}}

Repeat a count-one pattern or a fully omitted generated set by mirror or pattern, save, reopen, grow count and restore.

**Acceptance criteria**

- Initially and after restoration only the seed bore exists. Growth generates exactly the non-omitted copies and their nested repetitions; one closed receiver, exact bore centers, independent volume and rim topology agree.

Verification ID: `VER-SOLPAT-RECURSIVE-EMPTY`

Verifies: [`SPEC-SOLPAT-RECURSIVE`](#spec-solpat-recursive), [`SPEC-SOLPAT-COUNT-ONE`](#spec-solpat-count-one), [`SPEC-SOLPAT-OMISSION`](#spec-solpat-omission), [`BKS-SC-SOLPAT-RECURSIVE`](#bks-sc-solpat-recursive)

Owner: integration.backend.solidcraft

Test: **[TEST-SOLPAT-RECURSIVE-EMPTY](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/integration/backend/solidcraft/test_adapter_feature_pattern.py#L340)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_feature_pattern.py::test_adapter_empty_repeat_preserves_seed&#91;mirror-False&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-3/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_feature_pattern.py::test_adapter_empty_repeat_preserves_seed&#91;mirror-True&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-3/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_feature_pattern.py::test_adapter_empty_repeat_preserves_seed&#91;pattern-False&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-3/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_feature_pattern.py::test_adapter_empty_repeat_preserves_seed&#91;pattern-True&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-3/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-solpat-span-plan" "Span plan" "Backend unit" "ok" "10 passed" >}}

Plan a composed cut and modifier through all four pattern modes and feature mirror with both selection orders.

**Acceptance criteria**

- Two logical references bind the same three target-bound command indices in timeline order; no tool bodies are emitted.

Verification ID: `VER-SOLPAT-SPAN-PLAN`

Verifies: [`SPEC-SOLPAT-SPAN`](#spec-solpat-span), [`BKS-SC-SOLPAT-SPAN`](#bks-sc-solpat-span)

Owner: unit.backend

Test: **[TEST-SOLPAT-SPAN-PLAN](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/unit/backend/solidcraft/test_multi_command_feature_spans.py#L29)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_multi_command_feature_spans.py::test_composite_cut_and_modifier_preserve_complete_span&#91;False-circular&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_multi_command_feature_spans.py::test_composite_cut_and_modifier_preserve_complete_span&#91;False-linear&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_multi_command_feature_spans.py::test_composite_cut_and_modifier_preserve_complete_span&#91;False-mirror&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_multi_command_feature_spans.py::test_composite_cut_and_modifier_preserve_complete_span&#91;False-path&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_multi_command_feature_spans.py::test_composite_cut_and_modifier_preserve_complete_span&#91;False-rectangular&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_multi_command_feature_spans.py::test_composite_cut_and_modifier_preserve_complete_span&#91;True-circular&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_multi_command_feature_spans.py::test_composite_cut_and_modifier_preserve_complete_span&#91;True-linear&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_multi_command_feature_spans.py::test_composite_cut_and_modifier_preserve_complete_span&#91;True-mirror&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_multi_command_feature_spans.py::test_composite_cut_and_modifier_preserve_complete_span&#91;True-path&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_multi_command_feature_spans.py::test_composite_cut_and_modifier_preserve_complete_span&#91;True-rectangular&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-solpat-additive-group-plan" "Additive group plan" "Backend unit" "ok" "6 passed" >}}

Plan an explicitly selected cylinder, box or detached extrusion join, cut and modifier group.

**Acceptance criteria**

- Rectangular pattern and feature mirror bind exactly the join, cut and modifier on the same receiver, with no tool bodies.

Verification ID: `VER-SOLPAT-ADDITIVE-GROUP-PLAN`

Verifies: [`SPEC-SOLPAT-SPAN`](#spec-solpat-span), [`BKS-SC-SOLPAT-SPAN`](#bks-sc-solpat-span)

Owner: unit.backend

Test: **[TEST-SOLPAT-ADDITIVE-GROUP-PLAN](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/unit/backend/solidcraft/test_multi_command_feature_spans.py#L88)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_multi_command_feature_spans.py::test_dependent_additive_group_preserves_join_cut_modifier&#91;box-mirror&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_multi_command_feature_spans.py::test_dependent_additive_group_preserves_join_cut_modifier&#91;box-rectangular&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_multi_command_feature_spans.py::test_dependent_additive_group_preserves_join_cut_modifier&#91;cylinder-mirror&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_multi_command_feature_spans.py::test_dependent_additive_group_preserves_join_cut_modifier&#91;cylinder-rectangular&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_multi_command_feature_spans.py::test_dependent_additive_group_preserves_join_cut_modifier&#91;extrude-mirror&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_multi_command_feature_spans.py::test_dependent_additive_group_preserves_join_cut_modifier&#91;extrude-rectangular&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-solpat-span-geometry" "Span geometry" "SolidCraft native" "ok" "6 passed" >}}

Repeat a complete two-cutter span with one dependent upper rim chamfer through all four pattern modes and feature mirror; edit saved dimensions and reopen. Repeat and mirror a consuming non-Draft extrusion cut and its own exact row.

**Acceptance criteria**

- One closed receiver has exact independent bore stations, volume, bounds, cylinder areas, upper chamfer locations and sharp lower rims. Each span member is bound by its distinct observed feature name.

Verification ID: `VER-SOLPAT-SPAN-GEOMETRY`

Verifies: [`SPEC-SOLPAT-SPAN`](#spec-solpat-span), [`BKS-SC-SOLPAT-SPAN`](#bks-sc-solpat-span), [`SPEC-SOLPAT-EDIT`](#spec-solpat-edit)

Owner: integration.backend.solidcraft

Test: **[TEST-SOLPAT-SPAN-GEOMETRY](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/integration/backend/solidcraft/test_adapter_feature_spans.py#L98)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_feature_spans.py::test_composite_span_geometry&#91;circular&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-1/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_feature_spans.py::test_composite_span_geometry&#91;linear&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-1/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_feature_spans.py::test_composite_span_geometry&#91;mirror&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-1/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_feature_spans.py::test_composite_span_geometry&#91;path&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-1/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_feature_spans.py::test_composite_span_geometry&#91;rectangular&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-1/tests/backend.xml) |

Test: **[TEST-SOLPAT-CONSUMING-CUT-ROW-MIRROR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/integration/backend/solidcraft/test_adapter_feature_spans.py#L499)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_feature_spans.py::test_consuming_extrusion_cut_and_its_row_mirror | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-1/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-solpat-additive-group-geometry" "Additive group geometry" "SolidCraft native" "ok" "9 passed" >}}

Repeat a cylinder join followed by a through cut and rim chamfer, and equivalent box and detached extrusion join/cut groups, with rectangular pattern and feature mirror; save, reopen and edit dimensions. Check earlier direct join, immediate single join mirror and cut-then-join history separately.

**Acceptance criteria**

- One closed receiver has two raised annuli with exact bore stations, cylinder areas, conical rim locations, independent volume and bounds; all three observed feature names are bound in order. Other producer groups retain both posts and bore stations with independently calculated volume. Earlier join and immediate mirror select only the intended feature.

Verification ID: `VER-SOLPAT-ADDITIVE-GROUP-GEOMETRY`

Verifies: [`SPEC-SOLPAT-SPAN`](#spec-solpat-span), [`BKS-SC-SOLPAT-SPAN`](#bks-sc-solpat-span), [`SPEC-SOLPAT-EDIT`](#spec-solpat-edit)

Owner: integration.backend.solidcraft

Test: **[TEST-SOLPAT-ADDITIVE-GROUP-GEOMETRY](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/integration/backend/solidcraft/test_adapter_feature_spans.py#L222)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_feature_spans.py::test_dependent_join_cut_span_geometry&#91;mirror&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-1/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_feature_spans.py::test_dependent_join_cut_span_geometry&#91;rectangular&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-1/tests/backend.xml) |

Test: **[TEST-SOLPAT-ADDITIVE-GROUP-GENERIC](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/integration/backend/solidcraft/test_adapter_feature_spans.py#L332)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_feature_spans.py::test_dependent_non_cylinder_group_geometry&#91;box-mirror&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-1/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_feature_spans.py::test_dependent_non_cylinder_group_geometry&#91;box-rectangular&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-1/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_feature_spans.py::test_dependent_non_cylinder_group_geometry&#91;extrude-mirror&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-1/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_feature_spans.py::test_dependent_non_cylinder_group_geometry&#91;extrude-rectangular&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-1/tests/backend.xml) |

Test: **[TEST-SOLPAT-ADDITIVE-HISTORY](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/integration/backend/solidcraft/test_adapter_feature_spans.py#L419)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_feature_spans.py::test_direct_join_history_geometry&#91;cut-then-join&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-1/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_feature_spans.py::test_direct_join_history_geometry&#91;earlier-join&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-1/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_feature_spans.py::test_direct_join_history_geometry&#91;single-mirror&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-1/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-solpat-span-response" "Span response" "Backend unit" "ok" "4 passed" >}}

Execute a logical two-cut span and modifier through controlled transport replies.

**Acceptance criteria**

- All three distinct observed names bind in original command order; malformed second cut identity or name or missing modifier name fails before the repeat. This is simulated evidence.

Verification ID: `VER-SOLPAT-SPAN-RESPONSE`

Verifies: [`BKS-SC-SOLPAT-SPAN`](#bks-sc-solpat-span)

Owner: unit.backend

Test: **[TEST-SOLPAT-SPAN-RESPONSE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/unit/backend/solidcraft/test_feature_mirror_response.py#L258)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_feature_mirror_response.py::test_mirror_complete_logical_span_binds_all_observed_features&#91;None&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_feature_mirror_response.py::test_mirror_complete_logical_span_binds_all_observed_features&#91;modifier-name&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_feature_mirror_response.py::test_mirror_complete_logical_span_binds_all_observed_features&#91;second-id&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_feature_mirror_response.py::test_mirror_complete_logical_span_binds_all_observed_features&#91;second-name&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-cut-rim-plan" "Rim plan" "Source integration" "ok" "4 passed" >}}

Plan a named slot cut rim with an unrelated earlier or later hole and either edge modifier.

**Acceptance criteria**

- Preserve the typed operation selector and bind only the exact named target-bound cut command index.

Verification ID: `VER-CUT-RIM-PLAN`

Verifies: [`SPEC-CUT-RIM`](#spec-cut-rim), [`BKS-SC-CUT-RIM`](#bks-sc-cut-rim)

Owner: integration.source

Test: **[TEST-CUT-RIM-PLAN](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/integration/source/test_named_cut_rim_plan.py#L20)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/source/test_named_cut_rim_plan.py::test_named_cut_rim_binds_exact_operation&#91;False-chamfer&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/integration.xml) |
| tests/integration/source/test_named_cut_rim_plan.py::test_named_cut_rim_binds_exact_operation&#91;False-fillet&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/integration.xml) |
| tests/integration/source/test_named_cut_rim_plan.py::test_named_cut_rim_binds_exact_operation&#91;True-chamfer&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/integration.xml) |
| tests/integration/source/test_named_cut_rim_plan.py::test_named_cut_rim_binds_exact_operation&#91;True-fillet&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/integration.xml) |

{{< /forge-record >}}

{{< forge-record "ver-cut-rim-invalid" "Rim invalid" "Frontend unit" "ok" "4 passed" >}}

Request a missing, suppressed, duplicate or copied receiver name.

**Acceptance criteria**

- Reject the unavailable name before registering a modifier.

Verification ID: `VER-CUT-RIM-INVALID`

Verifies: [`SPEC-CUT-RIM`](#spec-cut-rim)

Owner: unit.frontend

Test: **[TEST-CUT-RIM-INVALID](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/unit/frontend/test_named_cut_rim_intent.py#L19)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_named_cut_rim_intent.py::test_cut_rim_rejects_unavailable_name&#91;copied&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/frontend/test_named_cut_rim_intent.py::test_cut_rim_rejects_unavailable_name&#91;duplicate&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/frontend/test_named_cut_rim_intent.py::test_cut_rim_rejects_unavailable_name&#91;missing&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/frontend/test_named_cut_rim_intent.py::test_cut_rim_rejects_unavailable_name&#91;suppressed&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-cut-rim-topology" "Rim topology" "Backend unit" "ok" "4 passed" >}}

Observe four generated slot walls and upper/lower, unrelated and outer adjacencies with controlled faces and edges.

**Acceptance criteria**

- Select exactly four upper indices; stale or inexact generated faces and ambiguous cap fail closed.

Verification ID: `VER-CUT-RIM-TOPOLOGY`

Verifies: [`SPEC-CUT-RIM`](#spec-cut-rim), [`BKS-SC-CUT-RIM`](#bks-sc-cut-rim)

Owner: unit.backend

Test: **[TEST-CUT-RIM-TOPOLOGY](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/unit/backend/solidcraft/test_named_cut_rims.py#L35)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_named_cut_rims.py::test_slot_topology_selects_four_exact_upper_edges&#91;None&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_named_cut_rims.py::test_slot_topology_selects_four_exact_upper_edges&#91;ambiguous&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_named_cut_rims.py::test_slot_topology_selects_four_exact_upper_edges&#91;inexact&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_named_cut_rims.py::test_slot_topology_selects_four_exact_upper_edges&#91;stale&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-cut-rim-geometry" "Rim geometry" "Forge native" "ok" "4 passed" >}}

Execute the named slot cut with chamfer or fillet alone or as eight finished slots via linear pattern and two feature mirrors; save, reopen and edit dimensions.

**Acceptance criteria**

- Exact four seed edge indices, independently calculated volume, bounds, cap stations, cylindrical areas, expanded upper arcs, independent chamfer or fillet surface areas and sharp lower rims agree. One unrelated through bore stays sharp. No fixed coordinate picks, duplicate tools or extra bodies.

Verification ID: `VER-CUT-RIM-GEOMETRY`

Verifies: [`SPEC-CUT-RIM`](#spec-cut-rim), [`BKS-SC-CUT-RIM`](#bks-sc-cut-rim), [`SPEC-SOLPAT-RECURSIVE`](#spec-solpat-recursive), [`SPEC-SOLPAT-EDIT`](#spec-solpat-edit)

Owner: integration.forge

Test: **[TEST-CUT-RIM-GEOMETRY](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/integration/forge/test_named_cut_rims_geometry.py#L57)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_named_cut_rims_geometry.py::test_named_cut_rim_saved_geometry&#91;False-chamfer&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-3/tests/backend.xml) |
| tests/integration/forge/test_named_cut_rims_geometry.py::test_named_cut_rim_saved_geometry&#91;False-fillet&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-3/tests/backend.xml) |
| tests/integration/forge/test_named_cut_rims_geometry.py::test_named_cut_rim_saved_geometry&#91;True-chamfer&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-3/tests/backend.xml) |
| tests/integration/forge/test_named_cut_rims_geometry.py::test_named_cut_rim_saved_geometry&#91;True-fillet&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-3/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-solpat-combined-worktop" "Combined worktop" "Forge native" "ok" "1 passed" >}}

Build a component with a bottom datum, corner chamfers, a revolved lead-in bore pattern and a diagonal named slot cut with a grouped chamfer, pattern and two mirrors. Place a linked rotated occurrence, edit saved dimensions and reopen.

**Acceptance criteria**

- Both placements retain independently calculated volume, bounds, exact bore and slot wall and cone stations, bevel areas, rim lengths and picked bevel heights. The slot repetition binds only the selected observed operation identities in order, and both placements share one definition.

Verification ID: `VER-SOLPAT-COMBINED-WORKTOP`

Verifies: [`SPEC-SOLPAT-GROUP`](#spec-solpat-group), [`SPEC-SOLPAT-RECURSIVE`](#spec-solpat-recursive), [`SPEC-SOLPAT-EDIT`](#spec-solpat-edit), [`SPEC-CUT-RIM`](#spec-cut-rim), [`BKS-SC-SOLPAT-RECURSIVE`](#bks-sc-solpat-recursive), [`BKS-SC-CUT-RIM`](#bks-sc-cut-rim)

Owner: integration.forge

Test: **[TEST-SOLPAT-COMBINED-WORKTOP](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/integration/forge/test_combined_worktop_geometry.py#L11)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_combined_worktop_geometry.py::test_combined_worktop_saved_geometry | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-3/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-draft-repeat-plan" "Repeat plan" "Backend unit" "ok" "2 passed" >}}

Plan direct detached drafted join repetition and cut-row mirror with both source orders.

**Acceptance criteria**

- Only the actual consuming Combine and, for mirror, its own exact row feature are selected on the same receiver.

Verification ID: `VER-DRAFT-REPEAT-PLAN`

Verifies: [`SPEC-DRAFT-REPEAT-JOIN`](#spec-draft-repeat-join), `SPEC-DRAFT-REPEAT-MIRROR`, [`BKS-SC-DRAFT-REPEAT-JOIN`](#bks-sc-draft-repeat-join), `BKS-SC-DRAFT-REPEAT-MIRROR`

Owner: unit.backend

Test: **[TEST-DRAFT-REPEAT-PLAN](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/unit/backend/solidcraft/test_drafted_tool_repeat_plan.py#L38)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_drafted_tool_repeat_plan.py::test_drafted_repeat_uses_exact_consuming_feature&#91;cut&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_drafted_tool_repeat_plan.py::test_drafted_repeat_uses_exact_consuming_feature&#91;join&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-draft-repeat-scope" "Repeat scope" "Backend unit" "ok" "9 passed" >}}

Plan an earlier join, other pattern modes and unsupported mirror selections.

**Acceptance criteria**

- Unsupported cases are refused before SolidCraft execution; existing applied source eligibility remains unchanged.

Verification ID: `VER-DRAFT-REPEAT-SCOPE`

Verifies: [`BKS-SC-DRAFT-REPEAT-JOIN`](#bks-sc-draft-repeat-join), `BKS-SC-DRAFT-REPEAT-MIRROR`

Owner: unit.backend

Test: **[TEST-DRAFT-REPEAT-SCOPE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/unit/backend/solidcraft/test_drafted_tool_repeat_plan.py#L82)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_drafted_tool_repeat_plan.py::test_drafted_join_rejects_unqualified_repeat&#91;center&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_drafted_tool_repeat_plan.py::test_drafted_join_rejects_unqualified_repeat&#91;earlier&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_drafted_tool_repeat_plan.py::test_drafted_join_rejects_unqualified_repeat&#91;omit&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_drafted_tool_repeat_plan.py::test_drafted_join_rejects_unqualified_repeat&#91;rectangular&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_drafted_tool_repeat_plan.py::test_drafted_join_rejects_unqualified_repeat&#91;reverse&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |

Test: **[TEST-DRAFT-MIRROR-SCOPE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/unit/backend/solidcraft/test_drafted_tool_repeat_plan.py#L120)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_drafted_tool_repeat_plan.py::test_drafted_cut_mirror_requires_exact_own_row&#91;cut-only&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_drafted_tool_repeat_plan.py::test_drafted_cut_mirror_requires_exact_own_row&#91;nondefault&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_drafted_tool_repeat_plan.py::test_drafted_cut_mirror_requires_exact_own_row&#91;other-plane&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_drafted_tool_repeat_plan.py::test_drafted_cut_mirror_requires_exact_own_row&#91;other-repeat&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-draft-repeat-join-geometry" "Repeat join geometry" "SolidCraft native" "ok" "2 passed" >}}

Execute immediate drafted join rows initially at count one and three; edit count, pitch and angle and reopen.

**Acceptance criteria**

- The exact consuming Combine name is selected; the closed stock, unrelated body, all sections and analytic volume agree through edits.

Verification ID: `VER-DRAFT-REPEAT-JOIN-GEOMETRY`

Verifies: [`SPEC-DRAFT-REPEAT-JOIN`](#spec-draft-repeat-join), [`BKS-SC-DRAFT-REPEAT-JOIN`](#bks-sc-draft-repeat-join), [`SPEC-SOLPAT-EDIT`](#spec-solpat-edit), [`SPEC-SOLPAT-COUNT-ONE`](#spec-solpat-count-one)

Owner: integration.backend.solidcraft

Test: **[TEST-DRAFT-JOIN-REPEAT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/integration/backend/solidcraft/test_adapter_drafted_tool_repeat.py#L17)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_drafted_tool_repeat.py::test_drafted_join_repeat&#91;1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-4/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_drafted_tool_repeat.py::test_drafted_join_repeat&#91;3&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-4/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-draft-repeat-public" "Repeat public" "Forge native" "ok" "2 passed" >}}

Execute parameter-dependent named Path2D socket and key with applied row and mirror inside a component owner.

**Acceptance criteria**

- One closed receiver per owner has all original and generated measured sections and independent volume through saved count, pitch, ratio and dimension edits.

Verification ID: `VER-DRAFT-REPEAT-PUBLIC`

Verifies: [`SPEC-DRAFT-REPEAT-JOIN`](#spec-draft-repeat-join), `SPEC-DRAFT-REPEAT-MIRROR`, [`BKS-SC-DRAFT-REPEAT-JOIN`](#bks-sc-draft-repeat-join), `BKS-SC-DRAFT-REPEAT-MIRROR`

Owner: integration.forge

Test: **[TEST-DRAFT-REPEAT-PUBLIC](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/integration/forge/test_public_drafted_tool_repeat.py#L80)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_public_drafted_tool_repeat.py::test_public_drafted_tool_repeat&#91;key&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-2/tests/backend.xml) |
| tests/integration/forge/test_public_drafted_tool_repeat.py::test_public_drafted_tool_repeat&#91;socket&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-2/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-solpat-complete-set-lifetime" "Complete set lifetime" "Backend unit" "ok" "9 passed" >}}

Resolve owner-local complete results after transfer, removal, recreation, copy and invalid transitions.

**Acceptance criteria**

- Retain the ordered complete current set and independent feature history; reject missing, empty, absent, partially consumed and stale operands.
- Equal opaque handles in different owners remain independent; invalid transitions preserve existing results and feature bindings.

Verification ID: `VER-SOLPAT-COMPLETE-SET-LIFETIME`

Verifies: [`SPEC-SOLPAT-COMPLETE-SET`](#spec-solpat-complete-set)

Owner: unit.backend

Test: **[TEST-SOLPAT-COMPLETE-SET-ORDER](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/unit/backend/core/test_shared_backend_execution.py#L427)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/core/test_shared_backend_execution.py::test_complete_operand_preserves_order_and_requires_every_member | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |

Test: **[TEST-SOLPAT-COMPLETE-SET-STALE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/unit/backend/core/test_shared_backend_execution.py#L458)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/core/test_shared_backend_execution.py::test_complete_operand_rejects_stale_result_with_live_names&#91;partial-recreated&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/backend/core/test_shared_backend_execution.py::test_complete_operand_rejects_stale_result_with_live_names&#91;recreated&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/backend/core/test_shared_backend_execution.py::test_complete_operand_rejects_stale_result_with_live_names&#91;retained&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |

Test: **[TEST-SOLPAT-COMPLETE-SET-OWNER](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/unit/backend/core/test_shared_backend_execution.py#L494)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/core/test_shared_backend_execution.py::test_complete_operand_is_independent_of_handle_type_and_owner | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |

Test: **[TEST-SOLPAT-COMPLETE-SET-EMPTY](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/unit/backend/core/test_shared_backend_execution.py#L518)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/core/test_shared_backend_execution.py::test_empty_and_no_result_are_not_complete_operands | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |

Test: **[TEST-SOLPAT-COMPLETE-SET-ATOMIC](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/unit/backend/core/test_shared_backend_execution.py#L540)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/core/test_shared_backend_execution.py::test_failed_transfer_preserves_complete_set | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |

Test: **[TEST-SOLPAT-COMPLETE-SET-COPY](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/unit/backend/core/test_shared_backend_execution.py#L560)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/core/test_shared_backend_execution.py::test_nonconsuming_copy_preserves_complete_source | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |

Test: **[TEST-SOLPAT-COMPLETE-SET-HISTORY](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/unit/backend/core/test_shared_backend_execution.py#L576)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/core/test_shared_backend_execution.py::test_bound_feature_history_is_not_a_material_operand | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-solpat-complete-set-plan" "Complete set plan" "Backend unit" "ok" "20 passed" >}}

Plan the supported ordinary nested pattern and independently invalid or out-of-scope source uses.

**Acceptance criteria**

- The exact earlier producer is the complete operand, including at count one; neutral serialization and ordinary source selection are unchanged.
- Scalar continuation, unsupported repeat modes, component-local scope, duplicate authored uses and unsupported annotations are rejected before execution.

Verification ID: `VER-SOLPAT-COMPLETE-SET-PLAN`

Verifies: [`SPEC-SOLPAT-COMPLETE-SET`](#spec-solpat-complete-set), [`BKS-SC-SOLPAT-COMPLETE-SET`](#bks-sc-solpat-complete-set)

Owner: unit.backend

Test: **[TEST-SOLPAT-COMPLETE-SET-PLAN](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/unit/backend/solidcraft/test_complete_set_contract.py#L42)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_complete_set_contract.py::test_complete_set_plan_keeps_ordinary_source_and_terminal_scalar_policy&#91;1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_complete_set_contract.py::test_complete_set_plan_keeps_ordinary_source_and_terminal_scalar_policy&#91;2&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |

Test: **[TEST-SOLPAT-COMPLETE-SET-SCOPE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/unit/backend/solidcraft/test_complete_set_contract.py#L105)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_complete_set_contract.py::test_complete_set_repeat_quantity_and_scope&#91;center-False&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_complete_set_contract.py::test_complete_set_repeat_quantity_and_scope&#91;higher-count-True&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_complete_set_contract.py::test_complete_set_repeat_quantity_and_scope&#91;negative-angle-True&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_complete_set_contract.py::test_complete_set_repeat_quantity_and_scope&#91;partial-angle-True&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_complete_set_contract.py::test_complete_set_repeat_quantity_and_scope&#91;reverse-False&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_complete_set_contract.py::test_complete_set_repeat_quantity_and_scope&#91;wrong-axis-False&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |

Test: **[TEST-SOLPAT-COMPLETE-SET-SYMBOLIC](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/unit/backend/solidcraft/test_complete_set_contract.py#L137)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_complete_set_contract.py::test_complete_set_plan_preserves_symbolic_outer_quantities | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |

Test: **[TEST-SOLPAT-COMPLETE-SET-EXCLUSIVE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/unit/backend/solidcraft/test_complete_set_contract.py#L268)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_complete_set_contract.py::test_complete_set_rejects_independent_authored_source&#91;copy&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_complete_set_contract.py::test_complete_set_rejects_independent_authored_source&#91;face&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_complete_set_contract.py::test_complete_set_rejects_independent_authored_source&#91;owner&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_complete_set_contract.py::test_complete_set_rejects_independent_authored_source&#91;producer-root&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_complete_set_contract.py::test_complete_set_rejects_independent_authored_source&#91;second-consumer&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_complete_set_contract.py::test_complete_set_rejects_independent_authored_source&#91;seed-root&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |

Test: **[TEST-SOLPAT-COMPLETE-SET-INDEPENDENT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/unit/backend/solidcraft/test_complete_set_contract.py#L296)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_complete_set_contract.py::test_equal_independent_sets_have_distinct_authored_identity | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |

Test: **[TEST-SOLPAT-COMPLETE-SET-ANNOTATION](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/unit/backend/solidcraft/test_complete_set_contract.py#L315)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_complete_set_contract.py::test_complete_set_rejects_named_or_annotated_results&#91;appearance-producer&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_complete_set_contract.py::test_complete_set_rejects_named_or_annotated_results&#91;appearance-repeat&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_complete_set_contract.py::test_complete_set_rejects_named_or_annotated_results&#91;name-producer&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_complete_set_contract.py::test_complete_set_rejects_named_or_annotated_results&#91;name-repeat&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-solpat-complete-set-effect" "Complete set effect" "Backend unit" "ok" "16 passed" >}}

Validate complete-set repeat responses against independent body inventories and exact producer binding.

**Acceptance criteria**

- Transfer all retained members in source order and add exactly the requested copies without modifying unrelated bodies.
- Reject missing or additional inventory, foreign or duplicate members, incorrect effects and invalid feature identity.

Verification ID: `VER-SOLPAT-COMPLETE-SET-EFFECT`

Verifies: [`BKS-SC-SOLPAT-COMPLETE-SET`](#bks-sc-solpat-complete-set)

Owner: unit.backend

Test: **[TEST-SOLPAT-COMPLETE-SET-EFFECT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/unit/backend/solidcraft/test_complete_set_contract.py#L192)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_complete_set_contract.py::test_complete_set_transition_transfers_all_members_and_not_the_sentinel | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |

Test: **[TEST-SOLPAT-COMPLETE-SET-INVALID-EFFECT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/unit/backend/solidcraft/test_complete_set_contract.py#L233)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_complete_set_contract.py::test_complete_set_rejects_inexact_effects&#91;patch0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_complete_set_contract.py::test_complete_set_rejects_inexact_effects&#91;patch10&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_complete_set_contract.py::test_complete_set_rejects_inexact_effects&#91;patch11&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_complete_set_contract.py::test_complete_set_rejects_inexact_effects&#91;patch1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_complete_set_contract.py::test_complete_set_rejects_inexact_effects&#91;patch2&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_complete_set_contract.py::test_complete_set_rejects_inexact_effects&#91;patch3&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_complete_set_contract.py::test_complete_set_rejects_inexact_effects&#91;patch4&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_complete_set_contract.py::test_complete_set_rejects_inexact_effects&#91;patch5&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_complete_set_contract.py::test_complete_set_rejects_inexact_effects&#91;patch6&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_complete_set_contract.py::test_complete_set_rejects_inexact_effects&#91;patch7&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_complete_set_contract.py::test_complete_set_rejects_inexact_effects&#91;patch8&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_complete_set_contract.py::test_complete_set_rejects_inexact_effects&#91;patch9&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |

Test: **[TEST-SOLPAT-COMPLETE-SET-INVALID-BINDING](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/unit/backend/solidcraft/test_complete_set_contract.py#L247)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_complete_set_contract.py::test_invalid_set_binding_or_membership_is_rejected&#91;members0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_complete_set_contract.py::test_invalid_set_binding_or_membership_is_rejected&#91;members1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/backend/solidcraft/test_complete_set_contract.py::test_invalid_set_binding_or_membership_is_rejected&#91;members2&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-solpat-complete-set-edit" "Complete set edit" "SolidCraft native" "ok" "7 passed" >}}

Repeat a complete rectangular body set around Z and edit saved source counts, pitches, dimensions, outer count and signed angular extent.

**Acceptance criteria**

- Exact closed body counts, centers, bounds and independent volumes agree for count one, growth, shrink, restoration and saved reopening.
- The exact observed producer is selected; asymmetric bore orientations, independent sets, sentinel and component ownership remain correct.

Verification ID: `VER-SOLPAT-COMPLETE-SET-EDIT`

Verifies: [`SPEC-SOLPAT-COMPLETE-SET`](#spec-solpat-complete-set), [`BKS-SC-SOLPAT-COMPLETE-SET`](#bks-sc-solpat-complete-set), [`SPEC-SOLPAT-EDIT`](#spec-solpat-edit)

Owner: integration.backend.solidcraft

Test: **[TEST-SOLPAT-COMPLETE-SET-EDIT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/integration/backend/solidcraft/test_adapter_complete_set_replay.py#L19)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_complete_set_replay.py::test_adapter_complete_set_count_replay&#91;initial0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-1/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_complete_set_replay.py::test_adapter_complete_set_count_replay&#91;initial1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-1/tests/backend.xml) |

Test: **[TEST-SOLPAT-COMPLETE-SET-INDEPENDENT-EDIT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/integration/backend/solidcraft/test_adapter_complete_set_replay.py#L175)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_complete_set_replay.py::test_independent_complete_set_replays | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-1/tests/backend.xml) |

Test: **[TEST-SOLPAT-COMPLETE-SET-ORIENTATION](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/integration/backend/solidcraft/test_adapter_complete_set_replay.py#L281)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_complete_set_replay.py::test_complete_set_replays_asymmetric_cut_seed&#91;False&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-1/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_complete_set_replay.py::test_complete_set_replays_asymmetric_cut_seed&#91;True&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-1/tests/backend.xml) |

Test: **[TEST-SOLPAT-COMPLETE-SET-GROUPS](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/integration/backend/solidcraft/test_adapter_complete_set_replay.py#L399)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_complete_set_replay.py::test_root_complete_set_preserves_completed_groups | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-1/tests/backend.xml) |

Test: **[TEST-SOLPAT-COMPLETE-SET-OUTER-EDIT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/integration/backend/solidcraft/test_adapter_complete_set_replay.py#L512)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_complete_set_replay.py::test_complete_set_replays_symbolic_outer_quantities | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-1/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-solpat-complete-set-public" "Complete set public" "Forge native" "ok" "2 passed" >}}

Author ordinary rectangular and circular composition through the existing public Shape methods.

**Acceptance criteria**

- The public model retains ordinary neutral pattern intent, no explicit applied-feature selection or backend identity.
- Exact physical centers, volumes and body counts agree through saved count and dimension edits.

Verification ID: `VER-SOLPAT-COMPLETE-SET-PUBLIC`

Verifies: [`SPEC-SOLPAT-COMPLETE-SET`](#spec-solpat-complete-set), [`SPEC-SOLPAT-EDIT`](#spec-solpat-edit)

Owner: integration.forge

Test: **[TEST-SOLPAT-COMPLETE-SET-PUBLIC](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/integration/forge/test_public_complete_set_replay.py#L13)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_public_complete_set_replay.py::test_public_complete_set_pattern | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-4/tests/backend.xml) |

Test: **[TEST-SOLPAT-COMPLETE-SET-PUBLIC-OUTER](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/integration/forge/test_public_complete_set_replay.py#L97)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_public_complete_set_replay.py::test_public_complete_set_symbolic_outer | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-4/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-pat-linear-extent-ir" "Linear extent ir" "Legacy unit" "ok" "10 passed" >}}

Author equivalent body, applied cut and sketch rows with literal and symbolic counts and extents.

**Acceptance criteria**

- Retain authored extent, scalar units and exact original-inclusive count, with no synthesized spacing field in the command.
- Invalid quantities and ambiguous distance choices are refused; count one resolves the original without dividing by zero.

Verification ID: `VER-PAT-LINEAR-EXTENT-IR`

Verifies: [`SPEC-SOLPAT-LINEAR-EXTENT`](#spec-solpat-linear-extent), `SPEC-SKPAT-LINEAR-EXTENT`, [`BKS-SC-SOLPAT-LINEAR-EXTENT`](#bks-sc-solpat-linear-extent), `BKS-SC-SKPAT-LINEAR-EXTENT`

Owner: unit.legacy

Test: **[TEST-PAT-LINEAR-EXTENT-IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/unit/test_linear_extent.py#L14)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/test_linear_extent.py::test_shared_linear_extent_contract&#91;False-1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/test_linear_extent.py::test_shared_linear_extent_contract&#91;False-4&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/test_linear_extent.py::test_shared_linear_extent_contract&#91;True-1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/test_linear_extent.py::test_shared_linear_extent_contract&#91;True-4&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |

Test: **[TEST-PAT-LINEAR-EXTENT-INVALID](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/unit/test_linear_extent.py#L74)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/test_linear_extent.py::test_distance_exclusivity_and_validation&#91;arguments0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/test_linear_extent.py::test_distance_exclusivity_and_validation&#91;arguments1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/test_linear_extent.py::test_distance_exclusivity_and_validation&#91;arguments2&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/test_linear_extent.py::test_distance_exclusivity_and_validation&#91;arguments3&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/test_linear_extent.py::test_distance_exclusivity_and_validation&#91;arguments4&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |

Test: **[TEST-PAT-LINEAR-EXTENT-GRID](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/unit/test_linear_extent.py#L102)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/test_linear_extent.py::test_extent_grid_collapsed_axes | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-pat-linear-extent-replay" "Linear extent replay" "SolidCraft native" "ok" "6 passed" >}}

Build body, sketch and applied cut rows at count one, save, reopen, edit count and extent and restore.

**Acceptance criteria**

- Start and centered reverse rows have independently expected first-to-last stations, exact source and retained identities.
- Count 1 to 4 to 3 to 1 to 4 and extent edits preserve closed body volumes, unaffected witnesses and surviving sketch slot identities.
- The existing command uses count_extent with named count and extent, not a frozen spacing.

Verification ID: `VER-PAT-LINEAR-EXTENT-REPLAY`

Verifies: [`BKS-SC-SOLPAT-LINEAR-EXTENT`](#bks-sc-solpat-linear-extent), `BKS-SC-SKPAT-LINEAR-EXTENT`

Owner: integration.backend.solidcraft

Test: **[TEST-PAT-LINEAR-EXTENT-REPLAY](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/integration/backend/solidcraft/test_adapter_linear_extent.py#L23)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_linear_extent.py::test_adapter_count_extent_original_only_replay&#91;False-body&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-2/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_linear_extent.py::test_adapter_count_extent_original_only_replay&#91;False-sketch&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-2/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_linear_extent.py::test_adapter_count_extent_original_only_replay&#91;True-body&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-2/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_linear_extent.py::test_adapter_count_extent_original_only_replay&#91;True-sketch&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-2/tests/backend.xml) |

Test: **[TEST-PAT-LINEAR-EXTENT-CUT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/integration/backend/solidcraft/test_adapter_linear_extent.py#L162)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_linear_extent.py::test_adapter_count_extent_applied_cut_replay&#91;False&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-2/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_linear_extent.py::test_adapter_count_extent_applied_cut_replay&#91;True&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-2/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-pat-linear-distances-ir" "Linear distances ir" "Legacy unit" "ok" "20 passed" >}}

Author equivalent cyclic and derived-count rows; inspect initial stations and commands.

**Acceptance criteria**

- Preserve exact authored distance fields and scalar units, original-inclusive quantity and initial observed profile index mapping.
- Reject invalid combinations, unused invalid gaps, out-of-span pitches and excessive quantity.

Verification ID: `VER-PAT-LINEAR-DISTANCES-IR`

Verifies: [`SPEC-SOLPAT-LINEAR-DISTANCES`](#spec-solpat-linear-distances), `SPEC-SKPAT-LINEAR-DISTANCES`, [`BKS-SC-SOLPAT-LINEAR-DISTANCES`](#bks-sc-solpat-linear-distances), `BKS-SC-SKPAT-LINEAR-DISTANCES`

Owner: unit.legacy

Test: **[TEST-PAT-LINEAR-DISTANCES-IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/unit/test_linear_extent.py#L183)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/test_linear_extent.py::test_linear_distance_modes&#91;arguments0-start-False-stations0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/test_linear_extent.py::test_linear_distance_modes&#91;arguments1-center-True-stations1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/test_linear_extent.py::test_linear_distance_modes&#91;arguments2-start-False-stations2&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/test_linear_extent.py::test_linear_distance_modes&#91;arguments3-end-False-stations3&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/test_linear_extent.py::test_linear_distance_modes&#91;arguments4-center-True-stations4&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/test_linear_extent.py::test_linear_distance_modes&#91;arguments5-start-False-stations5&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |

Test: **[TEST-PAT-LINEAR-DISTANCES-INVALID](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/unit/test_linear_extent.py#L261)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/test_linear_extent.py::test_invalid_linear_distance_modes&#91;arguments0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/test_linear_extent.py::test_invalid_linear_distance_modes&#91;arguments10&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/test_linear_extent.py::test_invalid_linear_distance_modes&#91;arguments11&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/test_linear_extent.py::test_invalid_linear_distance_modes&#91;arguments12&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/test_linear_extent.py::test_invalid_linear_distance_modes&#91;arguments1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/test_linear_extent.py::test_invalid_linear_distance_modes&#91;arguments2&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/test_linear_extent.py::test_invalid_linear_distance_modes&#91;arguments3&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/test_linear_extent.py::test_invalid_linear_distance_modes&#91;arguments4&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/test_linear_extent.py::test_invalid_linear_distance_modes&#91;arguments5&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/test_linear_extent.py::test_invalid_linear_distance_modes&#91;arguments6&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/test_linear_extent.py::test_invalid_linear_distance_modes&#91;arguments7&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/test_linear_extent.py::test_invalid_linear_distance_modes&#91;arguments8&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/test_linear_extent.py::test_invalid_linear_distance_modes&#91;arguments9&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |

Test: **[TEST-PAT-LINEAR-DISTANCES-SYMBOLIC](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/unit/test_linear_extent.py#L278)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/test_linear_extent.py::test_linear_distance_parameters | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-pat-linear-distances-replay" "Linear distances replay" "SolidCraft native" "ok" "7 passed" >}}

Measure body, applied cut and sketch rows through saved edits.

**Acceptance criteria**

- Exact independent stations, closed volumes, surviving curve identity and unaffected witnesses agree after distance edits, growth, shrink and reopening.
- Existing feature omission remains attached to its logical placement; the wire retains authored expressions rather than generated count or offsets.

Verification ID: `VER-PAT-LINEAR-DISTANCES-REPLAY`

Verifies: [`BKS-SC-SOLPAT-LINEAR-DISTANCES`](#bks-sc-solpat-linear-distances), `BKS-SC-SKPAT-LINEAR-DISTANCES`, [`SPEC-SOLPAT-LINEAR-EXTENT`](#spec-solpat-linear-extent)

Owner: integration.backend.solidcraft

Test: **[TEST-PAT-LINEAR-DISTANCES-REPLAY](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/integration/backend/solidcraft/test_adapter_linear_extent.py#L405)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_linear_extent.py::test_adapter_linear_distance_replay&#91;body-count_list&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-2/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_linear_extent.py::test_adapter_linear_distance_replay&#91;body-spacing_extent&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-2/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_linear_extent.py::test_adapter_linear_distance_replay&#91;cut-count_extent&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-2/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_linear_extent.py::test_adapter_linear_distance_replay&#91;cut-count_list&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-2/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_linear_extent.py::test_adapter_linear_distance_replay&#91;cut-spacing_extent&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-2/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_linear_extent.py::test_adapter_linear_distance_replay&#91;sketch-count_list&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-2/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_linear_extent.py::test_adapter_linear_distance_replay&#91;sketch-spacing_extent&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-2/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-pat-rectangular-distances-ir" "Rectangular distances ir" "Legacy unit" "ok" "29 passed" >}}

Author all four-by-four distance choices and inspect exact commands and observed grid binding.

**Acceptance criteria**

- Independent literal stations and cardinalities agree; each command contains only the authored fields for each direction.
- Invalid combinations, excess initial product and original omission are refused; scalar pitch broadcast remains compatible.
- Both nonuniform axes map to exact observed identities and reject ambiguous or off-grid positions.

Verification ID: `VER-PAT-RECTANGULAR-DISTANCES-IR`

Verifies: [`SPEC-SOLPAT-RECTANGULAR-DISTANCES`](#spec-solpat-rectangular-distances), `SPEC-SKPAT-RECTANGULAR-DISTANCES`, [`BKS-SC-SOLPAT-RECTANGULAR-DISTANCES`](#bks-sc-solpat-rectangular-distances), `BKS-SC-SKPAT-RECTANGULAR-DISTANCES`

Owner: unit.legacy

Test: **[TEST-PAT-RECTANGULAR-DISTANCES-IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/unit/test_rectangular_distances.py#L31)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/test_rectangular_distances.py::test_independent_rectangular_modes&#91;y0-x0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/test_rectangular_distances.py::test_independent_rectangular_modes&#91;y0-x1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/test_rectangular_distances.py::test_independent_rectangular_modes&#91;y0-x2&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/test_rectangular_distances.py::test_independent_rectangular_modes&#91;y0-x3&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/test_rectangular_distances.py::test_independent_rectangular_modes&#91;y1-x0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/test_rectangular_distances.py::test_independent_rectangular_modes&#91;y1-x1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/test_rectangular_distances.py::test_independent_rectangular_modes&#91;y1-x2&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/test_rectangular_distances.py::test_independent_rectangular_modes&#91;y1-x3&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/test_rectangular_distances.py::test_independent_rectangular_modes&#91;y2-x0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/test_rectangular_distances.py::test_independent_rectangular_modes&#91;y2-x1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/test_rectangular_distances.py::test_independent_rectangular_modes&#91;y2-x2&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/test_rectangular_distances.py::test_independent_rectangular_modes&#91;y2-x3&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/test_rectangular_distances.py::test_independent_rectangular_modes&#91;y3-x0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/test_rectangular_distances.py::test_independent_rectangular_modes&#91;y3-x1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/test_rectangular_distances.py::test_independent_rectangular_modes&#91;y3-x2&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/test_rectangular_distances.py::test_independent_rectangular_modes&#91;y3-x3&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |

Test: **[TEST-PAT-RECTANGULAR-DISTANCES-INVALID](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/unit/test_rectangular_distances.py#L117)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/test_rectangular_distances.py::test_invalid_rectangular_distances&#91;kwargs0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/test_rectangular_distances.py::test_invalid_rectangular_distances&#91;kwargs1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/test_rectangular_distances.py::test_invalid_rectangular_distances&#91;kwargs2&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/test_rectangular_distances.py::test_invalid_rectangular_distances&#91;kwargs3&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/test_rectangular_distances.py::test_invalid_rectangular_distances&#91;kwargs4&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/test_rectangular_distances.py::test_invalid_rectangular_distances&#91;kwargs5&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/test_rectangular_distances.py::test_invalid_rectangular_distances&#91;kwargs6&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/test_rectangular_distances.py::test_invalid_rectangular_distances&#91;kwargs7&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/test_rectangular_distances.py::test_invalid_rectangular_distances&#91;kwargs8&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |
| tests/unit/test_rectangular_distances.py::test_invalid_rectangular_distances&#91;kwargs9&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |

Test: **[TEST-PAT-RECTANGULAR-DISTANCES-SYMBOLIC](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/unit/test_rectangular_distances.py#L134)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/test_rectangular_distances.py::test_rectangular_symbolic_and_shared_pitch | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |

Test: **[TEST-PAT-RECTANGULAR-DISTANCES-OMISSION](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/unit/test_rectangular_distances.py#L175)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/test_rectangular_distances.py::test_mixed_grid_original_and_omission | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |

Test: **[TEST-PAT-RECTANGULAR-DISTANCES-LIMIT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/unit/test_rectangular_distances.py#L209)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/test_rectangular_distances.py::test_exact_rectangular_product_limit | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-pat-rectangular-distances-replay" "Rectangular distances replay" "SolidCraft native" "ok" "10 passed" >}}

Measure both orders of mixed distance choices through saved edits.

**Acceptance criteria**

- Exact independent stations, body counts, bounds, volumes and unaffected witnesses agree through resize and reopening.
- Applied omissions retain logical pairs; fixed sketch profiles bind observed identities and explicit construction omission follows surviving curves.

Verification ID: `VER-PAT-RECTANGULAR-DISTANCES-REPLAY`

Verifies: [`BKS-SC-SOLPAT-RECTANGULAR-DISTANCES`](#bks-sc-solpat-rectangular-distances), `BKS-SC-SKPAT-RECTANGULAR-DISTANCES`

Owner: integration.backend.solidcraft

Test: **[TEST-PAT-RECTANGULAR-DISTANCES-REPLAY](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/integration/backend/solidcraft/test_adapter_rectangular_distances.py#L24)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_rectangular_distances.py::test_adapter_independent_rectangular_replay&#91;False-body&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-4/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_rectangular_distances.py::test_adapter_independent_rectangular_replay&#91;False-cut&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-4/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_rectangular_distances.py::test_adapter_independent_rectangular_replay&#91;False-select&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-4/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_rectangular_distances.py::test_adapter_independent_rectangular_replay&#91;False-sketch&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-4/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_rectangular_distances.py::test_adapter_independent_rectangular_replay&#91;False-suppress&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-4/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_rectangular_distances.py::test_adapter_independent_rectangular_replay&#91;True-body&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-4/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_rectangular_distances.py::test_adapter_independent_rectangular_replay&#91;True-cut&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-4/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_rectangular_distances.py::test_adapter_independent_rectangular_replay&#91;True-select&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-4/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_rectangular_distances.py::test_adapter_independent_rectangular_replay&#91;True-sketch&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-4/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_rectangular_distances.py::test_adapter_independent_rectangular_replay&#91;True-suppress&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-4/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-draft-repeat-mirror-geometry" "Repeat mirror geometry" "SolidCraft native" "ok" "2 passed" >}}

Execute a drafted cut and its immediate row mirrored together, initially count one and three, with angle, count and pitch edits and reopen.

**Acceptance criteria**

- The mirror selects the exact cut and its repeat in timeline order, retains the single closed stock, and independently measured sections and volumes agree on both sides.

Verification ID: `VER-DRAFT-REPEAT-MIRROR-GEOMETRY`

Verifies: `SPEC-DRAFT-REPEAT-MIRROR`, `BKS-SC-DRAFT-REPEAT-MIRROR`, [`SPEC-SOLPAT-EDIT`](#spec-solpat-edit)

Owner: integration.backend.solidcraft

Test: **[TEST-DRAFT-CUT-ROW-MIRROR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0e844959be2e56ce48051c6abbd6fec15f11880/tests/integration/backend/solidcraft/test_adapter_drafted_tool_repeat.py#L29)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_drafted_tool_repeat.py::test_drafted_cut_row_mirror&#91;1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-4/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_drafted_tool_repeat.py::test_drafted_cut_row_mirror&#91;3&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/151c81a7b146feb7c8a40e65ce79aea2fda0ce7a/current/step0188/native-workers/worker-4/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-details "Controlled specification references" >}}

| Identity | Contract | Refines / realizes |
| --- | --- | --- |
| [`SPEC-SOLPAT-BODY`](#spec-solpat-body) | Body | — |
| [`SPEC-SOLPAT-PLACEMENT`](#spec-solpat-placement) | Placement | — |
| [`SPEC-SOLPAT-PATH`](#spec-solpat-path) | Path | — |
| [`SPEC-SOLPAT-SOURCE`](#spec-solpat-source) | Source | — |
| [`SPEC-SOLPAT-COMPOSED`](#spec-solpat-composed) | Composed | — |
| [`SPEC-SOLPAT-EDIT`](#spec-solpat-edit) | Edit | — |
| [`SPEC-SOLPAT-ADDITIVE`](#spec-solpat-additive) | Additive | — |
| [`SPEC-SOLPAT-COUNT-ONE`](#spec-solpat-count-one) | Count one | — |
| [`SPEC-SOLPAT-MODIFIER`](#spec-solpat-modifier) | Modifier | — |
| [`SPEC-SOLPAT-GROUP`](#spec-solpat-group) | Group | — |
| [`SPEC-SOLPAT-OMISSION`](#spec-solpat-omission) | Omission | — |
| [`SPEC-SOLPAT-RIM`](#spec-solpat-rim) | Rim | — |
| [`SPEC-SOLPAT-RECURSIVE`](#spec-solpat-recursive) | Recursive | — |
| [`SPEC-SOLPAT-SPAN`](#spec-solpat-span) | Span | — |
| [`SPEC-CUT-RIM`](#spec-cut-rim) | Rim | — |
| [`SPEC-DRAFT-REPEAT-JOIN`](#spec-draft-repeat-join) | Repeat join | — |
| [`SPEC-SOLPAT-COMPLETE-SET`](#spec-solpat-complete-set) | Complete set | — |
| [`SPEC-SOLPAT-LINEAR-EXTENT`](#spec-solpat-linear-extent) | Linear extent | — |
| [`SPEC-SOLPAT-LINEAR-DISTANCES`](#spec-solpat-linear-distances) | Linear distances | — |
| [`SPEC-SOLPAT-RECTANGULAR-DISTANCES`](#spec-solpat-rectangular-distances) | Rectangular distances | — |
| [`BKS-SC-SOLPAT-BODY`](#bks-sc-solpat-body) | Body | [`SPEC-SOLPAT-BODY`](#spec-solpat-body), [`SPEC-SOLPAT-PLACEMENT`](#spec-solpat-placement), [`SPEC-SOLPAT-PATH`](#spec-solpat-path) |
| [`BKS-SC-SOLPAT-FEATURE`](#bks-sc-solpat-feature) | Feature | [`SPEC-SOLPAT-SOURCE`](#spec-solpat-source), [`SPEC-SOLPAT-EDIT`](#spec-solpat-edit) |
| [`BKS-SC-SOLPAT-COMPOSED`](#bks-sc-solpat-composed) | Composed | [`SPEC-SOLPAT-COMPOSED`](#spec-solpat-composed), [`SPEC-SOLPAT-EDIT`](#spec-solpat-edit) |
| [`BKS-SC-SOLPAT-ADDITIVE`](#bks-sc-solpat-additive) | Additive | [`SPEC-SOLPAT-ADDITIVE`](#spec-solpat-additive), [`SPEC-SOLPAT-EDIT`](#spec-solpat-edit) |
| [`BKS-SC-SOLPAT-COUNT-ONE`](#bks-sc-solpat-count-one) | Count one | [`SPEC-SOLPAT-COUNT-ONE`](#spec-solpat-count-one) |
| [`BKS-SC-SOLPAT-MODIFIER`](#bks-sc-solpat-modifier) | Modifier | [`SPEC-SOLPAT-MODIFIER`](#spec-solpat-modifier), [`SPEC-SOLPAT-EDIT`](#spec-solpat-edit) |
| [`BKS-SC-SOLPAT-GROUP`](#bks-sc-solpat-group) | Group | [`SPEC-SOLPAT-GROUP`](#spec-solpat-group), [`SPEC-SOLPAT-EDIT`](#spec-solpat-edit) |
| [`BKS-SC-SOLPAT-OMISSION`](#bks-sc-solpat-omission) | Omission | [`SPEC-SOLPAT-OMISSION`](#spec-solpat-omission), [`SPEC-SOLPAT-EDIT`](#spec-solpat-edit) |
| [`BKS-SC-SOLPAT-RIM`](#bks-sc-solpat-rim) | Rim | [`SPEC-SOLPAT-RIM`](#spec-solpat-rim) |
| [`BKS-SC-SOLPAT-RECURSIVE`](#bks-sc-solpat-recursive) | Recursive | [`SPEC-SOLPAT-RECURSIVE`](#spec-solpat-recursive), [`SPEC-SOLPAT-EDIT`](#spec-solpat-edit), [`SPEC-SOLPAT-OMISSION`](#spec-solpat-omission) |
| [`BKS-SC-SOLPAT-SPAN`](#bks-sc-solpat-span) | Span | [`SPEC-SOLPAT-SPAN`](#spec-solpat-span), [`SPEC-SOLPAT-COMPOSED`](#spec-solpat-composed), [`SPEC-SOLPAT-EDIT`](#spec-solpat-edit) |
| [`BKS-SC-CUT-RIM`](#bks-sc-cut-rim) | Rim | [`SPEC-CUT-RIM`](#spec-cut-rim) |
| [`BKS-SC-DRAFT-REPEAT-JOIN`](#bks-sc-draft-repeat-join) | Repeat join | [`SPEC-DRAFT-REPEAT-JOIN`](#spec-draft-repeat-join), [`SPEC-SOLPAT-EDIT`](#spec-solpat-edit), [`SPEC-SOLPAT-COUNT-ONE`](#spec-solpat-count-one) |
| [`BKS-SC-SOLPAT-COMPLETE-SET`](#bks-sc-solpat-complete-set) | Complete set | [`SPEC-SOLPAT-COMPLETE-SET`](#spec-solpat-complete-set), [`SPEC-SOLPAT-EDIT`](#spec-solpat-edit) |
| [`BKS-SC-SOLPAT-LINEAR-EXTENT`](#bks-sc-solpat-linear-extent) | Linear extent | [`SPEC-SOLPAT-LINEAR-EXTENT`](#spec-solpat-linear-extent) |
| [`BKS-SC-SOLPAT-LINEAR-DISTANCES`](#bks-sc-solpat-linear-distances) | Linear distances | [`SPEC-SOLPAT-LINEAR-DISTANCES`](#spec-solpat-linear-distances), [`SPEC-SOLPAT-OMISSION`](#spec-solpat-omission) |
| [`BKS-SC-SOLPAT-RECTANGULAR-DISTANCES`](#bks-sc-solpat-rectangular-distances) | Rectangular distances | [`SPEC-SOLPAT-RECTANGULAR-DISTANCES`](#spec-solpat-rectangular-distances), [`SPEC-SOLPAT-OMISSION`](#spec-solpat-omission) |

{{< /forge-details >}}

