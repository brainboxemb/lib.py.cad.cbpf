# P3 — Ordinary rectangular pattern of an attached extrusion

Proposed next checkpoint S159 / Change 0427 after S158 (#1013).
Design preparation only; do not activate or implement before S158
permanent acceptance and immutable archive, and review of this scope.
Refs #483, #995, #948, current catalog PlasticEnclosurePi.

## Observable user contract

Retain the existing authoring API. For the actual mounting-post helper
the desired model spelling is:

```python
with Sketch("Mounting post", plane=enclosure.face(Faces.INNER_BOTTOM)) as post:
    Circle2D(d=6).move(x=-39, y=-24.5)
    Circle2D(d=2.5).move(x=-39, y=-24.5)
standoff = post.extrude(4)
posts = standoff.rectangular_pattern(count=(2, 2), spacing=(58, 49))
enclosure = enclosure + posts
```

The catalog currently uses the equivalent already-supported explicit
applied spelling: `enclosure = enclosure + standoff` followed by
`enclosure.rectangular_pattern(standoff, count=(2, 2), spacing=(58, 49))`.
No model migration required. No consumer source change in this library
checkpoint. Keep the ordinary Boolean and pattern in neutral IR;
no new syntax, signatures or backend-dependent frontend rewriting.

First scope: immediate ordinary join only, unshifted exact current
face-attached SketchIR extrusion, finite positive one-sided extent,
one supported material region (a rectangle or annulus), no taper,
explicit profile selection, text, projection, independent sketch
pattern, separate tool naming/presentation, or shared seed/set.
Default rectangular pattern axes, alignment, reversal and omission
as in S158; count one retains an editable repeat. Retain the exact
face owner, orientation and existing shell lineage. No detached
multi-region tool, arbitrary historical face owner, through-all
cut, other pattern type or arbitrary body set. A changed face or
multiple material bodies is not a request for a numeric face guess
or fallback. Preserve the existing connected-solid scope.

## Current implementation paths and impact

In current DEV, plan_boolean has an exact face-attached extrusion
branch for direct Boolean tools. It translates ExtrudeIR, replaces
the existing ExtrudeCommand operation, binds it to the realized
left receiver and preserves the exact sketch support. The existing
pattern_sources.is_eligible_additive_source already recognizes
an immediate rectangular join with a non-through-all ExtrudeIR and
SketchIR plane Face whose owner is the actual left operand.
The accepted explicit applied route was measured in #995
49026984261, including the annular shell floor, count growth/shrink,
wall, height and pitch edits, bore bottom and post top.

S158 candidate introduces a narrow ordinary pattern tool route
and shared emit_pattern function. Reuse that function and seed
feature observation, not a second pattern translator. For the
attached seed, reuse or extract the direct face-extrusion plan
emission from plan_boolean; keep existing guard logic for ordinary
nonpatterned face extrusions and the exact receiver. The plan must
emit one applied ExtrudeCommand and one PatternCommand with exact
source index; no temporary standoff body, separate Combine, or
synthetic authored Boolean/feature reference. No new resolver or
kernel-side coordinate classification.

The S158 material path and incoming-reference audit distinguishes
actual material construction paths from nonconsuming references.
An attached SketchIR.plane Face.owner is an expected nonconsuming
reference to the left receiver, not an additional independent use
of the seed or tool. A later face sketch on the completed Boolean
can reference its result; that should not expand the receiver's
material construction paths a second time. Reuse the audit unchanged
if evidence confirms these cases. No waiver for shared tool
identities or separate root/component ownership.

The exact accepted S158 code and source/geometry evidence must be
reviewed before choosing implementation details; do not assume the
current candidate is accepted. Pinned production SCPF
bd9f4a4749c72be115eec78637ebf75667770cb1 does not establish ordinary
pattern consumption. This is an extension with no production
changes or consumer migration.

## Verification

Source-level:
- Verify frontend ordinary tool and Boolean preserve exact IR
  objects; one shell receiver, one extrude on its exact Face, one
  rectangular feature repeat. Compare command quantities with the
  existing explicit applied alternative, including count one.
- Reject wrong/older/foreign support, shifted or named tool, shared
  seed/set, unsupported extent/region/profile mode, through-all
  and selected composite operation. Preserve all existing explicit
  applied face and independent pattern behavior.
- Verify later cut on the shell outer-front face retains its exact
  support; test final component material/presentation and a linked
  occurrence without treating it as independent tool use.

Backend geometry (neutral IR) and public syntax:
- Flat plate and rectangular post witness with a simple independent
  volume and count-one-to-grid edit.
- Rounded shell tray 95 × 66 × 24, outer corner radius 5, wall 2,
  annular post outer radius 3, bore radius 1.25, height 4, floor
  centers (-39,-24.5), 58 × 49 pitch. Independent volume for a
  tray without rim fillet:
  24*[95*66-(4-pi)*25] -
  (24-t)*[(95-2*t)*(66-2*t)-(4-pi)*(5-t)^2] +
  N*pi*(9-1.25^2)*h.
  Check envelope, one closed receiver, exact bore bottoms at Z=t,
  annular tops at Z=t+h, floor outside posts. Reduce X pitch to 29
  before increasing X count 2→3; reduce to 1, restore, wall 2→3→2
  and height 4→5→4; save/reopen all significant states.
- Follow with the existing measured front-port cut on the actual
  retained outer-front face. Compare independently subtracted
  rectangular wall volume and sketch plane Y=-33. Confirm
  that subsequent face-reference selection does not bind to the
  extruded post or a guessed coordinate.
- Keep a complete catalog assembly migration separate. The actual
  current consumer adds a rim fillet, three front connector openings,
  right opening, five floor vents and recessed text. Its accepted
  nominal reference volume is 23844.172022030103 mm³; retain the
  restored independent STEP blob f4da31253e08aed2ce2bd698beef67992d97cc4b,
  exact five parameter inputs, PETG material, component envelope,
  nominal command counts and existing cumulative/combined parameter
  reference checks if the catalog later adopts the new syntax.
  Do not compare the partial analytic tray directly to the complete
  enclosure, or derive expected consumer volume from current output.

Complete source and measured geometry checks, executable public
examples, specs, API/CHANGELOG, full Ready, permanent DEV and
immutable archive before the next dependent implementation.

## Implementation review detail

Do not infer a single profile from `len(entities) == 2`. The first
annular witness uses two explicitly concentric circles with literal
center and strictly ordered positive diameters; the other witness
uses one rectangle. Restrict any first-slice eligibility check to the
actual authored supported profiles, rather than adding a generic region
classifier. Existing extrusion translation owns direction and distance
expression rendering and existing response validation owns result
cardinality. Preserve parameterized positive height and exact face
binding. Reject symmetric/negative or interval extent and unsupported
sketch construction/selection in this slice. Later symbolic annular
profile edits or broader region support require their own measured
evidence; do not silently evaluate coordinates into fixed values.

## Additional measured prerequisite

Research #1011 run 49093928720 passed the existing explicit applied
annular grid with the three actual Pi front-port rectangles applied to
the resulting outer-front face. All independent volume, post/bore/floor
and front-port/intact-wall station assertions passed through count,
pitch, height and wall edits and every saved reopen. Use this exact
witness as the comparison for the future ordinary attached pattern
operand. It establishes the existing execution route, not S159
eligibility or a catalog migration.
