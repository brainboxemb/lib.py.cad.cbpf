---
title: "Typed occurrence translation"
sidebar:
  exclude: true
excludeSearch: true
---

Set an occurrence's absolute position in its parent.

Snapshot **step0137** · passed (adopted)

[API reference](../../../api/) · [Expected behavior](#expected-behavior) · [Verification evidence](#verification-evidence)

## Ordered occurrence placement

```python
from cbpf import Axis, Box, Component

with Component("Bracket") as bracket:
    Box(60, 40, 10).move(x=10)

early = bracket.copy()
bracket.move(x=-100).rotate(Axis.Z, 90)
right = bracket.copy()
right.move(x=200)
right.rotate(axis=Axis.X, angle=90)
right.at(x=120, rotation=(0, 0, 0))
bracket.at(x=-120)
```

[Native model](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/examples/occurrence_placement/model.sc) · [Geometry verification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/examples/occurrence_placement/verification.json) · [Saved-edit trace](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/examples/occurrence_placement/reopen-session.json) · [Native session trace](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/examples/occurrence_placement/session.json) · [IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/examples/occurrence_placement/ir.json) · [Execution evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/examples/occurrence_placement/execution.json)

![Native model preview](https://raw.githubusercontent.com/brainboxemb/lib.py.cad.cbpf/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/examples/occurrence_placement/preview.png)

## Expected behavior

| Behavior | What Forge must do |
| --- | --- |
| {{< forge-anchor "spec-occurrence-editable-translation" "Editable translation" >}} | Preserve typed length coordinates in occurrence placement. An editable first placement of an identity occurrence retains native translation dependencies with a literal rigid orientation. Fixed length constants retain the existing numeric path. Reject copying an editable pose or composing a subsequent placement until qualified. |
| {{< forge-anchor "spec-occurrence-copy-pose" "Copy pose" >}} | A linked copy retains the source's logical parent-local pose at its authored copy point, with independent subsequent placement. Native execution order need not match authoring order; preserve relative/absolute actions and existing symbolic capability limits. |
| {{< forge-anchor "spec-occurrence-ownership" "Ownership" >}} | A linked occurrence references the same component definition, retaining its exact owned bodies and distinct parent-local occurrence identity throughout realization and placement. |
| {{< forge-anchor "spec-occurrence-instance" "Instance" >}} | Explicit factory instantiation reuses a compatible completed definition within one authoring owner; every fresh occurrence starts at identity regardless of an earlier occurrence's pose, while copy retains its source pose. |
| {{< forge-anchor "spec-occurrence-revolute" "Attach two physical leaf occurrences with a revolute joint" >}} | Retain explicit or named fixed component-local orthonormal frames, exact sibling identities, initial angle, optional finite ordered limits and mating orientation. A native relationship is distinct from static alignment. Reject unsupported joint kinds, foreign or identical endpoints, ambiguous chains and conflicting placement. Linked definitions share geometry, not physical endpoint identities. |

{{< forge-details "API definition — signatures, parameters and examples" >}}

[Standalone API Reference](../../../api/)

## API definition

Snapshot: **step0137**

Qualified source: `b53c1d8db3cbbf7697685a9c7db4e7e1a3c08f56`

Qualification: **passed (adopted)**

### Components

#### at {#components-at-component}

Set the occurrence origin to the specified XYZ coordinates in millimeters, measured in the parent coordinate system. Omitted coordinates are zero. Without rotation, preserve the current orientation. Otherwise supply an absolute XYZ rotation tuple in degrees.

The method changes the occurrence placement, not the shared component definition, and returns the same occurrence.

**Parameter-dependent placement.** Editable length expressions are supported for the first placement of an occurrence that starts at the origin without rotation. Fixed dimensioned constants are also accepted. Later combinations of parameter-dependent placement operations are not supported.


```python
component.at(x=0, y=0, z=0, *, rotation=None)
```

**Usage**

Place linked occurrences independently.

```python
from cbpf import Box, Component

with Component("Bracket") as bracket:
    Box(60, 40, 10).move(x=10)

early = bracket.copy()
bracket.move(x=-100).rotate(z=90)
right = bracket.copy()
right.move(x=200)
right.rotate(x=90)
right.at(x=120, rotation=(0, 0, 0))
bracket.at(x=-120)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| x | Scalar | mm | 0 | Absolute X coordinate.  |
| y | Scalar | mm | 0 | Absolute Y coordinate.  |
| z | Scalar | mm | 0 | Absolute Z coordinate.  |
| rotation | tuple&#91;float, float, float&#93; &#124; None | — | None | Absolute XYZ degrees or preserve orientation.  |

**Returns:** Component. The same occurrence with its updated placement.

**Complete examples**

**Ordered occurrence placement**

```python
from cbpf import Axis, Box, Component

with Component("Bracket") as bracket:
    Box(60, 40, 10).move(x=10)

early = bracket.copy()
bracket.move(x=-100).rotate(Axis.Z, 90)
right = bracket.copy()
right.move(x=200)
right.rotate(axis=Axis.X, angle=90)
right.at(x=120, rotation=(0, 0, 0))
bracket.at(x=-120)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/examples/occurrence_placement/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/examples/occurrence_placement/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/examples/occurrence_placement/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/examples/stub_occurrence_placement/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/api-examples/components.at-component/1.json)

#### at {#components-at-occurrence}

Set the occurrence origin to the specified XYZ coordinates in millimeters, measured in the parent coordinate system. Omitted coordinates are zero. Without rotation, preserve the current orientation. Otherwise supply an absolute XYZ rotation tuple in degrees.

The method changes the occurrence placement, not the shared component definition, and returns the same occurrence.

**Parameter-dependent placement.** Editable length expressions are supported for the first placement of an occurrence that starts at the origin without rotation. Fixed dimensioned constants are also accepted. Later combinations of parameter-dependent placement operations are not supported.


```python
occurrence.at(x=0, y=0, z=0, *, rotation=None)
```

**Usage**

Place linked occurrences independently.

```python
from cbpf import Box, Component

with Component("Bracket") as bracket:
    Box(60, 40, 10).move(x=10)

early = bracket.copy()
bracket.move(x=-100).rotate(z=90)
right = bracket.copy()
right.move(x=200)
right.rotate(x=90)
right.at(x=120, rotation=(0, 0, 0))
bracket.at(x=-120)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| x | Scalar | mm | 0 | Absolute X coordinate.  |
| y | Scalar | mm | 0 | Absolute Y coordinate.  |
| z | Scalar | mm | 0 | Absolute Z coordinate.  |
| rotation | tuple&#91;float, float, float&#93; &#124; None | — | None | Absolute XYZ degrees or preserve orientation.  |

**Returns:** Occurrence. The same occurrence with its updated placement.

**Complete examples**

**Ordered occurrence placement**

```python
from cbpf import Axis, Box, Component

with Component("Bracket") as bracket:
    Box(60, 40, 10).move(x=10)

early = bracket.copy()
bracket.move(x=-100).rotate(Axis.Z, 90)
right = bracket.copy()
right.move(x=200)
right.rotate(axis=Axis.X, angle=90)
right.at(x=120, rotation=(0, 0, 0))
bracket.at(x=-120)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/examples/occurrence_placement/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/examples/occurrence_placement/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/examples/occurrence_placement/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/examples/stub_occurrence_placement/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/api-examples/components.at-occurrence/1.json)

#### move {#components-move-component}

Move the occurrence by the specified XYZ displacements in millimeters along its parent coordinate axes. Omitted displacements are zero. The orientation and shared component definition remain unchanged. The method returns the same occurrence with its updated placement.

**Parameter-dependent placement.** Editable length expressions are supported for the first placement of an occurrence that starts at the origin without rotation. Fixed dimensioned constants are also accepted. Later combinations of parameter-dependent placement operations are not supported.


```python
component.move(x=0, y=0, z=0)
```

**Usage**

Place linked occurrences independently.

```python
from cbpf import Box, Component

with Component("Bracket") as bracket:
    Box(60, 40, 10).move(x=10)

early = bracket.copy()
bracket.move(x=-100).rotate(z=90)
right = bracket.copy()
right.move(x=200)
right.rotate(x=90)
right.at(x=120, rotation=(0, 0, 0))
bracket.at(x=-120)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| x | Scalar | mm | 0 | Relative X displacement.  |
| y | Scalar | mm | 0 | Relative Y displacement.  |
| z | Scalar | mm | 0 | Relative Z displacement.  |

**Returns:** Component. The same occurrence with its updated placement.

**Complete examples**

**Ordered occurrence placement**

```python
from cbpf import Axis, Box, Component

with Component("Bracket") as bracket:
    Box(60, 40, 10).move(x=10)

early = bracket.copy()
bracket.move(x=-100).rotate(Axis.Z, 90)
right = bracket.copy()
right.move(x=200)
right.rotate(axis=Axis.X, angle=90)
right.at(x=120, rotation=(0, 0, 0))
bracket.at(x=-120)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/examples/occurrence_placement/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/examples/occurrence_placement/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/examples/occurrence_placement/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/examples/stub_occurrence_placement/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/api-examples/components.move-component/1.json)

#### move {#components-move-occurrence}

Move the occurrence by the specified XYZ displacements in millimeters along its parent coordinate axes. Omitted displacements are zero. The orientation and shared component definition remain unchanged. The method returns the same occurrence with its updated placement.

**Parameter-dependent placement.** Editable length expressions are supported for the first placement of an occurrence that starts at the origin without rotation. Fixed dimensioned constants are also accepted. Later combinations of parameter-dependent placement operations are not supported.


```python
occurrence.move(x=0, y=0, z=0)
```

**Usage**

Place linked occurrences independently.

```python
from cbpf import Box, Component

with Component("Bracket") as bracket:
    Box(60, 40, 10).move(x=10)

early = bracket.copy()
bracket.move(x=-100).rotate(z=90)
right = bracket.copy()
right.move(x=200)
right.rotate(x=90)
right.at(x=120, rotation=(0, 0, 0))
bracket.at(x=-120)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| x | Scalar | mm | 0 | Relative X displacement.  |
| y | Scalar | mm | 0 | Relative Y displacement.  |
| z | Scalar | mm | 0 | Relative Z displacement.  |

**Returns:** Occurrence. The same occurrence with its updated placement.

**Complete examples**

**Ordered occurrence placement**

```python
from cbpf import Axis, Box, Component

with Component("Bracket") as bracket:
    Box(60, 40, 10).move(x=10)

early = bracket.copy()
bracket.move(x=-100).rotate(Axis.Z, 90)
right = bracket.copy()
right.move(x=200)
right.rotate(axis=Axis.X, angle=90)
right.at(x=120, rotation=(0, 0, 0))
bracket.at(x=-120)
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/examples/occurrence_placement/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/examples/occurrence_placement/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/examples/occurrence_placement/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/examples/stub_occurrence_placement/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/api-examples/components.move-occurrence/1.json)

#### attach {#components-attach-component}

Create a mechanical joint between two completed sibling occurrences. The target stays stationary during attachment and the receiving occurrence is the moving member. Specify kind="revolute" explicitly; this is the only supported joint type.

**Joint frames.** Supply fixed AnchorFrame values in the local coordinate systems of the two components, or names of frames provided by their anchors() methods. Parent identifies the stationary frame; child identifies the moving frame.

**Angle and limits.** Value is the initial angle in degrees. Optional limits specify the minimum and maximum permitted angles. Flip reverses the mating orientation. The joint name must be unique within its owner.

Unlike align and on, attach creates a persistent revolute joint in SolidCraft. Joint chains, copying attached assemblies, parameter-dependent frames, topology references and explicitly placed moving members are not supported.


```python
component.attach(target, *, parent, child, kind, value=0, limits=None, flip=False, name='Revolute')
```

**Usage**

Create a hinge with a revolute joint.

```python
moving.attach(
    fixed, parent="hinge_axis", child="hinge_axis", kind="revolute",
    value=60, limits=(0, 180), name="Hinge",
)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| target | Component &#124; Occurrence | — | Required | Stationary sibling occurrence.  |
| parent | str &#124; [AnchorFrame](../../../api/geometry/#geometry-anchorframe) | — | Required | Target component-local frame.  |
| child | str &#124; [AnchorFrame](../../../api/geometry/#geometry-anchorframe) | — | Required | Moving component-local frame.  |
| kind | str | — | Required | Joint type; use revolute.  |
| value | float | — | 0 | Initial angle in degrees.  |
| limits | tuple&#91;float, float&#93; &#124; None | — | None | Optional minimum and maximum angles in degrees.  |
| flip | bool | — | False | Reverse the mating orientation.  |
| name | str | — | Revolute | Unique joint name.  |

**Returns:** Component. The same moving occurrence with its joint.

**Complete examples**

**Hinge with revolute joint**

```python
from cbpf import Anchor, AnchorFrame, Axis, Box, Cylinder, component


@component
class HingeLeaf:
    length_mm = 40
    width_mm = 30
    thickness_mm = 3
    knuckle_diameter_mm = 8
    knuckle_length_mm = 40
    knuckle_y_mm = 33
    knuckle_z_mm = 4

    def anchors(self):
        # Joint Z is the outward bottom-rim normal (-X), not extrusion +X.
        return {
            "hinge_axis": AnchorFrame(origin=(0, 33, 4), z=(-1, 0, 0), x=(0, 0, -1))
        }

    def build(self):
        plate = Box(
            self.length_mm, self.width_mm, self.thickness_mm, anchor=Anchor.BOTTOM
        ).move(x=self.length_mm / 2, y=self.width_mm / 2)
        knuckle = Cylinder(
            d=self.knuckle_diameter_mm,
            h=self.knuckle_length_mm,
            axis=Axis.X,
            anchor=Anchor.LEFT,
        ).move(y=self.knuckle_y_mm, z=self.knuckle_z_mm)
        return plate + knuckle


leaf_a = HingeLeaf(name="LeafA")
leaf_b = HingeLeaf(name="LeafB").attach(
    leaf_a,
    parent="hinge_axis",
    child="hinge_axis",
    kind="revolute",
    value=60,
    limits=(0, 180),
    name="Hinge",
)
model = leaf_a + leaf_b
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/examples/hinge/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/examples/hinge/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/examples/hinge/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/examples/stub_hinge/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/api-examples/components.attach-component/1.json)

#### attach {#components-attach-occurrence}

Create a mechanical joint between two completed sibling occurrences. The target stays stationary during attachment and the receiving occurrence is the moving member. Specify kind="revolute" explicitly; this is the only supported joint type.

**Joint frames.** Supply fixed AnchorFrame values in the local coordinate systems of the two components, or names of frames provided by their anchors() methods. Parent identifies the stationary frame; child identifies the moving frame.

**Angle and limits.** Value is the initial angle in degrees. Optional limits specify the minimum and maximum permitted angles. Flip reverses the mating orientation. The joint name must be unique within its owner.

Unlike align and on, attach creates a persistent revolute joint in SolidCraft. Joint chains, copying attached assemblies, parameter-dependent frames, topology references and explicitly placed moving members are not supported.


```python
occurrence.attach(target, *, parent, child, kind, value=0, limits=None, flip=False, name='Revolute')
```

**Usage**

Create a hinge with a revolute joint.

```python
moving.attach(
    fixed, parent="hinge_axis", child="hinge_axis", kind="revolute",
    value=60, limits=(0, 180), name="Hinge",
)
```

| Parameter | Type | Unit | Default | Description |
| --- | --- | --- | --- | --- |
| target | Component &#124; Occurrence | — | Required | Stationary sibling occurrence.  |
| parent | str &#124; [AnchorFrame](../../../api/geometry/#geometry-anchorframe) | — | Required | Target component-local frame.  |
| child | str &#124; [AnchorFrame](../../../api/geometry/#geometry-anchorframe) | — | Required | Moving component-local frame.  |
| kind | str | — | Required | Joint type; use revolute.  |
| value | float | — | 0 | Initial angle in degrees.  |
| limits | tuple&#91;float, float&#93; &#124; None | — | None | Optional minimum and maximum angles in degrees.  |
| flip | bool | — | False | Reverse the mating orientation.  |
| name | str | — | Revolute | Unique joint name.  |

**Returns:** Occurrence. The same moving occurrence with its joint.

**Complete examples**

**Linked hinge with revolute joint**

```python
from cbpf import Anchor, AnchorFrame, Axis, Box, Cylinder, component


@component
class HingeLeaf:
    length_mm = 40
    width_mm = 30
    thickness_mm = 3
    knuckle_diameter_mm = 8
    knuckle_length_mm = 40
    knuckle_y_mm = 33
    knuckle_z_mm = 4

    def anchors(self):
        # Joint Z is the outward bottom-rim normal (-X), not extrusion +X.
        return {
            "hinge_axis": AnchorFrame(origin=(0, 33, 4), z=(-1, 0, 0), x=(0, 0, -1))
        }

    def build(self):
        plate = Box(
            self.length_mm, self.width_mm, self.thickness_mm, anchor=Anchor.BOTTOM
        ).move(x=self.length_mm / 2, y=self.width_mm / 2)
        knuckle = Cylinder(
            d=self.knuckle_diameter_mm,
            h=self.knuckle_length_mm,
            axis=Axis.X,
            anchor=Anchor.LEFT,
        ).move(y=self.knuckle_y_mm, z=self.knuckle_z_mm)
        return plate + knuckle


leaf_a = HingeLeaf.instance(name="LeafA")
leaf_b = HingeLeaf.instance(name="LeafB").attach(
    leaf_a,
    parent="hinge_axis",
    child="hinge_axis",
    kind="revolute",
    value=60,
    limits=(0, 180),
    name="Hinge",
)
model = leaf_a + leaf_b
```

**Support**

| Layer | Status |
| --- | --- |
| Frontend | available |
| SolidCraft | observed |
| Stub | simulated |

- [Ir Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/examples/hinge_linked/ir.json)
- [Execution Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/examples/hinge_linked/execution.json)
- [Verification Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/examples/hinge_linked/verification.json)
- [Stub Evidence](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/examples/stub_hinge_linked/execution.json)
- [Example 1 Ir](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/api-examples/components.attach-occurrence/1.json)


{{< /forge-details >}}

{{< forge-details "Backend specification — how the contract is realized" >}}

#### solidcraft · Editable translation {#bks-sc-occurrence-editable-translation}

Lower a first editable identity placement to the native relative matrix with expression-valued translation in parent axes. Independently validate the observed initial transform. Preserve existing numeric absolute matrices.

Realizes: [`SPEC-OCCURRENCE-EDITABLE-TRANSLATION`](#spec-occurrence-editable-translation)

#### solidcraft · Realization order {#bks-sc-occurrence-realization-order}

Realize all component definitions across the complete assembly tree, then all linked occurrence IDs in source-dependency order, then captured occurrence moves. Replay absolute authored poses with copy-time inheritance and retain first editable translation expressions. Materialize inherited nonidentity pose for an untouched copy.

Realizes: [`SPEC-OCCURRENCE-COPY-POSE`](#spec-occurrence-copy-pose), [`SPEC-OCCURRENCE-EDITABLE-TRANSLATION`](#spec-occurrence-editable-translation)

#### solidcraft · Ownership {#bks-sc-occurrence-ownership}

Independently observe component.list membership before and after placement of assemblies containing linked copies; reject mismatched definition bodies, occurrence identities or parent membership even when copy replies appear valid.

Realizes: [`SPEC-OCCURRENCE-OWNERSHIP`](#spec-occurrence-ownership)

#### solidcraft · Instance {#bks-sc-occurrence-instance}

Realize fresh linked occurrences before captured placements; preserve exact native definition membership and identity pose without a synthetic reset. First editable translations retain their independent expressions.

Realizes: [`SPEC-OCCURRENCE-INSTANCE`](#spec-occurrence-instance)

#### solidcraft · Revolute {#bks-sc-occurrence-revolute}

Resolve observed occurrence IDs and paths after definitions, copies and fixed placements. Ground the stationary endpoint, free the moving one, and create and inspect the actual native revolute relationship. Preserve component-local frame, angular value and limits without a static pose substitute or Python solver. Saved motion retains exact joint identity.

Realizes: [`SPEC-OCCURRENCE-REVOLUTE`](#spec-occurrence-revolute)

{{< /forge-details >}}

## Verification evidence

**15 verification obligations** · 5 functional specifications · 5 backend specifications

Snapshot: **step0137** · Qualification: **passed (adopted)**

Qualified source: `b53c1d8db3cbbf7697685a9c7db4e7e1a3c08f56`

Expand a check to see its acceptance criteria, test implementation and observed cases. A declared test is not evidence that it passed or that its assertions are sufficient.

Native runtime: solidcraft-cli 0.57.0.

[Full verification matrix](../../verification-matrix/)

{{< forge-record "ver-config-public-position" "Switch a display plate between saved positions" "Forge native" "ok" "1 passed" >}}

Build the documented display assembly once, reopen and activate each native row.

**Acceptance criteria**

- Exactly two closed bodies retain volumes of 40000 and 8000 mm3 within 0.001 mm3.
- The screen bounds remain fixed; the plate follows the Front, Rear, Below and Service Y/Z coordinates within 0.001 mm.
- The same two child occurrence IDs persist, the native table matches every requested row, and Front is restored.
- Save the native document, row previews and measured geometry evidence.

Verification ID: `VER-CONFIG-PUBLIC-POSITION`

Verifies: `components.configure`, `SPEC-CONFIG-ROWS`, [`SPEC-OCCURRENCE-EDITABLE-TRANSLATION`](#spec-occurrence-editable-translation)

Owner: integration.forge

Test: **[TEST-CONFIG-PUBLIC-POSITION](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b53c1d8db3cbbf7697685a9c7db4e7e1a3c08f56/tests/integration/forge/test_configuration_native.py#L464)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_configuration_native.py::test_display_plate_configuration | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/native-workers/worker-3/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-occurrence-editable-ir" "Editable ir" "Legacy unit" "ok" "1 passed" >}}

Inspect typed placement intent and its initial numeric rigid pose.

**Acceptance criteria**

- Parameter is retained with length unit and initial position is exact.

Verification ID: `VER-OCCURRENCE-EDITABLE-IR`

Verifies: [`SPEC-OCCURRENCE-EDITABLE-TRANSLATION`](#spec-occurrence-editable-translation)

Owner: unit.legacy

Test: **[TEST-OCCURRENCE-EDITABLE-IR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b53c1d8db3cbbf7697685a9c7db4e7e1a3c08f56/tests/unit/test_placement.py#L128)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/test_placement.py::test_symbolic_occurrence_position_intent | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-occurrence-editable-native" "Editable native" "Forge native" "ok" "1 passed" >}}

Place a linked occurrence using a length parameter, save, reopen, edit and restore.

**Acceptance criteria**

- The native matrix retains its expression, and the original and linked occurrences preserve their shared definition and independent bounds.

Verification ID: `VER-OCCURRENCE-EDITABLE-NATIVE`

Verifies: [`SPEC-OCCURRENCE-EDITABLE-TRANSLATION`](#spec-occurrence-editable-translation), [`BKS-SC-OCCURRENCE-EDITABLE-TRANSLATION`](#bks-sc-occurrence-editable-translation)

Owner: integration.forge

Test: **[TEST-OCCURRENCE-EDITABLE-NATIVE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b53c1d8db3cbbf7697685a9c7db4e7e1a3c08f56/tests/integration/forge/test_mirror_occurrence_native.py#L118)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_mirror_occurrence_native.py::test_first_editable_occurrence_placement | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/native-workers/worker-2/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-occurrence-copy-pose" "Copy pose" "Backend unit" "ok" "1 passed" >}}

Plan an authored placed/rotated component, linked copy and copy-of-copy with subsequent independent source moves.

**Acceptance criteria**

- Exact copy-time pose snapshots and original authored actions survive; the untouched copy has a derived placement.

Verification ID: `VER-OCCURRENCE-COPY-POSE`

Verifies: [`SPEC-OCCURRENCE-COPY-POSE`](#spec-occurrence-copy-pose)

Owner: unit.backend

Test: **[TEST-OCCURRENCE-COPY-POSE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b53c1d8db3cbbf7697685a9c7db4e7e1a3c08f56/tests/unit/backend/test_assembly_execution_planning.py#L15)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/test_assembly_execution_planning.py::test_copy_pose_is_snapshotted_before_later_source_motion | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-occurrence-ownership" "Ownership" "Backend unit" "ok" "4 passed" >}}

Verify observed component membership with independently corrupted tree snapshots.

**Acceptance criteria**

- Reject reparented or duplicate bodies, missing linked IDs and wrong parent membership with BACKEND_INVALID_RESPONSE.

Verification ID: `VER-OCCURRENCE-OWNERSHIP`

Verifies: [`SPEC-OCCURRENCE-OWNERSHIP`](#spec-occurrence-ownership), [`BKS-SC-OCCURRENCE-OWNERSHIP`](#bks-sc-occurrence-ownership)

Owner: unit.backend

Test: **[TEST-OCCURRENCE-OWNERSHIP](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b53c1d8db3cbbf7697685a9c7db4e7e1a3c08f56/tests/unit/backend/test_assembly_ownership.py#L63)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/test_assembly_ownership.py::test_observed_tree_rejects_valid_reply_with_wrong_membership&#91;duplicate-body&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/tests/unit.xml) |
| tests/unit/backend/test_assembly_ownership.py::test_observed_tree_rejects_valid_reply_with_wrong_membership&#91;lost-copy&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/tests/unit.xml) |
| tests/unit/backend/test_assembly_ownership.py::test_observed_tree_rejects_valid_reply_with_wrong_membership&#91;parent&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/tests/unit.xml) |
| tests/unit/backend/test_assembly_ownership.py::test_observed_tree_rejects_valid_reply_with_wrong_membership&#91;reparent&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-occurrence-deferred-native" "Deferred native" "Forge native" "ok" "1 passed" >}}

Execute the nested interleaved #487 mirror/copy reproduction; save, reopen, edit and restore height.

**Acceptance criteria**

- All definitions and copies precede captured moves; the two exact definitions retain their bodies and all three occurrences have expected bounds, volume and placement.

Verification ID: `VER-OCCURRENCE-DEFERRED-NATIVE`

Verifies: [`SPEC-OCCURRENCE-OWNERSHIP`](#spec-occurrence-ownership), [`BKS-SC-OCCURRENCE-REALIZATION-ORDER`](#bks-sc-occurrence-realization-order), [`BKS-SC-OCCURRENCE-OWNERSHIP`](#bks-sc-occurrence-ownership)

Owner: integration.forge

Test: **[TEST-OCCURRENCE-DEFERRED-NATIVE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b53c1d8db3cbbf7697685a9c7db4e7e1a3c08f56/tests/integration/forge/test_mirror_occurrence_native.py#L172)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_mirror_occurrence_native.py::test_interleaved_nested_mirror_copy | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/native-workers/worker-2/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-occurrence-copy-inherited-native" "Copy inherited native" "Forge native" "ok" "1 passed" >}}

Copy a placed/rotated mirrored occurrence, copy its copy, then move the earlier occurrences; save and reopen.

**Acceptance criteria**

- All three share one definition; independent copy-time positions and rotations persist, and only authored moves appear in placement results.

Verification ID: `VER-OCCURRENCE-COPY-INHERITED-NATIVE`

Verifies: [`SPEC-OCCURRENCE-COPY-POSE`](#spec-occurrence-copy-pose), [`BKS-SC-OCCURRENCE-REALIZATION-ORDER`](#bks-sc-occurrence-realization-order)

Owner: integration.forge

Test: **[TEST-OCCURRENCE-COPY-INHERITED-NATIVE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b53c1d8db3cbbf7697685a9c7db4e7e1a3c08f56/tests/integration/forge/test_mirror_occurrence_native.py#L281)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_mirror_occurrence_native.py::test_untouched_linked_copy_keeps_earlier_pose | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/native-workers/worker-2/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-occurrence-copy-order" "Copy order" "Forge native" "ok" "3 passed" >}}

Build two small box definitions, one mirrored, and two linked copies in three authoring orders.

**Acceptance criteria**

- All definitions and mirror commands precede linked copies, which precede captured moves; both definitions retain their bodies and all four occurrences have independent expected bounds and volume.

Verification ID: `VER-OCCURRENCE-COPY-ORDER`

Verifies: [`BKS-SC-OCCURRENCE-REALIZATION-ORDER`](#bks-sc-occurrence-realization-order), [`SPEC-OCCURRENCE-OWNERSHIP`](#spec-occurrence-ownership)

Owner: integration.forge

Test: **[TEST-OCCURRENCE-COPY-ORDER](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b53c1d8db3cbbf7697685a9c7db4e7e1a3c08f56/tests/integration/forge/test_mirror_occurrence_native.py#L352)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_mirror_occurrence_native.py::test_unrelated_copy_order_preserves_mirrored_definition&#91;after-copy&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/native-workers/worker-2/tests/backend.xml) |
| tests/integration/forge/test_mirror_occurrence_native.py::test_unrelated_copy_order_preserves_mirrored_definition&#91;before-copy&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/native-workers/worker-2/tests/backend.xml) |
| tests/integration/forge/test_mirror_occurrence_native.py::test_unrelated_copy_order_preserves_mirrored_definition&#91;before-definition&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/native-workers/worker-2/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-occurrence-instance-reuse" "Instance reuse" "Frontend unit" "ok" "1 passed" >}}

Instantiate equivalent and distinct arguments after placing the first component and compare ordinary calls and copies.

**Acceptance criteria**

- Equivalent explicit instances share exact definition identity; fresh pose intent differs from copy and ordinary calls create independent definitions.

Verification ID: `VER-OCCURRENCE-INSTANCE-REUSE`

Verifies: [`SPEC-OCCURRENCE-INSTANCE`](#spec-occurrence-instance)

Owner: unit.frontend

Test: **[TEST-OCCURRENCE-INSTANCE-REUSE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b53c1d8db3cbbf7697685a9c7db4e7e1a3c08f56/tests/unit/frontend/test_component_instances.py#L22)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_component_instances.py::test_instances_share_canonical_arguments_but_not_placement | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-occurrence-instance-native" "Instance native" "Forge native" "ok" "1 passed" >}}

Instantiate a mirrored offset box twice, copy the rotated first occurrence and instantiate a distinct blue variant; save, reopen and edit shared height.

**Acceptance criteria**

- Four closed physical bodies occupy independently derived bounds and volumes with exact shared and separate definition memberships, RGB and material.

Verification ID: `VER-OCCURRENCE-INSTANCE-NATIVE`

Verifies: [`SPEC-OCCURRENCE-INSTANCE`](#spec-occurrence-instance), [`BKS-SC-OCCURRENCE-INSTANCE`](#bks-sc-occurrence-instance), `SPEC-PRES-IMMUTABLE-FACTORY`

Owner: integration.forge

Test: **[TEST-OCCURRENCE-INSTANCE-NATIVE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b53c1d8db3cbbf7697685a9c7db4e7e1a3c08f56/tests/integration/forge/test_component_instances_native.py#L11)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_component_instances_native.py::test_fresh_mirrored_instances_and_variants | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/native-workers/worker-3/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-occurrence-instance-editable" "Instance editable" "Forge native" "ok" "1 passed" >}}

Instantiate after an editable first pose; change height and spacing singly and atomically, reverse, restore and reopen.

**Acceptance criteria**

- Independent native parameter values, three shared-definition placements, exact transforms and measured geometry remain correct; native telemetry is recorded unmodified.

Verification ID: `VER-OCCURRENCE-INSTANCE-EDITABLE`

Verifies: [`SPEC-OCCURRENCE-INSTANCE`](#spec-occurrence-instance), [`BKS-SC-OCCURRENCE-INSTANCE`](#bks-sc-occurrence-instance), [`SPEC-OCCURRENCE-EDITABLE-TRANSLATION`](#spec-occurrence-editable-translation)

Owner: integration.forge

Test: **[TEST-OCCURRENCE-INSTANCE-EDITABLE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b53c1d8db3cbbf7697685a9c7db4e7e1a3c08f56/tests/integration/forge/test_component_instances_native.py#L70)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_component_instances_native.py::test_fresh_instances_after_editable_pose_and_atomic_edits | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/native-workers/worker-3/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-occurrence-revolute-source" "Revolute source" "Source integration" "ok" "19 passed" >}}

Compile the actual Hinge leaf geometry with named frames and either independent or linked definitions.

**Acceptance criteria**

- Exact owner-local endpoint indices, frame axes, value, limits and non-flipped orientation persist.
- Selecting only one endpoint, invalid frame, out-of-range value and conflicting placement fail before native execution.

Verification ID: `VER-OCCURRENCE-REVOLUTE-SOURCE`

Verifies: [`SPEC-OCCURRENCE-REVOLUTE`](#spec-occurrence-revolute)

Owner: integration.source

Test: **[TEST-HINGE-SOURCE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b53c1d8db3cbbf7697685a9c7db4e7e1a3c08f56/tests/integration/source/test_hinge_source.py#L17)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/source/test_hinge_source.py::test_hinge_source&#91;False&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/tests/integration.xml) |
| tests/integration/source/test_hinge_source.py::test_hinge_source&#91;True&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/tests/integration.xml) |

Test: **[TEST-HINGE-INVALID](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b53c1d8db3cbbf7697685a9c7db4e7e1a3c08f56/tests/integration/source/test_hinge_source.py#L72)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/source/test_hinge_source.py::test_hinge_invalid_source&#91;HingeLeaf(name="LeafB").attach(-HingeLeaf(name="LeafB").move(x=2).attach(&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/tests/integration.xml) |
| tests/integration/source/test_hinge_source.py::test_hinge_invalid_source&#91;kind="revolute"-kind="rigid"&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/tests/integration.xml) |
| tests/integration/source/test_hinge_source.py::test_hinge_invalid_source&#91;model = leaf_a + leaf_b-leaf_b.move(x=5)\nmodel = leaf_a + leaf_b&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/tests/integration.xml) |
| tests/integration/source/test_hinge_source.py::test_hinge_invalid_source&#91;model = leaf_a + leaf_b-model = leaf_b&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/tests/integration.xml) |
| tests/integration/source/test_hinge_source.py::test_hinge_invalid_source&#91;parent="hinge_axis"-parent="missing"&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/tests/integration.xml) |
| tests/integration/source/test_hinge_source.py::test_hinge_invalid_source&#91;value=60-value=181&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/tests/integration.xml) |
| tests/integration/source/test_hinge_source.py::test_hinge_invalid_source&#91;z=(-1, 0, 0)-z=(0, 0, 0)&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/tests/integration.xml) |

Test: **[TEST-HINGE-EXPLICIT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b53c1d8db3cbbf7697685a9c7db4e7e1a3c08f56/tests/integration/source/test_hinge_source.py#L84)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/source/test_hinge_source.py::test_hinge_explicit_frames&#91;False&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/tests/integration.xml) |
| tests/integration/source/test_hinge_source.py::test_hinge_explicit_frames&#91;True&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/tests/integration.xml) |

Test: **[TEST-HINGE-BAD-FRAME](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b53c1d8db3cbbf7697685a9c7db4e7e1a3c08f56/tests/integration/source/test_hinge_source.py#L123)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/source/test_hinge_source.py::test_hinge_rejects_bad_frame_or_angle&#91;limits=(0, 180)-limits=(0, float('nan'))&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/tests/integration.xml) |
| tests/integration/source/test_hinge_source.py::test_hinge_rejects_bad_frame_or_angle&#91;limits=(0, 180)-limits=(180, 0)&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/tests/integration.xml) |
| tests/integration/source/test_hinge_source.py::test_hinge_rejects_bad_frame_or_angle&#91;name="Hinge"-name=" "&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/tests/integration.xml) |
| tests/integration/source/test_hinge_source.py::test_hinge_rejects_bad_frame_or_angle&#91;origin=(0, 33, 4)-origin=(0, True, 4)&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/tests/integration.xml) |
| tests/integration/source/test_hinge_source.py::test_hinge_rejects_bad_frame_or_angle&#91;value=60-value=True&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/tests/integration.xml) |
| tests/integration/source/test_hinge_source.py::test_hinge_rejects_bad_frame_or_angle&#91;value=60-value=float('inf')&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/tests/integration.xml) |
| tests/integration/source/test_hinge_source.py::test_hinge_rejects_bad_frame_or_angle&#91;x=(0, 0, -1)-x=(1, 0, 0)&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/tests/integration.xml) |
| tests/integration/source/test_hinge_source.py::test_hinge_rejects_bad_frame_or_angle&#91;z=(-1, 0, 0)-z=(2, 0, 0)&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/tests/integration.xml) |

{{< /forge-record >}}

{{< forge-record "ver-occurrence-revolute-native" "Revolute native" "SolidCraft native" "ok" "2 passed" >}}

Execute neutral IR of both actual fused Hinge leaves with original local axis and clocking; drive, save and reopen.

**Acceptance criteria**

- Native joint has exact distinct endpoints and one angular coordinate, with the original 60 degree pose and 0 to 180 degree limits.
- At 0, 60, 90 and 180 degrees the complete child transform, fixed parent and both closed body volumes and bounds agree with independent source geometry.
- Out-of-range requests clamp to documented limits and report the held value; reopen retains the same native identity and drive behavior.

Verification ID: `VER-OCCURRENCE-REVOLUTE-NATIVE`

Verifies: [`SPEC-OCCURRENCE-REVOLUTE`](#spec-occurrence-revolute), [`BKS-SC-OCCURRENCE-REVOLUTE`](#bks-sc-occurrence-revolute)

Owner: integration.backend.solidcraft

Test: **[TEST-HINGE-NATIVE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b53c1d8db3cbbf7697685a9c7db4e7e1a3c08f56/tests/integration/backend/solidcraft/test_adapter_hinge.py#L21)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/backend/solidcraft/test_adapter_hinge.py::test_native_hinge_motion&#91;False&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/native-workers/worker-2/tests/backend.xml) |
| tests/integration/backend/solidcraft/test_adapter_hinge.py::test_native_hinge_motion&#91;True&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/native-workers/worker-2/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-occurrence-revolute-stub" "Revolute stub" "Source integration" "ok" "6 passed" >}}

Load the actual independent and linked Hinge source with the public Forge engine and exact independently authored StubConnector exchanges.

**Acceptance criteria**

- Preserve original leaf construction, distinct occurrence IDs, linked definition identity, explicit grounding, native joint intent and exact inspection request.
- Consume every scripted exchange; no static placement substitute or real CAD runtime.

Verification ID: `VER-OCCURRENCE-REVOLUTE-STUB`

Verifies: [`SPEC-OCCURRENCE-REVOLUTE`](#spec-occurrence-revolute), [`BKS-SC-OCCURRENCE-REVOLUTE`](#bks-sc-occurrence-revolute)

Owner: integration.source

Test: **[TEST-HINGE-STUB](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b53c1d8db3cbbf7697685a9c7db4e7e1a3c08f56/tests/integration/source/test_hinge_stub.py#L19)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/source/test_hinge_stub.py::test_hinge_source_to_stub&#91;explicit-hinge&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/tests/integration.xml) |
| tests/integration/source/test_hinge_stub.py::test_hinge_source_to_stub&#91;explicit-hinge_linked&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/tests/integration.xml) |
| tests/integration/source/test_hinge_stub.py::test_hinge_source_to_stub&#91;imported-hinge&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/tests/integration.xml) |
| tests/integration/source/test_hinge_stub.py::test_hinge_source_to_stub&#91;imported-hinge_linked&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/tests/integration.xml) |
| tests/integration/source/test_hinge_stub.py::test_hinge_source_to_stub&#91;local-hinge&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/tests/integration.xml) |
| tests/integration/source/test_hinge_stub.py::test_hinge_source_to_stub&#91;local-hinge_linked&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/tests/integration.xml) |

{{< /forge-record >}}

{{< forge-record "ver-occurrence-revolute-binding" "Revolute binding" "Backend unit" "ok" "9 passed" >}}

Bind literal neutral frames at independent nested world poses using scripted observations and inject identity, solver and frame failures.

**Acceptance criteria**

- Exact owner path, local frame transformed to world coordinates, native grounding and angle request.
- Reject corrupted grounding, solver DOF, endpoint, joint identity, angular value, limits and local snap observations.

Verification ID: `VER-OCCURRENCE-REVOLUTE-BINDING`

Verifies: [`SPEC-OCCURRENCE-REVOLUTE`](#spec-occurrence-revolute), [`BKS-SC-OCCURRENCE-REVOLUTE`](#bks-sc-occurrence-revolute)

Owner: unit.backend

Test: **[TEST-HINGE-BINDING](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b53c1d8db3cbbf7697685a9c7db4e7e1a3c08f56/tests/unit/backend/test_joint_binding.py#L31)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/test_joint_binding.py::test_exact_joint_binding_at_nested_world_poses&#91;None&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/tests/unit.xml) |
| tests/unit/backend/test_joint_binding.py::test_exact_joint_binding_at_nested_world_poses&#91;angle&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/tests/unit.xml) |
| tests/unit/backend/test_joint_binding.py::test_exact_joint_binding_at_nested_world_poses&#91;dof&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/tests/unit.xml) |
| tests/unit/backend/test_joint_binding.py::test_exact_joint_binding_at_nested_world_poses&#91;endpoint&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/tests/unit.xml) |
| tests/unit/backend/test_joint_binding.py::test_exact_joint_binding_at_nested_world_poses&#91;grounding&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/tests/unit.xml) |
| tests/unit/backend/test_joint_binding.py::test_exact_joint_binding_at_nested_world_poses&#91;joint_id&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/tests/unit.xml) |
| tests/unit/backend/test_joint_binding.py::test_exact_joint_binding_at_nested_world_poses&#91;limits&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/tests/unit.xml) |
| tests/unit/backend/test_joint_binding.py::test_exact_joint_binding_at_nested_world_poses&#91;snap&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/tests/unit.xml) |
| tests/unit/backend/test_joint_binding.py::test_exact_joint_binding_at_nested_world_poses&#91;suppressed&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/5821270559aca3916f82d30b3944d2ce66477f26/current/step0137/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-details "Controlled specification references" >}}

| Identity | Contract | Refines / realizes |
| --- | --- | --- |
| [`SPEC-OCCURRENCE-EDITABLE-TRANSLATION`](#spec-occurrence-editable-translation) | Editable translation | — |
| [`SPEC-OCCURRENCE-COPY-POSE`](#spec-occurrence-copy-pose) | Copy pose | — |
| [`SPEC-OCCURRENCE-OWNERSHIP`](#spec-occurrence-ownership) | Ownership | — |
| [`SPEC-OCCURRENCE-INSTANCE`](#spec-occurrence-instance) | Instance | — |
| [`SPEC-OCCURRENCE-REVOLUTE`](#spec-occurrence-revolute) | Attach two physical leaf occurrences with a revolute joint | — |
| [`BKS-SC-OCCURRENCE-EDITABLE-TRANSLATION`](#bks-sc-occurrence-editable-translation) | Editable translation | [`SPEC-OCCURRENCE-EDITABLE-TRANSLATION`](#spec-occurrence-editable-translation) |
| [`BKS-SC-OCCURRENCE-REALIZATION-ORDER`](#bks-sc-occurrence-realization-order) | Realization order | [`SPEC-OCCURRENCE-COPY-POSE`](#spec-occurrence-copy-pose), [`SPEC-OCCURRENCE-EDITABLE-TRANSLATION`](#spec-occurrence-editable-translation) |
| [`BKS-SC-OCCURRENCE-OWNERSHIP`](#bks-sc-occurrence-ownership) | Ownership | [`SPEC-OCCURRENCE-OWNERSHIP`](#spec-occurrence-ownership) |
| [`BKS-SC-OCCURRENCE-INSTANCE`](#bks-sc-occurrence-instance) | Instance | [`SPEC-OCCURRENCE-INSTANCE`](#spec-occurrence-instance) |
| [`BKS-SC-OCCURRENCE-REVOLUTE`](#bks-sc-occurrence-revolute) | Revolute | [`SPEC-OCCURRENCE-REVOLUTE`](#spec-occurrence-revolute) |

{{< /forge-details >}}

