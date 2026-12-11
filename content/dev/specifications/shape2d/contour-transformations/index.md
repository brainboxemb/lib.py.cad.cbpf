---
title: "Independent contour copy and mirror"
sidebar:
  exclude: true
excludeSearch: true
---

Create an independent copy of a closed contour.

Snapshot **step0137** · passed (adopted)

[API reference](../../../api/) · [Expected behavior](#expected-behavior) · [Verification evidence](#verification-evidence)

## Independent rounded contours

```python
from cbpf import Axis, Polygon2D, Sketch

with Sketch("Independent contours") as sketch:
    seed = Polygon2D(
        [("a", (10, 5, 2)), ("b", (22, 5)), ("c", (22, 13)), ("d", (10, 13))]
    )
    seed.copy().move(x=30)
    seed.copy().mirror(Axis.Y)
    seed.move(y=10)

model = sketch
```

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/examples/contour_copy_mirror/model.sc) · [Geometry verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/examples/contour_copy_mirror/verification.json) · [Saved-edit trace](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/examples/contour_copy_mirror/reopen-session.json) · [Native session trace](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/examples/contour_copy_mirror/session.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/examples/contour_copy_mirror/ir.json) · [Execution evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/examples/contour_copy_mirror/execution.json)

![Native model preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/examples/contour_copy_mirror/preview.png)

## Expected behavior

| Behavior | What Forge must do |
| --- | --- |
| {{< forge-anchor "spec-cmirror-independent" "Independent" >}} | Copy a Polygon2D or Path2D as a distinct authored contour retaining names, symbolic dimensions, exact arcs and radii. Independent movement or reflection does not change the original. |
| {{< forge-anchor "spec-cmirror-reflect" "Reflect" >}} | Axis.X reflects local Y and Axis.Y reflects local X through the origin. A standalone reflection returns an independent value and reflects the separate translation consistently. |
| {{< forge-anchor "spec-cmirror-owner" "Owner" >}} | Modify an owned contour only in its active sketch; reject closed or foreign sketch use and nonplanar reflection axes. |
| {{< forge-anchor "spec-cmirror-native" "Native" >}} | Independent contours retain separate authored geometry and do not imply an associative native sketch mirror pattern. |

{{< forge-details "API definition — signatures, parameters and examples" >}}

[Standalone API Reference](../../../api/)

## API definition

Snapshot: **step0137**

Qualified source: `612ac14e481b4fea2ddf6f3fd6daf0b54813b540`

Qualification: **passed (adopted)**

### Shape 2D

#### copy {#shape2d-copy}

Copy a Polygon2D or Path2D profile. The copy preserves the named vertices and segments, circular arcs, corner radii and parameter expressions of the original.

Inside an active sketch, the copy is added as a separate entity. Moving or reflecting either contour does not change the other. Outside a sketch, the result is a separate planar profile.

A contour belonging to a sketch can be copied only while that same sketch is active.


```python
contour.copy()
```

**Usage**

Keep an independent contour.

```python
from cbpf import Polygon2D, Sketch
with Sketch() as sketch:
    seed = Polygon2D([(10, 5), (22, 5), (10, 13)])
    seed.copy().move(x=30)
model = sketch
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |

**Returns:** Contour2D. A new independent closed contour.

**Complete examples**

**Independent rounded contours**

```python
from cbpf import Axis, Polygon2D, Sketch

with Sketch("Independent contours") as sketch:
    seed = Polygon2D(
        [("a", (10, 5, 2)), ("b", (22, 5)), ("c", (22, 13)), ("d", (10, 13))]
    )
    seed.copy().move(x=30)
    seed.copy().mirror(Axis.Y)
    seed.move(y=10)

model = sketch
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/examples/contour_copy_mirror/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/examples/contour_copy_mirror/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/examples/contour_copy_mirror/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/api-examples/shape2d.copy/1.json)

#### mirror {#shape2d-mirror}

Reflect a Polygon2D or Path2D profile across a line through the local origin. Axis.X reverses the Y coordinates; Axis.Y reverses the X coordinates. Segment names, circular arcs, corner radii and parameter relationships are preserved.

**Inside a sketch.** The operation changes the selected contour and returns the same entity. Copy the contour first if the original should remain unchanged.

**Outside a sketch.** The operation returns a new independent planar profile.

Unlike Sketch.mirror, this method does not create a symmetry-constrained pattern. The reflected contour and the original can be changed independently.


```python
contour.mirror(axis)
```

**Usage**

Keep an independent contour.

```python
from cbpf import Axis, Polygon2D, Sketch
with Sketch() as sketch:
    seed = Polygon2D([(10, 5), (22, 5), (10, 13)])
    seed.copy().mirror(Axis.Y)
model = sketch
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| axis | [Axis](../../../api/geometry/#geometry-axis) | — | Required | Local X or Y reflection line through the origin.  |

**Returns:** Contour2D. The modified sketch entity or a new independent profile.

**Complete examples**

**Independent rounded contours**

```python
from cbpf import Axis, Polygon2D, Sketch

with Sketch("Independent contours") as sketch:
    seed = Polygon2D(
        [("a", (10, 5, 2)), ("b", (22, 5)), ("c", (22, 13)), ("d", (10, 13))]
    )
    seed.copy().move(x=30)
    seed.copy().mirror(Axis.Y)
    seed.move(y=10)

model = sketch
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | not verified |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/examples/contour_copy_mirror/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/examples/contour_copy_mirror/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/examples/contour_copy_mirror/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/api-examples/shape2d.mirror/1.json)


{{< /forge-details >}}

{{< forge-details "Backend specification — how the contract is realized" >}}

#### solidcraft · Contours {#bks-sc-cmirror-contours}

Realize independent authored contours with their exact arcs and rounded corners, without a native associative mirror dependency between them.

Realizes: [`SPEC-CMIRROR-INDEPENDENT`](#spec-cmirror-independent), [`SPEC-CMIRROR-REFLECT`](#spec-cmirror-reflect), [`SPEC-CMIRROR-NATIVE`](#spec-cmirror-native)

{{< /forge-details >}}

## Verification evidence

**4 verification obligations** · 4 functional specifications · 1 backend specifications

Snapshot: **step0137** · Qualification: **passed (adopted)**

Qualified source: `612ac14e481b4fea2ddf6f3fd6daf0b54813b540`

Expand a check to see its acceptance criteria, test implementation and observed cases. A declared test is not evidence that it passed or that its assertions are sufficient.

Native runtime: solidcraft-cli 0.57.0.

[Full verification matrix](../../verification-matrix/)

{{< forge-record "ver-cmirror-owned-copy" "Owned copy" "Frontend unit" "ok" "1 passed" >}}

Copy, reflect and independently move a named symbolic polygon inside its sketch.

**Acceptance criteria**

- Three distinct contours retain expected placements, segment names, corner radius and exact symbolic negation.

Verification ID: `VER-CMIRROR-OWNED-COPY`

Verifies: [`SPEC-CMIRROR-INDEPENDENT`](#spec-cmirror-independent), [`SPEC-CMIRROR-REFLECT`](#spec-cmirror-reflect)

Owner: unit.frontend

Test: **[TEST-CMIRROR-OWNED-COPY](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/612ac14e481b4fea2ddf6f3fd6daf0b54813b540/tests/unit/frontend/test_contour_transformations.py#L21)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_contour_transformations.py::test_independent_owned_copy_and_mirror | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-cmirror-standalone" "Standalone" "Frontend unit" "ok" "1 passed" >}}

Reflect a moved standalone arc contour across X.

**Acceptance criteria**

- Original and reflected offsets, reflected arc through-point and retained segment names match independent expected values.

Verification ID: `VER-CMIRROR-STANDALONE`

Verifies: [`SPEC-CMIRROR-REFLECT`](#spec-cmirror-reflect), [`SPEC-CMIRROR-INDEPENDENT`](#spec-cmirror-independent)

Owner: unit.frontend

Test: **[TEST-CMIRROR-STANDALONE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/612ac14e481b4fea2ddf6f3fd6daf0b54813b540/tests/unit/frontend/test_contour_transformations.py#L52)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_contour_transformations.py::test_standalone_moved_arc_mirror_preserves_source_and_offset | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-cmirror-invalid-owner" "Invalid owner" "Frontend unit" "ok" "1 passed" >}}

Attempt invalid owner-scope operations and a nonplanar reflection.

**Acceptance criteria**

- All four invalid operations raise ForgeError.

Verification ID: `VER-CMIRROR-INVALID-OWNER`

Verifies: [`SPEC-CMIRROR-OWNER`](#spec-cmirror-owner)

Owner: unit.frontend

Test: **[TEST-CMIRROR-INVALID-OWNER](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/612ac14e481b4fea2ddf6f3fd6daf0b54813b540/tests/unit/frontend/test_contour_transformations.py#L76)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_contour_transformations.py::test_contour_transform_scope_is_explicit | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-sc-cmirror-reopen" "Cmirror reopen" "Legacy native" "ok" "1 passed" >}}

Execute the documented independent rounded contours and inspect the reopened sketch.

**Acceptance criteria**

- Expected IR agrees, 15 normal curves, three arcs with exact centers and radii, three independent profile areas and stable curve IDs are observed. Three native sketch fillets execute and no solid bodies are created.

Verification ID: `VER-SC-CMIRROR-REOPEN`

Verifies: [`BKS-SC-CMIRROR-CONTOURS`](#bks-sc-cmirror-contours), [`SPEC-CMIRROR-NATIVE`](#spec-cmirror-native)

Owner: native.legacy

Test: **[TEST-SC-CMIRROR-REOPEN](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/612ac14e481b4fea2ddf6f3fd6daf0b54813b540/tests/native_legacy/test_contour_transformations_native.py#L18)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/native_legacy/test_contour_transformations_native.py::test_documented_independent_rounded_contours | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cf0feee4101f1f0b23836119c31e8ebeedeb1de7/current/step0137/native-workers/worker-3/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-details "Controlled specification references" >}}

| Identity | Contract | Refines / realizes |
| --- | --- | --- |
| [`SPEC-CMIRROR-INDEPENDENT`](#spec-cmirror-independent) | Independent | — |
| [`SPEC-CMIRROR-REFLECT`](#spec-cmirror-reflect) | Reflect | — |
| [`SPEC-CMIRROR-OWNER`](#spec-cmirror-owner) | Owner | — |
| [`SPEC-CMIRROR-NATIVE`](#spec-cmirror-native) | Native | — |
| [`BKS-SC-CMIRROR-CONTOURS`](#bks-sc-cmirror-contours) | Contours | [`SPEC-CMIRROR-INDEPENDENT`](#spec-cmirror-independent), [`SPEC-CMIRROR-REFLECT`](#spec-cmirror-reflect), [`SPEC-CMIRROR-NATIVE`](#spec-cmirror-native) |

{{< /forge-details >}}

