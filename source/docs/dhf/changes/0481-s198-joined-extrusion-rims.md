# CR 0481 — End rims of named sketch joins

Step S0198; second bounded part of issue #1205.

## Objective

Select the raised pad top and the six exposed rib ends on the clamp
without coordinate picks. Reuse Edges.from_operation(name, faces=...)
and the existing feature context.

## Design

A named finite sketch join is eligible for the existing feature context.
Realize the named join directly on the receiver, using the existing
extrusion path, subject to the same ownership and metadata guards.
Resolve named operations across named sketch joins without crossing
independent body or unnamed join boundaries. Do not change the general
profile history or source continuity contract.

For joined extrusions, faces= selects the requested outward-facing
extrusion caps belonging to that operation. Select only edges shared
with its generated sides, never the attachment boundary. Multiple
exact cap pieces in one direction are allowed. The existing cut and
modifier selector meaning stays unchanged. No new selector option,
coordinate fallback, primitive-specific selection or runtime change.

Diagnostic 53287821769 established the original pad four upper
adjacencies and six rib half-cylinder end arcs. Validate directly
applied named joins and their saved dimensions independently.

## Acceptance

- Exact generated cap/side adjacency, including multiple cap pieces,
  unrelated surfaces, attachment boundaries, stale and inexact faces.
- Public model with two named joins, one using a patterned sketch,
  select the top pad rim and both rib ends independently.
- Verify body count, analytic volume and cap sizes; save, reopen, edit
  rib diameter, pitch, extrusion length and restore.
- Full primary, permanent, Extended and archive acceptance.
- Original contour and groove selections remain #1205 follow-ups.
