# Change 0057 — S34 explicit extrusion profile selection

> Public pattern signatures are superseded by approved [change 0059](0059-pattern-api.md).
> Earlier native evidence remains valid; the internal IR and lowering are unchanged.

Status: implementation direction approved in S33–S37 roadmap on 2026-12-01.
Detailed contract below is the implementation proposal; qualify before merge.
S33 accepted on dev at 9dfb710c. Native feasibility run 46743892053
passed all 136 backend tests; exact nested outer/disk/both point selections
retain correct volume after diameter edit and save/reopen. S34 candidate #165.

## User contract

Keep profiles= on Sketch.extrude(), distinct from sketch geometry suppression.

```python
with Sketch("Plate") as sketch:
    Rectangle2D(60, 40)
    Circle2D(d=8)
    Circle2D(d=8).move(x=20)

model = sketch.extrude(10, profiles=[(-20, 0), (0, 0)])
```

A fixed XY point picks the exact native closed region containing it. The
first point picks the outer region including its hole loops, the second the
inner disk. Use profiles=None for all regions. Reject empty, repeated and
non-finite point requests. Let the native kernel decide containment and
boundary ambiguity; do not implement a planar kernel. Native SolidCraft
0.50.0 solid.extrude accepts {"point": [x,y]} and stores the selected region
by boundary curves. Test actual volume and exact loops in nested contours
and disjoint regions, including parameter edits and save/reopen.

Pattern selection:

```python
model = board - sketch.extrude(
    through_all=True, profiles=grid.select([(0, 0), (8, 6)])
)
model = board - sketch.extrude(
    through_all=True, profiles=grid.exclude([(0, 0), (8, 6)])
)
```

Initial scope is one rectangular single-circle pattern. Initial zero-based
indices are determined from observed local grid positions, not native return
order. A selector belongs to its original Sketch and operation; reject
cross-owner, repeated/out-of-range indices and empty result. select includes
only those initial instances. exclude selects the remaining initial instances
of that grid, not unrelated sketch geometry or newly created native copies.
Both are fixed curve selections, not dynamic instance suppression. Reuse S33
observed grid binding if available; do not author N circles or repeat pitch
calculations. Circular/multi-curve indexing requires a separately proved
mapping. Distinguish suppression from selection even when initial volumes match.

For SolidCraft exact curve selections with holes use the native loops form
when required, rather than flattening every boundary into an independent
region. Existing Boolean2D internal selection behavior remains compatible.
No exact_regions switch: public point picks have one exact-region meaning.
No native IDs/indices in public API. No mixed point/pattern selector union
until a concrete need is reviewed.

## Evidence

Production baseline 538faa7e999b5b40c111d1a7c105bbceb15c7ce5 supports
profiles=[(x,y),...] and exact_regions. New explicit region semantics should
preserve exact_regions=True intent, not silently use the old whole-loop
selection convention. S33 probes #156 showed native all profiles follows
pattern count 63→77→49; explicit subset stays 61 on expansion and may fail
when a selected curve is deleted. This limitation belongs in public docs.
If no valid region is found, retain native diagnostics with source location
and selected points/semantic indices. Never reselect an unrelated region.

## Implementation and tests

- Neutral IR: optional typed selection (points or owner-local pattern
  reference/indices), persisted in extrusion; no change to default IR
  serialization. Validate selection belongs to exact source.
- Backend plan: keep selection separate from existing internal material
  boundary selection. Resolve pattern instance IDs using native observed
  mapping; point selections pass native exact pick records.
- Native: outer annulus only, disk only, outer+disk, two disjoint regions,
  MFT select/exclude, pitch and count edits, save/reopen and native errors.
  Verify loop/hole identities and volume. Keep all-profile history associative.
- Docs and examples: distinguish profile exclusion from pattern suppression;
  explain fixed selection after count change.

REQ-002/008/012/013/014/021/024/027. No configuration rules, no synthetic
geometry or automatic repair. Qualify against accepted S33 before merge.
