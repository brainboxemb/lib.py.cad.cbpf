# Change 0060 — Prioritize practical solid edge modifiers

Status: maintainer requested roadmap reprioritization 2026-12-02.
Concrete modifier and edge-selector API is a design proposal, not yet
approved for implementation. No production changes.

## Rationale

The current foundation is sufficient to construct many simple bodies.
Do not keep deepening parameter publication and symbolic anchors before
providing common basic CAD operations. Complete S35 patterns and explicit
named feature references, then focus on solid fillet and chamfer.

| Step | Scope |
| --- | --- |
| S35 | Native shape patterns and named feature references |
| S36 | Solid fillet and minimal shared edge selection |
| S37 | Solid chamfer using the same selectors |
| S38 | Parametric anchors (previously S36) |
| S39 | Component parameters (previously S37) |

Only future steps are renumbered. S38/S39 remain planned; review their
priority after S37, with practical model needs as the deciding factor.

## Candidate public API and compatibility

Production Forge at 538faa7e999b5b40c111d1a7c105bbceb15c7ce5 already
provides Shape.fillet(radius, *, edges=Edges.VERTICAL) and
Shape.chamfer(distance, *, distance2=None, flip=False, edges=Edges.VERTICAL).
The previous API also supports Edges.from_faces, named profile and vertex
selectors, cardinal box-edge selectors and XYZ picks. Do not copy all of
that complexity without use cases.

Candidate examples for review:

```python
model = Box(80, 50, 15).fillet(3, edges=Edges.VERTICAL)
model = Box(80, 50, 15).chamfer(1, edges=Edges.from_faces(Faces.TOP))
```

Review explicit edge selection, clear shared selector semantics, practical
box edges, face boundaries and circular hole rims first. Establish which
selectors can bind actual native edges reliably after edits and transforms.
No general topology engine or guessed edge identities. Preserve simple
parameterized radius/distance and native history. Review unequal-distance
chamfer separately as part of S37, based on a concrete model need and
native evidence. S27 concerns 2D corner rounding, not these solid operations.

## Evidence and design impact

REQ-002/008/012/013/021/024/027. Prepare native proofs using simple plates,
boxes and drilled plates. Check actual edge selection, geometry/volume,
invalid radius/distance diagnostics, parameter edits and save/reopen.
Reuse the observed topology binding from S24 and the qualified native
feature identity mechanism from S35 where appropriate. Avoid duplicating
selectors across fillet and chamfer. Document practical public examples
and compare production compatibility before implementation.
