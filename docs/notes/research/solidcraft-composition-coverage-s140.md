# SolidCraft behavior-to-CBPF evidence matrix — composition review S140

Issue #947. Detailed initial composition review, supplement to [capability matrix](solidcraft-capability-matrix-s140.md). Evidence is pinned to accepted CBPF source `e13ef0d45088fe1edb238e3d8f03b99a656af1f3`, SolidCraft `4779e45a4dc7e81bded1b43a708281fc55cd3988`, and build evidence `b48b9856f5753ed99fdd5e68a05931ee011ec669`. The [permanent verification report](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b48b9856f5753ed99fdd5e68a05931ee011ec669/step0140/tests/verification.json) identifies 390 logical TEST IDs; CAD/source counts in the table are passed cases in those IDs, not totals of unique tests across rows. The upstream function bodies and selected assertions were inspected; not every assertion or variant in the underlying files has been mapped. No upstream or new CBPF test was executed for this audit.

## 1. Behavior coverage

Status **Verified subset** means the stated bounded CBPF behavior has matching observed evidence, not full parity with the upstream test family. **Verified intent** means only source-level evidence is identified for that obligation. **Partial** means relevant existing coverage plus a remaining variant; **Explicit gap** means the public contract excludes or does not define the behavior; **Review** means insufficient matching evidence. Evidence in a gap row verifies the related supported subset or deliberate refusal, not the missing behavior. Rows are testable behavioral obligations, not a one-to-one mapping between APIs and commands.

| ID | Behavior | Upstream source and assertion summary | CBPF contract | Accepted CBPF evidence | Disposition | Remaining requirement |
| --- | --- | --- | --- | --- | --- | --- |
| C01 | Applied cut + immediate modifier in rectangular/circular pattern | [patterns:4206–4221](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/patterns_tests.rs#L4206-L4221): Six holes with two chamfers; independent bore and cone volume. | features.shape-rectangular-pattern / circular-pattern; SPEC-SOLPAT-GROUP | [TEST-SOLPAT-GROUP-RECTANGULAR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/tests/integration/backend/solidcraft/test_adapter_feature_pattern.py#L34) (2 CAD, 0 source); [TEST-SOLPAT-GROUP-CIRCULAR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/tests/integration/forge/test_direct_hole_pattern_native.py#L59) (2 CAD, 0 source) | Verified subset | Retain exact circular and rectangular grouped geometry; extend only dependent compositions. |
| C02 | Immediate fillet/chamfer alone or grouped in linear/circular/path | [patterns:4206–4221](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/patterns_tests.rs#L4206-L4221): Grouped circular witness; CBPF broader bounded mode matrix. | SPEC-SOLPAT-MODIFIER / GROUP | [TEST-SOLPAT-MODES-EDIT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/tests/integration/forge/test_modifier_pattern_modes_native.py#L14) (12 CAD, 0 source); [TEST-SOLPAT-MODIFIER-EDIT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/tests/integration/backend/solidcraft/test_adapter_feature_pattern.py#L18) (2 CAD, 0 source) | Verified subset | Existing three-mode matrix includes modifier-only and grouped cases; do not duplicate it. |
| C03 | Selection order vs operation order | [patterns:4222–4225](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/patterns_tests.rs#L4222-L4225): Upstream next test documents copying in original order. | SPEC-SOLPAT-GROUP | [TEST-SOLPAT-GROUP-IDENTITY](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/tests/unit/frontend/test_generic_pattern_source.py#L178) (0 CAD, 8 source); [TEST-SOLPAT-GROUP-INVALID](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/tests/unit/frontend/test_generic_pattern_source.py#L213) (0 CAD, 4 source) | Verified intent | Exact ordered source identities and rejection checked; geometric scenarios C01/C02 provide separate execution. |
| C04 | Pattern result as feature source; copies only | [patterns:2766–2838](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/patterns_tests.rs#L2766-L2838): Nested pattern/mirror case tests copied positions and untouched material; source excluded from the pattern feature itself. | SPEC-SOLPAT-SOURCE explicitly excludes prior pattern results. | — | Explicit gap | Pattern of pattern, mirror of pattern; original appears only when explicitly selected with its copies. #946. |
| C05 | Seed plus pattern selected as group | [patterns:8586–8612](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/patterns_tests.rs#L8586-L8612): Circular copy of original and rectangular pattern: eight exact holes, one receiver and independent volume. | SPEC-SOLPAT-SOURCE / GROUP; no prior pattern source. | — | Explicit gap | Ordered seed + expanded pattern; no duplicate seed or receiver; edits and reopen. |
| C06 | Mirror of applied dependent join + cut | [patterns:3320–3338](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/patterns_tests.rs#L3320-L3338): Both prior extrusion features reflected; expected incremental volume. | transformations.mirror is whole-body replacement; MirrorCommand binds bodies only. | — | Explicit gap | Use same feature source selection as pattern; selected originals stay. #946. |
| C07 | Mirror of a mirrored edge round in moved owner | [patterns:3879–3889](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/patterns_tests.rs#L3879-L3889): Three round axes and independent volume in a turned part. | SPEC-BMIRROR-HISTORY covers body reflection only. | — | Explicit gap | Mirror-of-mirror uses copied geometry only; correct owner-local plane and persistent edges. |
| C08 | Additive join + cut circular group | [patterns:3344–3372](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/patterns_tests.rs#L3344-L3372): Original slot survives re-added post material; analytical volume and original face names. | SPEC-SOLPAT-ADDITIVE; bounded immediate rectangular joins; negative nonrectangular cases. | [TEST-SOLPAT-NATIVE-ADDITIVE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/tests/integration/forge/test_applied_additive_pattern_native.py#L62) (4 CAD, 0 source); [TEST-SOLPAT-ADDITIVE-SCOPE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/tests/unit/backend/test_unqualified_pattern_sources.py#L15) (0 CAD, 4 source); [TEST-SOLPAT-GROUP-ADDITIVE-SCOPE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/tests/unit/backend/test_unqualified_pattern_sources.py#L83) (0 CAD, 3 source) | Partial / explicit restriction | Extend supported additive families with ordered replay and receiver participation; preserve original cut. |
| C09 | Rectangular composed cutter selected with modifier | [patterns:4206–4221](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/patterns_tests.rs#L4206-L4221): Upstream grouped dependencies motivate replay; this exact compound source is a CBPF-specific requirement, not an upstream match. | SPEC-SOLPAT-COMPOSED supports narrow standalone composed cutter; group rejects multi-command logical operation. | [TEST-SOLPAT-NATIVE-COMPOSED](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/tests/integration/forge/test_composed_cut_pattern_native.py#L50) (1 CAD, 0 source); [TEST-SOLPAT-GROUP-COMPOSED-SCOPE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/tests/unit/backend/test_unqualified_pattern_sources.py#L124) (0 CAD, 1 source) | Partial / explicit restriction | Expand a selected logical operation to its ordered realized feature span, then combine with another selected span. |
| C10 | Body pattern distance lists / parameter changes | [patterns:1018–1051](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/patterns_tests.rs#L1018-L1051): Exact positions through edit and reopen, inch conversion. | Public pattern pitch scalar or pair only. | [TEST-SOLPAT-NATIVE-EXAMPLES](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/tests/integration/forge/test_shape_patterns_native.py#L17) (5 CAD, 0 source) | Partial / explicit restriction | Count + list, extent modes and copy-at-end; classify per operation; no new API approved. |
| C11 | Component occurrence pattern, count edits and identity | [patterns:1236–1287](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/patterns_tests.rs#L1236-L1287): Count 2→4→2→4; surviving occurrence ID, placement and reopened count edits. | Public Component/Occurrence.copy creates linked occurrence, no public occurrence pattern. | [TEST-OCCURRENCE-INSTANCE-NATIVE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/tests/integration/forge/test_component_instances_native.py#L11) (1 CAD, 0 source); [TEST-OCCURRENCE-COPY-POSE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/tests/unit/backend/test_assembly_execution_planning.py#L15) (0 CAD, 1 source) | Explicit gap | Linked definitions, surviving occurrence IDs, nested frame, dynamic counts and dependent relations. |
| C12 | Sketch chained mirror and pattern | [sketch_pattern:252–284](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch_pattern_tests.rs#L252-L284): Source point edit propagates to connected chain copies, arbitrary guide line/direction. | SPEC-SKPAT-SOURCE/MIRROR/SAVED uses initial curve IDs, local X/Y mirror; bounded linear/grid/circular. | [TEST-SKPAT-NATIVE-MIXED-MIRROR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/tests/native_legacy/test_pattern_alignment_native.py#L142) (1 CAD, 0 source); [TEST-SKPAT-NATIVE-QUADRANTS](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/tests/integration/forge/test_sketch_patterns_native.py#L232) (1 CAD, 0 source); [TEST-SKPAT-NATIVE-SAVED-EXAMPLES](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/tests/integration/forge/test_sketch_patterns_native.py#L27) (4 CAD, 0 source) | Partial | Mirror copy-only already verified; guide association, dynamic membership and source edits require review. |
| C13 | Sketch surviving curve IDs after count changes | [sketch_pattern:440–467](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch_pattern_tests.rs#L440-L467): Shrink, undo, redo, reopen and grow; surviving curve identity. | SPEC-SKPAT-SAVED: chained binding to initial observed curve IDs; suppression recreated state differs. | [TEST-SKPAT-NATIVE-SUPPRESSION](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/tests/integration/forge/test_sketch_patterns_native.py#L142) (1 CAD, 0 source); [TEST-SKPAT-AUTO-EDIT-DOMAIN](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/tests/integration/forge/test_automatic_pattern_native.py#L94) (2 CAD, 0 source) | Partial | Define dynamic vs fixed membership explicitly; compare sketch and feature omission restoration without forced equivalence. |
| C14 | Sketch distance extent/list modes | [sketch_pattern:965–1045](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch_pattern_tests.rs#L965-L1045): Spacing + extent, end copy, count/list positions and surviving IDs. | Sketch rectangular pattern pitch only. | [TEST-SKPAT-NATIVE-UNEQUAL-PITCH](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/tests/integration/forge/test_sketch_patterns_native.py#L202) (1 CAD, 0 source) | Partial / explicit restriction | Share distance semantics with solid patterns where equivalent; verify saved symbolic expressions. |
| C15 | Symmetric total-distance extrusion | [extrude_convention:36–49](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/extrude_convention_tests.rs#L36-L49): Total distance convention and saved parameter edit. | SPEC-EXTRUDE-EXTENT: Direction.BOTH means total thickness. | [TEST-EXTRUDE-EXTENT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/tests/unit/frontend/test_extrude.py#L21) (0 CAD, 5 source); [TEST-EXTRUDE-NATIVE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/tests/integration/forge/test_extrude_native.py#L33) (9 CAD, 0 source) | Verified subset | Existing total convention; start offsets and mixed extents separately. |
| C16 | Through-all plus finite second side | [extrude_convention:221–242](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/extrude_convention_tests.rs#L221-L242): Either sign direction, measure depth by removed volume. | Sketch.extrude(through_all=True) is attached cut, no distance/dir together. | [TEST-EXTRUDE-INVALID](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/tests/unit/frontend/test_extrude.py#L75) (0 CAD, 7 source) | Explicit gap | General extent contract incl. independent side mode; preserve existing direction conventions. |
| C17 | To-next extrude and feature repetition after stop movement | [extrude_convention:655–677](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/extrude_convention_tests.rs#L655-L677): Two posts follow moving slab; compare rebuilt volumes to freshly built design. | Public Sketch.extrude has no to_next mode. | — | Explicit gap | Associative stop geometry; new and applied operations; repeat and saved edit. |
| C18 | Detached multi-region cut with participants and consumed bodies | [features_more:436–470](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/features_more_tests.rs#L436-L470): Exact body inventory; consumed body disappears, others valid, undo. | SPEC-EXTRUDE-DETACHED-CUT single receiver; split/consumed targets not general. | [TEST-EXTRUDE-DETACHED-NATIVE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/tests/integration/forge/test_detached_multi_profile_cut_native.py#L10) (1 CAD, 0 source); [TEST-EXTRUDE-DETACHED-CONTROLS](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/tests/unit/backend/test_detached_multi_profile_cut.py#L81) (0 CAD, 7 source) | Partial / explicit restriction | Separate cardinality and target-set contract; avoid special text-only path. |
| C19 | Text moved once, preserving editable IDs | [sketch_text_move:16–36](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch_text_move_tests.rs#L16-L36): Move and rotate text; preserve IDs and saved model. | Text2D baseline positioning and saved parameter edits; general rotation/copy not documented. | [TEST-EXTRUDE-TEXT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/tests/integration/forge/test_extrude_native.py#L156) (6 CAD, 0 source); [TEST-EXTRUDE-TEXT-OWNERS](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/tests/integration/forge/test_extrude_native.py#L392) (1 CAD, 0 source) | Partial | Keep S140 standalone result and editable lettering; explicitly classify additional styles/rotation/copy. |
| C20 | Text following sketch path | [sketch_text_move:166–191](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch_text_move_tests.rs#L166-L191): Curve movement moves text, invalid direct glyph move refuses, detach and save. | Text2D curved text explicitly unsupported. | — | Explicit gap | Path reference/association; classify as modeling capability; no separate font engine. |
| C21 | Text emboss on cylindrical surfaces | [features_more:1778–1801](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/features_more_tests.rs#L1778-L1801): Wrap exterior and bore; compare added material to flat witness. | Text2D planar raise/engrave; no public emboss operation. | — | Explicit gap | Separate emboss vs planar extrusion; target selection and curvature. |
| C22 | Loft between associative body face sections | [features_more:2736–2770](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/features_more_tests.rs#L2736-L2770): Exact frustum volume, reopen, moving section and two-body join. | Loft exactly two standalone parallel sketch sections; no face sections. | [TEST-SC-LOFT-SAVED-EDIT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/tests/integration/forge/test_loft_native.py#L53) (1 CAD, 0 source); [TEST-LOFT-APPLIED-PLAN](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/tests/unit/test_loft.py#L44) (0 CAD, 2 source) | Partial / explicit restriction | Face vs sketch sections, moving face dependency and multi-target join. |
| C23 | Connected rounds at one corner | [fillet_connected_rounds:374–387](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/fillet_connected_rounds_tests.rs#L374-L387): Exact volume, three cylindrical faces and spherical corner, closed body. | Constant-radius fillet API; exact intersecting-edge coverage not yet mapped. | — | Review | Read CBPF fillet assertions; cover corner and topology rather than only volume. |
| C24 | Connected fillet parameter replay | [fillet_connected_rounds:35–57](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/fillet_connected_rounds_tests.rs#L35-L57): Radius edits, undo/redo and volume; rebuild. | Constant radius and semantic edge selectors; matching connected topology evidence not yet established. | — | Review | Audit existing tests before adding new, include atomic refusal. |
| C25 | Cross-owner body copy in placed components | [solid_move_copy:43–83](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/solid_move_copy_tests.rs#L43-L83): Copy from moved source into root or turned target, exact owner. | body.copy requires current body in active owner. | [TEST-PRES-COPY-NATIVE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/tests/integration/forge/test_presentation_native.py#L55) (1 CAD, 0 source) | Partial / explicit restriction | Clarify permitted cross-owner copy vs independent component clone. |
| C26 | Independent component clone parameters | [component_clone:254–278](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/component_clone_tests.rs#L254-L278): Distinct parameter names; edits affect source/clone independently. | Component.copy intentionally linked; not an independent history clone. | [TEST-OCCURRENCE-INSTANCE-NATIVE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/tests/integration/forge/test_component_instances_native.py#L11) (1 CAD, 0 source) | Explicit gap | Distinguish clone from linked occurrence; only require if scope accepted; no change to copy meaning. |
| C27 | Linked occurrence placement and shared definition | [occurrence:553–563](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/occurrence_tests.rs#L553-L563): Authoring in second placement shares definition. | Component.copy / Occurrence.copy linked; CBPF authored model semantics not app live editing. | [TEST-OCCURRENCE-INSTANCE-NATIVE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/tests/integration/forge/test_component_instances_native.py#L11) (1 CAD, 0 source); [TEST-OCCURRENCE-INSTANCE-EDITABLE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/tests/integration/forge/test_component_instances_native.py#L70) (1 CAD, 0 source) | Verified subset | Existing linked geometry/pose witnesses; app in-place editing is separate scope. |
| C28 | Sheet shallow pocket through forming | [sheet:292–315](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sheet_tests.rs#L292-L315): Pocket material remains through unfold/refold; crossing bend fails atomically. | Supported direct finite cuts, forming operations; exact pocket + bend crossing parity unreviewed. | [TEST-SC-SHEET-PHYSICAL-CUT-EDIT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/tests/integration/backend/solidcraft/test_adapter_sheet_continuation.py#L994) (2 CAD, 0 source); [TEST-SC-SHEET-FOLD-EDIT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/tests/integration/backend/solidcraft/test_adapter_sheet_continuation.py#L284) (2 CAD, 0 source) | Partial / review | Map actual formed and flat geometry, pocket-vs-bend refusal and saved edits. |
| C29 | Associative face edge projection | [sketch_project:429–461](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch_project_tests.rs#L429-L461): Projected edges and constrained circle follow support width; exact area and degrees of freedom. | Sketch face attachments exist; general projected references/constraints not exposed by inspected API. | [TEST-SHELL-NATIVE-FACE-ATTACHMENT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/tests/integration/forge/test_shell_face_references_native.py#L99) (2 CAD, 0 source); [TEST-FRAME-REUSABLE-PUBLIC](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/tests/integration/forge/test_reusable_construction_plane_native.py#L10) (1 CAD, 0 source) | Partial / explicit restriction | Separate face support from projected geometry; determine necessary authoring scope. |
| C30 | Unit errors, cyclic dependencies and mixed unit rebuild | [parameters:121–148](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/parameters_tests.rs#L121-L148): Refuse unit mismatch, cycles, duplicate names and unknown units. | Parameter/num/cadmath and edit contracts; source/engine evidence. | [TEST-PARAM-SET-CYCLE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/tests/unit/ir/test_parameter_edit_cycle.py#L13) (0 CAD, 1 source); [TEST-PARAM-SET-SC-MIXED-UNITS](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/tests/integration/backend/solidcraft/test_adapter_parameter_edits.py#L72) (1 CAD, 0 source); [TEST-PARAM-SET-SC-NATIVE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/tests/integration/backend/solidcraft/test_adapter_parameter_edits.py#L15) (3 CAD, 0 source) | Verified subset | Retain unit/dependency guarantees; map rest of parameter API separately. |

## 2. Confirmed composition failures are intentional boundaries, not unexplained engine defects

The existing [solid-pattern specification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/docs/dhf/specifications/features/solid-patterns.yml) explicitly excludes prior pattern results, shell, sheet forming, intersection and transforms as seeds. The [neutral lineage owner](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/ir/operations/history.py#L79-L125) already distinguishes receiver identity, continuity and operation relation, but `is_pattern_source` only admits cut/join and EdgeModifierIR. Prior Pattern and Mirror are not eligible. The [frontend](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/frontend/bodies/shape.py) uses a separate whole-body `mirror(plane)` and `_pattern_source` selecting applied operations. [PatternCommand](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/commands/pattern.py) accepts ordered observed features; [MirrorCommand](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/src/cbpf/backend/solidcraft/commands/mirror.py) serializes only bodies and combine=false. [Negative regression tests](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e13ef0d45088fe1edb238e3d8f03b99a656af1f3/tests/unit/backend/test_unqualified_pattern_sources.py) explicitly refuse earlier modifier, arbitrary join and multi-command groups. These are concrete design and implementation gaps to review, not test failures to remove.

The upstream nested-pattern cases distinguish the logical **source feature** from the **features generated by the repeat**. Repeating a pattern alone repeats only its generated copies. Selecting the original plus the pattern repeats the complete set. SketchPattern already documents an intentional different handle convention (pattern includes original, mirror returns copies only), so reusing a common resolver does not imply changing public sketch semantics. A new public contract needs explicit decisions about the source's membership and the effect of count edits.

## 3. OO audit: what should be common, what must remain distinct

| Responsibility | Existing owner and finding | Requirement |
| --- | --- | --- |
| Object identity and ownership | Shape/Operand, immutable authored ShapeIR and Lineage; exact receiver spine with boundary | Preserve same receiver validation and distinction between equal geometry and equal identity. Resolve exact operations independent of whether they are eligible for a particular action. |
| Logical operation vs command span | One logical operation may lower to several SolidCraft commands; grouped pattern currently rejects that combination | Define ordered realized feature span per selected logical operation, including nested pattern/mirror results. Resolve duplicates and dependencies without creating an alternate feature registry. |
| Repetition | Body pattern, applied feature pattern, sketch pattern, component repetition are separate semantic modes | Shared concepts: source membership, frame, count/distance, stable copies, invalid inputs. Use correct backend command/source mode; do not collapse bodies, features and occurrence definitions. |
| Result cardinality | Shape facade returned for body patterns and independent lettering, but translator rejects downstream multi-body use; text API explicitly terminal | Establish whether a result is one body, a group of bodies, an applied operation, or an occurrence set. Define downstream capability by result semantics before selecting a public type/protocol. Do not silently use one body from many. |
| Transform vs copy | Shape.move replaces, Shape.copy retains, Shape.mirror replaces. Component.copy is linked; engine also supports independent clone | Preserve established public meanings; separate independent clone, linked occurrence, copied feature and copied geometry. No generic copy that silently switches ownership. |
| Selection/provenance | Edges.from_operation bounded to named hole top rim; feature patterns retain original only for selection | Generated edges, faces and repeated copies need exact owner, feature, member and topology references across saved edits. Reuse existing named-reference mechanisms. |
| Parameter replay | Source model expressions, backend feature histories and observed results already linked | A valid composition must preserve dependency expressions and membership across edit/reopen; no geometry snapshot as replacement for authored intent. |
| Atomic refusal | Operand application validates chain and registration; unsupported patterns already refuse before CAD execution | Invalid source, foreign owner, duplicate feature, ambiguous reference or invalid resulting topology must not mutate authored roots or unrelated bodies. Preserve existing negative tests until revised contract has new independent evidence. |

The most urgent design issue is inconsistent **composition capability**, not absence of object-oriented syntax. More subclasses alone cannot prove capability. Do not change inheritance, public return types, or IR serialization before a concrete design review of each gap.

## 4. Proposed implementation work packages

No numbered milestone change is authorized by this document.

| Package | Scope / prerequisite | Acceptance |
| --- | --- | --- |
| P1 — applied operation composition | C04–C09, coordinate #946/#939/#752. Reuse existing lineage and exact observed feature spans; review public mirror selection and original/copies rule. | Grouped slot cut + chamfer, pattern then two mirrors, nested combinations, prior modifiers and supported join/cut dependencies. One receiver, exact source names and order, no duplicate original, saved parameter/reopen checks and negative tests. |
| P2 — common result and ownership contract | C11, C18, C25–C27 and S140 terminal results. Separate result cardinality/owner semantics from one-body facade; decide supported downstream operations. | No implicit first-body selection; explicit membership, independent vs linked copies, correct placed frames; exact effects and failure atomicity. P1 must not depend on a speculative generalized type hierarchy. |
| P3 — repeat geometry and extent options | C10, C12–C17; reuse sketch/feature distance semantics and reference dependencies. | Exact nominal/edited positions, count changes, symbolic extent/axis/path, stable identities, original membership. |
| P4 — feature and reference coverage | C19–C24, C28–C29; compare remaining solid/sketch/sheet commands. | Independent closed-solid geometry, connected edge topology, named references, formed/flat evidence; existing model contracts unchanged. |
| P5 — remaining domains | Scope review of surface, frame, weld, assembly motion, drawings, material/inspection; classify each engine behavior. | Explicit implementation or scope disposition and exact evidence for every approved modeling scenario. Interactive app facilities do not automatically belong in CBPF. |

Review first with maintainer. Record change-first design and acceptance for each approved work package. The actual consumer remains independent integration verification, not the sole evidence or a reason to implement only a one-off combination.

## 5. P1 implementation delta — S141–S145, 2026-12-12

Keep the S140 rows above as the original pinned comparison. The
following delta is based on accepted S144 source
`c42ce8f2511f1aede7ba1f2fbddbf3a4b3e641ab`, its permanent
qualification [48974374287](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48974374287),
and actual test assertions. S141–S144 permanent primary and archive
jobs have been checked. The detailed 20-example reconciliation is in
[p1-applied-feature-composition-s140.md](p1-applied-feature-composition-s140.md).

| Scenario | Current bounded support | Remaining gap or limit |
| --- | --- | --- |
| C04 | Earlier pattern as exact applied source. Source cases cover all four repeat modes, and measured nested bore cases cover all four modes. | Not a promise for every upstream feature family. |
| C05 | Explicit original plus generated features; measured seed+pattern mirror and complete eight-bore group. | Selection is explicit; no implicit inclusion of the seed. |
| C06 | S144 supports a cylinder join followed by cut and rim modifier, grouped rectangular repeat or feature mirror. | The exact upstream dependent extrusion join/cut family is not automatically equivalent. |
| C07 | Mirror of mirror and pattern of mirror on the same ordinary solid; exact measured stations. | The upstream moved/turned component owner case has not been demonstrated by those tests. Separate owner-local witness required. |
| C08 | Bounded additive cylinder join/cut/modifier group, measured rectangular and mirror cases. | Circular additive group from the upstream example remains outside this verified subset. Do not equate circular composed-cut support with circular additive support. |
| C09 | A logical two-cutter span with modifier expands to three exact ordered feature identities. Five measured modes: linear, rectangular, circular, path and mirror. | Evidence for the supported cutter families, not arbitrary multi-command logical operations. |

S145 adds the existing operation-edge selector for a named direct
face-attached sketch cut. Full Ready
[48980898008](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48980898008)
passed on candidate `3670a40eaf77e3e804d9cf3d1e04703c698f305f`.
All four measured cases (one/eight slots × chamfer/fillet) and
source/controlled topology cases passed. PR #954 merged at
`dc60c1e377a6232a618447763d9b7c47a75e6cda`; the accepted source
tree matches the tested merge tree
`0fd67a56f1a45899d5766419337b1f4c3dc29370`. Permanent primary 48981548192, Extended 48982139634 and immutable
snapshot 3c593b78 all passed; the snapshot tree is identical.
Other generated cut families and implicit repeated-copy selection are
not added by S145.

This resolves the initial shared-selection, recursive repetition and
logical-span gaps for the explicitly qualified families. It does not
resolve P2 result cardinality/ownership or P3 extent options. The
consumer-specific combination of a diagonal symbolic slot pattern,
earlier revolved bore pattern, a stock corner modifier and component
ownership passed S146 Ready qualification [48983854264](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48983854264),
merged as `a83d22e711fe6c396de14fe66989fc1622db099e`.
Permanent primary [48984438736](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48984438736)
passed, published `fa0ea88a`, and archived exact source tree at
`snapshot/step0146` (`dddcf95a`). No modeling code change was required.
The compact witness includes a rotated linked occurrence and saved edits;
it does not establish feature authoring into an already transformed owner,
all additive families or actual catalog acceptance. The actual shared
1 mm lead-in adoption remains deferred by the catalog owner; see
[s145-consumer-verification-draft.md](s145-consumer-verification-draft.md).

## 6. P2 preparation

The next design review, [result cardinality and ownership](p2-result-cardinality-ownership-s145.md), maps current result kinds against downstream operations, identifies the scalar target/tool assumption in the existing command planner, and records twenty initial scenarios and seven proposed neutral contract obligations. It distinguishes whole-set operations from exact member selection, linked occurrence from independent body copy and independent history clone, and explicitly selected multi-target cuts from implicit scene-wide operations. No P2 implementation or milestone is authorized by the research note.

## 7. P3 preparation

The [pattern distance and extrusion extent review](p3-repeat-distance-extent-s145.md) compares current scalar/interval semantics with pinned upstream count+extent, spacing+extent, cyclic gap list, mixed per-axis modes, associated guide and independent-sided extrusion witnesses. It records twenty independent expected-result scenarios. Existing original-inclusive order, suppression, units and symmetric total-distance conventions remain unchanged; no new API or milestone is authorized by the design review.

## 8. P4 connected solid fillet review

The [connected fillet coverage review](p4-connected-fillet-s145.md) distinguishes already measured direct edge groups, saved radius changes, named slot rims and repeated modifiers from the upstream three-round spherical corner and connected tangent-chain obligations. Existing tests select all twelve box edges and assert a closed body, but the explicit three-cylinder/one-sphere corner contract has not been mapped to an accepted CBPF test. A compact no-new-API witness is proposed with independent analytic volumes at radii 1, 2 and 3 mm. This is not a new implementation step or a report of a failing solid fillet.

## 9. P4 sheet pockets and projection review

The [sheet pocket and sketch projection review](p4-sheet-projection-s145.md) distinguishes already qualified physical sheet pockets, formed cuts, exact face attachments and shared construction planes from unverified rectangular pocket/flange and bend-crossing cases and the explicit projected-curve constraint authoring gap. It proposes independent volume, profile and association checks; no new API is authorized.

## 10. Approved revised package order and sketch design

The maintainer approved S147–S153 before the result/ownership package.
The [DEV plan](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/dev/docs/notes/plan.md)
and Change 0413 were integrated in #959. The initial P1 remains accepted
for its stated scope; the new P2 is Sketch Dimensions and Geometric
Constraints. The original P2 (cardinality/ownership), P3 (distance/extent),
P4 (feature/reference) and P5 (other domains) become P3–P6 for future
execution. Historical document names and prior source comparisons stay
unchanged. Actual catalog migration is outside this library plan.

The [generic sketch audit on #947](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/947#issuecomment-7653220309)
records twenty initial relationship cases following #957. S147 #960
implements the bounded internal owner-local reference contract before
introducing dimensions: 30 new IR unit cases and existing cheap gates
passed in focused 48986837871; full Ready remains a separate gate.
The [S148 driving-dimension design](p2-sketch-driving-dimensions-s147.md)
compares production segment/length/constraint usage and the pinned
SolidCraft dimension schema, specifies explicit numeric seed versus
driving intent, static length/angle unit roles, exact observed curve
binding and solve validation, and adds twenty proposed test-first cases.
The public spelling and final relation contract still need review.
No dependent implementation before S147 permanent/archive.

The [S149–S150 geometric relation and arc design](p2-sketch-relationships-and-arcs-s147.md)
adds twenty proposed relationship scenarios, typed operand rules, upstream
command witnesses, and a 13-degree-of-freedom closed crown example with
independent nominal and edited analytic volume expectations. These are
design evidence, not executed CBPF solver tests. S147 full Ready
48986966494 passed (1605 unit, 479 source integration, 539 tooling,
651 CAD); #960 merged at `4fbaef3e`. Permanent qualification remains
separate.

The [S151–S153 composition and association preparation](p2-sketch-composition-association-s147.md)
identifies detached profile extraction and seed-driven datum extents as
specific relation-loss risks in current source paths. It proposes owner
identity, transform/repetition ordering, associative references and six
integrated acceptance families without changing existing contracts.

S147 permanent primary 48987547239, Extended 48988217324 and immutable
`snapshot/step0147` at `5f94f6a5` passed. The snapshot tree equals the
accepted and tested source tree. Closeout #961 is integrated. The formal
[S148 Change 0414 design review](https://github.com/brainboxemb/lib.py.cad.cbpf/pull/962)
is proposed; public/internal scope and syntax review precede implementation.


## 11. Architecture reconciliation at accepted S161 (2026-12-13)

Maintainer direction at 19:34 UTC: return to the approved architecture
program rather than continuing consumer-driven cylinder variants. Park
S162 (#1024) without changing the accepted S161 or its archive.
Current package numbering is P1 applied composition, P2 sketch
dimensions/constraints, P3 cardinality/ownership, P4 distance/extent,
P5 feature/reference coverage and P6 remaining domains. Historical
filenames retain their original numbers.

Accepted source [106652d1](https://github.com/brainboxemb/lib.py.cad.cbpf/tree/106652d11883b132d99e9063027d40291dba501d),
permanent [49151924837](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49151924837),
archive 4c3f37f4075fdd241a2285955d31d63e252ea568, exact tree
f71ad0d907d4721b4507b45a3df5dd8ad37e86d6. SolidCraft remains 0.61.0 at
the original upstream revision. The published [S161 verification report](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/dc517cdc7edb6e5b86020bd50ba5235c0d1f7fd3/step0161/tests/verification.json)
identifies 546 logical tests. Primary explicitly omits TEST-SOLPAT-WORKTOP;
independent Extended 49152696139 succeeded. The primary and archive
jobs were checked directly. No new CAD run or public contract is claimed.

| Earlier row / program | Accepted S161 evidence (passing cases in report) | Current disposition / remaining gap |
| --- | --- | --- |
| C03–C06, C09 / P1 | TEST-SOLPAT-RECURSIVE-GEOMETRY 10; -EMPTY 4; -SPAN-GEOMETRY 5; TEST-FMIRROR-GEOMETRY 2; associated plan/response tests | Verified bounded applied histories and ordered spans. Do not equate feature membership with body membership. |
| C07–C08 / P1 | TEST-SOLPAT-ADDITIVE-GROUP-GEOMETRY 2; existing mirror geometry 2 | Partial; exact rotated-owner recursive/other additive combinations need mapping. |
| K01 / P2 | TEST-SKDIM-CIRCLE-EDIT 4, -LINE-EDIT 2, -ARC-EDIT 2; TEST-SKREL-LINES, -ROUND, -POINT-ALIGNMENT, -EQUAL-LINES, -ARC-CENTER, -RECTANGLE, -COINCIDENT-CENTERS, -GEOMETRIC-ONLY | Verified bounded neutral driving and relation behavior; public general authoring #957 remains a distinct gap. |
| K02 / P2 | TEST-SKPATH-OPEN-EDIT 2, -MAJOR-ROLL 1; TEST-SKPROJ-EDIT 2, -CONSTRUCTION 1, -MULTIPLE-LINKS 1 | Verified bounded arc and earlier independent-root construction projection. Generated, transformed and foreign references remain open. |
| C10 / P3–P4 | TEST-SOLPAT-TERMINAL-BODY 1 and TEST-SOLPAT-RESULT-EFFECT 2 | Terminal body patterns remain terminal even at count one; distance modes still P4. |
| C11 / P3 | TEST-OCCURRENCE-INSTANCE-NATIVE 1, -EDITABLE 1, -REUSE 1 source | Linked copy/pose verified; occurrence pattern and membership edits not implemented. |
| C18 / P3 | S154 result roles; existing detached single-receiver cut | Variable result recognition, not general multi-target binding or split/consumed-root authoring. |
| C25–C26 / P3 | Existing same-owner copy and linked occurrence contracts | Cross-owner body copy and independent component clone remain separate gaps. |
| E05 / P3 | TEST-EXTRUDE-TEXT 6, -EXAMPLE 1, -OWNERS 1 | Independent text body set supported as terminal; move, membership references and material consumption remain excluded. |
| Draft / P5 and P1 | TEST-DRAFT-GEOMETRY 2, -STANDARD-PLANES 3, -PROFILE-GEOMETRY 1, -PROFILE-MIXED 2, -KEY-FOUR-FACES 1; -JOIN-REPEAT 2, -CUT-ROW-MIRROR 2, -REPEAT-PUBLIC 2 | S155–S157 accepted bounded public draft and dependent histories. Explicitly record the priority interruption; not general P3 progress. |
| #483 / P3 | TEST-SHAPE-PATTERN-TOOL-GEOMETRY 8, -PUBLIC 3; -PLAN 4, -SHARED 7, -OWNERS 1, -LIMITS 12 | S158 single exclusive literal cylinder ordinary tool lowered to material feature repeat. Not a body-set consumer. |
| #483 / P3 | TEST-SHAPE-ATTACHED-PATTERN-GEOMETRY 4, -PUBLIC 1; -PLAN 4, -LIMITS 17 | S159 exact current-face rectangle/annulus join. Not detached arbitrary extrusion or general participant set. |
| #475 / P1 | TEST-SHAPE-SYMBOLIC-CYLINDER-GEOMETRY 2, -PUBLIC 1, -BUSPRINT 1; -PLAN 4, -SHARED 6, -COPY 1, -LIMITS 6, -NO-DEMAND 1 | S160 explicit moved-cylinder applied join. Reusable placement and ownership analysis, not a new cardinality primitive. |
| #483 / P3 | TEST-SHAPE-SYMBOLIC-PATTERN-GRID 4, -OVERLAP 4, -PUBLIC 3, -BUSPRINT 1; -PLAN 8, -OWNERS 8, -REFERENCES 1, -LIMITS 8 | S161 exclusive symbolic cylinder ordinary join/cut, default XY. Same observed receiver, not an independently materialized set. |
| S162 / P3 | #1024 draft; #1022 research 49152545786 | Parked; eight direct command cases are feasibility only, not public support. No change to prior scope. |

The most important correction is that S158–S161 close a bounded
equivalence between ordinary authored intent and an applied feature
sequence. They do not change the execution ledger's scalar operand
contract or establish a reusable body-set result. The revised
[cardinality and ownership review](p2-result-cardinality-ownership-s145.md#15-s161-architecture-reconciliation-and-next-decision)
reuses the existing result roles and identifies the next architectural
decision. The original C/R rows and command inventory are historical,
not rewritten to claim full parity.


### P3 general complete-set evidence after S161

The accepted matrix above is unchanged. Draft #1027 now has a first
complete-set operand caller in the existing execution architecture.
Source 49158425327 passed 1878 unit (+28), 479 integration and seven
architecture tests; focused 49157984771 passed the three complete-set
and four existing pattern controls. The latter precedes the additional
ownership audit and independent-set geometry witness. The direct
research #1026 confirms producer-feature replay, but separately fails
persistent member names (49155824826) and editable set Move
(49158221497; fixed membership passed). Keep those failures as gaps.
No accepted result, public contract or archive is changed.
See the [P3 evidence and design review](p2-result-cardinality-ownership-s145.md#16-p3ap3b-implementation-evidence-and-replay-boundaries-2026-12-13).


### Final focused candidate evidence (2026-12-13)

PR #1027, commit `564e7007a6ed16dd4f9c2a324d86cfec2cbf7a47`: run 49158645668 passed 8/8 focused SolidCraft cases in 33.6 s. The additional case verifies two independent complete-set producers with equal-sized members, distinct observed producer feature identities, separate count edits and save/reopen. Source run 49158425327 passed 1878 unit tests (+28), 479 integration tests and 7 architecture tests. The candidate remains draft; these are focused checks, not full acceptance. The stable-member-name and dynamic Move failures in #1026 remain open architecture boundaries.


## 12. P3 architecture checkpoint (2026-12-14)

The historical S161 matrix is retained above. The current integrated
DEV revision remains `ec81f71fc94a7998fdce9af3d3a139b9982b929e`;
#1028 (current result lifetime) and #1027 (complete material-set
operand and editable circular repetition) are merged. S161 remains
the accepted numbered step and S162 stays parked. The first fixed
participant cut prototype and all new occurrence/copy probes are
research drafts, not accepted public support.

| General behavior | Current status and exact evidence | Remaining obligation |
| --- | --- | --- |
| Current material result lifetime | Integrated #1028, then #1027; owner-local ledger, exact observed operand resolution | Preserve one ledger; no stale-handle or first-member fallback. |
| Complete material-set repetition | Integrated #1027; Ready 49252473195, permanent 49253899688, Extended 49254240575 | Additional complete-set operations require their own saved-edit evidence; no blanket transform support. |
| Individual logical body-pattern member | Blocked #1030; two-axis count edit selects the wrong member | Persistent logical selector or explicit unsupported outcome, not generated-name repair. |
| Joint material operation on stable scalar roots | #1031: full draft 49278305999 at 84f9cf77 (3,857 tests); later focused 49280464146 at 381030b5 (2,071 unit, 483 source integration, 7 architecture, 21 measured), including private authoring-to-Forge root and linked replay and unified owner checks | Public export and contract review pending. Latest full draft 49280730245 requested at e217a0da. Terminal result only; full Ready and accepted evidence remain separate. |
| Dynamic material participation after upstream topology change | Blocked #1032: four retained failures for targets/participants with upstream consumption or split | Persistent complete producer-result selection; no implicit all-body cut or replay workaround. |
| Managed occurrence pattern of eligible first placements | Direct-command evidence 49235465408 (two positive cases) and 49266789647 (nested definition control) | Separate occurrence result contract, not material pattern; arbitrary selected path not covered. |
| Complete occurrence-result composition | Direct-command 49265487570, two definitions, rectangular then circular repeat, count/pitch and saved edits | No public pattern producer or consumer yet. |
| Arbitrary exact occurrence as managed pattern seed | Blocked #1033; later and nested exact paths return free linked placements | Require saved editable feature; do not silently substitute definition or first occurrence. |
| Linked copy across owner frames | Direct-command 49276072733: local and world frames, explicit destination path, shared destination definition | Complete-model exact source/destination reference and copy-time pose review. |
| Independent definition/history clone | Direct-command 49276072733: independent generated parameters and internally linked child graph; explicit global parameters remain shared | Review clone dependency policy; no public contract. |
| Clone of transferred external-history body | Negative control 49276072733: reports frozen body, source edits do not change clone geometry | Cannot claim copied editable history from an initially equal shape. |
| Cross-owner material copy | Direct-command 49271545149 and 49276072733: captured source frame, live material dependency, distinct new body/feature and destination owner | Exact placed-body reference, backend result mapping; no production implementation. |
| Multiple placed bodies in different frames | Direct-command 49276072733: one command, two material results, two distinct feature IDs, per-body feature membership through edits | One authored operation is not necessarily one backend feature; no first-ID assumption. |
| Coincident nested placed-body identity | Direct-command 49276589027: distinct full paths and reverse path/name resolution despite coincident geometry and shared local occurrence ID | Selection-state interface is research evidence; review a read-only adapter query before production use. |

Detailed evidence, bounded public proposal and the reference-resolution
research are in [P3c/P3d fixed participant and ownership review](p3-fixed-participant-contract.md).
This matrix distinguishes integrated behavior, direct engine capability,
candidate IR-to-adapter support and blocked behavior. No public API or
new numbered step is selected by this checkpoint. The next product
decision remains the bounded P3c contract; do not advance to P4 or
promote the parked S162 merely because the research cases pass.


## 13. P3 accepted capability reconciliation at S169 (2026-12-15)

The historical S161/S162 candidate checkpoint above is retained.
The accepted numbered reviews now define the following scope. Current
DEV b789a563 contains the S169 retrospective; the immutable accepted
S169 source is 8556c275. S170 is a separate Ready candidate, not an
accepted capability. Do not equate closure of an increment with general
coverage of its capability family.

| Package | Accepted step / permanent qualification | Supported behavior | Explicit remaining boundary |
| --- | --- | --- | --- |
| P3a/P3b | S162 / [49293564272](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49293564272) | Current result ownership and bounded whole rectangular-set circular repeat | Individual generated member, arbitrary complete-set operation, component-local set repeat |
| P3c | S163 / [49297727975](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49297727975) | Joint cut of independently stable scalar targets, including removal and restoration, linked/nested owners | Dynamic upstream producer membership, terminal result continuation |
| P3d | S164 / [49332358945](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49332358945) | Managed root occurrence row, first supported source, shared definition, signed direction, count one | Later/nested source path, generated occurrence member, occurrence-set composition, joints and cross-owner copy |
| P3e | S165 / [49342210523](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49342210523) | Complete editable material partition, Box and bounded single-profile extrusion, changing cardinality | Oriented side retention not yet accepted, side reference and independent side ownership |
| P3f | S166 / [49350892898](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49350892898), S167 / [49367910431](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49367910431) | Scalar positive factor-one scale and ordered Scale/Move/Rotate, exact affine authored origin | Unqualified downstream geometry, reference and set consumers |
| P3f | S168 / [49375899140](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49375899140), S169 / [49492648311](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49492648311) | Five analytic primitives, symmetric current bounds-center pivot and exact original Box corner pivot | Frustum-associated center, arbitrary source histories, complete-set scale, downstream geometry |

The current candidate #1077 (S170) preserves the terminal partition
role and introduces the bounded Keep modes. Focused
[49501648047](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49501648047)
at db21f31a passed 2217 unit, 498 source integration, seven architecture
and 12 selected SolidCraft cases, plus the independent affected module
checks. Six measured retention replay cases and the public example
passed. Full Ready [49502005142](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49502005142)
is not yet accepted at this checkpoint.

### Architecture gap disposition

- #1030: logical body-pattern member persistence remains blocked on a
  demonstrated engine selector. Preserve the wrong-station geometry
  witness; do not infer identity from generated names.
- #1032: dynamic material participation and general concave side
  retention remain blocked on a complete producer-result binding.
  S163 fixed participant replay does not solve dynamic producer
  membership; S170 convex retention does not solve a side whose
  membership changes.
- #1033: root first-occurrence repeat is accepted; later linked or
  nested path must produce a managed feature, not a free placement.
- #1044: separate retained-side scalar continuation from positive/
  negative references to the same partition producer. The latter
  requires disjoint result ownership and cannot alias a whole-result
  ledger index. See the [side-reference review](p2-result-cardinality-ownership-s145.md#29-post-s169-preparation-oriented-members-versus-retained-results-2026-12-15).
- #1048: direct scaled cut feasibility is measured; do not lift all
  Scale guards or claim arbitrary Boolean and other feature support.
- #1034: CNC relief belongs to P5 feature/reference coverage. Do not
  turn it into a P3 consumer exception or claim it is accepted.

P4 distance/extent and P5 feature/reference coverage remain ordered
after the active P3 work. Revisit blocked engine families when a
verified selector or concrete capability arrives. No new step,
public spelling or product change is authorized by this reconciliation.
