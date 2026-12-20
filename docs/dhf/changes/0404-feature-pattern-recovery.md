# Change 0404 — S139 solid feature patterns

| Item | Definition |
| --- | --- |
| Change category | Public API extension and SolidCraft adapter correction |
| Objective | Repeat applied modeling operations, including edge modifications, with optional omission of individual pattern instances |
| Affected library | CBPF |
| Accepted baseline | S138, [snapshot 7719327b](https://github.com/brainboxemb/lib.py.cad.cbpf/tree/7719327bfd2292f112d3172acc262825d6c08ccf) |
| Development baseline | `3f6aeae2196501c79bfe29f46eea8006ca330cd1` |
| CAD system | SolidCraft 0.61.0 |
| Change request | [#939](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/939) |
| Consumer requirement | [Simple MFT dog-hole chamfers, catalog #286](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/286) |
| Implementation | [PR #941](https://github.com/brainboxemb/lib.py.cad.cbpf/pull/941), Draft |
| Decision | All four pattern methods, including suppression, belong to S139; maintainer confirmed 2026-12-11 |

This document defines the change from the accepted S138 baseline to the
intended S139 behavior. Examples describe the target API, not a released
library. Implementation progress and qualification results do not replace
the requirements or the acceptance criteria below.

## 1. Existing situation

### 1.1 Body patterns and feature patterns

CBPF provides four methods on `Shape`: `linear_pattern`,
`rectangular_pattern`, `circular_pattern` and `path_pattern`.
Without a source argument, these methods copy an entire body. With a
source argument, they repeat a previously applied operation on the same
body, such as a hole or a cut. The original is included in the count.

S138 can identify an exact fillet or chamfer result in the modeling
history, but the SolidCraft adapter rejects that result as a pattern
source. Only one applied source can be selected. A designer cannot
repeat a hole and its entry chamfer together as a single feature pattern.

S138 also supports sketch-grid suppression, using zero-based grid
positions. Solid feature patterns do not expose this facility. A sketch
pattern creates sketch entities; it does not repeat the subsequent hole,
chamfer or fillet features. Sketch profile exclusion is a separate
operation and does not solve solid feature-instance omission.

### 1.2 Consumer problem

The Simple MFT worktop is 805 × 555 × 18 mm. Its 9 × 7 grid uses
76 mm pitch and nominal Ø20 mm dog holes. Twelve of the 63 grid
positions must not become independent dog holes: four are deliberately
absent and eight are incorporated into clamp slots. The required result
has 51 circular holes, eight slots and four corner chamfers.

The designer must be able to apply one hole and one entry chamfer,
repeat both together and omit the twelve reserved positions. Selecting
the top rim of that hole must not require a fixed XYZ edge pick.
Changing the board thickness, hole diameter or grid pitch must not
select another edge or introduce a chamfer on a clamp slot.

A 0.5 mm entry chamfer is used for library verification. This change
does not approve that dimension for the actual catalog product.

### 1.3 Existing API limitations

| Operation | S138 behavior | Required S139 behavior |
| --- | --- | --- |
| Repeat a single applied hole or supported cut | Available within existing geometry limits | Preserve |
| Repeat an exact fillet or chamfer result | Source can be identified; SolidCraft model generation rejects it | Repeat on corresponding edges in all four modes |
| Repeat several applied operations together | No source collection | Accept a collection on the same body in all four modes |
| Omit a solid feature-pattern instance | No public argument | Add `suppress` to all four modes |
| Select the original top rim of a named Hole | Not supported by the existing operation-edge lookup | Extend the existing selector |
| Repeat a whole body | Existing behavior | Preserve; omitted body copies are outside this change |

## 2. Proposed public API

### 2.1 Method signatures

Extend the existing `source` argument. Add one optional keyword-only
argument, `suppress`, to each method. Retain the existing return type,
count, spacing, direction, axis, plane, alignment, reversal and named
feature arguments.

The following type alias is used only to present the signatures
concisely. It is not a new symbol that designers need to import.

```python
PatternSource = Shape | PlacedHole | PlacedPlasticFeature
SourceSelection = PatternSource | Sequence[PatternSource] | None

def linear_pattern(
    self, source: SourceSelection = None, *,
    count: Scalar, spacing: Scalar,
    direction: Axis | Vector = Axis.X,
    alignment: str = "start", reversed: bool = False,
    feature: Feature | None = None,
    suppress: list[int] | None = None,
) -> Shape: ...

def rectangular_pattern(
    self, source: SourceSelection = None, *,
    count: tuple[Scalar, Scalar],
    spacing: Scalar | tuple[Scalar, Scalar],
    plane: Plane = Plane.XY,
    alignment: str | tuple[str, str] = "start",
    reversed: bool | tuple[bool, bool] = False,
    feature: Feature | None = None,
    suppress: list[tuple[int, int]] | None = None,
) -> Shape: ...

def circular_pattern(
    self, source: SourceSelection = None, *,
    count: Scalar, angle: Scalar = 360,
    axis: Axis | Vector = Axis.Z,
    alignment: str = "start", reversed: bool = False,
    feature: Feature | None = None,
    suppress: list[int] | None = None,
) -> Shape: ...

def path_pattern(
    self, source: SourceSelection = None, *,
    path: Sketch, count: Scalar, spacing: Scalar,
    feature: Feature | None = None,
    suppress: list[int] | None = None,
) -> Shape: ...
```

All counts include the original. Linear and rectangular patterns permit
a count of one; circular and path patterns require at least two
instances. The existing limit of 500 total instances remains.
Spacing is positive and expressed in millimeters. Circular angle is
signed, nonzero and at most 360 degrees in magnitude. Path patterns
retain the existing closed, unrounded, principal-plane contour and
identical-orientation requirements.

### 2.2 Source selection

| Source argument | Meaning |
| --- | --- |
| `None`, without `feature` | Copy the whole body |
| One applied operand or exact operation result | Repeat that operation |
| A sequence containing one source | Equivalent to the existing single-source form |
| A sequence of distinct sources | Repeat exactly the selected operations together, in their original modeling order |
| Existing `feature=...` | Select one completed named feature; mutually exclusive with `source` |

A source refers to the actual operation applied to the receiver, not to
another object with equal dimensions. An operand and the corresponding
applied result identify the same application and must not both appear
in a group. Reject empty, repeated, ambiguous, unrelated, unapplied and
foreign-component selections during model definition. A failed
selection must not register another model root.

The order of a supplied sequence does not change the order in which the
operations are repeated. Selecting a chamfer alone does not repeat the
hole on which it was originally applied. Selecting both repeats the
hole before its chamfer. Do not silently include unselected operations.

The presence of a type in the signature does not establish that every
combination of geometry and pattern is supported. Preserve the existing
rectangular additive subset: an immediate direct cylinder join or an
immediate sketch extrusion attached to a face. Other additive joins and
Boss patterns are not included. A group requires each selected
application to produce one feature on the same body. Preserve the
existing singular composed cylinder/cone cutter capability for
rectangular patterns; do not extend it to multi-command source groups.

### 2.3 Select the edge of a named hole

Reuse `feature(name)` and the existing
`Edges.from_operation(name, faces=(Faces.TOP,))` API. No new edge
selector or selector parameter is necessary.

```python
from cbpf import Box, Edges, Faces, Hole, feature

plate = Box(100, 80, 10)
hole = Hole(d=8, through_all=True).on(plate.top)
with feature("Bore"):
    plate = plate + hole

beveled = plate.chamfer(
    0.5, edges=Edges.from_operation("Bore", faces=(Faces.TOP,))
)
```

The selection identifies the circular boundary between the cylindrical
wall of the named through hole and the top face of its receiver. It must
not select the bottom rim, the outside perimeter or an unrelated bore.
The original rim may be selected after a feature pattern if it still
exists. Copied rims are not selected implicitly. Missing, suppressed,
ambiguous and removed geometry must fail explicitly. Independent body
copies remain a boundary for this lookup.

This extension is limited to the top rim of a named through hole.
General selection of edges generated by arbitrary Boolean cuts and
joins remains separate work.

### 2.4 Repeat a modifier or a group

The following alternatives use the preceding plate example. Each is
an independent continuation, not a sequence of four patterns on the
same plate.

```python
# Repeat both the hole and its chamfer along X.
model = beveled.linear_pattern(
    [hole, beveled], count=5, spacing=18, alignment="center",
    suppress=[0, 4],
)

# Repeat both operations on a two-dimensional grid.
model = beveled.rectangular_pattern(
    [hole, beveled], count=(3, 3), spacing=20,
    alignment="center", suppress=[(0, 0)],
)
```

The first model has three beveled holes at X = −18, 0 and +18 mm.
The second has eight beveled holes, with one corner of the grid absent.

A modifier-only pattern is a separate modeling operation. For example:

```python
from cbpf import Box, Edges, Faces, Hole, feature

plate = Box(100, 80, 10)
hole = Hole(d=8).on(plate.top, x=-30)
with feature("Bore"):
    plate = plate + hole
plate = plate.linear_pattern(hole, count=4, spacing=20)
beveled = plate.chamfer(
    0.5, edges=Edges.from_operation("Bore", faces=(Faces.TOP,))
)
model = beveled.linear_pattern(beveled, count=4, spacing=20)
```

The result contains four holes and four entry chamfers. The second
pattern repeats only the chamfer, not the four existing holes.

A circular group uses a hole away from the rotation axis:

```python
from cbpf import Cylinder, Edges, Faces, Hole, feature

disc = Cylinder(d=100, h=10)
hole = Hole(d=8).on(disc.top, x=25)
with feature("Bore"):
    disc = disc + hole
beveled = disc.chamfer(
    0.5, edges=Edges.from_operation("Bore", faces=(Faces.TOP,))
)
model = beveled.circular_pattern(
    [hole, beveled], count=4, suppress=[2],
)
```

The original at (25, 0) mm and copies at (0, 25) and (0, −25) mm
remain. The hole at (−25, 0) mm is absent.

A path group follows successive distances along a closed contour:

```python
from cbpf import Box, Edges, Faces, Hole, Polygon2D, Sketch, feature

plate = Box(100, 100, 10)
hole = Hole(d=8).on(plate.top)
with feature("Bore"):
    plate = plate + hole
beveled = plate.chamfer(
    0.5, edges=Edges.from_operation("Bore", faces=(Faces.TOP,))
)
with Sketch("Guide") as path:
    Polygon2D([(0, 0), (20, 0), (20, 30), (0, 30)])
model = beveled.path_pattern(
    [hole, beveled], path=path, count=4, spacing=20,
    suppress=[1],
)
```

The original and the stations at distances 40 and 60 mm remain.
The station at 20 mm is absent. The path changes the positions but
not the orientation of the copied operations.

### 2.5 Suppression: index meaning

`suppress=None` or an empty list leaves every instance present.
A nonempty list omits complete feature-pattern instances, not individual
members of a source group. A suppressed hole-plus-chamfer station
therefore contains neither operation.

Indices are zero-based and refer to the initial pattern defined by
the Python model. They are not SolidCraft feature identifiers or copy
numbers.

| Mode | Index order |
| --- | --- |
| Linear | Ascending distance along the authored direction |
| Rectangular | A pair `(i, j)` along the two authored plane axes |
| Circular | Ascending signed, unwrapped angle around the authored axis |
| Path | Increasing distance along the authored path from the original station |

Alignment and reversal determine the position of the original in this
order. A negative circular angle reverses angular order; a negative
angle combined with reversal restores the positive order. Do not sort
angles again at the 0/360-degree boundary. A closed path may cross its
starting point; indices still follow increasing traveled distance.

| Arguments | Positions in index order | Original index | Example omission |
| --- | --- | ---: | --- |
| Linear, count 5, center, pitch 10 mm | −20, −10, 0, 10, 20 mm | 2 | `[0, 4]` |
| Linear, count 4, center, reversed, pitch 10 mm | −20, −10, 0, 10 mm | 2 | `[0]` |
| Rectangular, count (4, 3), center | X: −1, 0, 1, 2 pitches; Y: −1, 0, 1 pitches | (1, 1) | `[(0, 0)]` |
| Circular, count 4, +360°, start | 0°, 90°, 180°, 270° | 0 | `[2]` |
| Circular, count 4, −360°, start | −270°, −180°, −90°, 0° | 3 | `[0]` |
| Circular, count 5, +120°, center | −60°, −30°, 0°, 30°, 60° | 2 | `[1]` |
| Path, count 4, pitch 20 mm | 0, 20, 40, 60 mm | 0 | `[2]` |

Reject the original position, repeated indices, negative indices,
indices outside the initial count, non-integers including booleans,
and incorrect index shapes. Use `INVALID_SHAPE_PATTERN` during model
definition. A nonempty suppression list without a feature source is
also invalid. Sheet feature suppression is outside the supported
scope; reject it explicitly.

### 2.6 Saved parameter edits

Suppression follows the selected logical copy step, not the physical
index in a newly sorted list. For example, a linear start-aligned
pattern with count 5, pitch 20 mm and `suppress=[3]` retains positions
0, 20, 40 and 80 mm. Reducing the saved count to 3 leaves 0, 20 and
40 mm. Restoring count 5 excludes 60 mm again. Editing the pitch to
25 mm produces 0, 25, 50 and 100 mm, not a fixed exclusion at 60 mm.

A full circle uses an angular pitch of angle/count. A partial circle
uses angle/(count−1). Changing count or angle can move an omitted
logical step to another angle. A path pitch edit can move a step
around a corner. These are intentional consequences of the existing
pattern placement rules.

A fresh Python execution validates the supplied indices against its
new initial count. It is not equivalent to editing an existing saved
SolidCraft model.

## 3. Design and compatibility

### 3.1 Implementation approach

Use the existing model history, pattern representation, SolidCraft
adapter and command execution path. Do not introduce a second pattern
class, feature wrapper, public feature-ID interface or consumer-specific
operation.

1. The frontend resolves each selected operand or applied result to
   the exact operation on the current body. It validates collections
   and preserves the existing single-source representation.
2. The neutral IR stores distinct operation references in modeling
   order and the authored suppression indices. It validates the
   original position, index range and uniqueness without consulting
   SolidCraft.
3. The SolidCraft translator resolves each application to its observed
   feature-producing command on the same body. It retains the existing
   restrictions for additive joins and composite tools. A missing,
   overlapping or foreign command reference is an error, not a
   request to copy the body.
4. The translator maps suppression indices to SolidCraft copy numbers
   once, when generating the pattern. It uses the existing
   `PatternCommand` and `skip` parameter, not repeated Python cuts
   or individual member exclusion.
5. The SolidCraft model stores the excluded logical steps. CBPF does
   not implement a separate regeneration mechanism.
6. For named hole rims, reuse the existing observed face and edge
   selection. Confirm the generated hole wall still meets the
   requested top face; never substitute coordinates or a copied rim.
7. For two patterns using the same authored path sketch, reuse its
   observed sketch and curve identifiers within one body execution.
   Do not merge separate sketches that happen to have equal geometry.

### 3.2 Suppression translation

SolidCraft numbers the original as 1. Its centered copy order is
0, +1, −1, +2, −2 and so on, expressed in pitch units from the
original. The translator sorts these signed offsets to map an initial
public index to a zero-based SolidCraft copy position.

For a rectangular grid, if the mapped zero-based positions are
`a` and `b`, the SolidCraft copy number is
`1 + a * second_count + b`. A one-dimensional pattern uses the same
mapping with a second count of one. Circular mapping also accounts
for the initial angle sign; path mapping follows travel order.

| Input | Public index | Expected SolidCraft copy number |
| --- | ---: | ---: |
| Linear, count 5, center | 0 | 5 |
| Linear, count 4, center, reversed | 0 | 4 |
| Circular, count 4, +360°, start | 2 | 3 |
| Circular, count 4, −360°, start | 0 | 4 |
| Circular, count 5, +120°, center | 1 | 3 |
| Path, count 4 | 2 | 3 |

The translator must never send copy number 1 for an omission. The
existing SolidCraft exclusion storage handles saved count reduction
and restoration. This design does not use `skip_members`, which
selects a different level of geometry.

### 3.3 Representation and compatibility

Existing single-source fields (`feature`, `source_step` and
`operation_ref`) retain their meaning and serialized form.
A group uses `operation_refs`, containing distinct history offsets
in modeling order. A nonempty `suppress` is serialized as a list of
integer positions or a list of two-element grid positions.
An omitted argument must not introduce new serialized fields.

No migration is required for existing model source. Existing
whole-body patterns, single-source patterns, sketch patterns, supported
sheet cuts and shell face selection must continue to work. A model
using the new source collection or suppression argument requires S139
or a later compatible library. Compatibility of its saved SolidCraft
model with older SolidCraft versions is not claimed.

### 3.4 Reference implementations

Production Forge at
[bd9f4a47](https://github.com/brainboxemb/lib.py.solidcraft.forge/blob/bd9f4a4749c72be115eec78637ebf75667770cb1/cadlib/src/scpf/frontend/patterns.py)
accepts applied source collections for rectangular and circular
patterns. Its one-direction rectangular form provides linear
repetition. It does not expose a matching path group or public
instance suppression in that module. Preserve CBPF's existing public
method names, count pairs, plane and alignment conventions. The
additional CBPF capabilities do not require a production Forge change.

SolidCraft 0.61.0 provides the relevant operation repetition and
omission mechanisms. Implementation references at revision
`4779e45a4dc7e81bded1b43a708281fc55cd3988`:

| Source | Relevant behavior |
| --- | --- |
| [Pattern tests: hole and chamfers](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/patterns_tests.rs#L4197-L4221) | Repeat a bore and both chamfers; check independent volume |
| [Pattern tests: rectangular omission](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/patterns_tests.rs#L2233-L2268) | Exact surviving positions, original protection and reopening |
| [Pattern tests: omission persistence](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/patterns_tests.rs#L5811-L5923) | Validation, stored step identity and count reduction/restoration |
| [Alignment](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/sketch/src/pattern.rs#L10-L33) | Original-first centered order and reversal |
| [Transform generation](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/doc/src/eval.rs#L23724-L23883) | Path travel, circular angle step and alignment |

These upstream sources were inspected, not independently rerun.
CBPF qualification must establish the behavior of the complete
translation and modeling chain.

## 4. File-level implementation plan

Paths in this section are relative to the repository root.
Files already changed in the Draft are included; the table defines
their responsibility rather than claiming that each change is complete.

### 4.1 Product code

| File | Required change |
| --- | --- |
| `src/cbpf/frontend/bodies/shape.py` | Extend the four public methods and their shared source resolver. Normalize a one-item sequence; reject invalid source collections before registration. Forward authored suppression indices. |
| `src/cbpf/ir/shape.py` | Extend `BodyPatternIR` source collections, validation and serialization. Validate suppression for all modes. Extend operation-name lookup to named holes and same-body feature patterns. |
| `src/cbpf/ir/sketch_pattern.py` | Reuse zero-based grid validation and provide the original's index for each alignment/reversal. Preserve sketch behavior. |
| `src/cbpf/ir/sheet_metal.py` | Keep existing sheet history restrictions; reject new group or suppression combinations that are not supported. |
| `src/cbpf/backend/solidcraft/pattern_sources.py` | Permit immediate edge modifiers and share the existing additive eligibility rule between singular and grouped sources. |
| `src/cbpf/backend/solidcraft/pattern_alignment.py` | Map authored positions to SolidCraft copy numbers using alignment and reversal. Reuse the same mapping for a single axis. |
| `src/cbpf/backend/solidcraft/translators/patterns.py` | Bind distinct command references in modeling order; translate all suppression modes to `skip`; retain existing pattern command forms. |
| `src/cbpf/backend/solidcraft/translators/shape.py` | Collect all selected applied operations and record edge-modifier command references. Preserve the existing body realization order. |
| `src/cbpf/backend/solidcraft/translators/modifiers.py` | Locate a named unsuppressed hole and allow same-body feature patterns in the lookup without relaxing independent body boundaries. |
| `src/cbpf/backend/solidcraft/shell_faces.py` | Preserve existing shell-face restrictions when a source collection is used. |
| `src/cbpf/backend/solidcraft/executors/solid.py` | Reuse an identical authored path sketch and its curves for multiple patterns in one execution. |

The existing `PatternCommand`, receiver history and face observation
mechanisms remain in use. No new execution subsystem or runtime
dependency is planned.

### 4.2 API, specifications and development records

| File | Required change |
| --- | --- |
| `api/modeling/features/shape-linear-pattern.yml` | Document the source collection, integer suppression indices and a concrete example. |
| `api/modeling/features/shape-rectangular-pattern.yml` | Document the source collection, grid suppression, modifier group example and additive limitations. |
| `api/modeling/features/shape-circular-pattern.yml` | Document integer suppression, signed angular ordering, full/partial circle behavior and example. |
| `api/modeling/features/shape-path-pattern.yml` | Document integer suppression, travel order, closed-path limitations and example. |
| `api/modeling/geometry/edges.yml` | Explain named through-hole rim selection with a concrete model example. |
| `docs/dhf/specifications/features/solid-patterns.yml` | Extend `SPEC-SOLPAT-SOURCE`; specify modifier repetition, groups, all omission modes and named rim selection. |
| `docs/dhf/specifications/backends/solidcraft/solid-patterns.yml` | Specify command references, group restrictions, skip mapping and named rim resolution. |
| `docs/dhf/verification/features/solid-patterns.yml` | Define independent expectations and map each test to the relevant specification. Extend omission verification to all modes. |
| `docs/dhf/design-log.md` | Summarize the design, production comparison and remaining limitations. |
| `docs/notes/plan.md` | Record S139 as the active change; all four omission modes must be complete before closure. |
| `CHANGELOG.md` | Describe the public changes and migration impact under Unreleased; finalize the milestone entry on acceptance. |
| `ci.yml` | Select S139 and retain the five required qualification layers. |
| `build.yml` | Use the existing branch-local qualification request for development feedback. |
| `tests/qualification.yml` | Register small integration cases as primary and the full-size worktop case as Extended. |
| `docs/dhf/changes/0404-feature-pattern-recovery.md` | Maintain this change definition. Keep execution history separate from the design. |

### 4.3 Test implementation files

| File | Required change |
| --- | --- |
| `tests/unit/frontend/test_generic_pattern_source.py` | Source collection identity, ordering, one-item compatibility and invalid selections. |
| `tests/unit/frontend/test_solid_pattern_validation.py` | Suppression indices, original protection, invalid lists and body omission for every mode. |
| `tests/unit/ir/test_receiver_history.py` | Exact history offsets, duplicate and invalid group selectors, body boundaries. |
| `tests/unit/backend/test_applied_pattern_plans.py` | Exact modifier and group command references; add independent copy-number mapping cases for every omission mode. |
| `tests/unit/backend/test_unqualified_pattern_sources.py` | Reject unsupported grouped joins and composed multi-command selections without issuing CAD commands. |
| `tests/unit/test_named_operations.py` | Named hole recognition, missing or suppressed sources, feature-pattern continuity and independent body boundaries. |
| `tests/integration/backend/solidcraft/test_adapter_feature_pattern.py` | Measure modifier-only and grouped rectangular patterns using neutral IR. |
| `tests/integration/forge/test_direct_hole_pattern_native.py` | Public circular group, rectangular omission, countersink and revolve alternatives, named rim selection. |
| `tests/integration/forge/test_modifier_pattern_modes_native.py` | Public linear, circular and path modifier/group repetition; add single-hole and grouped omission cases with saved edits. |
| `tests/integration/extended/test_worktop_feature_pattern_native.py` | Verify the full-size worktop independently of the catalog. |
| `tests/static/test_architecture.py` | Permit only the intended IR and adapter dependencies; retain all other architecture assertions. |

Names containing `native` are existing source file or test identifiers,
not terminology for the CAD system.

## 5. Verification plan

Use the existing test layers. Unit tests prove source identity,
validation and command parameters. Adapter integration tests consume
neutral IR and measure the SolidCraft model. Forge integration tests
verify public authoring, translation and saved-model edits together.
Do not use the code under test to calculate the expected geometry.

### 5.1 Source and validation tests

| Test case | Given / when | Expected result |
| --- | --- | --- |
| `test_grouped_sources_keep_exact_timeline_order` | Hole and two modifiers; select in either order using each method | Identical canonical history offsets; only selected operations |
| `test_invalid_group_rejected_before_registration` | Empty, duplicate, aliased or unapplied group | Model-definition error; unchanged registered roots |
| `test_group_rejects_foreign_source_before_registration` | Source from a different component | Cross-component error |
| `test_single_item_sequence_preserves_existing_wire_format` | Same source supplied alone or in a one-item sequence | Identical serialized IR |
| `test_invalid_group_selectors` | Direct IR with conflicting, invalid or repeated offsets | Explicit rejection |
| `test_feature_grid_cannot_omit_original` | Odd/even, start/end/center and reversed grid | Original cannot be omitted |
| `test_feature_grid_rejects_invalid_indices` | Duplicate, negative, out-of-range or Boolean grid coordinate | `INVALID_SHAPE_PATTERN` |
| `test_row_omission_rejects_seed_and_invalid_indices` | Each one-dimensional mode; alignment, reversal and angle sign variants | Reject original, duplicates, wrong types and out-of-range positions; valid list serialized; absent list preserves old form |
| Additional sheet-omission rejection case (planned) | A sheet with an otherwise valid cut pattern and nonempty suppression | Explicit rejection without generating unsupported sheet geometry |

### 5.2 Command planning and edge selection tests

| Test case | Given / when | Expected result |
| --- | --- | --- |
| `test_modifier_pattern_binds_exact_feature` | Immediate chamfer or fillet after a hole grid | One modifier reference; earlier cut and grid excluded |
| `test_group_binds_supported_immediate_join` | Earlier cut and supported immediate rectangular cylinder join | Two distinct command references in modeling order; command planning only |
| `test_group_cannot_bypass_additive_scope` | Box join, non-rectangular cylinder join or earlier cylinder join | `BACKEND_UNSUPPORTED_OPERATION` before CAD execution |
| `test_group_rejects_multi_command_cut` | Composed cutter selected with a modifier | Explicit rejection; singular composed cutter remains supported |
| Copy-number mapping test (planned) | Inputs from §3.2 plus mixed rectangular axes, centered even counts, negative circular angle with reversal and count one | Exact `skip` list; never copy number 1; symbolic count/angle remain expressions |
| `test_named_hole_cap_binds_the_exact_prior_cut` | Named hole and adjacent top face | Correct applied hole reference |
| `test_suppressed_and_ambiguous_named_holes_are_rejected` | Suppressed or repeated hole label | No fallback selection |
| `test_named_hole_remains_addressable_across_feature_pattern_only` | Same-body feature pattern versus independent body pattern | Original hole accessible only across the valid same-body history |

### 5.3 Measured SolidCraft models

Use plates or discs with disjoint holes. Assert one closed body,
unchanged outer bounds, exact bore locations and radii, and the
expected cylindrical wall and entry-edge geometry. Inspect the
actual feature references and reject whole-body copies or repeated
independent cuts as substitutes.

| Test case | Initial geometry and action | Independent expected result |
| --- | --- | --- |
| `test_adapter_modifier_pattern_saved_edits` | Four existing holes; repeat one top chamfer or fillet in a rectangular grid | Four modified top rims, four sharp bottom rims; modifier-only pattern |
| `test_adapter_grouped_pattern_saved_edits` | Repeat a hole with one chamfer or fillet as a group | Four bores, two selected operations in order, independent volume |
| `test_circular_hole_and_two_chamfers` | Circular group with top and bottom chamfers; vary selection order | Both chamfers on every intended bore; equal geometry for both source orders |
| `test_feature_grid_omission_saved_edits` | Single hole or hole-plus-chamfer; start, mixed and centered/reversed grids | Exact surviving stations through count reduction, restoration and pitch changes |
| `test_alternative_rectangular_cut_saved_edits` | Countersunk hole or positioned subtractive revolve | Four expected cuts, exact measured geometry and saved dimension changes |
| `test_semantic_hole_rim_group_saved_edits` | Named hole plus unrelated bore; select and repeat the named top rim | Four beveled bores; unrelated bore remains sharp |
| `test_modifier_modes_saved_edits` | Linear, circular and turning path; chamfer or fillet; group or separate modifier | Twelve combinations; exact bore locations and rim geometry, saved edits; shared path created once |
| One-dimensional omission model cases (planned) | Four layouts in §5.4, each with a single hole and a hole-plus-chamfer group | Eight combinations, exact surviving geometry and saved step identity |
| `test_worktop_group_and_slot_geometry` | 805 × 555 × 18 mm plate, 9 × 7 grid, 76 mm pitch, twelve omissions, eight slots and four corners | 51 Ø20 mm bores and 51 top bevels; 16 slot caps; exact volume and bounds; saved edits |

For a plate with disjoint cylindrical through holes of radius
`r`, thickness `h`, and a 45° entry chamfer of size `c`, each
finished hole removes

```text
V = pi * r² * h + pi * c² * (r + c/3)
```

The cylindrical wall area is `2 * pi * r * (h - c)`.
For a top fillet, calculate the removed volume from the circular
cross-section and its radial first moment, independently of the CAD
measurements. Verify upper and lower rim lengths, not merely total
volume. For the worktop, subtract the four corner triangles, eight
stadium-shaped slots and 51 finished bores from the rectangular plate.
Compare the complete set of bore and slot-cap centers.

### 5.4 Planned one-dimensional omission cases

The expected step sequences below are specified independently of
the CBPF index mapping. Use a seed hole at the origin for the row
and path, and at radius 20 mm for circular patterns. Each layout
uses initial count 5 and then saved count 3, followed by restoration
to 5. A step is expressed in pitch units, angular pitch units or
path pitch units.

| Layout | Initial omission indices | Expected surviving steps, count 5 | Expected surviving steps, count 3 |
| --- | --- | --- | --- |
| Linear, center, reversed | [0, 1] | 0, +1, +2 | 0, +1 |
| Full circular, −360°, start | [0, 3] | 0, −2, −3 | 0, −2 |
| Partial circular, +120°, center, reversed | [0, 1] | 0, +1, +2 | 0, +1 |
| Closed turning path, start | [1, 3] | 0, 2, 4 | 0, 2 |

For the path, use a 20 × 30 mm closed contour with an initial
28 mm pitch; step 4 travels 112 mm and wraps around its 100 mm
perimeter. Verify the actual position after the wrap, not an
unbounded straight-line extrapolation. Edit pitch while retaining
the omissions. Edit the partial angle and verify the resulting
centers using the new angular pitch. The single-hole versions must
contain no entry chamfers; the grouped versions must contain a
chamfer at every surviving hole and none at an omitted station.

Save and reopen before editing. Check error-free parameter changes,
exact station sets after shrinking and restoring, and an additional
reopen of the edited model. Keep the existing rectangular tests and
all earlier regression assertions.

## 6. Work plan and acceptance

| Order | Work package | Required evidence before moving on |
| ---: | --- | --- |
| 1 | Confirm the complete API and design in this change document | Review of §§1–4, including every suppression mode |
| 2 | Implement source groups, modifier repetition and hole-rim lookup | Source/IR tests and command-planning tests |
| 3 | Implement suppression for all four modes | Invalid-index tests, exact copy-number mapping, API extraction |
| 4 | Execute small measured SolidCraft cases | All geometry and saved-edit cases in §§5.3–5.4 |
| 5 | Execute full-size worktop regression | 51 beveled bores, unchanged slots and corners, expected volume and saved edits |
| 6 | Review API text, examples, specifications and verification links | All signatures match source; examples load; required measured evidence is linked |
| 7 | Complete full current-head/current-base Ready qualification | All five configured layers and affected independent modules pass |
| 8 | Integrate through the owner-authorized merge policy | Accepted DEV source, permanent qualification, exact S139 snapshot; separate Extended evidence |

A Draft run, a green Markdown-only check or successful unit tests
alone do not establish acceptance. Do not weaken assertions, change
the qualification policy or start a dependent modeling step before
S139 is accepted. Extended and Pages follow their existing independent
execution routes.

The primary deliverable is a library capability. Actual Simple MFT
geometry adoption, dog fit and catalog release remain catalog work.
General Boolean-edge selection, omitted body copies, per-member
omission, new sheet pattern modes and new additive geometry are not
included in this change.

## 7. Existing evidence and remaining work

This section is an evidence index, not the development log. The
previous chronological document remains available in the
[Git history before this rewrite](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/492bfcf564b5839d4b781ba0206dbee80b299df4/docs/dhf/changes/0404-feature-pattern-recovery.md).

| Earlier evidence | Scope |
| --- | --- |
| [48798360349](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48798360349) | Rectangular omission, saved edits and source validation |
| [48805386707](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48805386707) | Named hole-rim selection, countersink and revolve grids |
| [48806173550](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48806173550) | Full-size worktop geometry |
| [48808692020](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48808692020) | Twelve linear/circular/path modifier and group cases |
| [48809362247](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48809362247) | Full primary qualification of earlier revision `2996f6ed`: 1,437 unit, 475 source integration, 606 SolidCraft and 538 tooling tests |
| [48811701002](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48811701002) | Later revision: 1,442 unit tests passed; formatting failed and the CAD phase did not run |

One-dimensional suppression implementation was started on the Draft
before this document was reorganized. Its remaining test cases, API
descriptions and specification updates are not yet qualified. Review
the planned behavior against the actual code before proceeding.
No S139 integration, permanent qualification or accepted snapshot is
claimed.
