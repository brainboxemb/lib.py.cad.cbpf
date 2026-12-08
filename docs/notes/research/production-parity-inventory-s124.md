# S124 release compatibility review

Reviewed 2026-12-08, #654. Source-only comparison of the accepted S124
baseline, re-delivered as part of numbered S125. The comparison itself is
not a new native qualification.
The [consumer register](../planning/consumer-blockers.md) owns the
current actual consumer status; the [S95 inventory](production-parity-inventory-s95.md)
retains historical findings.

## Exact inputs

| Lane | Immutable source / evidence |
| --- | --- |
| Stable CBPF S121 | snapshot `84e953381052c73319491a52aea43ddcc3c7234a`; MAIN source `eca2da5086faebd3f673f7f9fa9105c2e9893b32`, step0121; generated S121 API/modeling inventories from build/main `a3963726fae7c80777e016863be3df2d57b9b581` |
| Development CBPF S124 | snapshot `31622656edde7c02637c65ca9988c81b047f0419`; permanent evidence `804d4991ce98d9f48eb7fa03648c9f7d1e0f266b`, run 48008933132 |
| Production SCPF | `538faa7e999b5b40c111d1a7c105bbceb15c7ce5`, cadlib/src/scpf |

Read accepted api.json and modeling.json from both CBPF evidence trees,
compared root __all__ and selected production frontend signatures, and
checked changed contract records against S124 source. Not a new native
run, exhaustive behavioral equivalence test or consumer qualification.

## Stable-to-development contract delta

| Inventory | S121 | S124 |
| --- | ---: | ---: |
| Root CBPF exports | 86 | 86 (identical source bytes) |
| Generated API symbols (including qualified modules) | 133 | 133 |
| Modeling operations | 162 | 165 |
| Geometric value types | 10 | 10 |
| Operations with observed SolidCraft support | 133 | 136 |
| Operations marked SolidCraft not verified | 29 | 29 |

No existing operation ID or generated symbol was removed. Compared the
existing operation form, syntax, parameters, return semantics, description
and usage; only flange and hem have changed fields (extended selectors,
description and usage). Three new operation IDs are
components.with-exploded-view, components.show-exploded and
components.show-assembled. The observed status is the published
classification, not proof of every allowed input combination.

- S122: Shape.flange and Shape.hem retain the fixed XYZ inputs and
  extend edges to Anchor and Edges. Edges.from_profile retains the
  default both and adds top/bottom. For sheet selection, explicit
  one-skin original straight surviving boundaries are required; do not
  claim arbitrary generated or split edge support. The Edges value
  type's constructor and field type widen accordingly.
- S123: three Assembly methods added; ModelIR gains two appended
  fields exploded_views=() and active_exploded_view=None, preserving
  the prior constructor arguments by default. Physical assembly is not
  the displayed exploded state. Use show_assembled before physical
  interference or flat output. Direct interference comparison remains
  an actual catalog acceptance requirement.
- S124: no public API change; internal command reuse and independent
  verification retained. See [S124 review](../../dhf/history/reviews/step0124-native-backend-simplification.md).

These are additive changes in the compared declarations. Do not equate
declaration compatibility with guaranteed behavior for every consumer.

## Production comparison: avoid mechanical compatibility aliases

Pinned root __all__ comparison: 69 SCPF names, 86 CBPF names, 50 in
common. All eight original 3D primitive names, four Hole constructors,
four plastic-feature constructors, ten original planar constructors
and the drawing value constructors are present. Names alone do not
establish behavioral parity.

SCPF-only exports are Depth, Shape, AnchorTopology, X/Y/Z/CENTER,
up/down/left/right/front/back, pv, Placement, compile_model, run_script,
ModelParameterWarning and ModelError. CBPF's public construction,
typed references/frames, Axis/Anchor, num, Component/Occurrence,
Forge lifecycle and diagnostics are intentionally different. Do not
add import aliases merely to make the name inventories equal.

Selected source method comparison:

| Production scope | Accepted CBPF scope / remaining distinction |
| --- | --- |
| Shape.taper | TaperedBox and Sketch.extrude(taper_deg=...); not a generic modifier. |
| Shape.transform | Separate move/rotate; no claimed parity for one grouped suppressible transform. |
| Sketch.profile/add/segment, horizontal/vertical/length, move_points | Declarative Path2D and bounded sketch patterns, not the old fluent constraint/edit-handle API. Open chains exist; general constraints and point edits are not implied. |
| Native sheet base, contour/edge/path flange, fold, hem and perforate | Present in qualified bounded contracts. Contour flange is on OpenSketchChain. S122 selector expansion does not generalize manufactured topology. |
| ModelInstance.copy/attach, Assembly.group/with_anchor/anchor/resolve | CBPF Component/Occurrence with linked copy, owner-local datum/child references and explicit revolute attach; no general Placement object, rigid/as-built joint or assembly-anchor resolver parity claimed. |
| with_drawing | Qualified CBPF native drawing intent/export lifecycle since S108, with current tangent-edge option; actual catalog drawing production still pending. |
| with_exploded_view/show_exploded/show_assembled | Qualified native presentation since S123, with explicit world offsets/scale and exact occurrence identity. |

No new consumer failure is proven by this comparison. The register
and its issue links remain authoritative for prioritization.

## Reader quality findings from accepted normalized S124 data

All 165 operation IDs have canonical records, but eleven operations
lack both a plain-language summary and dedicated short usage entry:
components.drawing-dimension, drawing-faces, drawing-linear,
drawing-note, drawing-radial, drawing-revision, drawing-view,
with-drawing, with-exploded-view, show-exploded, show-assembled
(each with the components. prefix). Complete examples remain present.
The current reader pilot #657 uses existing canonical descriptions
and examples; it cannot invent a qualified short usage contract.
This explains why the drawing/presentation section remains less
approachable than Box and Shape.on.

Another concrete wording defect: transformations.on's example caption
"on center" references examples/on_center/model.py, which actually places
on plate.top, not a center datum. Origin and center targets are explicitly
unsupported. Correct the canonical caption to "Centered on the top face"
in S125; retain the example path, geometry, expected IR and IDs.

The accepted evidence labels 29 operations "not verified" for SolidCraft,
including three tube factories, eight drawing value/intent operations,
several feature and selection operations. This is not a missing-feature
count: some are frontend or composition contracts and may have qualified
native scenarios recorded elsewhere. Do not silently convert these
labels to observed, or require redundant CAD execution for reader styling.
Review mappings against actual existing TEST evidence separately.

Exact partition of the 29 rows: 24 explicit native: not verified
overrides in api-bindings.yml; three Tube-family cases without a
primary execution/verification pair; and two rows using the same
face_through pair (features.extrude-sketch, body.face). In the accepted
S124 evidence, face_through/execution.json is passed, non-simulated and
has execution_id 1c3985c9-13ac-4550-b557-bfb0a68a75db, while its passed
verification.json has body/sketch/history proof but no execution_id.
The strict existing common valid_native_evidence correctly rejects
that unpaired proof. The writer is tests/native_legacy/
test_face_extrusion_native.py::test_native_supported_sketch, shared by
seven cases. Handed off to test-infrastructure owner #374. Preserve
identity checks and native assertions; do not overwrite accepted
evidence or simply change the support flag. The technical_drawing
execution/verification pair has matching identity, but the operation
rows intentionally retain conservative binding overrides; that
distinction is not a native failure.

Canonical API YAML is outside the frozen-step maintenance allowlist.
The maintainer explicitly approved S125 for the stabilization and reader
scope after reverting the premature promotion. The canonical prose
candidate #665 is included in S125; no hardcoded renderer overrides.

## Promotion readiness

S124 is accepted; MAIN was restored to S121 after premature #662 promotion.
S125 re-delivers #657/#660 plus #665 under the explicit numbered milestone.
The source comparison above is historical S124 evidence. The S125 candidate
preserves operation IDs, signatures, exports, bindings, example paths and
fixtures; only reader presentation, canonical prose and stabilization records
change. New exact qualification, permanent DEV evidence, archive and final
review are required before promotion. Independent CI performance remains
separate and the historical timing is not a new acceptance threshold.
