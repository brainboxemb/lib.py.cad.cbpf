# Change 0348 — S134: Cut contour edge lineage (#752)

Status: approved design; feasibility investigation, 2026-12-09.
Accepted S133 source: `3555e92d0377154c0b580289580f858210fa4173`;
snapshot: `e516b0b0abac87a47db8391dfc7f788f4bbbefd6`.
Development base: `44db230968c322ee731db3f3e0777e2542a7ca7d`.
Production SCPF main: `92a32a8d08ae7dd50579a19f72edfaf21c3ce5f9`.
Catalog DEV: `6d82d74b7e23fcb3ea2871ac2e5470de07dc66c3`.

## Objective and impact

Select the four internal slot corners in Flex Bench Dog by authored
contour vertex identity, not calculated XYZ picks. Production SCPF's
profile edge selection derives coordinate picks from an independent
extrusion; it does not establish cut-created edge provenance.
CBPF currently follows the material receiver of a cut for named
contours. Its operation selectors recognize named edge modifiers.
Neither exposes the cut tool's named contour.

Independent CadQuery reconstruction matched the existing cross-cut
construction in eight Free/Installed and changed-parameter states:
zero symmetric solid difference. The intended corners are four
vertical edges at (+/- slot_width/2, +/- slot_width/2), z=-20..-4.
Free has four vertical edges; Installed has twelve. The composite
also has two upward-facing planes, so a global TOP selector is
ambiguous. Applying the top chamfer to the separate head before
joining produced equivalent geometry in all eight states; native
feature replay must still be checked in the separate catalog change.

## Scope and proof sequence

1. Observe exact corner edge and adjacent face identities on a
   separately realized finite straight cross-contour extrusion and
   on its receiver after the Boolean cut, at zero and nonzero taper.
   Independently assert closed geometry and volume; do not assume
   names survive. One focused SolidCraft draft, only the witness file.
2. If exact identity survives, investigate reuse of the existing
   named-vertex selector and binding machinery for the immediate
   cut, without changing established material contour selection.
   Limit the first candidate to an unshifted finite straight
   single-contour cutter; reject missing, ambiguous or stale lineage.
   If identity does not survive, assess observed operation provenance
   before choosing an implementation. No coordinate fallback,
   new public API or broad provenance redesign is approved.
3. Prove exact selected edges, independent volumes and geometry,
   parameter/configuration edits and save/reopen. Retain all existing
   selector cases, negative checks and independent catalog expectations.
4. Update existing API/specification/verification/example records
   for the actual supported contract; retire or integrate exploratory
   tests according to their distinct evidence value.
5. Coordinate the I018/I019 acceptance boundary. Restore the inherited
   draft selection before integration, then retain mandatory full
   Ready, permanent acceptance and immutable S134 snapshot.

Record actual qualification costs and failure causes in the existing
issue and final retrospective. No new measurement infrastructure.
No production SCPF or catalog source changes in this milestone.

## Focused proof and implementation

Run 48280471576 on 8512d86e passed static and both selected adapter
cases (561 deselected); eight module jobs passed. Runner 49.8 s,
backend 3.5 s, one batch container, two CLI launches, session wall
0.7 s. Both taper states preserve all four exact tool edge names and
adjacent face pairs. Reuse the existing observation and binding, with
the demanded extrusion source switched to the immediate cut tool.
The authored selector remains unchanged; no new API spelling or
IR serialization. Keep material vertex and segment collections
unchanged; explicitly permit cut vertex names/references only when
the receiver's history terminates in a primitive or join (possibly
prior edge modifiers). Multiple cuts, shifted tools, rounded or
patterned contours and profile/cap selectors are outside this slice.

Reconcile I018/I019 accepted DEV 97b5eeac. Batch product, source
contracts and both real geometry cases in one draft. Independent
CadQuery fillet volumes agree with the pre-fillet volume less four
quarter-square-minus-quarter-circle sections of radius 0.5 and
length 16. Saved width 1.5 -> 1.6 -> 1.5 remains a mandatory proof.
