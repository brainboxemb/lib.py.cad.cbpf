---
title: "Sketch patterns and mirrors"
sidebar:
  exclude: true
excludeSearch: true
---

Create an associative row of sketch geometry.

Snapshot **step0133** · passed (adopted)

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

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e37552ec593c640234e13760bf8ec483ae46346a/current/step0133/examples/sketch_pattern_linear/model.sc) · [Geometry verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e37552ec593c640234e13760bf8ec483ae46346a/current/step0133/examples/sketch_pattern_linear/verification.json) · [Saved-edit trace](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e37552ec593c640234e13760bf8ec483ae46346a/current/step0133/examples/sketch_pattern_linear/reopen-session.json) · [Native session trace](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e37552ec593c640234e13760bf8ec483ae46346a/current/step0133/examples/sketch_pattern_linear/session.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e37552ec593c640234e13760bf8ec483ae46346a/current/step0133/examples/sketch_pattern_linear/ir.json) · [Execution evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e37552ec593c640234e13760bf8ec483ae46346a/current/step0133/examples/sketch_pattern_linear/execution.json)

![Native model preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/e37552ec593c640234e13760bf8ec483ae46346a/current/step0133/examples/sketch_pattern_linear/preview.png)

## Expected behavior

| Behavior | What Forge must do |
| --- | --- |
| {{< forge-anchor "spec-skpat-source" "Source" >}} | Use earlier geometry in the same open Sketch. Linear, rectangular and circular pattern handles include the original; a mirror handle identifies reflected copies only. |
| {{< forge-anchor "spec-skpat-counts" "Counts" >}} | Pattern counts include the original. Counts and pitch can be symbolic with compatible scalar roles. A rectangular grid uses two counts and shared or independent local pitches. |
| {{< forge-anchor "spec-skpat-alignment" "Alignment" >}} | Keep the original fixed while distributing copies along local directions using start, center or end alignment and optional reversal. Even centered counts have one extra copy on the authored direction side; reversal changes that side. |
| {{< forge-anchor "spec-skpat-circular" "Circular" >}} | Circular patterns distribute around a fixed local center. Full rotations divide the angle by count; partial rotations divide it by count minus one. |
| {{< forge-anchor "spec-skpat-mirror" "Mirror" >}} | Reflect across local X or Y and retain distinct source and reflected curves. Chained mirrors operate on the reflected-only handle, not the original again. |
| {{< forge-anchor "spec-skpat-suppression" "Suppression" >}} | Suppress selected initial generated circles in a rectangular grid, not the seed. Initial zero-based indices follow the authored local directions. Surviving instances retain their suppression across supported edits; recreated instances do not inherit it. |
| {{< forge-anchor "spec-skpat-saved" "Saved" >}} | Supported native patterns and mirrors retain associative geometry across save, reopen and parameter edits. A chained operation binds initial observed curve identities, not an automatically growing set. |
| {{< forge-anchor "spec-skpat-auto-suppression" "Auto suppression" >}} | A linear pattern with explicit auto_suppress=True still requires a valid positive original-inclusive initial count. For a final ordinary cut or eligible pre-fold sheet cut whose extrusion consumes only that original and its row, a later count of zero suppresses the applied cut and a positive count restores it. Separate mandatory cuts remain active. Do not require another public statement or count parameter. Reject mixed sketches, chains, explicit selected profiles and unsupported dependencies. Fixed positive counts need no switch. Invalid nonzero counts remain errors. |

{{< forge-details "API definition — signatures, parameters and examples" >}}

[Standalone API Reference](../../../api/)

## API definition

Snapshot: **step0133**

Qualified source: `97b5eeac604b4fdcce0995fe91173678c24364ac`

Qualification: **passed (adopted)**

### Sketch

#### linear_pattern {#sketch-linear-pattern}

Alignment is start, center or end; the original stays fixed. Reversal flips placement and the extra side of an even centered count. Count includes the original. Count and pitch may be symbolic. Direction is local to the sketch, independent of its world plane. Axis.X and Axis.Y are principal directions; Vector(x, y, 0) permits arbitrary nonzero in-plane directions. Alignment locates the original. For a two-direction grid use rectangular_pattern instead. With auto_suppress=True, a later zero count suppresses the exclusive applied cut and a positive count restores it. Initial count must be positive. Supports a final ordinary cut or an eligible pre-fold sheet cut only; mixed sketches, chained patterns and explicit profile selections are rejected.


```python
sketch.linear_pattern(source, *, count, spacing, direction=Axis.X, alignment='start', reversed=False, auto_suppress=False)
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

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| source | Shape2D &#124; SketchPattern | — | Required | Earlier geometry in this Sketch.  |
| count | Scalar | — | Required | Original-inclusive number of instances.  |
| spacing | Scalar | — | Required | Pitch in mm.  |
| direction | [Axis](../../../api/geometry/#geometry-axis) &#124; [Vector](../../../api/geometry/#geometry-vector) | — | Axis.X | Local in-plane direction.  |
| alignment | str | — | start | Start (default), center or end position of the original.  |
| reversed | bool | — | False | Reverse the row direction.  |
| auto_suppress | bool | — | False | Suppress the exclusive applied cut when a later count becomes zero.  |

**Returns:** SketchPattern. Owner-local source and generated curves for later sketch operations.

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

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e37552ec593c640234e13760bf8ec483ae46346a/current/step0133/examples/sketch_pattern_linear/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e37552ec593c640234e13760bf8ec483ae46346a/current/step0133/examples/sketch_pattern_linear/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e37552ec593c640234e13760bf8ec483ae46346a/current/step0133/examples/sketch_pattern_linear/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e37552ec593c640234e13760bf8ec483ae46346a/current/step0133/api-examples/sketch.linear-pattern/1.json)

#### rectangular_pattern {#sketch-rectangular-pattern}

Alignment is start, center or end; the original stays fixed. Reversal flips placement and the extra side of an even centered count. Count=(nx, ny) follows local X/Y of the existing Sketch plane. Counts include the original and may be symbolic. A scalar spacing uses the same pitch in both directions; spacing=(dx, dy) sets unequal pitches. Alignment and reversal accept a shared value or an X/Y pair. For one direction use linear_pattern. Later operations bind initial curves. suppress omits selected generated circle instances via construction geometry. Initial zero-based indices increase along the authored local directions. Surviving instances retain construction across native edits. Deleted and recreated instances lose suppression. Seed suppression and chaining a suppressed grid are rejected. This is not a dynamic complement.


```python
sketch.rectangular_pattern(source, *, count, spacing, alignment='start', reversed=False, suppress=None)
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

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| source | Shape2D &#124; SketchPattern | — | Required | Earlier geometry in this Sketch.  |
| count | tuple&#91;Scalar, Scalar&#93; | — | Required | Original-inclusive counts along local X and Y.  |
| spacing | Scalar &#124; tuple&#91;Scalar, Scalar&#93; | — | Required | Shared pitch or X/Y pitches in mm.  |
| alignment | str &#124; tuple&#91;str, str&#93; | — | start | Shared or X/Y original alignment.  |
| reversed | bool &#124; tuple&#91;bool, bool&#93; | — | False | Shared or X/Y reversal.  |
| suppress | list&#91;tuple&#91;int, int&#93;&#93; &#124; None | — | None | Initial generated circle positions to suppress.  |

**Returns:** SketchPattern. Owner-local source and generated curves for later sketch operations.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e37552ec593c640234e13760bf8ec483ae46346a/current/step0133/examples/sketch_pattern_rectangular/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e37552ec593c640234e13760bf8ec483ae46346a/current/step0133/examples/sketch_pattern_rectangular/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e37552ec593c640234e13760bf8ec483ae46346a/current/step0133/examples/sketch_pattern_rectangular/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e37552ec593c640234e13760bf8ec483ae46346a/current/step0133/api-examples/sketch.rectangular-pattern/1.json)

#### circular_pattern {#sketch-circular-pattern}

Alignment is start, center or end; the original stays fixed. Reversal flips placement and the extra side of an even centered count. The original is included. Full rotations divide the angle by count; partial rotations divide it by count minus one. Center is fixed XY.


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
| source | Shape2D &#124; SketchPattern | — | Required | Earlier geometry in this Sketch.  |
| count | Scalar | — | Required | Original-inclusive count.  |
| center | tuple&#91;float, float&#93; &#124; None | — | None | Fixed local center; omitted means origin.  |
| angle | Scalar | — | 360 | Signed angular extent in degrees.  |
| alignment | str | — | start | Source alignment.  |
| reversed | bool | — | False | Reverse direction.  |

**Returns:** SketchPattern. Owner-local source and generated curves for later sketch operations.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e37552ec593c640234e13760bf8ec483ae46346a/current/step0133/examples/sketch_pattern_circular/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e37552ec593c640234e13760bf8ec483ae46346a/current/step0133/examples/sketch_pattern_circular/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e37552ec593c640234e13760bf8ec483ae46346a/current/step0133/examples/sketch_pattern_circular/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e37552ec593c640234e13760bf8ec483ae46346a/current/step0133/api-examples/sketch.circular-pattern/1.json)

#### mirror {#sketch-mirror}

Creates constrained copies across local Axis.X or Axis.Y. Source geometry and generated curves remain distinct. The returned handle refers only to the reflected copies; a linear, rectangular or circular pattern handle includes its original source. Mirroring an earlier mirror therefore does not mirror the earlier original again. Native chained operations bind initial observed curve identities; newly added instances after count edits are not implied.


```python
sketch.mirror(source, axis)
```

**Usage**

Mirror sketch curves with native symmetry constraints.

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
| source | Shape2D &#124; SketchPattern | — | Required | Earlier geometry in this Sketch.  |
| axis | [Axis](../../../api/geometry/#geometry-axis) | — | Required | Local X or Y axis.  |

**Returns:** SketchPattern. Owner-local reflected copies for later sketch operations.

**Complete examples**

**Mirror sketch curves with native symmetry constraints.**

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e37552ec593c640234e13760bf8ec483ae46346a/current/step0133/examples/sketch_pattern_mirror/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e37552ec593c640234e13760bf8ec483ae46346a/current/step0133/examples/sketch_pattern_mirror/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e37552ec593c640234e13760bf8ec483ae46346a/current/step0133/examples/sketch_pattern_mirror/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e37552ec593c640234e13760bf8ec483ae46346a/current/step0133/api-examples/sketch.mirror/1.json)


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

{{< /forge-details >}}

## Verification evidence

**26 verification obligations** · 8 functional specifications · 4 backend specifications

Snapshot: **step0133** · Qualification: **passed (adopted)**

Qualified source: `97b5eeac604b4fdcce0995fe91173678c24364ac`

Expand a check to see its acceptance criteria, test implementation and observed cases. A declared test is not evidence that it passed or that its assertions are sufficient.

Native runtime: solidcraft-cli 0.57.0.

[Full verification matrix](../../verification-matrix/)

{{< forge-record "ver-skpat-grid-count" "Grid count" "Legacy unit" "ok" "1 passed" >}}

Construct a derived symbolic grid and bind its seed.

**Acceptance criteria**

- Parameter roles and evaluated values, 62 copies, named count and pitch expressions, and the four translated commands match expected values.

Verification ID: `VER-SKPAT-GRID-COUNT`

Verifies: [`SPEC-SKPAT-COUNTS`](#spec-skpat-counts), [`BKS-SC-SKPAT-COPIES`](#bks-sc-skpat-copies)

Owner: unit.legacy

Test: **[TEST-SKPAT-GRID-COUNT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/97b5eeac604b4fdcce0995fe91173678c24364ac/tests/unit/test_sketch_patterns.py#L21)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/test_sketch_patterns.py::test_typed_grid_and_derived_count | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e37552ec593c640234e13760bf8ec483ae46346a/current/step0133/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-skpat-chain-source" "Chain source" "Legacy unit" "ok" "1 passed" >}}

Inspect a circular pattern followed by mirror lowering.

**Acceptance criteria**

- The second operation refers to the first pattern, angle has degree units and the command binds the three supplied curve names.

Verification ID: `VER-SKPAT-CHAIN-SOURCE`

Verifies: [`SPEC-SKPAT-SOURCE`](#spec-skpat-source), [`BKS-SC-SKPAT-COPIES`](#bks-sc-skpat-copies)

Owner: unit.legacy

Test: **[TEST-SKPAT-CHAIN-SOURCE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/97b5eeac604b4fdcce0995fe91173678c24364ac/tests/unit/test_sketch_patterns.py#L48)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/test_sketch_patterns.py::test_circular_and_mirror_chain_retains_source | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e37552ec593c640234e13760bf8ec483ae46346a/current/step0133/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-skpat-invalid-count" "Invalid count" "Frontend unit" "ok" "5 passed" >}}

Author five invalid literal linear counts.

**Acceptance criteria**

- Each invalid count raises ForgeError.

Verification ID: `VER-SKPAT-INVALID-COUNT`

Verifies: [`SPEC-SKPAT-COUNTS`](#spec-skpat-counts)

Owner: unit.frontend

Test: **[TEST-SKPAT-INVALID-COUNT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/97b5eeac604b4fdcce0995fe91173678c24364ac/tests/unit/frontend/test_sketch_pattern_validation.py#L11)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_sketch_pattern_validation.py::test_invalid_count&#91;-1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e37552ec593c640234e13760bf8ec483ae46346a/current/step0133/tests/unit.xml) |
| tests/unit/frontend/test_sketch_pattern_validation.py::test_invalid_count&#91;0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e37552ec593c640234e13760bf8ec483ae46346a/current/step0133/tests/unit.xml) |
| tests/unit/frontend/test_sketch_pattern_validation.py::test_invalid_count&#91;2.5&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e37552ec593c640234e13760bf8ec483ae46346a/current/step0133/tests/unit.xml) |
| tests/unit/frontend/test_sketch_pattern_validation.py::test_invalid_count&#91;501&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e37552ec593c640234e13760bf8ec483ae46346a/current/step0133/tests/unit.xml) |
| tests/unit/frontend/test_sketch_pattern_validation.py::test_invalid_count&#91;True&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e37552ec593c640234e13760bf8ec483ae46346a/current/step0133/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-skpat-invalid-owner" "Invalid owner" "Frontend unit" "ok" "1 passed" >}}

Use a foreign seed and a closed sketch.

**Acceptance criteria**

- Both operations raise ForgeError.

Verification ID: `VER-SKPAT-INVALID-OWNER`

Verifies: [`SPEC-SKPAT-SOURCE`](#spec-skpat-source)

Owner: unit.frontend

Test: **[TEST-SKPAT-INVALID-OWNER](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/97b5eeac604b4fdcce0995fe91173678c24364ac/tests/unit/frontend/test_sketch_pattern_validation.py#L23)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_sketch_pattern_validation.py::test_wrong_owner_and_closed_scope | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e37552ec593c640234e13760bf8ec483ae46346a/current/step0133/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-skpat-invalid-count-unit" "Invalid count unit" "Frontend unit" "ok" "1 passed" >}}

Use a length parameter as the pattern count.

**Acceptance criteria**

- ModelIR rejects the dimensional mismatch.

Verification ID: `VER-SKPAT-INVALID-COUNT-UNIT`

Verifies: [`SPEC-SKPAT-COUNTS`](#spec-skpat-counts)

Owner: unit.frontend

Test: **[TEST-SKPAT-INVALID-COUNT-UNIT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/97b5eeac604b4fdcce0995fe91173678c24364ac/tests/unit/frontend/test_sketch_pattern_validation.py#L40)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_sketch_pattern_validation.py::test_dimension_mismatch_rejected | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e37552ec593c640234e13760bf8ec483ae46346a/current/step0133/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-skpat-invalid-count-ratio" "Invalid count ratio" "Frontend unit" "ok" "1 passed" >}}

Use an incompatible length to angle ratio as count.

**Acceptance criteria**

- ModelIR raises ForgeError.

Verification ID: `VER-SKPAT-INVALID-COUNT-RATIO`

Verifies: [`SPEC-SKPAT-COUNTS`](#spec-skpat-counts)

Owner: unit.frontend

Test: **[TEST-SKPAT-INVALID-COUNT-RATIO](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/97b5eeac604b4fdcce0995fe91173678c24364ac/tests/unit/frontend/test_sketch_pattern_validation.py#L55)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_sketch_pattern_validation.py::test_incompatible_ratio_rejected | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e37552ec593c640234e13760bf8ec483ae46346a/current/step0133/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-skpat-grid-binding" "Grid binding" "Legacy unit" "ok" "1 passed" >}}

Resolve centered grid coordinates from reversed native response order.

**Acceptance criteria**

- The two corner indices and the center resolve to the independently expected curve IDs.

Verification ID: `VER-SKPAT-GRID-BINDING`

Verifies: [`BKS-SC-SKPAT-SUPPRESSION`](#bks-sc-skpat-suppression)

Owner: unit.legacy

Test: **[TEST-SKPAT-GRID-BINDING](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/97b5eeac604b4fdcce0995fe91173678c24364ac/tests/unit/test_sketch_patterns.py#L63)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/test_sketch_patterns.py::test_grid_binding_uses_observed_positions_not_return_order | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e37552ec593c640234e13760bf8ec483ae46346a/current/step0133/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-skpat-invalid-suppression" "Invalid suppression" "Frontend unit" "ok" "4 passed" >}}

Request seed, duplicate or out of range suppression positions.

**Acceptance criteria**

- All four requests raise ForgeError.

Verification ID: `VER-SKPAT-INVALID-SUPPRESSION`

Verifies: [`SPEC-SKPAT-SUPPRESSION`](#spec-skpat-suppression)

Owner: unit.frontend

Test: **[TEST-SKPAT-INVALID-SUPPRESSION](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/97b5eeac604b4fdcce0995fe91173678c24364ac/tests/unit/frontend/test_sketch_pattern_validation.py#L75)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_sketch_pattern_validation.py::test_invalid_suppression&#91;indices0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e37552ec593c640234e13760bf8ec483ae46346a/current/step0133/tests/unit.xml) |
| tests/unit/frontend/test_sketch_pattern_validation.py::test_invalid_suppression&#91;indices1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e37552ec593c640234e13760bf8ec483ae46346a/current/step0133/tests/unit.xml) |
| tests/unit/frontend/test_sketch_pattern_validation.py::test_invalid_suppression&#91;indices2&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e37552ec593c640234e13760bf8ec483ae46346a/current/step0133/tests/unit.xml) |
| tests/unit/frontend/test_sketch_pattern_validation.py::test_invalid_suppression&#91;indices3&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e37552ec593c640234e13760bf8ec483ae46346a/current/step0133/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-skpat-grid-pairs" "Grid pairs" "Legacy unit" "ok" "1 passed" >}}

Lower a grid with different pitches, alignments and reversal.

**Acceptance criteria**

- Copy count, both spacings, both native alignments and second reversal match expected values.

Verification ID: `VER-SKPAT-GRID-PAIRS`

Verifies: [`SPEC-SKPAT-COUNTS`](#spec-skpat-counts), [`BKS-SC-SKPAT-ALIGNMENT`](#bks-sc-skpat-alignment)

Owner: unit.legacy

Test: **[TEST-SKPAT-GRID-PAIRS](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/97b5eeac604b4fdcce0995fe91173678c24364ac/tests/unit/test_sketch_patterns.py#L89)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/test_sketch_patterns.py::test_rectangular_pairs_and_shared_spacing | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e37552ec593c640234e13760bf8ec483ae46346a/current/step0133/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-skpat-linear-vector" "Linear vector" "Legacy unit" "ok" "1 passed" >}}

Lower a diagonal local linear direction.

**Acceptance criteria**

- Four copies, normalized diagonal direction and one second-axis count match expected values.

Verification ID: `VER-SKPAT-LINEAR-VECTOR`

Verifies: [`SPEC-SKPAT-ALIGNMENT`](#spec-skpat-alignment), [`BKS-SC-SKPAT-ALIGNMENT`](#bks-sc-skpat-alignment)

Owner: unit.legacy

Test: **[TEST-SKPAT-LINEAR-VECTOR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/97b5eeac604b4fdcce0995fe91173678c24364ac/tests/unit/test_sketch_patterns.py#L111)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/test_sketch_patterns.py::test_linear_vector_and_local_direction | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e37552ec593c640234e13760bf8ec483ae46346a/current/step0133/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-skpat-invalid-direction" "Invalid direction" "Frontend unit" "ok" "3 passed" >}}

Construct rows with out of plane or zero directions.

**Acceptance criteria**

- All three invalid directions raise ForgeError.

Verification ID: `VER-SKPAT-INVALID-DIRECTION`

Verifies: [`SPEC-SKPAT-ALIGNMENT`](#spec-skpat-alignment)

Owner: unit.frontend

Test: **[TEST-SKPAT-INVALID-DIRECTION](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/97b5eeac604b4fdcce0995fe91173678c24364ac/tests/unit/frontend/test_sketch_pattern_validation.py#L94)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_sketch_pattern_validation.py::test_invalid_linear_direction&#91;Z&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e37552ec593c640234e13760bf8ec483ae46346a/current/step0133/tests/unit.xml) |
| tests/unit/frontend/test_sketch_pattern_validation.py::test_invalid_linear_direction&#91;direction1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e37552ec593c640234e13760bf8ec483ae46346a/current/step0133/tests/unit.xml) |
| tests/unit/frontend/test_sketch_pattern_validation.py::test_invalid_linear_direction&#91;direction2&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e37552ec593c640234e13760bf8ec483ae46346a/current/step0133/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-skpat-grid-count-pair" "Grid count pair" "Frontend unit" "ok" "1 passed" >}}

Provide one scalar rectangular count.

**Acceptance criteria**

- ForgeError names the count requirement.

Verification ID: `VER-SKPAT-GRID-COUNT-PAIR`

Verifies: [`SPEC-SKPAT-COUNTS`](#spec-skpat-counts)

Owner: unit.frontend

Test: **[TEST-SKPAT-GRID-COUNT-PAIR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/97b5eeac604b4fdcce0995fe91173678c24364ac/tests/unit/frontend/test_sketch_pattern_validation.py#L106)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_sketch_pattern_validation.py::test_rectangular_requires_two_counts | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e37552ec593c640234e13760bf8ec483ae46346a/current/step0133/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-skpat-alignment-lowering" "Alignment lowering" "Legacy unit" "ok" "3 passed" >}}

Inspect neutral and native alignment for three public values.

**Acceptance criteria**

- Both linear and circular patterns preserve the neutral value and lower to the independently expected native value.

Verification ID: `VER-SKPAT-ALIGNMENT-LOWERING`

Verifies: [`BKS-SC-SKPAT-ALIGNMENT`](#bks-sc-skpat-alignment)

Owner: unit.legacy

Test: **[TEST-SKPAT-ALIGNMENT-LOWERING](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/97b5eeac604b4fdcce0995fe91173678c24364ac/tests/unit/test_sketch_patterns.py#L128)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/test_sketch_patterns.py::test_alignment_is_neutral_until_native_lowering&#91;center-center&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e37552ec593c640234e13760bf8ec483ae46346a/current/step0133/tests/unit.xml) |
| tests/unit/test_sketch_patterns.py::test_alignment_is_neutral_until_native_lowering&#91;end-left&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e37552ec593c640234e13760bf8ec483ae46346a/current/step0133/tests/unit.xml) |
| tests/unit/test_sketch_patterns.py::test_alignment_is_neutral_until_native_lowering&#91;start-right&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e37552ec593c640234e13760bf8ec483ae46346a/current/step0133/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-skpat-invalid-alignment" "Invalid alignment" "Frontend unit" "ok" "3 passed" >}}

Use two obsolete and one invalid alignment value.

**Acceptance criteria**

- Each raises ForgeError.

Verification ID: `VER-SKPAT-INVALID-ALIGNMENT`

Verifies: [`SPEC-SKPAT-ALIGNMENT`](#spec-skpat-alignment)

Owner: unit.frontend

Test: **[TEST-SKPAT-INVALID-ALIGNMENT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/97b5eeac604b4fdcce0995fe91173678c24364ac/tests/unit/frontend/test_sketch_pattern_validation.py#L119)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_sketch_pattern_validation.py::test_old_public_alignment_is_rejected&#91;invalid&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e37552ec593c640234e13760bf8ec483ae46346a/current/step0133/tests/unit.xml) |
| tests/unit/frontend/test_sketch_pattern_validation.py::test_old_public_alignment_is_rejected&#91;left&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e37552ec593c640234e13760bf8ec483ae46346a/current/step0133/tests/unit.xml) |
| tests/unit/frontend/test_sketch_pattern_validation.py::test_old_public_alignment_is_rejected&#91;right&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e37552ec593c640234e13760bf8ec483ae46346a/current/step0133/tests/unit.xml) |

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

Test: **[TEST-SKPAT-NATIVE-SAVED-EXAMPLES](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/97b5eeac604b4fdcce0995fe91173678c24364ac/tests/integration/forge/test_sketch_patterns_native.py#L27)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_sketch_patterns_native.py::test_native_pattern&#91;circular-4-8-144000-10&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e37552ec593c640234e13760bf8ec483ae46346a/current/step0133/native-workers/worker-3/tests/backend.xml) |
| tests/integration/forge/test_sketch_patterns_native.py::test_native_pattern&#91;linear-5-8-240000-10&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e37552ec593c640234e13760bf8ec483ae46346a/current/step0133/native-workers/worker-3/tests/backend.xml) |
| tests/integration/forge/test_sketch_patterns_native.py::test_native_pattern&#91;mirror-2-8-80000-10&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e37552ec593c640234e13760bf8ec483ae46346a/current/step0133/native-workers/worker-3/tests/backend.xml) |
| tests/integration/forge/test_sketch_patterns_native.py::test_native_pattern&#91;rectangular-63-20-5670000-15&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e37552ec593c640234e13760bf8ec483ae46346a/current/step0133/native-workers/worker-3/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-skpat-native-suppression" "Native suppression" "Forge native" "ok" "1 passed" >}}

Suppress two generated circles, reopen, grow, shrink and reenable construction curves.

**Acceptance criteria**

- Two expected suppressed positions and IDs survive the tested edits; closed cut volumes agree before and after each edit and reenabling all circles restores the full count.

Verification ID: `VER-SKPAT-NATIVE-SUPPRESSION`

Verifies: [`SPEC-SKPAT-SUPPRESSION`](#spec-skpat-suppression), [`BKS-SC-SKPAT-SUPPRESSION`](#bks-sc-skpat-suppression)

Owner: integration.forge

Test: **[TEST-SKPAT-NATIVE-SUPPRESSION](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/97b5eeac604b4fdcce0995fe91173678c24364ac/tests/integration/forge/test_sketch_patterns_native.py#L142)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_sketch_patterns_native.py::test_native_rectangular_suppression | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e37552ec593c640234e13760bf8ec483ae46346a/current/step0133/native-workers/worker-3/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-skpat-native-unequal-pitch" "Native unequal pitch" "Forge native" "ok" "1 passed" >}}

Execute a 9 by 7 circle grid with 76 and 70 mm pitches.

**Acceptance criteria**

- The exact 63 center positions and closed cut volume match independent expected geometry.

Verification ID: `VER-SKPAT-NATIVE-UNEQUAL-PITCH`

Verifies: [`SPEC-SKPAT-COUNTS`](#spec-skpat-counts), [`SPEC-SKPAT-ALIGNMENT`](#spec-skpat-alignment)

Owner: integration.forge

Test: **[TEST-SKPAT-NATIVE-UNEQUAL-PITCH](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/97b5eeac604b4fdcce0995fe91173678c24364ac/tests/integration/forge/test_sketch_patterns_native.py#L202)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_sketch_patterns_native.py::test_native_rectangular_unequal_pitches | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e37552ec593c640234e13760bf8ec483ae46346a/current/step0133/native-workers/worker-3/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-skpat-native-quadrants" "Native quadrants" "Forge native" "ok" "1 passed" >}}

Mirror a circle into four quadrants and edit the saved X parameter.

**Acceptance criteria**

- Exactly four expected centers, unchanged curve IDs and independent closed cut volume agree before and after the edit.

Verification ID: `VER-SKPAT-NATIVE-QUADRANTS`

Verifies: [`SPEC-SKPAT-MIRROR`](#spec-skpat-mirror), [`SPEC-SKPAT-SAVED`](#spec-skpat-saved)

Owner: integration.forge

Test: **[TEST-SKPAT-NATIVE-QUADRANTS](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/97b5eeac604b4fdcce0995fe91173678c24364ac/tests/integration/forge/test_sketch_patterns_native.py#L232)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_sketch_patterns_native.py::test_mirror_result_contains_only_reflected_copies | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e37552ec593c640234e13760bf8ec483ae46346a/current/step0133/native-workers/worker-3/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-skpat-native-linear-alignment" "Native linear alignment" "Legacy native" "ok" "1 passed" >}}

Observe seven fixed rows including reversal, negative pitch and odd/even counts.

**Acceptance criteria**

- Every native source stays at its original center; the set and total count of observed centers equal the independent expected rows.

Verification ID: `VER-SKPAT-NATIVE-LINEAR-ALIGNMENT`

Verifies: [`SPEC-SKPAT-ALIGNMENT`](#spec-skpat-alignment), [`BKS-SC-SKPAT-ALIGNMENT`](#bks-sc-skpat-alignment)

Owner: native.legacy

Test: **[TEST-SKPAT-NATIVE-LINEAR-ALIGNMENT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/97b5eeac604b4fdcce0995fe91173678c24364ac/tests/native_legacy/test_pattern_alignment_native.py#L19)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/native_legacy/test_pattern_alignment_native.py::test_sketch_linear_alignment_and_source_identity | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e37552ec593c640234e13760bf8ec483ae46346a/current/step0133/native-workers/worker-2/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-skpat-native-angular-grid" "Native angular grid" "Legacy native" "ok" "1 passed" >}}

Observe six fixed angular rows and one reversed rectangular grid.

**Acceptance criteria**

- All expected centers and source identities agree for partial/full rotation, start/center/end, reversal and independent rectangular pitch.

Verification ID: `VER-SKPAT-NATIVE-ANGULAR-GRID`

Verifies: [`SPEC-SKPAT-ALIGNMENT`](#spec-skpat-alignment), [`SPEC-SKPAT-CIRCULAR`](#spec-skpat-circular)

Owner: native.legacy

Test: **[TEST-SKPAT-NATIVE-ANGULAR-GRID](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/97b5eeac604b4fdcce0995fe91173678c24364ac/tests/native_legacy/test_pattern_alignment_native.py#L71)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/native_legacy/test_pattern_alignment_native.py::test_sketch_circular_and_rectangular_alignment | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e37552ec593c640234e13760bf8ec483ae46346a/current/step0133/native-workers/worker-2/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-skpat-native-mixed-mirror" "Native mixed mirror" "Legacy native" "ok" "1 passed" >}}

Combine a mirrored arc contour, a circular pattern and a linear row.

**Acceptance criteria**

- There are 21 normal curves and nine profiles; four guide centroids are symmetric and guide areas and five circle centers match independent expectations.

Verification ID: `VER-SKPAT-NATIVE-MIXED-MIRROR`

Verifies: [`SPEC-SKPAT-MIRROR`](#spec-skpat-mirror), [`SPEC-SKPAT-SOURCE`](#spec-skpat-source)

Owner: native.legacy

Test: **[TEST-SKPAT-NATIVE-MIXED-MIRROR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/97b5eeac604b4fdcce0995fe91173678c24364ac/tests/native_legacy/test_pattern_alignment_native.py#L142)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/native_legacy/test_pattern_alignment_native.py::test_mixed_patterns_and_double_mirror | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e37552ec593c640234e13760bf8ec483ae46346a/current/step0133/native-workers/worker-2/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-skpat-auto-ir" "Auto ir" "Legacy unit" "ok" "1 passed" >}}

Construct a public opted-in row and inspect its exact applied-cut switch and native count expression.

**Acceptance criteria**

- The cut, original expression and editable declaration retain identity; the only declared input is the authored driver; native count uses zero-only conditional.

Verification ID: `VER-SKPAT-AUTO-IR`

Verifies: [`SPEC-SKPAT-AUTO-SUPPRESSION`](#spec-skpat-auto-suppression), [`BKS-SC-SKPAT-AUTO-SUPPRESSION`](#bks-sc-skpat-auto-suppression)

Owner: unit.legacy

Test: **[TEST-SKPAT-AUTO-IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/97b5eeac604b4fdcce0995fe91173678c24364ac/tests/unit/test_sketch_patterns.py#L139)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/test_sketch_patterns.py::test_automatic_pattern_binds_exclusive_cut | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e37552ec593c640234e13760bf8ec483ae46346a/current/step0133/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-skpat-auto-invalid" "Auto invalid" "Frontend unit" "ok" "9 passed" >}}

Author invalid initial counts and unsupported opted-in contexts.

**Acceptance criteria**

- Each invalid count, mixed sketch, selected profile, unattached extrusion or non-cut use raises ForgeError before native execution.

Verification ID: `VER-SKPAT-AUTO-INVALID`

Verifies: [`SPEC-SKPAT-AUTO-SUPPRESSION`](#spec-skpat-auto-suppression)

Owner: unit.frontend

Test: **[TEST-SKPAT-AUTO-INVALID](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/97b5eeac604b4fdcce0995fe91173678c24364ac/tests/unit/frontend/test_sketch_pattern_validation.py#L132)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_sketch_pattern_validation.py::test_automatic_pattern_rejects_invalid_initial_count&#91;-1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e37552ec593c640234e13760bf8ec483ae46346a/current/step0133/tests/unit.xml) |
| tests/unit/frontend/test_sketch_pattern_validation.py::test_automatic_pattern_rejects_invalid_initial_count&#91;0.5&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e37552ec593c640234e13760bf8ec483ae46346a/current/step0133/tests/unit.xml) |
| tests/unit/frontend/test_sketch_pattern_validation.py::test_automatic_pattern_rejects_invalid_initial_count&#91;0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e37552ec593c640234e13760bf8ec483ae46346a/current/step0133/tests/unit.xml) |
| tests/unit/frontend/test_sketch_pattern_validation.py::test_automatic_pattern_rejects_invalid_initial_count&#91;2.5&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e37552ec593c640234e13760bf8ec483ae46346a/current/step0133/tests/unit.xml) |
| tests/unit/frontend/test_sketch_pattern_validation.py::test_automatic_pattern_rejects_invalid_initial_count&#91;501&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e37552ec593c640234e13760bf8ec483ae46346a/current/step0133/tests/unit.xml) |

Test: **[TEST-SKPAT-AUTO-CONTEXT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/97b5eeac604b4fdcce0995fe91173678c24364ac/tests/unit/frontend/test_sketch_pattern_validation.py#L145)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_sketch_pattern_validation.py::test_automatic_pattern_rejects_unsupported_context&#91;join&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e37552ec593c640234e13760bf8ec483ae46346a/current/step0133/tests/unit.xml) |
| tests/unit/frontend/test_sketch_pattern_validation.py::test_automatic_pattern_rejects_unsupported_context&#91;mixed&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e37552ec593c640234e13760bf8ec483ae46346a/current/step0133/tests/unit.xml) |
| tests/unit/frontend/test_sketch_pattern_validation.py::test_automatic_pattern_rejects_unsupported_context&#91;selection&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e37552ec593c640234e13760bf8ec483ae46346a/current/step0133/tests/unit.xml) |
| tests/unit/frontend/test_sketch_pattern_validation.py::test_automatic_pattern_rejects_unsupported_context&#91;unapplied&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e37552ec593c640234e13760bf8ec483ae46346a/current/step0133/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-skpat-auto-saved" "Auto saved" "Forge native" "ok" "1 passed" >}}

Build public plate once, save and reopen, then edit native parameters across zero and positive counts.

**Acceptance criteria**

- Independent expected volumes, bounds, hole counts and exact native cut identity agree at every state; required cut stays active and native user parameters equal authored declarations.
- Initial positive count and later zero retain the same native sketch and dependent cut; positive edits restore geometry without Python replay.

Verification ID: `VER-SKPAT-AUTO-SAVED`

Verifies: [`SPEC-SKPAT-AUTO-SUPPRESSION`](#spec-skpat-auto-suppression), [`BKS-SC-SKPAT-AUTO-SUPPRESSION`](#bks-sc-skpat-auto-suppression)

Owner: integration.forge

Test: **[TEST-SKPAT-AUTO-SAVED](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/97b5eeac604b4fdcce0995fe91173678c24364ac/tests/integration/forge/test_automatic_pattern_native.py#L11)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_automatic_pattern_native.py::test_automatic_pattern_saved_native_edits | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e37552ec593c640234e13760bf8ec483ae46346a/current/step0133/native-workers/worker-4/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-skpat-auto-edit-domain" "Auto edit domain" "Forge native" "ok" "2 passed" >}}

Edit a direct and two-input count through zero and invalid nonzero values on the saved native part.

**Acceptance criteria**

- Zero and subsequent valid positive counts produce exact volume and suppression; negative, fractional and excessive counts fail atomically.
- Changing the second dependency alone switches the same cut; no added user parameter appears.

Verification ID: `VER-SKPAT-AUTO-EDIT-DOMAIN`

Verifies: [`SPEC-SKPAT-AUTO-SUPPRESSION`](#spec-skpat-auto-suppression), [`BKS-SC-SKPAT-AUTO-SUPPRESSION`](#bks-sc-skpat-auto-suppression)

Owner: integration.forge

Test: **[TEST-SKPAT-AUTO-EDIT-DOMAIN](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/97b5eeac604b4fdcce0995fe91173678c24364ac/tests/integration/forge/test_automatic_pattern_native.py#L94)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_automatic_pattern_native.py::test_automatic_pattern_count_domain&#91;False&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e37552ec593c640234e13760bf8ec483ae46346a/current/step0133/native-workers/worker-4/tests/backend.xml) |
| tests/integration/forge/test_automatic_pattern_native.py::test_automatic_pattern_count_domain&#91;True&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e37552ec593c640234e13760bf8ec483ae46346a/current/step0133/native-workers/worker-4/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-skpat-auto-sheet" "Auto sheet" "Forge native" "ok" "1 passed" >}}

Build two independent editable sheet definitions, a linked occurrence and a fixed positive definition, then edit the saved native model.

**Acceptance criteria**

- Each cut identity and linked definition persists; independent driver changes affect only the intended definition.
- Exact flat cut centers, radii, bend length, closed volume and bounds match the independent expected geometry; fixed positive input creates no additional parameter.

Verification ID: `VER-SKPAT-AUTO-SHEET`

Verifies: [`SPEC-SKPAT-AUTO-SUPPRESSION`](#spec-skpat-auto-suppression), [`BKS-SC-SKPAT-AUTO-SUPPRESSION`](#bks-sc-skpat-auto-suppression)

Owner: integration.forge

Test: **[TEST-SKPAT-AUTO-SHEET](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/97b5eeac604b4fdcce0995fe91173678c24364ac/tests/integration/forge/test_automatic_pattern_native.py#L176)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_automatic_pattern_native.py::test_automatic_pattern_independent_sheet_definitions | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e37552ec593c640234e13760bf8ec483ae46346a/current/step0133/native-workers/worker-4/tests/backend.xml) |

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
| [`BKS-SC-SKPAT-COPIES`](#bks-sc-skpat-copies) | Copies | [`SPEC-SKPAT-SOURCE`](#spec-skpat-source), [`SPEC-SKPAT-COUNTS`](#spec-skpat-counts), [`SPEC-SKPAT-CIRCULAR`](#spec-skpat-circular), [`SPEC-SKPAT-MIRROR`](#spec-skpat-mirror) |
| [`BKS-SC-SKPAT-ALIGNMENT`](#bks-sc-skpat-alignment) | Alignment | [`SPEC-SKPAT-ALIGNMENT`](#spec-skpat-alignment) |
| [`BKS-SC-SKPAT-SUPPRESSION`](#bks-sc-skpat-suppression) | Suppression | [`SPEC-SKPAT-SUPPRESSION`](#spec-skpat-suppression) |
| [`BKS-SC-SKPAT-AUTO-SUPPRESSION`](#bks-sc-skpat-auto-suppression) | Auto suppression | [`SPEC-SKPAT-AUTO-SUPPRESSION`](#spec-skpat-auto-suppression) |

{{< /forge-details >}}

