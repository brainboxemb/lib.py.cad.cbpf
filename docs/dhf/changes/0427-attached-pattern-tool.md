# Change 0427 — Ordinary attached extrusion pattern tool (S159)

Refs #483, #995, #1011; S158 permanent and immutable archive verified.
Maintainer's 2026-12-13 10:40 UTC continuation after the concrete S159
proposal is interpreted as approval of this bounded implementation.
Public behavior extension; no signature, neutral IR, serialization,
runtime or production SCPF changes. Pinned production SCPF
bd9f4a4749c72be115eec78637ebf75667770cb1 does not establish this contract.

## Intent

```python
with Sketch("Mounting post", plane=enclosure.face(Faces.INNER_BOTTOM)) as post:
    Circle2D(d=6).move(-39, -24.5)
    Circle2D(d=2.5).move(-39, -24.5)
standoff = post.extrude(4)
posts = standoff.rectangular_pattern(count=(2, 2), spacing=(58, 49))
enclosure = enclosure + posts
```

Immediate join of an exclusive unnamed unannotated, unshifted extrusion
from a sketch on the exact current receiver Face. Positive one-sided
extent; editable height. One rectangle or two concentric circles with
literal centers and strictly ordered literal diameters. No taper,
profile selection, projection, independent sketch pattern, dimensions,
sketch rotation/origin or other profile families in this first scope.
Default rectangular pattern directions X/Y, start alignment, no reversal
or omission. Count one retains an editable repeat. Existing cylinder
tool support, independent body patterns and explicit applied alternatives
unchanged. No migration needed. No separate feature selection of this
composite Boolean. Other source types, cuts and arbitrary historical
supports remain outside this extension.

## Ordered work

1. Reuse S158 ownership preflight; verify exact later face support does
   not count as another material path. Validate attached source and
   profile subset before realization. Extract the existing applied
   face-extrusion emission; preserve existing direct Boolean guards.
   Observe exact seed feature and use existing emit_pattern. No synthetic
   authored shape, temporary body, Combine or topology classifier.
2. Source tests for plan equality, original IR, count one, subsequent
   face cut, and explicit refusal of unsupported cases/independent uses.
3. Neutral adapter and public component geometry tests with independent
   volumes, bounds, sections and actual feature identity. Include
   rectangular plate and rounded shell annular posts, later front-port
   cut, height/wall/count/pitch edits and reopening. No relaxed gates.
4. Update specifications, verification, API, CHANGELOG and plan.
   Full Ready, owner integration, permanent primary and archive.

Existing explicit applied route #995 49026984261 proves annular floor
and count edits; #1011 49093928720 proves subsequent actual Pi front
ports and saved edits. S158 49093637104 passed 1786 unit, 479 integration,
539 tooling and 720 SolidCraft tests; snapshot 119ffbf18 tree
644972c4f266762ab66e43d0a1186fd3afe666f9 matches accepted DEV.
Symbolic primitive placement (#475/#1014) and non-default alignment
(#1011) are separate extensions; not implemented here.
