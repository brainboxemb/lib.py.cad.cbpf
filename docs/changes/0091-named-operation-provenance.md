# Change 0091 — named operations and backend topology provenance

Maintainer approved implementation 2026-12-03, #273, supersedes from_feature proposal in 0090. Preserve existing Feature cut-pattern contract.

## Public contract

    body = body.chamfer(6, edges=Edges.at_start("outer_horizontal"), name="outer_corner")
    edges = Edges.from_operation("outer_corner", faces=(Faces.FRONT, Faces.BACK))

Fillet and chamfer accept keyword-only name: str | None. The label names the operation, never the body. Exact unique label on the receiver's supported ordered material history. Edges.from_operation(name, *, faces=()) selects current edges bounding exact generated faces of that operation; optional cardinal faces restrict the opposite adjacent face (OR across requested faces, each requested face must resolve uniquely and contribute). Without filter select all surviving edges adjacent to generated faces, including rails and caps. Do not equate this with all modified edges or the original removed corner. Combine with existing selectors using +. Unknown/duplicate/cross-body names, missing topology, ambiguous native adjacency and unsupported history fail closed. No new public Feature semantics, Faces/Vertices selectors, or arbitrary operation naming promises. First slice is fillet/chamfer; identity infrastructure reusable.

## Ownership

Neutral IR stores operation name, ordered source and selector intent only. Backend plan binds the exact ancestor command, then its actual native feature id and observed exact generated face names. At selection time intersect evidence with current exact faces and resolve actual edge adjacency; no cached indices or geometry guessing. Native pre/post probes #276 (47098626506 passed) and #278 (47098919561: 337 native passed including full six-segment CornerBracket against byte-pinned production STEP; formatting only failed) establish native F<id> history naming, rails/caps, edge-loop and saved-edit proof. Capture generated faces only for referenced operations, preserving unchanged unnamed paths. Conservative first slice tracks exact surviving generated face identities; splits/renames without evidence, deleted topology, general vertex provenance, arbitrary cut-generated edges and copy/join paths are not claimed. Native feature ID/name remains backend data. Mitcad rejects unqualified named operations.

## Acceptance / design impact

REQ-002/012/014: neutral identity, backend exact topology evidence; no new kernel or frontend geometry. REQ-013/015: native save/edit proof and explicit capability limits. REQ-005/021: public contract and executable example. REQ-004/022/024: new independent snapshot, static guards and full exact-head gate. Verify native fillet/chamfer rails/caps, filtering, grouped selection with original shortened profile edges, invalid/removed names, saved edits; preserve full CornerBracket independent comparison and distinguish raw backend fixture from full public authoring. Production and accepted steps immutable. Text2D and Shell remain later.
