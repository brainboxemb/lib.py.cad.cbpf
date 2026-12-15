# Change 0441 — Independent oriented Split results (S172 candidate)

Refs #1044/#948. S171 accepted and archived; maintainer continuation
2026-12-15 10:41 UTC follows the previously approved side-access target.
No change to the P4/P5 order or to #1082.

## Public objective

```python
from cbpf import Box, Plane

parts = Box(20, 8, 6).split(Plane.YZ)
left = parts.negative.move(x=-15)
right = parts.positive.move(x=15)
```

The two oriented material roles share exactly one authored partition.
Access itself does not change geometry. The first consuming Move must
preserve the untouched sibling; subsequent reads refer to the same
original role and cannot silently regenerate consumed material. Initial
scope is the existing qualified exclusive Box/relative Move source
family, complete partition, and ordered relative Move only. The model
must account for both sides in one contiguous owner-local solid group.
Cross-group material scheduling is deferred. A single explicit model selection that
drops a sibling or resurrects the consumed aggregate is refused; use
the existing Keep modes for explicit removal. Existing complete Split
with no side selection keeps its exact representation and behavior.
General concave role membership, other consumers, datums and empty
roles remain deferred. No external runtime or production change.

## Ordered work and evidence

1. Neutral typed side reference to the exact shared producer, retaining
   orientation and dependencies, with owner-local deterministic inspection
   identity. Validate both roles and exclusive producer/source use,
   reject duplicate roles, aggregate overlap, foreign ownership,
   incomplete material accounting, annotations and other consumers.
   Test independent identical producers and literal/parameter Move.
2. Integrate with existing authoring root scope and compiler. Read-only
   access and atomic material transfer; reject stale and incomplete
   selection. Test implicit roots, owner boundaries and source equivalence.
3. Reuse the measured owner-local producer/role execution ledger
   experiment (#1080). Keep feature indices distinct from material keys.
   Lower one partition, exact two oriented members for role-demanded
   convex scope, managed Move transitions and independent final roots.
   Do not change ordinary complete partition cardinality or wire schema.
4. Qualify public example, both move orders, single moved side, identical
   independent producers, linked definitions, parameter edits and saved
   reopening, invalid plane recovery, unrelated geometry and exact
   feature/owner inventory. Preserve other-adapter refusal.
5. Update numbered changelog before archive; full exact-head Ready,
   owner-controlled DEV merge, permanent acceptance and exact archive.

Production Forge pinned at 0baee90c has no Split contract. Additive CBPF
extension; no existing source migration. This candidate is not accepted
until all layers and measured behavior pass. No broad selector framework
or second ownership registry is authorized.
