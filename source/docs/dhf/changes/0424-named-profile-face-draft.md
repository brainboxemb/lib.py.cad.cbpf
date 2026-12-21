# Change 0424 — Draft from named profile segments (S156)

Refs #999, #1000, #1003 and #1005. Base DEV ae84d664; S155
permanent primary and Extended passed, exact snapshot verified.
Maintainer requested another work batch on 2026-12-13 directly
after the proposed S156 API example. Interpret this continuation
as authorization for the demonstrated bounded profile selector,
not for additional public pattern or mirror contracts.

## Objective and public contract

Extend only the existing `Shape.draft(..., faces=...)` argument
to accept the existing authored `SegmentReference` values.

```python
from cbpf import Axis, Direction, Plane, Polygon2D, Sketch

with Sketch("Section", plane=Plane.YZ, offset=24) as section:
    Polygon2D([
        ("bottom", (-6, 0)),
        ("right_flank", (6, 0)),
        ("top", (3, 6)),
        ("left_flank", (-3, 6)),
    ])
body = section.extrude(12, dir=Direction.NEGATIVE)
model = body.draft(
    angle_deg=-5,
    faces=(body.segments["left_flank"], body.segments["right_flank"]),
    neutral_plane=Plane.YZ.move(x=24),
    pull=-Axis.X,
)
```

A SegmentReference identifies its exact authored contour and segment,
not an engine face or particular body instance. The receiver chooses
the extrusion to operate on; a reference from an unrelated contour,
even with identical names and coordinates, is invalid. References
from the same authored contour are valid regardless of which handle
exposes them. Preserve the existing cardinal selection contract;
mixed cardinal/segment selections must resolve to distinct actual
faces. Reject duplicate selections (including aliases), raw strings,
wildcards, points, and vertex references.

First scope: a direct finite one-sided extrusion of one straight
unrounded contour, from a standalone contour or single-entity
standard-plane sketch with optional offset. No sketch patterns,
projections, explicit driving-constraint graph, rotated sketch,
post-extrusion history, multiple regions, curved/rounded contour,
or through-all extent. Existing parametric coordinates, length,
neutral offset, angle and pull remain supported. No new public
selector class or kernel. In neutral IR store the selected authored
segment name, serialized explicitly as {"segment": name}, keeping
existing cardinal serialization unchanged. Use exact source/index/name
validation at the frontend; reject unsupported neutral input directly.
Reuse existing demanded cap edge observations and exact intersection
of cap face adjacency, then check current receiver/planarity and
distinct identities before issuing the existing solid.draft command.

Pinned production SCPF bd9f4a4749c72be115eec78637ebf75667770cb1
has no selected-face Draft. S155 behavior and defaults are unchanged;
this additive extension requires no migration. No production SCPF,
runtime, catalog, group replay, additive pattern or mirror change.

## Evidence and ordered work

#1000 run 49075054423 passed the named inclined profile witness.
#1003 run 49082354442 passed the negative-offset orientation,
saved edits, detached cardinal cut/join and legacy cut repeat;
the existing additive repeat and group mirror refusals are separate.
#1005 run 49083585991 passed all seven focused cases including
two/four selected key faces and their independently calculated
shoulder/section geometry through signed angle edits and reopen.
The nominal consumer-specific mating clearance is separate.

1. Add source-only selector validation, deterministic IR and exact
   reference ownership tests. Preserve existing cardinal cases.
2. Reuse existing extrusion observation and Draft command path; add
   planned-demand, distinct face and unsupported-selection tests.
3. Execute a neutral offset negative extrusion with two selected
   sloping faces; independent volume/sections, unchanged planes and
   unrelated body, length/angle/neutral parameter edits and reopen.
   Run the public example, documentation and verification contracts.
4. Full current-head Ready qualification, owner-policy merge,
   permanent primary and immutable archive before the next dependent
   step. No test assertion or qualification gate may be weakened.

## Candidate checkpoints

Focused source run 49084924033 passed: 1748 unit, 479 integration,
seven architecture tests, static checks and active API contract.
The initial lint/import ordering, Ruff format and exact topology
diagnostics allowlist issues were corrected without weakening any
assertion. Focused geometry/public run 49085051379 passed all eleven
Draft cases including existing cardinal behavior, negative-offset
named flanks, mixed cardinal/named distinct faces, duplicate actual
face refusal and the public example. All affected module jobs passed.
Research run 49084488059 independently measured the nominal socket,
key and relief; sampled unilateral clearance 0.21–0.34 mm. Add a
four-face neutral key regression on the product path before full Ready.

## Accepted checkpoint

Full candidate 49085479871 and fresh Ready 49086888851 passed. Owner
policy merged #1006 at 95e11a460938a313e0427894a4ee3542f43234be.
Permanent primary 49087586010 passed all layers and published
5d90b17624fd5375e2727329dbb9d27910fa67a3. Immutable snapshot
a346174fd50725a06745efca245bc7840eecd82d has exact tree
76979452a5497937ac59a4a15ad415862a431200, equal to the tested merge.
703 SolidCraft cases include the four-face key regression.
See [S156 review](../history/reviews/step0156-named-profile-face-draft.md).
