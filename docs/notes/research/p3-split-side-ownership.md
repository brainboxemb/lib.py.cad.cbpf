# P3e follow-up — Oriented partition result ownership

2026-12-14. Research/design only; do not activate a dependent numbered
step until S165's permanent evidence and immutable archive are verified.
S165 Ready run 49340599061 accepted a terminal complete partition and
merged as fe3ee09f0051c91aac3b95f0dd2fa18bf2dbd5c8. Refs #1044,
#1030, #1032, #1036 and Change 0434.

## Approved target and distinctions

```python
parts = stock.split(Plane.YZ.move(x=section_mm), keep=Keep.BOTH)
left = parts.negative
right = parts.positive
```

A side is the intersection of the authored material with the respective
oriented half-space, potentially containing multiple disconnected solids.
It is not the first or second result in a list. A side reference is not
a request to delete the other side. Retention and downstream operand
selection are different demands.

Candidate authoring rules for the follow-up:

- The partition has one exact producer and two disjoint result roles.
  Reading a side reference is non-destructive; repeated reads identify
  the same authored result, not a copied body or another split feature.
- Consuming a side with a downstream operation transfers ownership of
  that side only. Its sibling remains live. Reusing an already consumed
  side as a separate material root must follow the existing exact
  ownership rules; do not duplicate it implicitly.
- Keeping both sides and selecting the complete partition for export
  must preserve the S165 behavior. A model containing downstream side
  operations must account for both sides' final material inventory.
- `Keep.POSITIVE` or `Keep.NEGATIVE` explicitly excludes the opposite
  side from final material, not merely from the Python return value.
  Explicit model selection of an individual side requires a reviewed
  retention rule consistent with the existing compiler selection
  semantics; a mere property read must never delete material.
- A scalar downstream operation may bind only a proven stable scalar
  side. A complete-set operation must resolve all current members,
  including members added after saving. No implicit member selection.

## Existing execution owner

The current BodyExecution ledger records a single live owner index for
each observed body. S165 can store all pieces under one index.
Aliasing the same handles under several ordinary result indices is not
compatible with that invariant. A partial transfer from the aggregate
also makes its existing final-root check fail.

The next design must extend the existing ledger's result representation
to support disjoint roles of one producer and an atomic side transfer,
not add another material registry or create a synthetic split for each
side. Planner validation must distinguish producer identity, selected
role, demand (scalar/complete set) and final roots independently of
observed body count. A side reference carries no SolidCraft name or
feature handle in neutral IR. The adapter owns the physical binding.
A repeated side read or a failed transfer cannot mutate the ledger.

## Adapter capability boundary

The pinned SolidCraft 0.61.0 evaluator stores the original body name on
the first positive piece, the first negative piece next, then additional
disconnected lumps. Its SplitBodyParams has no side retention option.
Its RemoveParams is a fixed list of body names. The newer default
branch's keep_name_at is a point-based single-member naming preference,
not a dynamic oriented half-space selector, and is absent from the pin.

Thus a bounded convex two-piece source may support one managed split
and one managed removal of the opposite observed piece. This still needs
saved replay proof: #1036 adds both plane-normal signs and both retained
sides, preserving an independent witness and exact feature identities.
The initial observed count alone cannot establish convexity or stable
scalar sides across valid edits. Do not silently use fixed-name removal
for arbitrary concave stock, since new members can appear on the
discarded side. The complete-set gap #1032 is distinct from #1030
individual logical member identity.

For full dynamic side semantics the engine must resolve the split
producer and oriented result role at each replay, either for retention
or as an operand group. This is a required capability, not a claim that
the current schema supports it. No Python repair, geometry sorting or
name-suffix workaround. Keep the bounded scalar feature and general
side-set contract distinct.

## Acceptance matrix

| Case | Independent observable |
| --- | --- |
| Both sides, no continuation | One split feature, both complete sets, original S165 output |
| Repeated side read | Same producer and role, no extra feature or body |
| One side transformed/cut | Other side and witness unchanged; exact final membership |
| Both sides independently transformed | One partition; two exact subsequent operations, no repeated execution |
| Duplicate/stale side consumption | Explicit rejection, unchanged authored roots |
| Explicit positive/negative retention | Correct side under either normal sign, exact volumes and bounds |
| Plane misses then restored | Explicit split error, restore same feature and side roles |
| Concave 2-to-3-to-2 pieces | Each side's complete current membership, no frozen list |
| Shared definition | Both placed occurrences share edited geometry, poses unchanged |
| Unsupported adapter | Preflight refusal before CAD commands |

Retain fixed-member and fixed-participant counterexamples until the
corresponding general behavior is independently measured. Scale's
stable scalar fixed-pivot implementation does not need to be coupled
to an unproven dynamic side-selector design, but no dependent product
change begins before the S165 permanent/archive boundary.
