# Change 0102 — Reusable native drilling compositions (#333)

Status: public composition-first proposal approved by the maintainer on
2026-12-03. Implement the consumer-facing contract now; keep accepted
S1–S77 immutable. Candidate #341 on accepted S77 proposes earlier acceptance
as S78, since the frontend contract is independent of Revolve and Loft and
the maintainer requests a consumer-visible release now. Move Revolve and Loft
to S79/S80; full HUB75 consumer gate remains S81.

## Actual consumers

CornerBracket exp source `models/components/corner_bracket/forge/corner_bracket.py`
blob `1e5e53fc82c8c54b94f5e491d6b5fbde1da5d296` has four identical fixing
seats, two in each arm, each made with four ordered native holes:
flat head recess, countersunk bore from its floor, outside relief, inside
relief. Its default head diameter is 10.4 mm, through diameter 5.4 mm,
recess depth 1 mm and edge relief 0.2 mm. The user wants one complete reusable
object, not four separate reusable definitions or an application helper.

HUB75 Center `scpf/center_family.py` blob
`6daa068b0182cbe94a2c6b49b50fd154a3d1aff9` currently repeats three coaxial
cutter features at mounting positions; the retained source uses native
stepped revolve cuts. Keep the exact Revolve route and native repeat as
the first choice; do not convert it to several holes simply because this
API exists. Optional reference holes use a cylinder plus a truncated cone
(`features.py` blob `434a3eb7539e89ef14936a774e67b21045d37a28`).
SolidCraft 0.54.1 solid.hole supports drilled tip_angle, but this alone
does not establish an exact flat-tip/truncated-cone match. Investigate
retained dimensions and native feature history; leave that additional
hole geometry/pattern contract separate unless exact parity is proven.
Review Edge/Corner variants too. #180 remains the end-to-end consumer gate.

## Proposed user API — composition first

    screw_seat = (
        Hole(d=head_d_mm, depth=recess_mm, direction=Vector(0, 0, -1))
        .at(0, 0, 0)
        + CountersinkHole(
            d=through_d_mm, countersink_d=head_d_mm, countersink_angle=90,
            depth=wall_mm - recess_mm, direction=Vector(0, 0, -1),
        ).at(0, 0, -recess_mm)
        + Hole(
            d=head_d_mm + 2 * relief_mm, depth=relief_mm,
            direction=Vector(0, 0, -1),
        ).at(0, 0, 0)
        + Hole(
            d=through_d_mm + 2 * relief_mm, depth=relief_mm,
            direction=Vector(0, 0, 1),
        ).at(0, 0, -wall_mm)
    )

    for bolt_x_mm in (first_bolt_mm, second_bolt_mm):
        body = body + screw_seat.copy().at(bolt_x_mm, bolt_y_mm, wall_mm)
        body = body + screw_seat.copy().rotate(y=-90).at(
            -wall_mm, bolt_y_mm, -bolt_x_mm
        )

No public constructor/class name for the composition is required. Prefer
a single private immutable composed-intent value in the frontend only.
A placed hole and a composed hole support the same placement vocabulary;
composition preserves left-to-right order, never unions cutters or merges
identical operations. Addition of placed intent to a Shape applies all
operations to the current receiver, while addition of placed intent to
placed intent composes unapplied operations. Reject unplaced Hole objects,
mixed material/operation groups and subtraction of hole intent. No material
body or independent model root is created.

## Placement semantics proposed

- Explicit local pivot: first placed member's entry establishes composite
  origin (consistent with the existing left-operand origin rule); later
  members retain their relative entries. A composition created at origin
  has origin (0,0,0), including the CornerBracket example.
- at(x,y,z) sets pivot absolutely, move(x,y,z) translates it relatively;
  rotate(Axis.Y,-90) and rotate(y=-90) rotate every relative entry and
  drilling direction together about the current pivot, using the same
  right-handed rotation order as Shape. at then rotate does not rotate
  world translation around the origin. Chaining preserves transformation
  order; repeated copies do not mutate source.
- For the initial bounded native slice use fixed numeric angles (including
  compound X/Y/Z and exact cardinal rotations). Preserve symbolic lengths
  in rotated entries by multiplying by numeric matrix coefficients, clean
  numerical roundoff only at exact cardinal angles, never num()/float()
  evaluate an entry or a recess/wall dimension. Existing HoleIR.direction
  is numeric XYZ, so symbolic angle changes require a separate direction
  IR/translator contract even though native solid.hole accepts expressions.
- Require explicit direction on composable/rotatable members. Exact
  attached face references are receiver-bound; reject composition and
  transforms of attached holes in the initial slice, not silent rebinding.
  Existing single-hole .on() and inferred-direction .at() keep behavior.
  Placement on a whole face-relative group and generated floor references
  (#302) are separate review. No anchor or bounds of a void inferred.
- copy preserves options and shared scalar dependencies but creates fresh
  member identities; transformations produce immutable distinct handles.
  A group is not one applied feature. Each application binds each member
  to the preceding exact ShapeIR in order, and retains unique operation
  identity; review duplicate application semantics explicitly. Existing
  one-applied-source pattern semantics remain unchanged. No promise of a
  group source for native feature patterns, suppression, body mirroring,
  or configuration. If required for actual #180, separately qualify native
  multiple-feature pattern provenance instead of duplicating Python cuts.

## Architecture / design impact

REQ-010/011/013/014: expose reusable rigid placements for target-dependent
operations. S77 `frontend/primitives3d/hole.py` already owns Hole and
PlacedHole, while Shape.__add__ binds exactly one PlacedHole. HoleIR already
holds receiver, symbolic position, numeric direction and typed options.
Prefer private frontend composition of immutable members and ordered lowering
through the existing binding route; no backend imports, no new IR operation,
no new backend command, no model-root registry for a hole. Reuse shared
rotation argument validation / fixed-angle matrix helpers where appropriate.
Do not add a generic FeatureGroup manager or mutate the actual receiver.
Preserve existing single-hole callers and exact face-owner validation.
Document the API and executable examples against the qualified snapshot.

## Qualification plan

1. Frontend/IR unit tests: composition order and associativity of authored
   entries, first-member pivot including a nonzero pivot, relative vs
   absolute moves, right-handed single-axis and mixed numeric rotation,
   -90° about Y maps -Z to +X, +Z to -X and (0,0,-wall) to (+wall,0,0).
   Source unchanged and distinct member identities, identical dimension
   expressions and all four existing Hole option types, unsupported
   face/unplaced/mixed/symbolic-angle combinations reject clearly.
   Verify no standalone model root.
2. Simple independent L-bracket/receiver proof: apply two seats on
   perpendicular faces, exactly eight native solid.hole commands in authored
   order, explicit same receiver, no cutter bodies/combine, compare analytic
   removed volume and actual cylindrical/conical faces. Retain native
   source history and save/reopen with independent wall/recess/diameter/
   spacing edits. Compare explicit baseline and candidate geometry.
3. Full actual CornerBracket: use pinned catalog source above, all three
   corner variants, 16 hole operations, 35 retained saved edits, exact
   reference STEP comparison with existing tolerance and native identity.
   Do not modify the catalog until its independent qualification.
4. HUB75 #180: choose the feature matching the retained source. Exact
   mounting bore and locator Revolve; exact Loft seam; use reusable hole
   composition only where mechanically equivalent. Review optional
   truncated reference holes and associative count separately rather than
   claiming the group alone resolves those limitations.
5. Static, unit, integration, documentation, complete Primary, then exact
   permanent Primary and Extended. No relaxed geometric tolerance.

## Explicit non-goals

No general multi-operation feature-history group, no arbitrary symbolic
rotating drill direction in this slice, no automatic face reassignment, no
native cutter substitute, no open-path or Sweep prerequisite. Do not copy
an already machined bracket. Distinguish reuse of intent from native
material Shape.copy().

## Review

Maintainer approved #333 and requested immediate consumer-visible delivery.
Implement the approved bounded contract; do not extend speculative pattern
probes. Revolve and Loft proposals remain separate (S79/S80). The catalog
candidate brainboxemb/2026-011-02.cad.solidcraft#379 uses the public API and
all existing acceptance fixtures unchanged. No promotion until qualification. 

## Native feasibility results (2026-12-03)

Exploratory #337, head b698a3463233cb5b8822b79526bb96851b45ac8b,
run 47182672511 passed both new native probes. The seat test uses a test-only
tuple of four local operations, expands four instances into exactly sixteen
native solid.hole calls on an orthogonal synthetic L body, and checks
analytic volume, cylindrical axes and eight independent saved edits. This
proves the existing native path supports the intended ordered composition;
it does not implement the public composition API. No new IR or native
command is needed for this bounded proposal.

PlacedHole is already public and must remain available. Retain the single
PlacedHole constructor/behavior; compose into a private frontend value.
Reuse the existing Shape.__add__ binding path (register(result, self)) for
each member's ordered result, with no intermediate standalone roots.
Unapplied holes/groups must not register as model roots. Test exact identity
and ownership through the final result; do not introduce backend dependencies
into the frontend. The initial fixed-angle restriction follows the existing
numeric HoleIR.direction, not a claim that the native kernel lacks expressions.

The second probe independently confirms the retained HUB75 optional reference
hole can be modeled as straight cut and taper cut from the same sketch,
preserving the flat 2 mm tip and saved edits. A separate bounded extrusion
start-offset/taper and sketch-reuse review is needed for that optional
geometry. Mounting and locator Revolve pattern proof belongs to #336 and
the #180 consumer gate. Full actual CornerBracket remains unqualified with
the proposed public composition API.
