---
title: "Independent contour copy and mirror"
sidebar:
  exclude: true
excludeSearch: true
---

Create an independent Polygon2D or Path2D contour.

Snapshot **step0132** · passed (adopted)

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

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1e21ea6c322b9dec61c4476f0798f8faa05c615c/current/step0132/examples/contour_copy_mirror/model.sc) · [Geometry verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1e21ea6c322b9dec61c4476f0798f8faa05c615c/current/step0132/examples/contour_copy_mirror/verification.json) · [Saved-edit trace](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1e21ea6c322b9dec61c4476f0798f8faa05c615c/current/step0132/examples/contour_copy_mirror/reopen-session.json) · [Native session trace](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1e21ea6c322b9dec61c4476f0798f8faa05c615c/current/step0132/examples/contour_copy_mirror/session.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1e21ea6c322b9dec61c4476f0798f8faa05c615c/current/step0132/examples/contour_copy_mirror/ir.json) · [Execution evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1e21ea6c322b9dec61c4476f0798f8faa05c615c/current/step0132/examples/contour_copy_mirror/execution.json)

![Native model preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/1e21ea6c322b9dec61c4476f0798f8faa05c615c/current/step0132/examples/contour_copy_mirror/preview.png)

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

Snapshot: **step0132**

Qualified source: `acd3d10e1e5195470d9926b4390b8c465b9dd155`

Qualification: **passed (adopted)**

### Shape 2D

#### copy {#shape2d-copy}

Creates a new independent authored contour, preserving semantic names, exact arcs, corner radii and symbolic dimensions. Inside an active Sketch, the result is registered as a distinct entity; later movement or reflection of either handle does not change the other. Outside a Sketch, returns a separate planar value. A closed or foreign Sketch cannot be modified.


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

**Returns:** Contour2D. New independent Polygon2D or Path2D handle.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1e21ea6c322b9dec61c4476f0798f8faa05c615c/current/step0132/examples/contour_copy_mirror/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1e21ea6c322b9dec61c4476f0798f8faa05c615c/current/step0132/examples/contour_copy_mirror/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1e21ea6c322b9dec61c4476f0798f8faa05c615c/current/step0132/examples/contour_copy_mirror/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1e21ea6c322b9dec61c4476f0798f8faa05c615c/current/step0132/api-examples/shape2d.copy/1.json)

#### mirror {#shape2d-mirror}

Available on Polygon2D and Path2D. Axis.X reflects Y and Axis.Y reflects X across the respective local origin line. In an active Sketch this changes only the receiver; outside a Sketch it returns a new value. Use copy() first to keep the original unchanged. Unlike sketch.mirror(), this is not a native associative mirror pattern. Shared symbolic dimensions remain editable; exact arcs, radii and names are preserved.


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

**Returns:** Contour2D. The same active sketch handle or a new standalone value.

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

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1e21ea6c322b9dec61c4476f0798f8faa05c615c/current/step0132/examples/contour_copy_mirror/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1e21ea6c322b9dec61c4476f0798f8faa05c615c/current/step0132/examples/contour_copy_mirror/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1e21ea6c322b9dec61c4476f0798f8faa05c615c/current/step0132/examples/contour_copy_mirror/verification.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1e21ea6c322b9dec61c4476f0798f8faa05c615c/current/step0132/api-examples/shape2d.mirror/1.json)


{{< /forge-details >}}

{{< forge-details "Backend specification — how the contract is realized" >}}

#### solidcraft · Contours {#bks-sc-cmirror-contours}

Realize independent authored contours with their exact arcs and rounded corners, without a native associative mirror dependency between them.

Realizes: [`SPEC-CMIRROR-INDEPENDENT`](#spec-cmirror-independent), [`SPEC-CMIRROR-REFLECT`](#spec-cmirror-reflect), [`SPEC-CMIRROR-NATIVE`](#spec-cmirror-native)

{{< /forge-details >}}

## Verification evidence

**4 verification obligations** · 4 functional specifications · 1 backend specifications

Snapshot: **step0132** · Qualification: **passed (adopted)**

Qualified source: `acd3d10e1e5195470d9926b4390b8c465b9dd155`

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

Test: **[TEST-CMIRROR-OWNED-COPY](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/acd3d10e1e5195470d9926b4390b8c465b9dd155/tests/unit/frontend/test_contour_transformations.py#L21)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_contour_transformations.py::test_independent_owned_copy_and_mirror | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1e21ea6c322b9dec61c4476f0798f8faa05c615c/current/step0132/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-cmirror-standalone" "Standalone" "Frontend unit" "ok" "1 passed" >}}

Reflect a moved standalone arc contour across X.

**Acceptance criteria**

- Original and reflected offsets, reflected arc through-point and retained segment names match independent expected values.

Verification ID: `VER-CMIRROR-STANDALONE`

Verifies: [`SPEC-CMIRROR-REFLECT`](#spec-cmirror-reflect), [`SPEC-CMIRROR-INDEPENDENT`](#spec-cmirror-independent)

Owner: unit.frontend

Test: **[TEST-CMIRROR-STANDALONE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/acd3d10e1e5195470d9926b4390b8c465b9dd155/tests/unit/frontend/test_contour_transformations.py#L52)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_contour_transformations.py::test_standalone_moved_arc_mirror_preserves_source_and_offset | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1e21ea6c322b9dec61c4476f0798f8faa05c615c/current/step0132/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-cmirror-invalid-owner" "Invalid owner" "Frontend unit" "ok" "1 passed" >}}

Attempt invalid owner-scope operations and a nonplanar reflection.

**Acceptance criteria**

- All four invalid operations raise ForgeError.

Verification ID: `VER-CMIRROR-INVALID-OWNER`

Verifies: [`SPEC-CMIRROR-OWNER`](#spec-cmirror-owner)

Owner: unit.frontend

Test: **[TEST-CMIRROR-INVALID-OWNER](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/acd3d10e1e5195470d9926b4390b8c465b9dd155/tests/unit/frontend/test_contour_transformations.py#L76)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_contour_transformations.py::test_contour_transform_scope_is_explicit | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1e21ea6c322b9dec61c4476f0798f8faa05c615c/current/step0132/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-sc-cmirror-reopen" "Cmirror reopen" "Legacy native" "ok" "1 passed" >}}

Execute the documented independent rounded contours and inspect the reopened sketch.

**Acceptance criteria**

- Expected IR agrees, 15 normal curves, three arcs with exact centers and radii, three independent profile areas and stable curve IDs are observed. Three native sketch fillets execute and no solid bodies are created.

Verification ID: `VER-SC-CMIRROR-REOPEN`

Verifies: [`BKS-SC-CMIRROR-CONTOURS`](#bks-sc-cmirror-contours), [`SPEC-CMIRROR-NATIVE`](#spec-cmirror-native)

Owner: native.legacy

Test: **[TEST-SC-CMIRROR-REOPEN](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/acd3d10e1e5195470d9926b4390b8c465b9dd155/tests/native_legacy/test_contour_transformations_native.py#L18)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/native_legacy/test_contour_transformations_native.py::test_documented_independent_rounded_contours | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1e21ea6c322b9dec61c4476f0798f8faa05c615c/current/step0132/native-workers/worker-1/tests/backend.xml) |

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

