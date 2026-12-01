# Contour naming and inspection — proposal for review

Applies to S26–S28, before implementing the shared contour IR. This is
a proposed public naming contract. Maintainer prefers ordinal automatic
names on 2026-12-01; other naming/inspection details remain for review.

- Prefer public `name=` for individual Path2D segments and `names=`
  for a Polygon2D segment-name list, consistent with named Forge objects.
  The earlier examples use `id=` and production Polygon2D uses `ids=`;
  changing these spellings requires explicit approval. Avoid parallel
  aliases by default. Keep the compact named-vertex tuple form.
- Every authored segment and vertex has a deterministic contour-local
  semantic name even if omitted. Selected defaults: line1, line2,
  arc1, arc2 and vertex1, vertex2, ... in authoring order, with
  type-specific counters. Explicit names remain unchanged. Reject
  duplicate explicit labels within each kind of namespace; reserve
  explicit names before allocating automatic ones, skipping collisions.
- Polygon named tuple labels both the sharp vertex and its outgoing
  segment in separate namespaces, preserving production intent.
  A Path line/arc name denotes that segment. Start may name its vertex;
  explicit names of other Path vertices require a separate design
  (do not overload a segment name with its endpoint).
- Corner rounding retains the semantic names of shortened segments and
  the theoretical sharp vertex. Generated fillet arc receives a
  deterministic name derived from that vertex, e.g. fillet_vertex2 or
  fillet_b. Reject conflicting generated arc names rather than quietly
  retargeting a reference. A rounded theoretical vertex is not a
  surviving physical endpoint; do not pretend it is a native point.
  Separate logical vertex references from generated tangent endpoints.
- Proposed inexpensive inspection: profile.segment_names() returns
  the semantic boundary segment names in contour order, including
  intended fillet arcs; profile.vertex_names() returns authored vertex
  names, including theoretical rounded corners. Immutable tuples, no
  backend connection, no measurement or topology service. Future typed
  profile.segment("bottom") / profile.vertex("b") references can feed
  constraints and downstream selection once qualified; names alone are
  not a promise of physical native geometry existence or history.
- Native curve and point IDs are execution-local evidence, bound to
  semantic names through observed responses. Never use Python variable
  names or guessed native IDs. Multiple profiles may reuse names;
  references are scoped by contour owner. Auto names are deterministic
  for identical authored topology and independent of dimensions, radius,
  coordinates and placement, but not guaranteed stable after inserting
  or reordering segments. Use explicit labels for durable references.
- Test deterministic naming, explicit/auto collisions, independent
  contours, moved handles, identical Polygon2D and Path2D topology,
  rounding identity preservation and save/reopen native binding.
  S26 establishes straight names and inspection, S27 generated fillet
  names, S28 mixed arc names. No general parameter/property query.


## Decision: ordinal rather than dimension-derived names

Maintainer prefers vertex1, line1, arc1, line2, line3, line4, line5
for the example Start, Right, ArcBy, Left, Up, Left, Close (when
Close creates an actual line). Use independent counters per entity
kind. Right/Left/Up/Down and LineTo/LineBy share the line counter.
An existing closing endpoint must not create a zero-length segment
or consume a line number. Changing a dimension, including future
parameter values, does not rename existing authored segments.
Retain explicit labels for references that must survive topology edits.

The alternative start_0_0 / right_60 / arc_by_5_10_0_20 was considered
and rejected as the default because it couples names to dimensions
and authored syntax and complicates expression and collision handling.
Do not implement that alternative. The remaining name= versus id=
spelling, corner-generated labels and inspection details remain open.
