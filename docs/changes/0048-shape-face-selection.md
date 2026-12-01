# Change 0048 — Shape face selection (S24)

Status: approved for implementation 2026-12-01 (#121). Maintainer
approved the vocabulary, Shape-only receiver and continuation through S25.
Use the conservative owner-local unique-match policy below.

## Public API

```python
from forge import Box, Faces

plate = Box(60, 40, 10)
face = plate.face(Faces.TOP)
```

Reuse the production enum unchanged: TOP (+Z), BOTTOM (-Z), LEFT (-X),
RIGHT (+X), FRONT (-Y), BACK (+Y). No aliases, diagonal selectors or
Anchor reuse. Export Faces as a geometry value. Shape.face returns a
typed, immutable neutral reference to source intent and cardinal selector,
not a native face index or eager query. It does not change authoring roots.

Component and Occurrence have no face method in this proof: their
definitions can contain several bodies, and occurrence topology requires
explicit body identity and placement path. Keep existing shape.top,
on(), attach() and align() construction-datum semantics unchanged.

## Selection policy

Match the outward planar normal in the owning component's coordinate
system, not global axes of a placed occurrence. Require exactly one
candidate; report missing, ambiguous or unavailable pick point rather
than guessing the largest/highest face. For a rotated body, its authored
top datum may differ from the actual owner +Z-facing surface.
Defer arbitrary normals, point selectors, curved faces, collections and
cross-owner queries. The production selector chooses the largest matching
planar face; this is a deliberate semantic difference to review.

## Native proof

Use SolidCraft 0.50.0 model.faces with the observed realized body name.
Check response identity, planar normal, observed index and native pick
point; never use the centroid as a pick or persist backend identifiers
in the IR. Test all six normals on a box, translation, Boolean result,
rotated box, multiple candidates, no candidate, invalid native response,
and same-owner placement. No duplicate body realization or synthetic
geometry. Expose no independent public query service. S25 provides the
first consuming modeling operation. REQ-002/012/014/005.
