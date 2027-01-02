# Change Request 0480 — Select original and mirrored cut rims

Status: maintainer requested semantic edge selection, 2027-01-02.
Step S0197; first bounded part of issue #1205.

## Objective

Finish the eight blind hole entrances on the Split Clamp Block without
coordinate picks. The original cut contains four sketch-patterned holes
and its applied mirror contains four more. The floors and unrelated outer
edges must not be selected.

## Design

Keep the existing owner-local Edges.from_operation selector and add an
explicit opt-in include_repeated=True. By default select the original
operation as before. With the opt-in, require explicit cardinal faces,
resolve the exact named operation on the receiver, and follow its directly
selected single-source feature mirrors. Reject unsupported repeat histories
rather than silently omitting copies. The initial scope is applied cut
rim selection, not a new general face query API.

SolidCraft 0.79.0 diagnostic run 53283511512 measured all eight stages
of the original clamp on S0196. The four original cut walls have F9:side
identities; their four mirrors retain the F9 origin and add @F10.1.
The floors carry the same repeat identity and split suffixes. The two
end caps remain exact and independent. This supports observing the
same exact face lineage and binding current adjacent edges, not guessing
points or relying on face indices. The top pad, ribs, split source
contours and seam lips need further selection work; do not broaden this
step to those distinct cases without evidence.

Reuse the existing operation source resolution, topology observations
and edge adjacency parser. Retain the exact source and mirror plan
indices in the same topology executor. Filter cardinal faces against
the adjacent non-generated faces in opt-in mode; a blind floor belongs
to the cut, not the rim. Preserve the existing strict selector behavior
without the opt-in. No geometry-class special cases, engine upgrade,
production Forge change or MitCAD scope expansion.

## Acceptance

- Unit tests for explicit opt-in, exact mirror identities, foreign and
  inexact faces, floor exclusion, and unchanged original behavior.
- Public saved-model tests for a named patterned blind cut and its
  single-source mirror, with unrelated holes and multiple same-normal
  faces. Verify all eight entrance rims, no floors, one body, independent
  volume and edited depth, diameter and pitch; test restore.
- No changes to geometry tolerance or coordinate fallback.
- Full primary, permanent, Extended and archive acceptance.
- #1205 remains open until the other clamp edge groups are supported.
