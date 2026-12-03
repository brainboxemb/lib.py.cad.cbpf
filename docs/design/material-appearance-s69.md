# S69 — material and appearance design review

Status: proposed detail under approved change 0092 / #281. Production pin 538faa7e999b5b40c111d1a7c105bbceb15c7ce5, frontend/shape.py and frontend/presentation.py. Accepted S68 d8894e2f514d1818a657456257b3c977abbef115. Native runtime 0.54.1. Probe #283 (8c6a0c2bc590a556a803007160e485d16dbe4558) is awaiting evidence.

## Public contract

    body = body.with_material("PETG prototype", density_g_cm3=1.27, color="#30343B")
    body = body.with_appearance("#B80D0A")

Preserve production final-body contract: these calls return immutable Shape intent, not a component, feature, named geometry operation or new body. Fixed density in g/cm3 (finite, non-bool, >0 and <=1000), nonempty trimmed material name up to 128 characters, optional opaque hex RGB default look; appearance requires hex RGB. Canonical uppercase colors. Repeated same-category calls replace that category on the same final shape; explicit body appearance wins over material default color regardless of call order, without changing density/mass. No automatic native numeric density parameter, color configuration, library appearance recipes, physical cards or per-face/occurrence appearance API.

## Ownership and lowering proposal

Use small immutable neutral material/presentation values on ShapeIR rather than adding geometry to the operation tree. Preserve existing geometry, positions, names, Feature/operation identity, dependencies and JSON for unannotated shapes. Frontend registers replacement as existing Shape ownership semantics. Geometry result assignment is deliberately after the final body exists; no synthetic geometry or extra timeline feature. Model root or copy-source single-body ownership only; reject ambiguous multi-body or unsupported intermediate geometry assignment explicitly rather than silently dropping metadata.

SolidCraft plan associates annotations with its exact realized result, not a guessed authored name. Use native material.list/inspect and material.create for document-owned definition, material.assign for one observed body, appearance.assign for one observed body. Same case-insensitive material name and same density/default look reuse one definition, including distinct component groups and repeated execution in a document; conflicting definitions or built-in-name collision fail closed, never mutate an existing definition behind the user's back. Prefer validate conflicting authored definitions before native mutation. No global process material registry. Send material then appearance to make override precedence deterministic; verify actual native response and current assigned body. Keep typed command evidence and actual response diagnostics; no fake feature/result identity. Preserve unannotated path without extra native calls.

Independent body copy: verify native inheritance first (probe #283), then ensure explicit copy presentation is preserved independently; if native does not carry an attribute, reapply only to the copied result from authored intent. Linked occurrences use the same component definition's body, not repeated appearance writes to each placement. Explicit override on an individual linked occurrence is outside this Shape-level contract. Unsupported Mitcad presentation fails before execution; stub/script evidence is not native qualification. Clarify handling of annotations before transformations and geometry operations; do not broaden production's final-body guarantee silently.

## Native evidence and acceptance

- Native material.create (document-owned, 1–128 name, case-insensitive uniqueness, density >0 and <=1000), material.assign (observed body), material.inspect and appearance.list (resolved appearance). assembly.mass_properties yields per-world-body density, volume_mm3 and mass_kg; independent expected mass = volume_mm3 * density_g_cm3 / 1e6. inspect.center_of_mass is uniform-density volume-based and is not mass proof.
- Probe #283 tests appearance-before-material and material-before-appearance, physical isolation of other body, native save/reopen, edited geometric parameter, independent body copy and linked component occurrences. Do not equate API schema with actual capability.
- Final qualification: known analytical volume and mass; unchanged geometry, command counts and identity; color override preserving material; repeated identical material reuse and conflict rejection; separate components and copies, save/reopen with edit; invalid input and unsupported adapter diagnostic; executable API reference.
- Consumer candidate source pins: MFT Rail Corner Bracket 0747a459f2a2c950368bbbfe07e6ff6238f0153a, MFT Rail Corner Insert 10094cf1f5302749be61f4fd86809d8e8acc108f. Both assign PETG prototype only after all geometry operations. Geometry migration remains separate: legacy Sketch(origin=...) and arc_center_to require equivalent qualified move/ArcTo authoring; preserve exact independent geometry and avoid claiming catalog conversion from material-only tests. HUB75 red appearance and galvanized steel density are additional representative cases.

## Design impact

REQ-001/002/003: neutral immutable intent, no native material handles in IR; REQ-009/016: ownership and reuse; REQ-013/015: native persistence and backend limitations; REQ-005/021: public documentation and executable examples; REQ-004/022/024: new snapshot and full gates. Production Forge and accepted snapshots remain unchanged. No source implementation in this design PR.
