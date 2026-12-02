# S55 reference and associative placement qualification design

Status: technical proposal for review; no new native qualification. Follows accepted S53 and candidate S54 (#233, change 0076); #210. Production Forge v0.30.1 pin 538faa7e999b5b40c111d1a7c105bbceb15c7ce5.

## Evidence at accepted S53 bd6e180045954b04657b0d578aedbc591035961a

Reference.frame in ir/shape.py computes numeric primitive half sizes (Box/Cylinder/Sphere), and rejects other owners. AttachmentIR.__post_init__ calls effective_geometry, rejects repeated attachment and some primitive orientations; AlignmentIR requires eagerly resolved parallel normals. Frontend Shape.on accepts literal floats and IR validates with numeric-only coordinate. These are authoring-time implementation restrictions, not a generic CAD contract. SolidCraft ShapeTranslator._realize_geometry and _apply flatten relative placement into the primitive translator, using primitive_geometry and _primitive_position. The target need not be realized as a native body at that point. Merely moving a helper to backend does not make the resulting placement associative or retain native source history. test_attachment.py and test_surface_placement.py currently expect non-Cartesian, repeated, and composite placement to fail in model construction. Preserve actual invalid ownership, self-reference and illegal datum checks; replace capability assertions with valid intent plus explicit backend failure (or native proof). Production component joints and body attachment are distinct; do not confuse occurrence placement with body operations.

## Actual SolidCraft 0.53.0 schemas

Source: brainboxemb/tool.cad.reference, reference/solidcraft/versions/0.53.0/describe (pinned blob identities below). Schema evidence, not execution evidence.

| Command | Blob | Evidence |
| --- | --- | --- |
| solid.align | ef02386cccaca4cc9ce20d9477c502d0e9f18272 | Native timeline feature; from/to point, face, plane or frame. from_frame/to_frame can refer to named joint origin or sketch point/curve, re-resolved when design changes; same own component, placed once; target cannot be on a moving body. Faces/planes/frames also rotate to meet; flip changes normal sense. Point to plane moves along normal. |
| solid.move | 3a5e42727c2657f8fcc99ef879d0dde0a4ff1865 | Symbolic translate and rotation pivot/angle; rigid matrix numeric alternative. about can keep an observed edge/round face reference; it is not a general relative attachment operation. |
| model.faces | a8a3bc910d266195299539a68cec3b344e31f67d | Face name, index, exact, centroid, actual pick point, outward plane normal and supported surface data. Centroid is not guaranteed on trimmed face. |

SolidCraft align is a concrete native candidate for preserving history, not proof it implements Forge align's no-rotation/normal-only contract or all Forge datum semantics. A raw face pick may not denote the authored datum center, and two coincident normals may have different tangents. Do not silently substitute max-area, nearest point, centroid or a face's arbitrary UV orientation. Native frame binding and offset edit behavior require direct evidence.

## Slice A — move restrictions to the execution boundary

Keep exact owner snapshots, symbolic offsets, structural validation and public operation meaning. Separate neutral authored datum/frame math from backend feasibility. Split Reference, AttachmentIR and AlignmentIR ownership out of the oversized shape module without duplicating implementation; remove premature primitive-only/repeated/unsupported-native checks from construction. For known literal nonparallel authored datums, preserve documented invalid alignment; unresolved normals must be checked at backend. Retain the already-qualified literal primitive lowering as a compatibility path pending the native alternative; label its limits explicitly and do not claim native associativity. A backend capability rejection must identify missing operation/selector support, not pretend model syntax is invalid. No automatic rewriting of a consumer model.

## Slice B — native feature feasibility and identity

Build two bodies in one owner; observe actual face identities; compare a native align frame operation with independent expected child position and orientation. Preserve child body identity and native history; the target remains live. Save, reopen, change target height, verify relative position updates without Forge replay. Then vary a tangential offset and child height, verify the same intended reference points and both bodies. Probe native frame/point selection and native history with a vertical-fillet target and a rotated target. If native tangent/offset constraints are not representable, record unsupported capability and keep the already-qualified literal path, not a guessed transform. Establish whether the same mechanism can support a normal-only alignment without changing the child's tangential coordinates. Verify same-owner component scope and reject unavailable/ambiguous actual topology. Never claim native association from a one-time numeric matrix.

## Slice C — symbolic authored datum path

For primitive datum coordinates, use exact neutral symbolic arithmetic only where the authored contract determines them (e.g. Box bottom-anchor top is the authored height, not a topology query). Verify an existing symbolic primitive placement can be lowered without discarding parameters, then compare against native-frame binding. For a composite face-dependent reference the kernel owns the actual surface. If a standalone placement references a target not included in the output roots, explicitly design ownership/temporary-body policy rather than making an unrelated target visible or silently dropping its dependency.

## Required qualification matrix

| Case | Required evidence |
| --- | --- |
| Existing literal Box/Cylinder/Sphere attach/on/align | All old geometry, orientation, IR and native tests preserved |
| Parameterized target height and offset | Parameter table, no synthetic editable values, native save/reopen edits |
| Modified receiver and rotated child | Real queried topology, native history, geometry and exact identities |
| Repeated placement / composite child | Authored intent accepted; qualified native proof or explicit backend unsupported |
| Ambiguous/missing support | Fail closed at backend; no guessed face |
| Wrong owner, self-reference, malformed offset | Reject at model definition |
| Same-owner versus cross-owner and multiple occurrence placements | No accidental motion of other body/occurrence |
| Through-all Hole and attached Sketch | Prior Plate and sketch regressions unchanged |

Do not expand the public selector syntax, redefine TOP as a point-local extremum, or alter component semantics without review. Actual second adapter capability, generalized body pattern/feature ancestry and full composition qualification remain distinct work. This document does not claim a native align run or completed implementation.
