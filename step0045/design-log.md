# S45 — Primitive parametric placement parity

Approved 2026-12-02 (#205, #207, change 0068). Preserve the public signatures and constructor anchors; correct backend lowering and diagnostics. Production comparison pin 538faa7e999b5b40c111d1a7c105bbceb15c7ce5: simple-box native verification checks editable dimensions and length edit with bottom datum; corner-anchor and parametric-anchor additionally prove associative attachment. DEV consumer regression reproduces the first contract. Relative attachments are not automatically solved by primitive center coordinates.

## Internal design / audit

- Keep neutral scalar arithmetic for primitive AABB half-extents (box per axis; sphere radius; oriented cylinder h/2*abs(axis_i) + d/2*hypot(other axes)). Zero coefficients must produce a literal zero, not a dependency that changes units. Preserve constructor anchor and ordered transform semantics.
- Keep numeric origin/frame inspection separate from symbolic coordinates. Primitive lowering may use an independent scalar-center path so composite parent offsets and existing numeric provenance do not accidentally accept strings. Render once at SolidCraft command boundary. Preserve numeric command spelling and existing default-center tests where appropriate.
- Absolute alternate anchor: compute authored-to-selected offset using scalar arithmetic, then ordered native move, retaining the constructor datum. Chained at after symbolic move must subtract the actual symbolic origin, not its initial value. Rotation with a symbolic origin uses native axis-angle and expression-valued origin (documented 0.53 solid.move), not a frozen rigid matrix. Preserve numeric matrix path and named topology checks.
- Diagnostics: separate invalid authoring, numeric-only inspection, unsupported backend lowering and actual native response failures. Do not blanket relabel every literal_dimension use. Explicitly audit Reference.frame, attach/on/align, Hole.on(Reference), named edge provenance, component pose, and 2D topology containment. Do not silently freeze or pretend all reference combinations qualified.
- Native command contracts in tool.cad.reference 0.53 accept expressions in solid.box corner/center, solid.cylinder base, solid.sphere center, solid.move translate/origin. Native tests, not schema alone, decide support.

## Acceptance-first preparation

YAML contract changes and exact consumer example, native three-dimension save/reopen edit, matrix and transform regressions precede implementation. Candidate based on unaccepted S44; do not merge or claim qualification until S44 accepted, rebased and all required tests pass. No production changes. Carry forward #179, #184 and other outstanding prior limitations.

First isolated implementation: scalar half-extents and primitive center coordinates remain neutral until native command serialization. Preserve existing numeric frame/Boolean traversal and existing native numeric command spellings. S44 is still undergoing final qualification; no S45 merge or qualification claim. Alternate anchors, chained at, rotation and remaining diagnostics still pending.

Second isolated implementation: symbolic alternate anchor and chained origin arithmetic, native axis-angle with symbolic pivot, orientation-only Reference creation and Hole.on, precise backend errors for numeric-only attachment and planar Boolean lowering. Remaining associative attachment positions are not yet solved; diagnose and qualify separately rather than flatten dimensions. S45 still depends on accepted S44 reconciliation and real native tests.

Audit follow-up: mirrored authored origins now retain symbolic signs for later transforms. Remaining numeric-only attachment and alignment coordinates are explicitly described in their YAML contracts; the native planning boundary translates residual numeric-only failures into structured backend limitations, while invalid dimensions/anchors keep model_definition. Separate follow-up scope includes associative reference frames and named-edge provenance after symbolic transforms. No native qualification yet.
