# Change 0406 — Standalone extruded lettering (S140)

## Existing situation

Text2D creates editable text in a sketch. The current backend allows one
text entity on a planar face for raised or engraved lettering. A sketch
on an independent plane is rejected by both sketch and extrusion
translation. The body response validator also requires exactly one new
body for ordinary extrusion, whereas a word can have several disconnected
material regions. The existing execution ledger already retains multiple
terminal body identities, for example after whole-body patterns.

## Proposed behavior and usage

```python
from cbpf import Plane, Sketch, Text2D

with Sketch("Letters", plane=Plane.XY) as text:
    Text2D("HELLO", height=20, font="DejaVu Sans Bold")

model = text.extrude(3)
```

This example defines five independent letters with a 20 mm capital height
and a 3 mm extrusion thickness. It requires the S140 change; existing
S139 rejects the sketch during backend translation.

Use the current signatures and default font, character restrictions,
baseline position and parameter expressions. Support one text entity on
a standard sketch plane, finite one-sided extrusion in either direction,
and separate closed solids for disconnected material regions. Preserve
inner letter openings and the editable sketch. Support saved height,
position and extrusion thickness edits. Existing face-attached join and
cut behavior must remain unchanged.

The independent lettering is a terminal result. No new public body-group
API, individual letter operations, artificial backing, text layout engine,
font format, multiline or Unicode expansion, mixed geometry, text on a
curve or new infrastructure. Use one sketch and one extrusion. Place text
with its sketch coordinates rather than moving the resulting group.
An explicit single body name or subsequent single-body operation is not
part of the standalone text scope.

## Production comparison

Pinned SCPF stable bd9f4a4749c72be115eec78637ebf75667770cb1.
The production public exports do not include Text2D. Preserve the existing
CBPF editable text entity and signed sketch extrusion interface.
Standalone text extrusion is a CBPF capability extension, not a production
parity claim. Existing models require no migration. Production Forge is
unchanged.

## Implementation and verification

| File / owner | Intended change |
| --- | --- |
| Text sketch and extrusion translators | Admit the independent standard-plane sketch for finite extrusion; retain existing restrictions for unrelated operations. |
| Sketch executor and text region selection | Reuse the current observed text identity and outer material loop selection. Do not select letter openings as material. |
| Solid executor and body response validation | Verify one new closed body per observed disconnected region with exact identities; retain the ordinary single-body rule and existing ledger. Check component membership where applicable. |
| Shape plan | Reject unsupported use of the terminal lettering as a single-body operand or named body. |
| API definitions and example | Document supported standalone usage, limitations and a reproducible example. |
| Existing text tests | Verify single and multiple regions, counters, spaces, detached dots, directions and saved parameter edits; retain attached regression tests. |

First run a focused SolidCraft case to determine the actual result of
one extrusion selecting all outer letter boundaries. Inspect the returned
feature and body identities, geometry and editable text. Use the existing
test runner. If SolidCraft cannot create the requested bodies in one
operation, record the exact limitation rather than inventing a workaround.

Acceptance: independent body inventory, measured bounds, volume from
material area times depth, open counters, spacing, positive and negative
directions, save/reopen and parameter edit checks; full primary and Extended
checks; current API example and evidence; owner-authorized integration and
immutable S140 snapshot.

## Status

Approved by the maintainer on 2026-12-12. S140 replaces the previous
provisional position in the plan; former S140/S141 proposals move to
S141/S142. Issue #944, PR #945. Implemented; focused verification passed.

Focused run 48953521382 on 9ce49cd0: 1,465 unit, 475 source integration,
and 18 SolidCraft cases passed (77.7 s total, 13.9 s CAD). One editable
HELLO sketch and one extrusion yielded five closed bodies, 3 mm thick,
with an open O and total measured volume 2,874.630167 mm³. Single-letter,
detached-dot, spacing, all three standard planes, negative extent, saved
parameter edits and the existing attached lettering cases passed.
Additional multiple-opening and component-ownership coverage precedes the
full Ready verification. No merge or snapshot has been requested.
