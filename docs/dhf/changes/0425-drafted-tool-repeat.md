# Change 0425 — Repeat applied Draft tools (proposed S157)

Refs #999, #1005, #1007, #1008 and S156 / Change 0424.
S156 source merged via #1006 at 95e11a46, full Ready 49086888851
passed. Do not start implementation until its permanent primary
evidence and exact immutable snapshot are verified.

## Objective and public contract

Use the existing same-receiver applied feature APIs with a detached
drafted tool. No new public methods, arguments or selectors:

```python
arm = arm + key
arm = arm.linear_pattern(key, count=3, spacing=20, direction=Axis.Y)

base = base - cutter
base = base.linear_pattern(cutter, count=3, spacing=20, direction=Axis.Y)
base = base.mirror(Plane.YZ, source=[cutter, base])
```

Here key and cutter are independently authored finite solid
Draft results, not references to separate Draft features in the
receiver history. Repeat the material effect of the exact consuming
Combine, not the standalone tool extrusion or Draft. Include the
original cut and its own generated repeat members once when mirroring.
The original receiver and its named parameters remain editable.
Preserve existing frontend ownership, neutral IR serialization, body
pattern semantics, existing additive rectangle cases, and legacy cut
patterns. No migration of existing models. Pinned production SCPF
bd9f4a4749c72be115eec78637ebf75667770cb1 does not have selected-face
Draft; this is a CBPF capability extension, not a change to SCPF.

First scope: immediate, single-source linear join of one direct
drafted box or S156 straight-contour extrusion, and a standard YZ
feature mirror of exactly a direct drafted cut and its immediately
following linear repeat of that cut. Use original-inclusive counts,
authored pitch, start alignment and non-reversed order; verify
count one and count restoration. Non-default alignment, reversal,
omission, other mirror planes or broader composite histories require
evidence before claiming support for the new source subset. Existing
supported cut patterns, including their other alignment and omission
modes, are unchanged. No general detached Combine permission,
whole-body pattern consumption, arbitrary additive group, standalone
Draft repetition, ordinary Shape-pattern Boolean (#483), fillet
workaround, runtime upgrade, catalog or production edits.

## Architecture and evidence

#1007 run 49087082202 passed both direct SolidCraft witnesses. The
actual observed Combine name supports linear join replay; the cut
and its actual pattern name support grouped reflection. Stock remains
one closed body, with analytic volume, three interior X sections per
station, both flanks, angle and count edits, restore and saved reopen.
Do not infer that every Combine has the same capability or result.

The neutral IR already represents the exact applied sources:
`operation_ref` for the additive join, legacy `source_step` for the
cut, and ordered `operation_refs` for the mirror. No neutral changes
needed. The planner already has the consumed-tool result and exact
receiver ancestry. Extend only the two narrow eligibility checks.
For the join require a direct Draft tool and one actual consuming
Combine step, with exact target and separate tool, on the receiver
spine; do not authorize any other separate-tool span. For mirror
require exactly the cut and its immediate pattern and confirm that
the latter references the former's exact one-feature span. Reuse
the existing feature binding, timeline.inspect, ledger and response
validators; the tool must be consumed and the receiver must be one
live body before repetition. Do not mark Combine as an always-single
result or weaken its variable-result validation. Failed operations and ambiguous material inventories remain explicit
failures. Disconnected material represented under a single body identity
is not established; no new connectivity classifier is introduced.

## Ordered work and acceptance

1. After S156 permanent and archive, implement the bounded neutral
   plan eligibility with no new public classes. Source tests show
   actual Combine/Pattern indices, exact receiver/consumed tool,
   both mirror source orders and the same canonical ordered span.
   Reject unqualified earlier join, grouped arbitrary tool,
   non-linear repeat, foreign, copied and unrelated selected
   operations. Preserve previous refusal tests.
2. Execute both cases through the real CBPF adapter, not raw commands.
   Measure one closed receiver, exact feature names, consumption,
   analytic section coordinates, unchanged outer bounds, count
   3 to 2 to 1 to 3, angle/pitch edits and save/reopen. If an initial
   count-one case refuses, record the limit rather than claim support.
3. Execute public named Path2D two-flank socket and four-face key
   examples on representative material receivers. Verify the actual
   negative offset, source dimensions, count and angle changes, all
   repeated/mirrored sections and independent volume. Retain the
   original side geometry; compare nominal mating sections separately.
   No whole clamp or physical fit claim without assembly verification.
4. Update API limits, specifications, backend support, CHANGELOG
   and examples/tests. Complete full Ready, owner integration,
   permanent primary and immutable archive before a dependent step.
   Do not weaken existing assertions or gates.

S156 permanent 49087586010 and immutable snapshot a346174f verified;
Extended 49088211146 passed. The maintainer's 2026-12-13 continuation
after the explicit remaining join/mirror work is interpreted as approval
for this bounded existing-syntax change only. #1008 run 49088152564
also passed initial count one and three, angle/count/pitch edits and
actual component-local Path2D profiles. The bounded implementation followed in #1010.

## Accepted checkpoint

Full Ready 49089236127 passed. Owner-policy integration of #1010 at
f4afab58d50e6e6e215055a12d55da35410c4dcf has the same tree as the
tested merge. Permanent primary 49089796261 passed and published
ce63312a31689e992d1bbedc8c94fa58fbe614f9; immutable snapshot
7cde17ecd24600ff372ee3808ff864babefd1994 matches tree
d95016e0aaf3d844ffff8b3156251485523dd9c5. All 709 SolidCraft cases
passed. [S157 review](../history/reviews/step0157-drafted-tool-repeat.md).
