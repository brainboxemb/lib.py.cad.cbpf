# Change 0090 — tangent chains and generated edge provenance

Maintainer approved priority 2026-12-03: finish S66, then #272 and #273 before Text2D and Shell. S67 and S68 respectively. Production baseline v0.30.1 538faa7e999b5b40c111d1a7c105bbceb15c7ce5. Native 0.54.1 describes tangent_chain default true for both solid.fillet and solid.chamfer. Production omits it; DEV deliberately sends false.

## S67: tangent propagation

Expose keyword-only tangent_chain: bool = False on both fillet and chamfer. Explicit true requests native propagation; preserve existing exact-selection default to avoid silently changing qualified models. No frontend graph traversal or synthetic blend. Retain the option in neutral IR, omit false from serialized IR for existing golden fixtures, send the actual boolean to native commands. Reject non-bool options; Mitcad true unsupported until demonstrated. This spelling/default is the implementation proposal consistent with approved explicit-control direction.

Test one seed on a profile with smooth tangent transitions and sharp stops: both true and false, actual geometry/volume and topology, saved edits, grouped selections, fixed picks and unchanged default. CornerBracket inner horizontal edge should propagate around the concave R4 blend when requested; demonstrate this independently. Do not equate exact seed selection with all propagated edges or assume every native blend succeeds.

## S68: generated topology

The full CornerBracket consumer #350 is the acceptance authority, not the simplified S65 test. The original 11-point production outline includes bevels and tip reliefs; two broad-face chamfer sizes, four local wedge cuts and four recessed bolt seats remain separate geometry requirements. A six-segment source plus native features is a proposed authoring improvement, not proof of equal geometry.

Investigate actual native feature responses, timeline identities and observed face/edge provenance before choosing public selector implementation. Candidate syntax: named modifier feature plus Edges.from_feature("outer_corner"), with additional semantic filtering by neighboring source face or contour role. Define exactly which edges are included (new rails versus cap boundaries) and whether a selection refers to a particular feature occurrence or name in owner scope. Do not silently remap at_start/at_end/between after their authored vertex disappears. Avoid numeric native IDs, guessed generated names, global max-area fallback and nearest-coordinate guesses. Reject ambiguous or vanished descendants. Preserve one-feature grouped selection. Prove actual generated rails, shortened source edges, split/coplanar faces, inner vs outer boundary, repeated operations and saved edits. Begin with raw native probe; final public contract requires evidence and review. Full production geometry comparison and unresolved consumer discrepancies must be reported separately.

## Design impact

REQ-002/012/014: semantic intent is neutral; backend observes live native topology and owns identity resolution. REQ-013/015: native history and saved edits; capability boundaries explicit. REQ-005/021: public documentation and executable examples. REQ-004/022/024: frozen snapshots, full gates and ordered dev integration. No production or consumer repository edits. #184 asymmetric flip remains distinct. Text2D/Shell design reviews unchanged.
