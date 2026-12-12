# P2 / S151–S153 preparation — Sketch composition and association boundaries

Design only; no API or implementation approval is implied. Execution order
remains the maintainer-approved DEV plan in #959. This review follows
the S147 reference contract and the S148–S150 design notes. Source baseline
is S147 merged source `4fbaef3e541c7fc758cfc278b2ea6c9d0c5ed2ed`.

## S151 — Keep one owner and preserve authored relationships

Current code has two distinct pathways: `Shape2D.to_ir()` returns the
profile value (the frozen entity at its index when sketch-owned), whereas
`Sketch.to_ir()` returns the full sketch including its support and
patterns. `Shape2D.extrude()` currently constructs ExtrudeIR from the
former; `Sketch.extrude()` uses the latter. An owner-local relation is
not an attribute of a detached profile. Silently using the former on
a relation-controlled entity would lose driving intent and may also lose
support placement. Preserve legacy coordinate-driven behavior; before
adding public relation authoring, review explicit refusal for detaching a
relation-controlled entity unless an exact independent relation-preserving
profile contract has been qualified. Prefer the completed sketch as the
source of a relational extrusion or revolve. Do not silently include
unrelated sketch entities to make a previously single-profile operation work.

Current sources:
- [Shape2D](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4fbaef3e541c7fc758cfc278b2ea6c9d0c5ed2ed/src/cbpf/frontend/primitives2d/shape.py)
- [Sketch](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4fbaef3e541c7fc758cfc278b2ea6c9d0c5ed2ed/src/cbpf/frontend/sketch.py)
- [Contour2D](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4fbaef3e541c7fc758cfc278b2ea6c9d0c5ed2ed/src/cbpf/frontend/primitives2d/contour.py)
- [ExtrudeIR](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4fbaef3e541c7fc758cfc278b2ea6c9d0c5ed2ed/src/cbpf/ir/extrude.py)

| Situation | Proposed acceptance boundary |
| --- | --- |
| Select segment then move its seed | Stable frontend owner/index, resolve current entity on freeze, not the superseded immutable source object. |
| Foreign owner with identical geometry | Refuse before recording a dimension or relation. |
| Independent contour copy | New authored index; never inherit a relationship to the original by copying a handle. Explicit internal/external relation-copy policy needed. |
| Reflect a relation-controlled contour | Separate seed reflection from reflection of constraints. Unsigned lengths/radii invariant; absolute point coordinates and signed angles/sweeps transform. Refuse unqualified combinations. |
| Sketch pattern / mirror | Existing source index contract remains distinct: patterns include original, mirror returns copies. Apply source dimensions before dependent repetition. Do not reinterpret a generated curve as an original. |
| Closed path / open chain | Same reference vocabulary where meaningful; preserve current open-chain sheet use and closed-profile consumption checks. |
| Profile extraction from related sketch | No loss of relations, support or dependent entities. Explicitly refuse until supported. |
| Cardinal side datum on relational extrusion | Existing analytic side extent reads authored rectangle/circle values; a numeric solver seed is not solved geometry. Refuse or use an independently qualified exact association. |

The active sketch stores mutable ordered entities, replacing an entity
at the same index on move/mirror. Public reference handles must retain
exact owner and member identity across this replacement without storing
the old entity as the sole source. Check member kind after replacement.
Existing named theoretical vertices and expanded fillet segment labels
must remain distinct from solver vertex/curve references.

## S152 — Reference association

Coordinate with the existing construction plane, exact face attachment,
named boundary and associative placement contracts; no separate global
reference registry. Extend the source vocabulary only for a proven
associative reference, including its source owner, feature, member and
frame. A projected point or curve is not simply a fixed numeric seed
from the current BRep. Preserve saved association after upstream edits,
and explicitly reject disappearance, ambiguity and foreign owner cases.

See the earlier
[pocket and projection review](p4-sheet-projection-s145.md) for actual
upstream command evidence and original limits. Projection and reference
dimensions must not become equivalent to copying coordinates.

## S153 — Independent integrated verification

Reserve actual test IDs and acceptance counts for implementation changes.
Use the existing test ownership, verification matrix and qualification
workflow. Proposed representative cases (not executed):

1. Closed line contour with a driving length and angle, plus geometric
   coincidence/orientation. Verify area, extruded volume and edited reopen.
2. Closed arc contour with radius and independent position/center constraint.
   Verify the analytic sector/segment area and resulting solid volume.
3. Closed revolved crown from the S150 design; independently edit radius,
   head diameter and height, restore, and reopen each resulting history.
4. Related original contour with supported sketch repetition; verify
   exact member count and movement under size edits; distinguish mirror
   copies from pattern original-inclusive membership.
5. Supported positioned/rotated sketch and associative reference; measure
   owner-local and world geometry after source edits and reopen.
6. Negative cases: foreign owner, duplicate driving dimensions, conflicting
   relations, missing reference, unsupported generated member, and
   attempted extraction of an unqualified related profile.

Measure actual solved geometry, constraint/dimension identities and
saved edits. Source seed values and green command-plan assertions alone
are not geometric acceptance. No catalog source, model migration or
promotion is a requirement of these library steps.


## S151 follow-up — stable source ownership and relation-preserving consumption

Reviewed S149 candidate ac426a10. The frontend currently freezes its
entity tuple in Sketch.__exit__; the existing SketchIR then owns the
neutral relation record. Shape2D.to_ir returns just the entity at its
authored index, and Shape2D.extrude passes that detached value to
ExtrudeIR. Sketch.extrude and Sketch.revolve instead pass the entire
completed SketchIR. A related source cannot be detached with the old
method without losing its constraints. Do not repair this by silently
extruding every entity in the parent sketch.

Contour2D.vertices/segments currently build read-only collections of
references holding the immutable ContourIR instance, index and name.
Move/mirror replaces that immutable instance in the active owner's
entity slot. S147's sketch_reference deliberately requires exact object
identity in the completed sketch. A previously captured name reference
to the old instance must not be reinterpreted as a geometrically equal
foreign object. For the future sketch relation handle, bind owner and
original entity index while active, preserve original member index and
kind, and resolve the current entity on freeze. Reuse S147's existing
reference validation; do not make a global object registry. The existing
theoretical-vertex and boundary-selection API is a different contract,
particularly for filleted contours, and should not be silently changed.

The initial compatible public authoring form must make solver seed
intent explicit rather than convert all ordinary parameterized profile
coordinates into free geometry. Preserve old signatures and examples.
Public spellings require their normal change-first review.

### Verification candidates

| Case | Expected independent behavior |
| --- | --- |
| O01 | Capture a curve address from one active owned contour; freeze and resolve that exact member. |
| O02 | Two identical contours with identical segment names: owner and entity slot distinguish them. |
| O03 | A reference from another Sketch with equal geometry is refused. |
| O04 | Numeric seed move before freeze retains the member slot; stored point anchors have explicit transformed position semantics. |
| O05 | Mirror before freeze retains member identities and explicit branch/orientation rules. Do not silently reinterpret signed dimensions. |
| O06 | Independent contour copy gets a new slot; existing relations remain on the original unless explicit duplication semantics are approved. |
| O07 | A generated fillet vertex cannot be used as an original solver endpoint. |
| O08 | A failed sketch context never publishes a completed relation graph. |
| O09 | Existing detached coordinate-driven Shape2D extrusion remains unchanged. |
| O10 | Related detached profile extrusion is refused until exact relation-preserving selection is qualified. |
| O11 | Whole related Sketch extrusion retains the exact dimensions and geometry after parameter edits. |
| O12 | Whole related Sketch revolve retains the exact support and axis; compare independent volume. |
| O13 | A related sketch with multiple original regions does not implicitly include unrelated regions in one-profile extrusion. |
| O14 | Related sketch pattern/mirror preserves original-inclusive pattern vs copy-only mirror membership, if explicitly supported in S151; otherwise reject. |
| O15 | Open-chain related sketch remains an open chain; no implicit closing profile or change to sheet-metal blank eligibility. |

O04/O05/O06/O14 need explicit compatibility decisions before implementation.
A simple local move changes seed positions, but a coordinate dimension
relative to origin has a different meaning from a translated anchor.
Mirroring preserves unsigned lengths and radii but can reverse signed
orientation or sweep. Decide how these authored relations transform,
or refuse the unsupported combination; never just reflect the numeric
seed while leaving the intended geometry ambiguous.

No new public feature or dependent S151 code is introduced by this
review. S150 permanent acceptance remains the prerequisite.
