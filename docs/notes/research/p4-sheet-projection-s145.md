# P4 — Sheet pocket forming and associative sketch projection

Issue #947, C28/C29. Design-only review against S146 merged source
`a83d22e711fe6c396de14fe66989fc1622db099e` and SolidCraft 0.61.0 at
`4779e45a4dc7e81bded1b43a708281fc55cd3988`.
No implementation, new public signatures or numbered step authorized.

## C28 — Physical sheet pockets

The upstream [pocket forming test](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sheet_tests.rs#L292-L315)
cuts a 10 × 10 × 1 mm pocket in a 100 × 60 × 2.5 mm blank.
It adds an edge flange of height 20, unfolds and refolds, checking
volume against the existing flange baseline minus 100 mm³. Its second
case attempts a fold through a pocket and verifies the error, identical
document JSON and unchanged undo length and volume (14900 mm³).
The neighboring opposite-side pocket test checks a 50 mm² overlap
with 0.5 mm overlapping depth; volume is 14725 mm³, one through
cutout and two pockets before and after unfold/refold.

Current CBPF [physical cut specification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a83d22e711fe6c396de14fe66989fc1622db099e/docs/dhf/specifications/features/sheet-metal.yml)
already preserves true pocket geometry and the sheet receiver. The
existing [counterbore and formed cuts witness](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a83d22e711fe6c396de14fe66989fc1622db099e/tests/integration/backend/solidcraft/test_adapter_sheet_continuation.py#L994-L1080)
covers both standalone and component-owned sheets, an underside
counterbore before folding, subsequent web and wall cuts, an independent
volume formula, three true flat openings and an annular pocket with
explicit depth, z interval and radii. It reopens, changes seat depth
0.4→0.6→0.4 and reopens the edited model. The separate fold test
checks saved line and angle edits. These are substantial existing
coverage, not a missing sheet implementation.

Remaining witnesses to review:

| Case | Independent result |
| --- | --- |
| Rectangular finite-depth pocket followed by edge flange | Difference from identical uncut flange witness is exactly 100 mm³ at 1 mm depth; pocket outline and depth remain. |
| Change depth to 0.6 and restore | Difference 60 mm³ then 100 mm³; exact sheet/rule/owner retained after reopen. |
| Fold crossing existing pocket | Refuse; retain previous valid geometry and history at the relevant validation boundary. Do not equate SolidCraft undo-stack length with a neutral CBPF public property. |
| Opposite-side overlapping pockets | 14725 mm³; explicit overlap produces one true through region, not two duplicated cutouts. Separate extrusion start-offset and side semantics must be approved first (P3). |

Use independent blank/formed comparators and existing sheet fixtures.
Do not add an artificial geometry route or a public unfold/refold command
merely to duplicate an interactive SolidCraft test. Flat-pattern output,
saved replay and authored fold history are the relevant library contracts.

## C29 — Face projection versus face attachment

The upstream [face projection witness](https://github.com/tangency-labs/solidcraft/blob/4779e45a4dc7e81bded1b43a708281fc55cd3988/crates/engine/src/cmd/sketch_project_tests.rs#L429-L461)
creates a sketch on a box face with four projected linked lines, one
closed profile of area 1200 mm² and zero initial degrees of freedom.
It dimensions a radius-3 circle center to a projected edge at 8 mm,
widens the box to 50 mm, and checks two profiles with outer remaining
area 1500 − 9π mm² and no warning.

CBPF already has measured [shell-relative sketch attachment](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a83d22e711fe6c396de14fe66989fc1622db099e/tests/integration/forge/test_shell_face_references_native.py#L99-L164):
exact plane origins follow edited width, depth, height and wall,
independent cut volumes are checked, and ambiguous or absent faces
are rejected. [Reusable construction-plane tests](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a83d22e711fe6c396de14fe66989fc1622db099e/tests/integration/forge/test_reusable_construction_plane_native.py#L10-L77)
also verify shared plane identity and transformed geometry across
two linked occurrences after edits. Neither contract exposes general
projected boundary curves or dimensions to those curves. The current
[Sketch frontend](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a83d22e711fe6c396de14fe66989fc1622db099e/src/cbpf/frontend/sketch.py)
does not have public projection or generic constraint methods.

Proposed design obligations, not chosen API syntax:

- Explicitly distinguish an attached support plane from projected geometry;
  distinguish construction-only references from selected profile boundaries.
- Resolve a projected curve to an exact owner and authored source reference,
  never to an arbitrary nearest edge or an unqualified world coordinate.
- Preserve association and curve membership under supported support edits.
  Reject disappearing or ambiguous sources without silently choosing one.
- Qualify first a single planar rectangular source: four linked edges,
  closed area 1200→1500 mm², radius-3 circle at edge offset 8 mm and
  remaining area 1200−9π→1500−9π mm². Check the actual curve/constraint
  references and reopened geometry, not only the attached plane origin.
- Scope constraint-solver facilities, topology changes and general projection
  independently. No claim that all interactive sketch operations belong
  in an authored Python model library.

Both scenarios retain current public behavior. C28 is partially verified
with exact remaining composition cases. C29 is an explicit authoring
capability gap, not a failure of the existing face attachment API.
