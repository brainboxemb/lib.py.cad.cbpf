# Change 0033 — S13 independent solid roots and result cardinality

Status: maintainer approved implementation of the S13 scope on 2026-12-01 (#73); exact syntax below is a proposed implementation choice, review with candidate. S12 candidate run 46603042365 passed and PR #72 merged to dev. Permanent publication is a separate check.

## Public intent

```python
from forge import Box, Cylinder
base = Box(60, 40, 10)
pin = Cylinder(d=10, h=30).move(x=40)
model = (base, pin)
```

A nonempty tuple or list of solid Shape values is an ordered collection of independent roots, not a Boolean or Component. A single existing Shape, Sketch or Shape2D remains accepted unchanged. Mixed or nested collections, empty collections and non-Shape items are rejected. No implicit collection from module locals. The tuple/list is ordinary Python, not a public wrapper. Compare production collection conventions before claiming compatibility.

## Execution

ModelIR already owns an ordered tuple of objects; no new model wrapper or IR node. ShapeTranslator appends each root into one command plan and records root result indices. Preserve the existing single-root translate interface for tests. The native backend tracks observed identities for each command as a tuple, and binds only a single live identity when a command requires a target/tool. A final root may have zero, one or several surviving bodies. An operation on an empty or multi-body operand fails with an explicit unsupported diagnostic until there is a qualified policy. Primitive creation still requires one new body. Native response deltas must be consistent with previously observed body identities; unrelated roots must survive. No predicted replacement identities. Native empty/split outcomes must be observed before claiming support; do not emulate geometry or fabricate native success.

## Acceptance

Prove ordered roots and single-root compatibility at frontend/IR; two disjoint and overlapping independent primitives, unchanged cut, empty intersection, split cut; exact connector deltas and malformed identity rejection. Native geometry/count/volume/bounds and save/reopen, independent evidence. If runtime rejects empty or split, record limitation rather than weakening checks. Preserve all prior step examples and active-step qualification. No components, occurrences, general planar regions or production changes. Carry #44 until all required cases qualify. Later component copies retain production copy() semantics.

## Design impact

REQ-009 first concrete proof; REQ-011 result cardinality extension; REQ-014 observed identities remain runtime-only; REQ-016 deferred. Frontend/IR stay backend independent. No extra manager or registry. Snapshot S12 remains unchanged.
