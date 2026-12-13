# Selected-face Draft — feasibility (#999)

Maintainer priority 2026-12-12: after S154, before ordinary patterned
Boolean tools #483. S154 merged at cb4b4c08; permanent run 49031003565
is independent. This is diagnostic work only. Do not change public
API, IR, production source, pins or the accepted milestone.
Do not merge the separate tapered extrusion research #990 as a substitute.

## Pinned SolidCraft contract

SolidCraft 0.61.0, 4779e45a4dc7e81bded1b43a708281fc55cd3988.
The command `solid.draft` takes nonempty face points or observed names,
angle expression, neutral plane (standard name, named construction plane,
or origin/normal), optional pull direction and explicit body.
The kernel tilts planar faces parallel to the pull around their
intersection with the neutral plane; positive angles lean in along
pull. Zero and angles too close to 90 degrees are refused.
An inclined dovetail flank in the YZ section is still parallel to X
before drafting along X. No need for a loft or an all-edge taper.

## Independent geometry witnesses

Extrude a trapezoid on YZ along X from 0 to L=20 mm, height H=6,
bottom width W=12, flank slope k=0.5. At any z, the undrafted half-width
is W/2+k*z. A rectangle is the special case k=0. Draft both side
faces about neutral x=a, pull sign s=+1 or -1. The predicted half-width
at x,z is W/2+k*z-s*(x-a)*sqrt(1+k*k)*tan(angle).
Volume is L*(W*H+k*H*H)-2*H*L*s*(L/2-a)*sqrt(1+k*k)*tan(angle).
Verify the unchanged z=0/H and x=0/L planes, exact receiver identity,
the two independently sampled flank sections and the closed volume.
Use named face observations in one case and explicit points in another.
Exercise signed angle edits and reopen, offset neutral and reversed pull.
No tolerance relaxation or generated reference guessed by name.

## Public design questions

Proposed receiver method `body.draft(angle, faces=..., neutral_plane=...)`.
Reuse existing Face/Faces references where applicable, plus explicitly
selected owner-local face points if needed for inclined noncardinal faces.
Existing cardinal selection alone cannot identify inclined trapezoid flanks.
Do not add an independent face-selection framework or pretend an inclined
face is cardinal. Compare the existing construction plane and direction
contracts; initially limit to demonstrated selections and planes.
Public spelling and exact scope require review. Grouped cut/join pattern
and mirror are separate feasibility cases; a Draft feature is not a
seed extrusion. Do not claim a group is supported from the prism test.

## Measured results, 2026-12-12

S154 was accepted on DEV at cb4b4c08 with permanent run 49031003565
and matching snapshot/step0154. Extended run 49031453839 passed.
The review and changed development priority are on DEV at 16cdf801.

The [six-case focused run](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49031505182)
passed all six selected CAD tests in 7.26 s at research head d425704c.
The build, verification and pages checks also passed. All geometric
checks use independent volume and ray-section expectations, not an
output regenerated from the result under test.

| Witness | Result |
| --- | --- |
| Rectangular prism, standard neutral plane, face names | Pass |
| Rectangular prism, offset neutral plane, negative pull, points | Pass |
| Inclined trapezoid, standard neutral plane, points | Pass |
| Inclined trapezoid, offset neutral plane, negative pull, face names | Pass |
| Drafted tool consumed by cut; repeat Combine and mirror row | Pass |
| Drafted tool consumed by join; repeat Combine | Pass |

For the first four, angle 5 → -4 → 8 → 5 survives save/reopen with
both selected flank sections, the other four planes and the analytic
volume intact. For the last two, the exact observed Combine feature,
not a guessed extrusion or Draft feature name, is the repeat source.
Count 3 → 2 → 3 and angle 3 → -3 → 3 survive reopen with the
expected closed receiver and sampled flank sections. The cut also
mirrors the original Combine and its repeat. This establishes that
the consuming Combine can carry the already-drafted tool geometry;
it does not establish a general group of independent operations.

Two additional cases exercise source width/length edits, a symbolic
neutral offset, positive/negative angles, neutral-section invariance
and preservation of an unrelated body, with save/reopen at every edit.
Their original focused run 49032308579 was canceled. The completed
[14-case run](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49073688670)
at 6f73c036 passed all CAD witnesses in 10.77 s, including actual
construction-plane feature ID binding and symbolic offset edits.
No full product qualification or merge is claimed for this research.

## Proposed implementation checkpoint S155 (contract review required)

Recommend the spelling from #999, with the existing Axis and Vector
direction vocabulary:

```python
from cbpf import Box, Faces, Plane, Axis

body = Box(20, 12, 6)
body = body.draft(
    angle_deg=5,
    faces=(Faces.FRONT, Faces.BACK),
    neutral_plane=Plane.YZ.move(x=-10),
    pull=Axis.X,
)
```

Omitting pull means the neutral-plane normal; reversing it can use
`-Axis.X`. The neutral section is fixed, not a second sketch or an
all-edge offset. The initial proposed plane scope is standard and
translated standard planes, including expression-driven translation
once the corresponding execution witness passes. Rotation and a
general oblique pull contract are deferred. The existing construction
plane command can bind a plane by observed feature ID; pinned
SolidCraft's plane parser accepts an ID. Verify that path before
claiming it works through CBPF.

Cardinal selection must use the existing unique observed planar
face resolution on the exact receiver. Inclined dovetail flanks
need an explicit owner-local XYZ selection, following the existing
point-selection convention, or an already-supported exact face
reference that identifies those flanks. Proposed point input is
a tuple of XYZ triples. Do not equate an inclined flank with a
cardinal selector, expose SolidCraft-specific topology names in
the public API, or silently accept a nearest unrelated face.
The SolidCraft face parser accepts numeric points; the explicit
body is necessary but by itself does not prove that the point
is on one unique intended face. Verify wrong-body, off-surface
and boundary picks; reject ambiguous selections using actual
kernel observations. Do not implement geometry classification
in CBPF. Expression-driven point authoring needs separate
evidence and is not included in the initial public claim.

Implementation sequence after contract review:

1. Author a receiver-preserving Draft operation in the existing
   frontend/IR style; validate types, ownership, selection and
   direction, keeping angle expressions and plane intent.
2. Translate through the existing modifier planner and bind exact
   body and face observations at execution. Use SolidCraft
   `solid.draft` and preserve the feature identity. No loft, taper
   substitution or change to the kernel.
3. Exercise public API, unit/IR contracts, saved geometry and
   rejection cases; provide the API example and CHANGELOG entry.
   Preserve existing tapered-extrusion behavior.
4. Address applied cut/join repetition as a separately bounded
   checkpoint, using the observed consuming Combine demonstrated
   here. Existing detached-tool additive eligibility is not
   silently broadened. Prove matching socket/key clearance in
   both insertion directions before a consumer migration.

The user-visible Draft API has not been implemented. Exact argument
names and selection scope require review; the catalog and SCPF
remain unchanged. Resume #483 after the Draft work.

## Additional selection findings, 2026-12-13

For the 20 x 12 x 6 prism, the initial volume is 1440 mm³. At
5 degrees about x=0, an interior point on the +Y face produces the
one-face volume 1335.013603769 mm³. Inside, outside and other-body
points are refused, leaving the volume unchanged. But the top-side
edge (10,6,3) and corner (20,6,3) both succeed with volume
1230.027207538 mm³, the two-face result. The default point classifier
reports only the +Z face for those boundary points. Consequently it
cannot establish unique intended face membership. Do not expose raw
point selection based on that classifier, even with an explicit body.

The bounded cardinal method is implemented in candidate #1002, not
accepted. For inclined flanks, investigate the existing exact contour
side provenance: `Shape.segments` provides authored SegmentReference
objects and the existing profile_faces resolver intersects the observed
adjacent faces at both original extrusion caps. An explicit segment
selection can therefore reuse existing topology observations rather than
inventing a geometric classifier or public SolidCraft face names. This
is a proposed extension, not a supported API or a consumer migration.
