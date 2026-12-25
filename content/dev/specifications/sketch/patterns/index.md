---
title: "Sketch patterns and mirrors"
sidebar:
  exclude: true
excludeSearch: true
---

Repeat sketch geometry along a straight row.

Snapshot **step0185** · passed (stale)

[API reference](../../../api/) · [Expected behavior](#expected-behavior) · [Verification evidence](#verification-evidence)

## Linear holes

```python
from cbpf import Axis, Box, Circle2D, Faces, Sketch

count_count = 5
pitch_mm = 20

plate = Box(120, 200, 10)
with Sketch("Linear holes", plane=plate.face(Faces.TOP)) as sketch:
    seed = Circle2D(d=8)
    sketch.linear_pattern(
        seed,
        count=count_count,
        spacing=pitch_mm,
        direction=Axis.Y,
        alignment="center",
    )

model = plate - sketch.extrude(through_all=True)
```

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/sketch_pattern_linear/model.sc) · [Geometry verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/sketch_pattern_linear/verification.json) · [Saved-edit trace](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/sketch_pattern_linear/reopen-session.json) · [Native session trace](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/sketch_pattern_linear/session.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/sketch_pattern_linear/ir.json) · [Execution evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/sketch_pattern_linear/execution.json)

![Native model preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/sketch_pattern_linear/preview.png)

## Expected behavior

| Behavior | What Forge must do |
| --- | --- |
| {{< forge-anchor "spec-skpat-source" "Source" >}} | Use earlier geometry in the same open Sketch. Linear, rectangular and circular pattern handles include the original; a mirror handle identifies reflected copies only. |
| {{< forge-anchor "spec-skpat-counts" "Counts" >}} | Pattern counts include the original. Counts and pitch can be symbolic with compatible scalar roles. A rectangular grid uses independent distance choices or shared pitch. The count may be derived from pitch and extent. |
| {{< forge-anchor "spec-skpat-alignment" "Alignment" >}} | Keep the original fixed while distributing copies along local directions using start, center or end alignment and optional reversal. Even centered counts have one extra copy on the authored direction side; reversal changes that side. |
| {{< forge-anchor "spec-skpat-circular" "Circular" >}} | Circular patterns distribute around a fixed local center. Full rotations divide the angle by count; partial rotations divide it by count minus one. |
| {{< forge-anchor "spec-skpat-mirror" "Mirror" >}} | Reflect across local X or Y and retain distinct source and reflected curves. Chained mirrors operate on the reflected-only handle, not the original again. |
| {{< forge-anchor "spec-skpat-suppression" "Suppression" >}} | Suppress selected initial generated circles in a rectangular grid, not the seed. Initial zero-based indices follow the authored local directions. Surviving instances retain their suppression across supported edits; recreated instances do not inherit it. |
| {{< forge-anchor "spec-skpat-saved" "Saved" >}} | Supported native patterns and mirrors retain associative geometry across save, reopen and parameter edits. A chained operation binds initial observed curve identities, not an automatically growing set. |
| {{< forge-anchor "spec-skpat-auto-suppression" "Auto suppression" >}} | A linear pattern with explicit auto_suppress=True still requires a valid positive original-inclusive initial count. For a final ordinary cut or eligible pre-fold sheet cut whose extrusion consumes only that original and its row, a later count of zero suppresses the applied cut and a positive count restores it. Separate mandatory cuts remain active. Do not require another public statement or count parameter. Reject mixed sketches, chains, explicit selected profiles and unsupported dependencies. Fixed positive counts need no switch. Invalid nonzero counts remain errors. |
| {{< forge-anchor "spec-skpat-linear-extent" "Linear extent" >}} | A linear sketch row accepts a positive total extent instead of spacing, with the same original-inclusive count and distance semantics as a body row. Count one retains the editable original. Preserve observed curve identity for surviving logical instances. Automatic suppression with extent is outside the initial scope. |
| {{< forge-anchor "spec-skpat-linear-distances" "Linear distances" >}} | A linear sketch row uses the same cyclic list and derived quantity semantics as the solid row. Preserve original-inclusive quantity, expression dependencies and fixed initial profile selection. Automatic suppression remains restricted to count and scalar spacing. |
| {{< forge-anchor "spec-skpat-rectangular-distances" "Rectangular distances" >}} | A rectangular sketch pattern uses the same independent distance choices and initial total quantity limit as a solid grid. Explicit circle omission binds initial observed identities; surviving circles retain construction status and recreated circles do not. Automatic suppression is unchanged. |

{{< forge-details "API definition — signatures, parameters and examples" >}}

[Standalone API Reference](../../../api/)

## API definition

Snapshot: **step0185**

Qualified source: `52c577245f57d469250b7966b433acf498e7c6de`

Qualification: **passed (stale)**

### Sketch

#### linear_pattern {#sketch-linear-pattern}

Repeat earlier geometry in the same sketch along one direction. Count includes the original and must initially evaluate to an integer from 1 to 500. Count one retains the editable original.

**Distance choices.** Use count with signed nonzero spacing, positive extent, or a cyclic spacing_list of positive gaps. Alternatively, omit count and specify positive spacing and extent to derive the number of copies. Set copy_at_end=True to add an exact endpoint when the span is not divisible by the pitch. Centered rows use half the span on each side and restart cyclic gaps at the original on each side. Distances are in millimeters and can be parameter expressions. Negative spacing reverses travel independently of reversal in the count and spacing form.

**Direction.** Use Axis.X, Axis.Y or a nonzero in-plane Vector(x, y, 0). The direction is relative to the sketch, independent of its orientation in the owning coordinate system. Use rectangular_pattern for a grid with two directions.

**Alignment.** Use start, center or end to position the original geometry within the pattern. The original stays fixed. Reversal changes the direction of the copies and the side containing the extra copy for an even centered count.

**Automatic suppression.** Set auto_suppress=True to switch off the cut made exclusively from this row when a later count change reaches zero, and restore it when the count becomes positive. The initial count must still be positive. Automatic suppression is supported only with count and scalar spacing. Supported cases are a final ordinary cut or an eligible cut on flat sheet metal before folding. Mixed sketches, chained patterns and explicit profile selections are not supported for automatic suppression.

The returned pattern includes the original geometry and its copies.


```python
sketch.linear_pattern(source, *, count=None, spacing=None, extent=None, spacing_list=None, copy_at_end=False, direction=Axis.X, alignment='start', reversed=False, auto_suppress=False)
```

**Usage**

Create one row of editable holes.

```python
from cbpf import Axis, Box, Circle2D, Faces, Sketch

count_count = 5
pitch_mm = 20

plate = Box(120, 200, 10)
with Sketch("Linear holes", plane=plate.face(Faces.TOP)) as sketch:
    seed = Circle2D(d=8)
    sketch.linear_pattern(
        seed,
        count=count_count,
        spacing=pitch_mm,
        direction=Axis.Y,
        alignment="center",
    )

model = plate - sketch.extrude(through_all=True)
```

Automatically suppress the exclusive optional row at zero.

```python
from cbpf import Axis, Box, Circle2D, Faces, Sketch, cadmath

length_mm = 250
count = cadmath.max(0, cadmath.floor((length_mm - 91.7) / 100) + 1)
plate = Box(80, length_mm, 4)
with Sketch("Optional holes", plane=plate.face(Faces.TOP)) as sketch:
    seed = Circle2D(d=4)
    sketch.linear_pattern(
        seed, count=count, spacing=100, direction=Axis.Y,
        alignment="center", auto_suppress=True,
    )
model = plate - sketch.extrude(through_all=True)
```

Distribute four circles over a fixed span of 90 mm.

```python
from cbpf import Circle2D, Sketch

with Sketch("Row") as sketch:
    seed = Circle2D(d=4)
    sketch.linear_pattern(seed, count=4, extent=90)
```

Repeat circles with a cyclic list of gaps.

```python
from cbpf import Circle2D, Sketch

with Sketch("Row") as sketch:
    seed = Circle2D(d=4)
    sketch.linear_pattern(seed, count=5, spacing_list=[10, 20, 30])
```

Fit a circle row in 80 mm with a copy at the exact end.

```python
from cbpf import Circle2D, Sketch

with Sketch("Row") as sketch:
    seed = Circle2D(d=4)
    sketch.linear_pattern(seed, spacing=30, extent=80, copy_at_end=True)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| source | Shape2D &#124; OperationReference | — | Required | Earlier geometry in this Sketch.  |
| count | Scalar &#124; None | — | None | Number including the original; omit only with spacing and extent.  |
| spacing | Scalar &#124; None | — | None | Signed nonzero pitch with count; positive pitch with extent, in mm.  |
| extent | Scalar &#124; None | — | None | Positive total first-to-last distance in mm.  |
| spacing_list | list&#91;Scalar&#93; &#124; None | — | None | Positive cyclic gaps in mm with count.  |
| copy_at_end | bool | — | False | Add the exact end position with spacing and extent.  |
| direction | [Axis](../../../api/geometry/#geometry-axis) &#124; [Vector](../../../api/geometry/#geometry-vector) | — | Axis.X | Local in-plane direction.  |
| alignment | str | — | start | Start (default), center or end position of the original.  |
| reversed | bool | — | False | Reverse the row direction.  |
| auto_suppress | bool | — | False | Suppress the exclusive applied cut when a later count becomes zero.  |

**Returns:** OperationReference. The original geometry and its copies for subsequent sketch operations.

**Complete examples**

**Linear holes**

```python
from cbpf import Axis, Box, Circle2D, Faces, Sketch

count_count = 5
pitch_mm = 20

plate = Box(120, 200, 10)
with Sketch("Linear holes", plane=plate.face(Faces.TOP)) as sketch:
    seed = Circle2D(d=8)
    sketch.linear_pattern(
        seed,
        count=count_count,
        spacing=pitch_mm,
        direction=Axis.Y,
        alignment="center",
    )

model = plate - sketch.extrude(through_all=True)
```

**Linear holes over a fixed extent**

```python
from cbpf import Axis, Box, Circle2D, Faces, Sketch

count_count = 4
extent_mm = 90

plate = Box(120, 200, 10)
with Sketch("Linear holes", plane=plate.face(Faces.TOP)) as sketch:
    seed = Circle2D(d=8)
    sketch.linear_pattern(
        seed,
        count=count_count,
        extent=extent_mm,
        direction=Axis.Y,
        alignment="center",
    )

model = plate - sketch.extrude(through_all=True)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/sketch_pattern_linear/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/sketch_pattern_linear/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/sketch_pattern_linear/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/api-examples/sketch.linear-pattern/1.json)
- [Example 2 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/api-examples/sketch.linear-pattern/2.json)

#### rectangular_pattern {#sketch-rectangular-pattern}

Create a grid of copies of earlier geometry along the sketch's local X and Y directions.

**Distance choices.** Each direction independently accepts count and signed nonzero spacing, count and positive extent, count and a cyclic list of positive gaps, or positive spacing and extent without count. Use None in a pair for an input that does not apply to that axis. A scalar spacing broadcasts to both axes. With spacing and extent, copy_at_end adds the exact endpoint if the pitch does not divide the span. Centered directions use half the span on each side for spacing and extent, and restart cyclic gaps at the original on both sides. Negative spacing reverses travel independently of reversal in the count and spacing form. All distances are in millimeters and may be expressions. Each count includes the original and the initial product must not exceed 500.

**Alignment.** Use start, center or end to position the original geometry within the pattern. The original stays fixed. Reversal changes the direction of the copies and the side containing the extra copy for an even centered count. Alignment and reversal can each be supplied once for both axes or as an X/Y pair.

**Omitting instances.** Use suppress with a list of zero-based (i, j) indices to change selected generated circles to construction geometry. Indices refer to the initial grid along the specified directions. The original circle cannot be suppressed, and a suppressed grid cannot be chained into another pattern.

Surviving instances retain their construction status when parameters change. Deleted and later recreated instances lose that status. Suppression is not a dynamic complement of the selected positions. Later pattern operations refer to the initial set of curves.

The returned pattern includes the original geometry and its copies.


```python
sketch.rectangular_pattern(source, *, count=None, spacing=None, extent=None, spacing_list=None, copy_at_end=False, alignment='start', reversed=False, suppress=None)
```

**Usage**

Create an associative rectangular sketch pattern.

```python
from cbpf import Box, Circle2D, Faces, Sketch, cadmath

width_cm = 70
margin_mm = 40
pitch_mm = 76
ny_count = 7
nx_count = cadmath.floor((width_cm - 2 * margin_mm) / pitch_mm) + 1
hole_mm = 20

plate = Box(width_cm, 540, 15)
with Sketch("Hole grid", plane=plate.face(Faces.TOP)) as sketch:
    seed = Circle2D(d=hole_mm)
    sketch.rectangular_pattern(
        seed,
        count=(nx_count, ny_count),
        spacing=pitch_mm,
        alignment="center",
    )

model = plate - sketch.extrude(through_all=True)
```

Use different distance choices in two directions.

```python
from cbpf import Circle2D, Sketch

with Sketch("Grid") as sketch:
    seed = Circle2D(d=4)
    sketch.rectangular_pattern(
        seed, count=(5, None), spacing=(None, 30),
        spacing_list=([10, 20, 30], None),
        extent=(None, 80), copy_at_end=(False, True),
    )
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| source | Shape2D &#124; OperationReference | — | Required | Earlier geometry in this Sketch.  |
| count | tuple&#91;Scalar &#124; None, Scalar &#124; None&#93; &#124; None | — | None | Original-inclusive counts; None for a derived-count direction.  |
| spacing | Scalar &#124; tuple&#91;Scalar &#124; None, Scalar &#124; None&#93; &#124; None | — | None | Shared pitch or independent pitches in mm.  |
| extent | tuple&#91;Scalar &#124; None, Scalar &#124; None&#93; &#124; None | — | None | Independent total spans in mm.  |
| spacing_list | tuple&#91;list&#91;Scalar&#93; &#124; None, list&#91;Scalar&#93; &#124; None&#93; &#124; None | — | None | Independent cyclic gap lists in mm.  |
| copy_at_end | bool &#124; tuple&#91;bool, bool&#93; | — | False | Add exact endpoints to spacing and extent directions.  |
| alignment | str &#124; tuple&#91;str, str&#93; | — | start | Shared or X/Y original alignment.  |
| reversed | bool &#124; tuple&#91;bool, bool&#93; | — | False | Shared or X/Y reversal.  |
| suppress | list&#91;tuple&#91;int, int&#93;&#93; &#124; None | — | None | Initial generated circle positions to suppress.  |

**Returns:** OperationReference. The original geometry and its copies for subsequent sketch operations.

**Complete examples**

**Create an associative rectangular sketch pattern.**

```python
from cbpf import Box, Circle2D, Faces, Sketch, cadmath

width_cm = 70
margin_mm = 40
pitch_mm = 76
ny_count = 7
nx_count = cadmath.floor((width_cm - 2 * margin_mm) / pitch_mm) + 1
hole_mm = 20

plate = Box(width_cm, 540, 15)
with Sketch("Hole grid", plane=plate.face(Faces.TOP)) as sketch:
    seed = Circle2D(d=hole_mm)
    sketch.rectangular_pattern(
        seed,
        count=(nx_count, ny_count),
        spacing=pitch_mm,
        alignment="center",
    )

model = plate - sketch.extrude(through_all=True)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/sketch_pattern_rectangular/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/sketch_pattern_rectangular/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/sketch_pattern_rectangular/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/api-examples/sketch.rectangular-pattern/1.json)

#### circular_pattern {#sketch-circular-pattern}

Create a circular pattern of earlier geometry in the same sketch. Count includes the original and must evaluate to an integer from 2 to 500. The center is a fixed local XY point; by default it is the sketch origin.

**Angle.** Specify a nonzero signed angular extent in degrees, with magnitude at most 360. For a full circle, the angle between copies is 360 degrees divided by count. For a partial circle, divide the specified extent by count minus one, so the first and last instances span the full extent. For example, four instances over 360 degrees are spaced 90 degrees apart; four over 180 degrees are spaced 60 degrees apart.

**Alignment.** Use start, center or end to position the original geometry within the pattern. The original stays fixed. Reversal changes the direction of the copies and the side containing the extra copy for an even centered count.

The returned pattern includes the original geometry and its copies.


```python
sketch.circular_pattern(source, *, count, center=None, angle=360, alignment='start', reversed=False)
```

**Usage**

Create an associative circular sketch pattern.

```python
from cbpf import Box, Circle2D, Faces, Sketch

count_count = 4
angle_deg = 360
radius_mm = 30

plate = Box(120, 120, 10)
with Sketch("Circular holes", plane=plate.face(Faces.TOP)) as sketch:
    seed = Circle2D(d=8).move(x=radius_mm)
    sketch.circular_pattern(seed, count=count_count, angle=angle_deg)

model = plate - sketch.extrude(through_all=True)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| source | Shape2D &#124; OperationReference | — | Required | Earlier geometry in this Sketch.  |
| count | Scalar | — | Required | Number of instances including the original.  |
| center | tuple&#91;float, float&#93; &#124; None | — | None | Fixed local center; omitted means origin.  |
| angle | Scalar | — | 360 | Signed angular extent in degrees.  |
| alignment | str | — | start | Source alignment.  |
| reversed | bool | — | False | Reverse direction.  |

**Returns:** OperationReference. The original geometry and its copies for subsequent sketch operations.

**Complete examples**

**Create an associative circular sketch pattern.**

```python
from cbpf import Box, Circle2D, Faces, Sketch

count_count = 4
angle_deg = 360
radius_mm = 30

plate = Box(120, 120, 10)
with Sketch("Circular holes", plane=plate.face(Faces.TOP)) as sketch:
    seed = Circle2D(d=8).move(x=radius_mm)
    sketch.circular_pattern(seed, count=count_count, angle=angle_deg)

model = plate - sketch.extrude(through_all=True)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/sketch_pattern_circular/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/sketch_pattern_circular/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/sketch_pattern_circular/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/api-examples/sketch.circular-pattern/1.json)

#### mirror {#sketch-mirror}

Reflect earlier geometry in the same sketch across its local X or Y axis. The reflected curves are linked to the source by symmetry constraints, and the original curves remain in the sketch.

The returned pattern refers only to the reflected copies. Unlike a linear, rectangular or circular pattern, it excludes the original source. Mirroring the result of an earlier mirror therefore does not mirror that earlier original again.

**Parameter changes.** When a mirror or another pattern uses an earlier pattern, it refers to that pattern's initial set of curves. Curves newly created by a later count change are not automatically included.


```python
sketch.mirror(source, axis)
```

**Usage**

Create linked reflected sketch curves.

```python
from cbpf import Axis, Box, Circle2D, Faces, Sketch

position_mm = 20
hole_mm = 8

plate = Box(100, 80, 10)
with Sketch("Mirrored holes", plane=plate.face(Faces.TOP)) as sketch:
    seed = Circle2D(d=hole_mm).move(y=position_mm)
    sketch.mirror(seed, Axis.X)

model = plate - sketch.extrude(through_all=True)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| source | Shape2D &#124; OperationReference | — | Required | Earlier geometry in this Sketch.  |
| axis | [Axis](../../../api/geometry/#geometry-axis) | — | Required | Local X or Y axis.  |

**Returns:** OperationReference. The reflected curves for subsequent sketch operations.

**Complete examples**

**Create linked reflected sketch curves.**

```python
from cbpf import Axis, Box, Circle2D, Faces, Sketch

position_mm = 20
hole_mm = 8

plate = Box(100, 80, 10)
with Sketch("Mirrored holes", plane=plate.face(Faces.TOP)) as sketch:
    seed = Circle2D(d=hole_mm).move(y=position_mm)
    sketch.mirror(seed, Axis.X)

model = plate - sketch.extrude(through_all=True)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/sketch_pattern_mirror/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/sketch_pattern_mirror/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/examples/sketch_pattern_mirror/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/api-examples/sketch.mirror/1.json)


{{< /forge-details >}}

{{< forge-details "Backend specification — how the contract is realized" >}}

#### solidcraft · Copies {#bks-sc-skpat-copies}

Bind observed native source curves and issue the appropriate associative sketch pattern or mirror command. Preserve named scalar expressions and distinguish copies from original-inclusive count.

Realizes: [`SPEC-SKPAT-SOURCE`](#spec-skpat-source), [`SPEC-SKPAT-COUNTS`](#spec-skpat-counts), [`SPEC-SKPAT-CIRCULAR`](#spec-skpat-circular), [`SPEC-SKPAT-MIRROR`](#spec-skpat-mirror)

#### solidcraft · Alignment {#bks-sc-skpat-alignment}

Translate neutral alignment to native right, center or left and preserve local direction, reversal and independent rectangular pitches.

Realizes: [`SPEC-SKPAT-ALIGNMENT`](#spec-skpat-alignment)

#### solidcraft · Suppression {#bks-sc-skpat-suppression}

Resolve initial generated circle identities by observed positions, not response order, and mark selected circles as construction geometry.

Realizes: [`SPEC-SKPAT-SUPPRESSION`](#spec-skpat-suppression)

#### solidcraft · Auto suppression {#bks-sc-skpat-auto-suppression}

Use a native conditional count expression that substitutes one only for exact zero, and existing complementary feature suppression rules bound to the observed exclusive cut. Preserve authored parameter dependencies, existing user parameter inventory and persisted cut identity on save, reopen and native edits. Do not introduce a second sketch or cut.

Realizes: [`SPEC-SKPAT-AUTO-SUPPRESSION`](#spec-skpat-auto-suppression)

#### solidcraft · Linear extent {#bks-sc-skpat-linear-extent}

Emit the existing rectangular sketch pattern with count_extent and the authored count and extent expressions. Bind the actual source curves. For initial profile selection use physical station positions; a zero-gap axis has only its original station and requires no division.

Realizes: [`SPEC-SKPAT-LINEAR-EXTENT`](#spec-skpat-linear-extent)

#### solidcraft · Linear distances {#bks-sc-skpat-linear-distances}

Emit the same authored distance choice and preserve actual source curve binding. Match initial nonuniform observed circle positions to the expected stations without inventing a pitch or a count expression.

Realizes: [`SPEC-SKPAT-LINEAR-DISTANCES`](#spec-skpat-linear-distances)

#### solidcraft · Rectangular distances {#bks-sc-skpat-rectangular-distances}

Emit independent distance choices using the existing sketch pattern command. Match observed circle centers on each authored direction to its own initial stations for selection and explicit omission.

Realizes: [`SPEC-SKPAT-RECTANGULAR-DISTANCES`](#spec-skpat-rectangular-distances), [`SPEC-SKPAT-SUPPRESSION`](#spec-skpat-suppression)

{{< /forge-details >}}

## Verification evidence

**35 verification obligations** · 11 functional specifications · 7 backend specifications

Snapshot: **step0185** · Qualification: **passed (stale)**

Qualified source: `52c577245f57d469250b7966b433acf498e7c6de`

Expand a check to see its acceptance criteria, test implementation and observed cases. A declared test is not evidence that it passed or that its assertions are sufficient.

Native runtime: solidcraft-cli 0.61.0.

[Full verification matrix](../../verification-matrix/)

{{< forge-record "ver-pat-linear-extent-ir" "Linear extent ir" "Legacy unit" "ok" "10 passed" >}}

Author equivalent body, applied cut and sketch rows with literal and symbolic counts and extents.

**Acceptance criteria**

- Retain authored extent, scalar units and exact original-inclusive count, with no synthesized spacing field in the command.
- Invalid quantities and ambiguous distance choices are refused; count one resolves the original without dividing by zero.

Verification ID: `VER-PAT-LINEAR-EXTENT-IR`

Verifies: `SPEC-SOLPAT-LINEAR-EXTENT`, [`SPEC-SKPAT-LINEAR-EXTENT`](#spec-skpat-linear-extent), `BKS-SC-SOLPAT-LINEAR-EXTENT`, [`BKS-SC-SKPAT-LINEAR-EXTENT`](#bks-sc-skpat-linear-extent)

Owner: unit.legacy

Test: **[TEST-PAT-LINEAR-EXTENT-IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/test_linear_extent.py#L14)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/test_linear_extent.py::test_shared_linear_extent_contract&#91;False-1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/test_linear_extent.py::test_shared_linear_extent_contract&#91;False-4&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/test_linear_extent.py::test_shared_linear_extent_contract&#91;True-1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/test_linear_extent.py::test_shared_linear_extent_contract&#91;True-4&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

Test: **[TEST-PAT-LINEAR-EXTENT-INVALID](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/test_linear_extent.py#L74)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/test_linear_extent.py::test_distance_exclusivity_and_validation&#91;arguments0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/test_linear_extent.py::test_distance_exclusivity_and_validation&#91;arguments1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/test_linear_extent.py::test_distance_exclusivity_and_validation&#91;arguments2&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/test_linear_extent.py::test_distance_exclusivity_and_validation&#91;arguments3&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/test_linear_extent.py::test_distance_exclusivity_and_validation&#91;arguments4&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

Test: **[TEST-PAT-LINEAR-EXTENT-GRID](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/test_linear_extent.py#L102)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/test_linear_extent.py::test_extent_grid_collapsed_axes | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-pat-linear-extent-replay" "Linear extent replay" "SolidCraft native" "ok" "6 passed" >}}

Build body, sketch and applied cut rows at count one, save, reopen, edit count and extent and restore.

**Acceptance criteria**

- Start and centered reverse rows have independently expected first-to-last stations, exact source and retained identities.
- Count 1 to 4 to 3 to 1 to 4 and extent edits preserve closed body volumes, unaffected witnesses and surviving sketch slot identities.
- The existing command uses count_extent with named count and extent, not a frozen spacing.

Verification ID: `VER-PAT-LINEAR-EXTENT-REPLAY`

Verifies: `BKS-SC-SOLPAT-LINEAR-EXTENT`, [`BKS-SC-SKPAT-LINEAR-EXTENT`](#bks-sc-skpat-linear-extent)

Owner: integration.backend.solidcraft

Test: **[TEST-PAT-LINEAR-EXTENT-REPLAY](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/backend/solidcraft/test_adapter_linear_extent.py#L23)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_linear_extent.py::test_adapter_count_extent_original_only_replay&#91;False-body&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-2/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_linear_extent.py::test_adapter_count_extent_original_only_replay&#91;False-sketch&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-2/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_linear_extent.py::test_adapter_count_extent_original_only_replay&#91;True-body&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-2/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_linear_extent.py::test_adapter_count_extent_original_only_replay&#91;True-sketch&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-2/tests/backend.xml) |

Test: **[TEST-PAT-LINEAR-EXTENT-CUT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/backend/solidcraft/test_adapter_linear_extent.py#L162)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_linear_extent.py::test_adapter_count_extent_applied_cut_replay&#91;False&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-2/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_linear_extent.py::test_adapter_count_extent_applied_cut_replay&#91;True&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-2/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-pat-linear-extent-profile" "Linear extent profile" "SolidCraft native" "ok" "2 passed" >}}

Select initial profiles of count-one and four-instance extent rows and edit the saved extent.

**Acceptance criteria**

- The exact selected disk regions retain their logical curve identities and expected bore centers and volume.
- A collapsed row resolves the original without introducing a second profile.

Verification ID: `VER-PAT-LINEAR-EXTENT-PROFILE`

Verifies: [`BKS-SC-SKPAT-LINEAR-EXTENT`](#bks-sc-skpat-linear-extent), `SPEC-PROFSEL-GRID`, `SPEC-PROFSEL-EDIT`

Owner: integration.backend.solidcraft

Test: **[TEST-PAT-LINEAR-EXTENT-PROFILE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/backend/solidcraft/test_adapter_linear_extent.py#L272)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_linear_extent.py::test_adapter_extent_selected_profiles&#91;1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-2/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_linear_extent.py::test_adapter_extent_selected_profiles&#91;4&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-2/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-pat-linear-distances-ir" "Linear distances ir" "Legacy unit" "ok" "20 passed" >}}

Author equivalent cyclic and derived-count rows; inspect initial stations and commands.

**Acceptance criteria**

- Preserve exact authored distance fields and scalar units, original-inclusive quantity and initial observed profile index mapping.
- Reject invalid combinations, unused invalid gaps, out-of-span pitches and excessive quantity.

Verification ID: `VER-PAT-LINEAR-DISTANCES-IR`

Verifies: `SPEC-SOLPAT-LINEAR-DISTANCES`, [`SPEC-SKPAT-LINEAR-DISTANCES`](#spec-skpat-linear-distances), `BKS-SC-SOLPAT-LINEAR-DISTANCES`, [`BKS-SC-SKPAT-LINEAR-DISTANCES`](#bks-sc-skpat-linear-distances)

Owner: unit.legacy

Test: **[TEST-PAT-LINEAR-DISTANCES-IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/test_linear_extent.py#L183)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/test_linear_extent.py::test_linear_distance_modes&#91;arguments0-start-False-stations0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/test_linear_extent.py::test_linear_distance_modes&#91;arguments1-center-True-stations1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/test_linear_extent.py::test_linear_distance_modes&#91;arguments2-start-False-stations2&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/test_linear_extent.py::test_linear_distance_modes&#91;arguments3-end-False-stations3&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/test_linear_extent.py::test_linear_distance_modes&#91;arguments4-center-True-stations4&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/test_linear_extent.py::test_linear_distance_modes&#91;arguments5-start-False-stations5&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

Test: **[TEST-PAT-LINEAR-DISTANCES-INVALID](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/test_linear_extent.py#L261)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/test_linear_extent.py::test_invalid_linear_distance_modes&#91;arguments0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/test_linear_extent.py::test_invalid_linear_distance_modes&#91;arguments10&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/test_linear_extent.py::test_invalid_linear_distance_modes&#91;arguments11&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/test_linear_extent.py::test_invalid_linear_distance_modes&#91;arguments12&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/test_linear_extent.py::test_invalid_linear_distance_modes&#91;arguments1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/test_linear_extent.py::test_invalid_linear_distance_modes&#91;arguments2&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/test_linear_extent.py::test_invalid_linear_distance_modes&#91;arguments3&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/test_linear_extent.py::test_invalid_linear_distance_modes&#91;arguments4&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/test_linear_extent.py::test_invalid_linear_distance_modes&#91;arguments5&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/test_linear_extent.py::test_invalid_linear_distance_modes&#91;arguments6&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/test_linear_extent.py::test_invalid_linear_distance_modes&#91;arguments7&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/test_linear_extent.py::test_invalid_linear_distance_modes&#91;arguments8&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/test_linear_extent.py::test_invalid_linear_distance_modes&#91;arguments9&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

Test: **[TEST-PAT-LINEAR-DISTANCES-SYMBOLIC](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/test_linear_extent.py#L278)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/test_linear_extent.py::test_linear_distance_parameters | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-pat-linear-distances-replay" "Linear distances replay" "SolidCraft native" "ok" "7 passed" >}}

Measure body, applied cut and sketch rows through saved edits.

**Acceptance criteria**

- Exact independent stations, closed volumes, surviving curve identity and unaffected witnesses agree after distance edits, growth, shrink and reopening.
- Existing feature omission remains attached to its logical placement; the wire retains authored expressions rather than generated count or offsets.

Verification ID: `VER-PAT-LINEAR-DISTANCES-REPLAY`

Verifies: `BKS-SC-SOLPAT-LINEAR-DISTANCES`, [`BKS-SC-SKPAT-LINEAR-DISTANCES`](#bks-sc-skpat-linear-distances), `SPEC-SOLPAT-LINEAR-EXTENT`

Owner: integration.backend.solidcraft

Test: **[TEST-PAT-LINEAR-DISTANCES-REPLAY](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/backend/solidcraft/test_adapter_linear_extent.py#L405)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_linear_extent.py::test_adapter_linear_distance_replay&#91;body-count_list&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-2/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_linear_extent.py::test_adapter_linear_distance_replay&#91;body-spacing_extent&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-2/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_linear_extent.py::test_adapter_linear_distance_replay&#91;cut-count_extent&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-2/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_linear_extent.py::test_adapter_linear_distance_replay&#91;cut-count_list&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-2/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_linear_extent.py::test_adapter_linear_distance_replay&#91;cut-spacing_extent&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-2/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_linear_extent.py::test_adapter_linear_distance_replay&#91;sketch-count_list&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-2/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_linear_extent.py::test_adapter_linear_distance_replay&#91;sketch-spacing_extent&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-2/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-pat-linear-distances-profile" "Linear distances profile" "SolidCraft native" "ok" "2 passed" >}}

Select two initial disk profiles in a nonuniform row and verify saved edits.

**Acceptance criteria**

- Selected curve identities and closed plate volume agree with independently expected bore locations.
- The selected logical slot survives edits without silently following a newly created endpoint.

Verification ID: `VER-PAT-LINEAR-DISTANCES-PROFILE`

Verifies: [`SPEC-SKPAT-LINEAR-DISTANCES`](#spec-skpat-linear-distances), [`BKS-SC-SKPAT-LINEAR-DISTANCES`](#bks-sc-skpat-linear-distances)

Owner: integration.backend.solidcraft

Test: **[TEST-PAT-LINEAR-DISTANCES-PROFILE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/backend/solidcraft/test_adapter_linear_extent.py#L636)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_linear_extent.py::test_adapter_nonuniform_selected_profiles&#91;count_list&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-2/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_linear_extent.py::test_adapter_nonuniform_selected_profiles&#91;spacing_extent&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-2/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-pat-rectangular-distances-ir" "Rectangular distances ir" "Legacy unit" "ok" "29 passed" >}}

Author all four-by-four distance choices and inspect exact commands and observed grid binding.

**Acceptance criteria**

- Independent literal stations and cardinalities agree; each command contains only the authored fields for each direction.
- Invalid combinations, excess initial product and original omission are refused; scalar pitch broadcast remains compatible.
- Both nonuniform axes map to exact observed identities and reject ambiguous or off-grid positions.

Verification ID: `VER-PAT-RECTANGULAR-DISTANCES-IR`

Verifies: `SPEC-SOLPAT-RECTANGULAR-DISTANCES`, [`SPEC-SKPAT-RECTANGULAR-DISTANCES`](#spec-skpat-rectangular-distances), `BKS-SC-SOLPAT-RECTANGULAR-DISTANCES`, [`BKS-SC-SKPAT-RECTANGULAR-DISTANCES`](#bks-sc-skpat-rectangular-distances)

Owner: unit.legacy

Test: **[TEST-PAT-RECTANGULAR-DISTANCES-IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/test_rectangular_distances.py#L31)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/test_rectangular_distances.py::test_independent_rectangular_modes&#91;y0-x0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/test_rectangular_distances.py::test_independent_rectangular_modes&#91;y0-x1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/test_rectangular_distances.py::test_independent_rectangular_modes&#91;y0-x2&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/test_rectangular_distances.py::test_independent_rectangular_modes&#91;y0-x3&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/test_rectangular_distances.py::test_independent_rectangular_modes&#91;y1-x0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/test_rectangular_distances.py::test_independent_rectangular_modes&#91;y1-x1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/test_rectangular_distances.py::test_independent_rectangular_modes&#91;y1-x2&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/test_rectangular_distances.py::test_independent_rectangular_modes&#91;y1-x3&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/test_rectangular_distances.py::test_independent_rectangular_modes&#91;y2-x0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/test_rectangular_distances.py::test_independent_rectangular_modes&#91;y2-x1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/test_rectangular_distances.py::test_independent_rectangular_modes&#91;y2-x2&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/test_rectangular_distances.py::test_independent_rectangular_modes&#91;y2-x3&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/test_rectangular_distances.py::test_independent_rectangular_modes&#91;y3-x0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/test_rectangular_distances.py::test_independent_rectangular_modes&#91;y3-x1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/test_rectangular_distances.py::test_independent_rectangular_modes&#91;y3-x2&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/test_rectangular_distances.py::test_independent_rectangular_modes&#91;y3-x3&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

Test: **[TEST-PAT-RECTANGULAR-DISTANCES-INVALID](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/test_rectangular_distances.py#L117)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/test_rectangular_distances.py::test_invalid_rectangular_distances&#91;kwargs0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/test_rectangular_distances.py::test_invalid_rectangular_distances&#91;kwargs1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/test_rectangular_distances.py::test_invalid_rectangular_distances&#91;kwargs2&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/test_rectangular_distances.py::test_invalid_rectangular_distances&#91;kwargs3&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/test_rectangular_distances.py::test_invalid_rectangular_distances&#91;kwargs4&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/test_rectangular_distances.py::test_invalid_rectangular_distances&#91;kwargs5&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/test_rectangular_distances.py::test_invalid_rectangular_distances&#91;kwargs6&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/test_rectangular_distances.py::test_invalid_rectangular_distances&#91;kwargs7&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/test_rectangular_distances.py::test_invalid_rectangular_distances&#91;kwargs8&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/test_rectangular_distances.py::test_invalid_rectangular_distances&#91;kwargs9&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

Test: **[TEST-PAT-RECTANGULAR-DISTANCES-SYMBOLIC](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/test_rectangular_distances.py#L134)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/test_rectangular_distances.py::test_rectangular_symbolic_and_shared_pitch | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

Test: **[TEST-PAT-RECTANGULAR-DISTANCES-OMISSION](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/test_rectangular_distances.py#L175)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/test_rectangular_distances.py::test_mixed_grid_original_and_omission | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

Test: **[TEST-PAT-RECTANGULAR-DISTANCES-LIMIT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/test_rectangular_distances.py#L209)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/test_rectangular_distances.py::test_exact_rectangular_product_limit | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-pat-rectangular-distances-replay" "Rectangular distances replay" "SolidCraft native" "ok" "10 passed" >}}

Measure both orders of mixed distance choices through saved edits.

**Acceptance criteria**

- Exact independent stations, body counts, bounds, volumes and unaffected witnesses agree through resize and reopening.
- Applied omissions retain logical pairs; fixed sketch profiles bind observed identities and explicit construction omission follows surviving curves.

Verification ID: `VER-PAT-RECTANGULAR-DISTANCES-REPLAY`

Verifies: `BKS-SC-SOLPAT-RECTANGULAR-DISTANCES`, [`BKS-SC-SKPAT-RECTANGULAR-DISTANCES`](#bks-sc-skpat-rectangular-distances)

Owner: integration.backend.solidcraft

Test: **[TEST-PAT-RECTANGULAR-DISTANCES-REPLAY](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/backend/solidcraft/test_adapter_rectangular_distances.py#L24)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_rectangular_distances.py::test_adapter_independent_rectangular_replay&#91;False-body&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-4/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_rectangular_distances.py::test_adapter_independent_rectangular_replay&#91;False-cut&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-4/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_rectangular_distances.py::test_adapter_independent_rectangular_replay&#91;False-select&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-4/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_rectangular_distances.py::test_adapter_independent_rectangular_replay&#91;False-sketch&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-4/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_rectangular_distances.py::test_adapter_independent_rectangular_replay&#91;False-suppress&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-4/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_rectangular_distances.py::test_adapter_independent_rectangular_replay&#91;True-body&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-4/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_rectangular_distances.py::test_adapter_independent_rectangular_replay&#91;True-cut&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-4/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_rectangular_distances.py::test_adapter_independent_rectangular_replay&#91;True-select&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-4/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_rectangular_distances.py::test_adapter_independent_rectangular_replay&#91;True-sketch&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-4/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_rectangular_distances.py::test_adapter_independent_rectangular_replay&#91;True-suppress&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-4/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-skpat-grid-count" "Grid count" "Legacy unit" "ok" "1 passed" >}}

Construct a derived symbolic grid and bind its seed.

**Acceptance criteria**

- Parameter roles and evaluated values, 62 copies, named count and pitch expressions, and the four translated commands match expected values.

Verification ID: `VER-SKPAT-GRID-COUNT`

Verifies: [`SPEC-SKPAT-COUNTS`](#spec-skpat-counts), [`BKS-SC-SKPAT-COPIES`](#bks-sc-skpat-copies)

Owner: unit.legacy

Test: **[TEST-SKPAT-GRID-COUNT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/test_sketch_patterns.py#L29)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/test_sketch_patterns.py::test_typed_grid_and_derived_count | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-skpat-chain-source" "Chain source" "Legacy unit" "ok" "1 passed" >}}

Inspect a circular pattern followed by mirror lowering.

**Acceptance criteria**

- The second operation refers to the first pattern, angle has degree units and the command binds the three supplied curve names.

Verification ID: `VER-SKPAT-CHAIN-SOURCE`

Verifies: [`SPEC-SKPAT-SOURCE`](#spec-skpat-source), [`BKS-SC-SKPAT-COPIES`](#bks-sc-skpat-copies)

Owner: unit.legacy

Test: **[TEST-SKPAT-CHAIN-SOURCE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/test_sketch_patterns.py#L56)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/test_sketch_patterns.py::test_circular_and_mirror_chain_retains_source | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-skpat-invalid-count" "Invalid count" "Frontend unit" "ok" "5 passed" >}}

Author five invalid literal linear counts.

**Acceptance criteria**

- Each invalid count raises ForgeError.

Verification ID: `VER-SKPAT-INVALID-COUNT`

Verifies: [`SPEC-SKPAT-COUNTS`](#spec-skpat-counts)

Owner: unit.frontend

Test: **[TEST-SKPAT-INVALID-COUNT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/frontend/test_sketch_pattern_validation.py#L13)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_sketch_pattern_validation.py::test_invalid_count&#91;-1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_sketch_pattern_validation.py::test_invalid_count&#91;0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_sketch_pattern_validation.py::test_invalid_count&#91;2.5&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_sketch_pattern_validation.py::test_invalid_count&#91;501&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_sketch_pattern_validation.py::test_invalid_count&#91;True&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-skpat-invalid-owner" "Invalid owner" "Frontend unit" "ok" "1 passed" >}}

Use a foreign seed and a closed sketch.

**Acceptance criteria**

- Both operations raise ForgeError.

Verification ID: `VER-SKPAT-INVALID-OWNER`

Verifies: [`SPEC-SKPAT-SOURCE`](#spec-skpat-source)

Owner: unit.frontend

Test: **[TEST-SKPAT-INVALID-OWNER](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/frontend/test_sketch_pattern_validation.py#L25)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_sketch_pattern_validation.py::test_wrong_owner_and_closed_scope | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-skpat-invalid-count-unit" "Invalid count unit" "Frontend unit" "ok" "1 passed" >}}

Use a length parameter as the pattern count.

**Acceptance criteria**

- ModelIR rejects the dimensional mismatch.

Verification ID: `VER-SKPAT-INVALID-COUNT-UNIT`

Verifies: [`SPEC-SKPAT-COUNTS`](#spec-skpat-counts)

Owner: unit.frontend

Test: **[TEST-SKPAT-INVALID-COUNT-UNIT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/frontend/test_sketch_pattern_validation.py#L42)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_sketch_pattern_validation.py::test_dimension_mismatch_rejected | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-skpat-invalid-count-ratio" "Invalid count ratio" "Frontend unit" "ok" "1 passed" >}}

Use an incompatible length to angle ratio as count.

**Acceptance criteria**

- ModelIR raises ForgeError.

Verification ID: `VER-SKPAT-INVALID-COUNT-RATIO`

Verifies: [`SPEC-SKPAT-COUNTS`](#spec-skpat-counts)

Owner: unit.frontend

Test: **[TEST-SKPAT-INVALID-COUNT-RATIO](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/frontend/test_sketch_pattern_validation.py#L57)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_sketch_pattern_validation.py::test_incompatible_ratio_rejected | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-skpat-grid-binding" "Grid binding" "Backend unit" "ok" "1 passed" >}}

Resolve centered grid coordinates from reversed native response order.

**Acceptance criteria**

- The two corner indices and the center resolve to the independently expected curve IDs.

Verification ID: `VER-SKPAT-GRID-BINDING`

Verifies: [`BKS-SC-SKPAT-SUPPRESSION`](#bks-sc-skpat-suppression)

Owner: unit.backend

Test: **[TEST-SKPAT-GRID-BINDING](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/backend/solidcraft/test_sketch_grid_binding.py#L11)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/solidcraft/test_sketch_grid_binding.py::test_grid_binding_uses_observed_positions_not_return_order | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-skpat-invalid-suppression" "Invalid suppression" "Frontend unit" "ok" "4 passed" >}}

Request seed, duplicate or out of range suppression positions.

**Acceptance criteria**

- All four requests raise ForgeError.

Verification ID: `VER-SKPAT-INVALID-SUPPRESSION`

Verifies: [`SPEC-SKPAT-SUPPRESSION`](#spec-skpat-suppression)

Owner: unit.frontend

Test: **[TEST-SKPAT-INVALID-SUPPRESSION](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/frontend/test_sketch_pattern_validation.py#L77)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_sketch_pattern_validation.py::test_invalid_suppression&#91;indices0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_sketch_pattern_validation.py::test_invalid_suppression&#91;indices1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_sketch_pattern_validation.py::test_invalid_suppression&#91;indices2&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_sketch_pattern_validation.py::test_invalid_suppression&#91;indices3&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-skpat-grid-pairs" "Grid pairs" "Legacy unit" "ok" "1 passed" >}}

Lower a grid with different pitches, alignments and reversal.

**Acceptance criteria**

- Copy count, both spacings, both native alignments and second reversal match expected values.

Verification ID: `VER-SKPAT-GRID-PAIRS`

Verifies: [`SPEC-SKPAT-COUNTS`](#spec-skpat-counts), [`BKS-SC-SKPAT-ALIGNMENT`](#bks-sc-skpat-alignment)

Owner: unit.legacy

Test: **[TEST-SKPAT-GRID-PAIRS](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/test_sketch_patterns.py#L75)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/test_sketch_patterns.py::test_rectangular_pairs_and_shared_spacing | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-skpat-linear-vector" "Linear vector" "Legacy unit" "ok" "1 passed" >}}

Lower a diagonal local linear direction.

**Acceptance criteria**

- Four copies, normalized diagonal direction and one second-axis count match expected values.

Verification ID: `VER-SKPAT-LINEAR-VECTOR`

Verifies: [`SPEC-SKPAT-ALIGNMENT`](#spec-skpat-alignment), [`BKS-SC-SKPAT-ALIGNMENT`](#bks-sc-skpat-alignment)

Owner: unit.legacy

Test: **[TEST-SKPAT-LINEAR-VECTOR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/test_sketch_patterns.py#L97)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/test_sketch_patterns.py::test_linear_vector_and_local_direction | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-skpat-invalid-direction" "Invalid direction" "Frontend unit" "ok" "3 passed" >}}

Construct rows with out of plane or zero directions.

**Acceptance criteria**

- All three invalid directions raise ForgeError.

Verification ID: `VER-SKPAT-INVALID-DIRECTION`

Verifies: [`SPEC-SKPAT-ALIGNMENT`](#spec-skpat-alignment)

Owner: unit.frontend

Test: **[TEST-SKPAT-INVALID-DIRECTION](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/frontend/test_sketch_pattern_validation.py#L96)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_sketch_pattern_validation.py::test_invalid_linear_direction&#91;Z&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_sketch_pattern_validation.py::test_invalid_linear_direction&#91;direction1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_sketch_pattern_validation.py::test_invalid_linear_direction&#91;direction2&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-skpat-grid-count-pair" "Grid count pair" "Frontend unit" "ok" "1 passed" >}}

Provide one scalar rectangular count.

**Acceptance criteria**

- ForgeError names the count requirement.

Verification ID: `VER-SKPAT-GRID-COUNT-PAIR`

Verifies: [`SPEC-SKPAT-COUNTS`](#spec-skpat-counts)

Owner: unit.frontend

Test: **[TEST-SKPAT-GRID-COUNT-PAIR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/frontend/test_sketch_pattern_validation.py#L108)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_sketch_pattern_validation.py::test_rectangular_requires_two_counts | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-skpat-alignment-lowering" "Alignment lowering" "Legacy unit" "ok" "3 passed" >}}

Inspect neutral and native alignment for three public values.

**Acceptance criteria**

- Both linear and circular patterns preserve the neutral value and lower to the independently expected native value.

Verification ID: `VER-SKPAT-ALIGNMENT-LOWERING`

Verifies: [`BKS-SC-SKPAT-ALIGNMENT`](#bks-sc-skpat-alignment)

Owner: unit.legacy

Test: **[TEST-SKPAT-ALIGNMENT-LOWERING](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/test_sketch_patterns.py#L114)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/test_sketch_patterns.py::test_alignment_is_neutral_until_native_lowering&#91;center-center&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/test_sketch_patterns.py::test_alignment_is_neutral_until_native_lowering&#91;end-left&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/test_sketch_patterns.py::test_alignment_is_neutral_until_native_lowering&#91;start-right&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-skpat-invalid-alignment" "Invalid alignment" "Frontend unit" "ok" "3 passed" >}}

Use two obsolete and one invalid alignment value.

**Acceptance criteria**

- Each raises ForgeError.

Verification ID: `VER-SKPAT-INVALID-ALIGNMENT`

Verifies: [`SPEC-SKPAT-ALIGNMENT`](#spec-skpat-alignment)

Owner: unit.frontend

Test: **[TEST-SKPAT-INVALID-ALIGNMENT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/frontend/test_sketch_pattern_validation.py#L121)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_sketch_pattern_validation.py::test_old_public_alignment_is_rejected&#91;invalid&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_sketch_pattern_validation.py::test_old_public_alignment_is_rejected&#91;left&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_sketch_pattern_validation.py::test_old_public_alignment_is_rejected&#91;right&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-skpat-native-saved-examples" "Native saved examples" "Forge native" "ok" "4 passed" >}}

Execute four documented circle-seed examples and inspect reopened and edited models.

**Acceptance criteria**

- Each example matches expected IR, yields correct closed cut volume, profile count and radius; reopened centers are unchanged and each saved edit has the expected count and volume.
- Rectangular retains surviving IDs and positions, linear retains expected positions, mirror retains both IDs and moves symmetrically, and circular edited centers retain expected radius.
- Exact initial and edited centers match the 9 by 7 to 11 by 7 grid at 76 mm pitch, four to six equally spaced points on a 30 mm radius, and mirror pairs at Y = ±20 mm and ±25 mm.

Verification ID: `VER-SKPAT-NATIVE-SAVED-EXAMPLES`

Verifies: [`SPEC-SKPAT-COUNTS`](#spec-skpat-counts), [`SPEC-SKPAT-MIRROR`](#spec-skpat-mirror), [`SPEC-SKPAT-SAVED`](#spec-skpat-saved)

Owner: integration.forge

Test: **[TEST-SKPAT-NATIVE-SAVED-EXAMPLES](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/forge/test_sketch_patterns_native.py#L27)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_sketch_patterns_native.py::test_native_pattern&#91;circular-4-8-144000-10&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-4/tests/backend.xml) |
| tests/integration/forge/test_sketch_patterns_native.py::test_native_pattern&#91;linear-5-8-240000-10&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-4/tests/backend.xml) |
| tests/integration/forge/test_sketch_patterns_native.py::test_native_pattern&#91;mirror-2-8-80000-10&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-4/tests/backend.xml) |
| tests/integration/forge/test_sketch_patterns_native.py::test_native_pattern&#91;rectangular-63-20-5670000-15&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-4/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-skpat-native-suppression" "Native suppression" "Forge native" "ok" "1 passed" >}}

Suppress two generated circles, reopen, grow, shrink and reenable construction curves.

**Acceptance criteria**

- Two expected suppressed positions and IDs survive the tested edits; closed cut volumes agree before and after each edit and reenabling all circles restores the full count.

Verification ID: `VER-SKPAT-NATIVE-SUPPRESSION`

Verifies: [`SPEC-SKPAT-SUPPRESSION`](#spec-skpat-suppression), [`BKS-SC-SKPAT-SUPPRESSION`](#bks-sc-skpat-suppression)

Owner: integration.forge

Test: **[TEST-SKPAT-NATIVE-SUPPRESSION](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/forge/test_sketch_patterns_native.py#L142)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_sketch_patterns_native.py::test_native_rectangular_suppression | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-4/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-skpat-native-unequal-pitch" "Native unequal pitch" "Forge native" "ok" "1 passed" >}}

Execute a 9 by 7 circle grid with 76 and 70 mm pitches.

**Acceptance criteria**

- The exact 63 center positions and closed cut volume match independent expected geometry.

Verification ID: `VER-SKPAT-NATIVE-UNEQUAL-PITCH`

Verifies: [`SPEC-SKPAT-COUNTS`](#spec-skpat-counts), [`SPEC-SKPAT-ALIGNMENT`](#spec-skpat-alignment)

Owner: integration.forge

Test: **[TEST-SKPAT-NATIVE-UNEQUAL-PITCH](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/forge/test_sketch_patterns_native.py#L202)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_sketch_patterns_native.py::test_native_rectangular_unequal_pitches | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-4/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-skpat-native-quadrants" "Native quadrants" "Forge native" "ok" "1 passed" >}}

Mirror a circle into four quadrants and edit the saved X parameter.

**Acceptance criteria**

- Exactly four expected centers, unchanged curve IDs and independent closed cut volume agree before and after the edit.

Verification ID: `VER-SKPAT-NATIVE-QUADRANTS`

Verifies: [`SPEC-SKPAT-MIRROR`](#spec-skpat-mirror), [`SPEC-SKPAT-SAVED`](#spec-skpat-saved)

Owner: integration.forge

Test: **[TEST-SKPAT-NATIVE-QUADRANTS](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/forge/test_sketch_patterns_native.py#L232)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_sketch_patterns_native.py::test_mirror_result_contains_only_reflected_copies | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-4/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-skpat-native-linear-alignment" "Native linear alignment" "Legacy native" "ok" "1 passed" >}}

Observe seven fixed rows including reversal, negative pitch and odd/even counts.

**Acceptance criteria**

- Every native source stays at its original center; the set and total count of observed centers equal the independent expected rows.

Verification ID: `VER-SKPAT-NATIVE-LINEAR-ALIGNMENT`

Verifies: [`SPEC-SKPAT-ALIGNMENT`](#spec-skpat-alignment), [`BKS-SC-SKPAT-ALIGNMENT`](#bks-sc-skpat-alignment)

Owner: native.legacy

Test: **[TEST-SKPAT-NATIVE-LINEAR-ALIGNMENT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/native_legacy/test_pattern_alignment_native.py#L19)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/native_legacy/test_pattern_alignment_native.py::test_sketch_linear_alignment_and_source_identity | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-4/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-skpat-native-angular-grid" "Native angular grid" "Legacy native" "ok" "1 passed" >}}

Observe six fixed angular rows and one reversed rectangular grid.

**Acceptance criteria**

- All expected centers and source identities agree for partial/full rotation, start/center/end, reversal and independent rectangular pitch.

Verification ID: `VER-SKPAT-NATIVE-ANGULAR-GRID`

Verifies: [`SPEC-SKPAT-ALIGNMENT`](#spec-skpat-alignment), [`SPEC-SKPAT-CIRCULAR`](#spec-skpat-circular)

Owner: native.legacy

Test: **[TEST-SKPAT-NATIVE-ANGULAR-GRID](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/native_legacy/test_pattern_alignment_native.py#L71)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/native_legacy/test_pattern_alignment_native.py::test_sketch_circular_and_rectangular_alignment | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-4/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-skpat-native-mixed-mirror" "Native mixed mirror" "Legacy native" "ok" "1 passed" >}}

Combine a mirrored arc contour, a circular pattern and a linear row.

**Acceptance criteria**

- There are 21 normal curves and nine profiles; four guide centroids are symmetric and guide areas and five circle centers match independent expectations.

Verification ID: `VER-SKPAT-NATIVE-MIXED-MIRROR`

Verifies: [`SPEC-SKPAT-MIRROR`](#spec-skpat-mirror), [`SPEC-SKPAT-SOURCE`](#spec-skpat-source)

Owner: native.legacy

Test: **[TEST-SKPAT-NATIVE-MIXED-MIRROR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/native_legacy/test_pattern_alignment_native.py#L142)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/native_legacy/test_pattern_alignment_native.py::test_mixed_patterns_and_double_mirror | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-4/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-skpat-auto-ir" "Auto ir" "Legacy unit" "ok" "1 passed" >}}

Construct a public opted-in row and inspect its exact applied-cut switch and native count expression.

**Acceptance criteria**

- The cut, original expression and editable declaration retain identity; the only declared input is the authored driver; native count uses zero-only conditional.

Verification ID: `VER-SKPAT-AUTO-IR`

Verifies: [`SPEC-SKPAT-AUTO-SUPPRESSION`](#spec-skpat-auto-suppression), [`BKS-SC-SKPAT-AUTO-SUPPRESSION`](#bks-sc-skpat-auto-suppression)

Owner: unit.legacy

Test: **[TEST-SKPAT-AUTO-IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/test_sketch_patterns.py#L125)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/test_sketch_patterns.py::test_automatic_pattern_binds_exclusive_cut | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-skpat-auto-invalid" "Auto invalid" "Frontend unit" "ok" "9 passed" >}}

Author invalid initial counts and unsupported opted-in contexts.

**Acceptance criteria**

- Each invalid count, mixed sketch, selected profile, unattached extrusion or non-cut use raises ForgeError before native execution.

Verification ID: `VER-SKPAT-AUTO-INVALID`

Verifies: [`SPEC-SKPAT-AUTO-SUPPRESSION`](#spec-skpat-auto-suppression)

Owner: unit.frontend

Test: **[TEST-SKPAT-AUTO-INVALID](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/frontend/test_sketch_pattern_validation.py#L134)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_sketch_pattern_validation.py::test_automatic_pattern_rejects_invalid_initial_count&#91;-1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_sketch_pattern_validation.py::test_automatic_pattern_rejects_invalid_initial_count&#91;0.5&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_sketch_pattern_validation.py::test_automatic_pattern_rejects_invalid_initial_count&#91;0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_sketch_pattern_validation.py::test_automatic_pattern_rejects_invalid_initial_count&#91;2.5&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_sketch_pattern_validation.py::test_automatic_pattern_rejects_invalid_initial_count&#91;501&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

Test: **[TEST-SKPAT-AUTO-CONTEXT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/unit/frontend/test_sketch_pattern_validation.py#L147)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_sketch_pattern_validation.py::test_automatic_pattern_rejects_unsupported_context&#91;join&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_sketch_pattern_validation.py::test_automatic_pattern_rejects_unsupported_context&#91;mixed&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_sketch_pattern_validation.py::test_automatic_pattern_rejects_unsupported_context&#91;selection&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |
| tests/unit/frontend/test_sketch_pattern_validation.py::test_automatic_pattern_rejects_unsupported_context&#91;unapplied&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-skpat-auto-saved" "Auto saved" "Forge native" "ok" "1 passed" >}}

Build public plate once, save and reopen, then edit native parameters across zero and positive counts.

**Acceptance criteria**

- Independent expected volumes, bounds, hole counts and exact native cut identity agree at every state; required cut stays active and native user parameters equal authored declarations.
- Initial positive count and later zero retain the same native sketch and dependent cut; positive edits restore geometry without Python replay.

Verification ID: `VER-SKPAT-AUTO-SAVED`

Verifies: [`SPEC-SKPAT-AUTO-SUPPRESSION`](#spec-skpat-auto-suppression), [`BKS-SC-SKPAT-AUTO-SUPPRESSION`](#bks-sc-skpat-auto-suppression)

Owner: integration.forge

Test: **[TEST-SKPAT-AUTO-SAVED](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/forge/test_automatic_pattern_native.py#L11)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_automatic_pattern_native.py::test_automatic_pattern_saved_native_edits | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-1/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-skpat-auto-edit-domain" "Auto edit domain" "Forge native" "ok" "2 passed" >}}

Edit a direct and two-input count through zero and invalid nonzero values on the saved native part.

**Acceptance criteria**

- Zero and subsequent valid positive counts produce exact volume and suppression; negative, fractional and excessive counts fail atomically.
- Changing the second dependency alone switches the same cut; no added user parameter appears.

Verification ID: `VER-SKPAT-AUTO-EDIT-DOMAIN`

Verifies: [`SPEC-SKPAT-AUTO-SUPPRESSION`](#spec-skpat-auto-suppression), [`BKS-SC-SKPAT-AUTO-SUPPRESSION`](#bks-sc-skpat-auto-suppression)

Owner: integration.forge

Test: **[TEST-SKPAT-AUTO-EDIT-DOMAIN](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/forge/test_automatic_pattern_native.py#L94)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_automatic_pattern_native.py::test_automatic_pattern_count_domain&#91;False&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-1/tests/backend.xml) |
| tests/integration/forge/test_automatic_pattern_native.py::test_automatic_pattern_count_domain&#91;True&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-1/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-skpat-auto-sheet" "Auto sheet" "Forge native" "ok" "1 passed" >}}

Build two independent editable sheet definitions, a linked occurrence and a fixed positive definition, then edit the saved native model.

**Acceptance criteria**

- Each cut identity and linked definition persists; independent driver changes affect only the intended definition.
- Exact flat cut centers, radii, bend length, closed volume and bounds match the independent expected geometry; fixed positive input creates no additional parameter.

Verification ID: `VER-SKPAT-AUTO-SHEET`

Verifies: [`SPEC-SKPAT-AUTO-SUPPRESSION`](#spec-skpat-auto-suppression), [`BKS-SC-SKPAT-AUTO-SUPPRESSION`](#bks-sc-skpat-auto-suppression)

Owner: integration.forge

Test: **[TEST-SKPAT-AUTO-SHEET](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/forge/test_automatic_pattern_native.py#L176)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_automatic_pattern_native.py::test_automatic_pattern_independent_sheet_definitions | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-1/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-skpat-signed-replay" "Signed replay" "SolidCraft native" "ok" "6 passed" >}}

Execute start, centered reversed and two-axis signed sketch rows with optional generated omission; save, reopen and change count and pitch signs.

**Acceptance criteria**

- The exact signed parameter expressions, authored directions and reversal are retained.
- Independent physical positions, original and surviving logical curve IDs and radii agree at each saved state.
- The initial physical omission selects the intended generated circle; its construction flag survives sign and count edits while that slot remains active.

Verification ID: `VER-SKPAT-SIGNED-REPLAY`

Verifies: [`SPEC-SKPAT-COUNTS`](#spec-skpat-counts), [`SPEC-SKPAT-ALIGNMENT`](#spec-skpat-alignment), [`SPEC-SKPAT-SUPPRESSION`](#spec-skpat-suppression), [`SPEC-SKPAT-SAVED`](#spec-skpat-saved), [`BKS-SC-SKPAT-COPIES`](#bks-sc-skpat-copies), [`BKS-SC-SKPAT-SUPPRESSION`](#bks-sc-skpat-suppression)

Owner: integration.backend.solidcraft

Test: **[TEST-SKPAT-SIGNED-REPLAY](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/52c577245f57d469250b7966b433acf498e7c6de/tests/integration/backend/solidcraft/test_adapter_pattern.py#L253)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_pattern.py::test_adapter_signed_sketch_saved_edits&#91;False-center_reversed&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-3/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_pattern.py::test_adapter_signed_sketch_saved_edits&#91;False-grid&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-3/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_pattern.py::test_adapter_signed_sketch_saved_edits&#91;False-start&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-3/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_pattern.py::test_adapter_signed_sketch_saved_edits&#91;True-center_reversed&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-3/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_pattern.py::test_adapter_signed_sketch_saved_edits&#91;True-grid&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-3/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_pattern.py::test_adapter_signed_sketch_saved_edits&#91;True-start&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/91299281bbc51c1045b9128d5c3bcad8f8a11a68/current/step0185/native-workers/worker-3/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-details "Controlled specification references" >}}

| Identity | Contract | Refines / realizes |
| --- | --- | --- |
| [`SPEC-SKPAT-SOURCE`](#spec-skpat-source) | Source | — |
| [`SPEC-SKPAT-COUNTS`](#spec-skpat-counts) | Counts | — |
| [`SPEC-SKPAT-ALIGNMENT`](#spec-skpat-alignment) | Alignment | — |
| [`SPEC-SKPAT-CIRCULAR`](#spec-skpat-circular) | Circular | — |
| [`SPEC-SKPAT-MIRROR`](#spec-skpat-mirror) | Mirror | — |
| [`SPEC-SKPAT-SUPPRESSION`](#spec-skpat-suppression) | Suppression | — |
| [`SPEC-SKPAT-SAVED`](#spec-skpat-saved) | Saved | — |
| [`SPEC-SKPAT-AUTO-SUPPRESSION`](#spec-skpat-auto-suppression) | Auto suppression | — |
| [`SPEC-SKPAT-LINEAR-EXTENT`](#spec-skpat-linear-extent) | Linear extent | — |
| [`SPEC-SKPAT-LINEAR-DISTANCES`](#spec-skpat-linear-distances) | Linear distances | — |
| [`SPEC-SKPAT-RECTANGULAR-DISTANCES`](#spec-skpat-rectangular-distances) | Rectangular distances | — |
| [`BKS-SC-SKPAT-COPIES`](#bks-sc-skpat-copies) | Copies | [`SPEC-SKPAT-SOURCE`](#spec-skpat-source), [`SPEC-SKPAT-COUNTS`](#spec-skpat-counts), [`SPEC-SKPAT-CIRCULAR`](#spec-skpat-circular), [`SPEC-SKPAT-MIRROR`](#spec-skpat-mirror) |
| [`BKS-SC-SKPAT-ALIGNMENT`](#bks-sc-skpat-alignment) | Alignment | [`SPEC-SKPAT-ALIGNMENT`](#spec-skpat-alignment) |
| [`BKS-SC-SKPAT-SUPPRESSION`](#bks-sc-skpat-suppression) | Suppression | [`SPEC-SKPAT-SUPPRESSION`](#spec-skpat-suppression) |
| [`BKS-SC-SKPAT-AUTO-SUPPRESSION`](#bks-sc-skpat-auto-suppression) | Auto suppression | [`SPEC-SKPAT-AUTO-SUPPRESSION`](#spec-skpat-auto-suppression) |
| [`BKS-SC-SKPAT-LINEAR-EXTENT`](#bks-sc-skpat-linear-extent) | Linear extent | [`SPEC-SKPAT-LINEAR-EXTENT`](#spec-skpat-linear-extent) |
| [`BKS-SC-SKPAT-LINEAR-DISTANCES`](#bks-sc-skpat-linear-distances) | Linear distances | [`SPEC-SKPAT-LINEAR-DISTANCES`](#spec-skpat-linear-distances) |
| [`BKS-SC-SKPAT-RECTANGULAR-DISTANCES`](#bks-sc-skpat-rectangular-distances) | Rectangular distances | [`SPEC-SKPAT-RECTANGULAR-DISTANCES`](#spec-skpat-rectangular-distances), [`SPEC-SKPAT-SUPPRESSION`](#spec-skpat-suppression) |

{{< /forge-details >}}

