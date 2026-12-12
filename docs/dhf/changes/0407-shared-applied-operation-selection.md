# Change 0407 — S141 shared applied-operation selection

| Item | Definition |
| --- | --- |
| Change category | Internal neutral IR and frontend refactoring; no public behavior change |
| Baseline | S140 DEV `e13ef0d45088fe1edb238e3d8f03b99a656af1f3` |
| CAD system | SolidCraft 0.61.0 |
| Change request | #947, P1; prerequisite to #946 |
| Status | Draft; first bounded implementation checkpoint |

## Existing and desired behavior

All four applied feature pattern methods already resolve exact source identity
and normalize groups to timeline order. The frontend and BodyPatternIR perform
the related offset validation separately. The next feature mirror operation
must reuse that contract rather than invent a different selector.

S141 extracts the two directions of this shared contract into the existing
neutral receiver-history module. This is intentionally a small step with
unchanged public signatures, supported geometries, IR wire format, legacy
named/singular selectors, error diagnostics and backend behavior.

```python
from cbpf import Box, Hole

plate = Box(120, 100, 10)
hole = Hole(d=8).on(plate.top, x=20, y=15)
cut = plate + hole
beveled = cut.chamfer(1, edges=[(24, 15, 5)])
model = beveled.linear_pattern([beveled, hole], count=2, spacing=20)
```

The existing and required result is a pattern with the exact selected cut
and chamfer in timeline order, serialized as `operation_refs: [1, 0]`
within the existing `body_pattern` geometry. The source order supplied
by the designer does not alter execution order.

## Neutral IR specification

- Convert a nonempty tuple of exact eligible ShapeIR snapshots on one
  receiver spine into distinct descending offsets (newest = 0).
- Resolve a nonempty tuple of distinct nonnegative integer offsets back
  to the exact original snapshots, in timeline order. Reject bool,
  negative, out-of-range, duplicate or ineligible references.
- The eligibility policy belongs to the calling operation; identity
  resolution never traverses an independent body boundary or tool history.
- Keep existing BodyPatternIR group minimum of two, existing mutually
  exclusive selector fields and singular/legacy serialization. The
  shared neutral selector also supports singleton references for S142.
- No new public feature mirror or recursion support in S141. No new
  classes, registry, CAD protocol or test framework.

## Production comparison

Pinned SCPF stable `bd9f4a4749c72be115eec78637ebf75667770cb1`
uses a Shape or list of Shapes for rectangular/circular feature selection.
Keep CBPF's existing public pattern contract and semantics unchanged.
This is internal preparation, not a production parity or new CAD
capability claim. No model migration. Production Forge is unchanged.

## Implementation and verification

1. Add direct unit cases to the existing receiver-history tests for
   round-trip selection, singleton, invalid offsets, duplicate identity,
   unrelated equal geometry, owner boundary and operation eligibility.
2. Extract normalized offset encoding/decoding into the existing neutral
   history module. Use it for grouped frontend and IR pattern selection.
3. Keep the existing public pattern tests (including all four modes,
   named/legacy formats, alias rejection and ownership) and backend
   translation tests unchanged; run the normal current-head checks.
4. Integrate only this bounded step after required checks and owner
   approval. Preserve the accepted snapshot and permanent evidence.

Future P1 target examples (including the 20-case test-first draft) remain
in #948; only tests applicable to this step enter the active suite.
S142 adds direct feature mirror, S143 recursive repetition, S144
multi-command and additive groups; existing integrated consumer verification
moves to S145. Each dependent step starts after acceptance of its predecessor.
P2–P5 remain separate. No all-or-nothing implementation branch.

## Draft verification

Focused run 48964989668 on `6e462692` passed lint, formatting, types,
architecture, public API and composition contracts, all 1,483 unit cases,
and the documentation contract. The first run 48964866793 failed only the
formatter; its exact changes were corrected without changing assertions.
No CAD execution occurred in this focused run. Full current-head checks,
owner-authorized integration and permanent evidence remain outstanding.
