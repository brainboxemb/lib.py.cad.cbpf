# S146 final review — Combined applied worktop operations

Accepted 2026-12-12. [PR #956](https://github.com/brainboxemb/lib.py.cad.cbpf/pull/956), [Change 0412](../../changes/0412-s146-combined-worktop.md), #946 and #947.

## Accepted scope

One additional primary public-chain integration case exercises the
existing S141–S145 capabilities together: bottom-anchored 220 × 180 mm
stock, four corner chamfers, a positioned revolved bore cut and its
rectangular pattern, a named diagonal slot cut and upper chamfer,
linear pattern and two feature mirrors. The resulting definition is
also placed as a linked occurrence rotated 90 degrees about Z.

Independent checks establish four bores, eight slots, 20 cylindrical
walls, 20 conical surfaces, 16 sloping planes, volume and exact cap
stations, surface areas and rim lengths. The ordered command inventory
and exact observed feature identities establish that repetitions use
the intended feature groups. Both physical placements retain their
geometry; sampled bevel heights agree at 72 transformed points.
Thickness, pitch and chamfer size edits, edited save/reopen and restored
values pass. No modeling implementation or public/IR contract change,
alternate geometry route, relaxed assertion or new test framework.

## Acceptance evidence

| Check | Result |
| --- | --- |
| Focused [48983698075](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48983698075) | New measured case passed, 10.09 s CAD |
| Ready [48983854264](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48983854264) | 1575 unit, 479 source integration, 539 tooling, 651 SolidCraft cases passed; all gates green |
| Permanent [48984438736](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48984438736) | Same counts, qualification, evidence publication and immutable archive passed |
| Accepted source | `a83d22e711fe6c396de14fe66989fc1622db099e` |
| Evidence | `fa0ea88a1128aba6c53ca2fe2eae117c41b28aa5` |
| Immutable snapshot | `snapshot/step0146`, `dddcf95ac88626672de7df427291d2bd9f04e147` |
| Tested merge, accepted source and snapshot tree | `27667ff6c65ba33b6c0e0de403bc5baf051f72c0` (exact equality independently checked) |
| Extended | [48984946575](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48984946575), independently requested; completion not asserted at primary closeout |

## Execution efficiency and lessons

First cheap run 48983132091 failed formatting; the formatter correction
passed cheap run 48983268570. First focused run 48983435994 selected a
shape as explicit root because the model script used the reserved
global name `model` inside a component. Changing the local name to
`board` retained component ownership and all geometry assertions.
The corrected focused run passed; no product defect was established.

Ready workflow elapsed 304 s (14:10:38–14:15:42 UTC), four CAD batch
containers, 935 CLI launches, 197.8 s CAD batch elapsed. Permanent reuse
was declined by the existing complete-inventory verifier; the fresh
full qualification passed with four workers (105.49–168.25 s),
171.5 s CAD batch elapsed, 24.65 s tooling, 6.41 s unit and 2.47 s
source integration. Parallel timings must not be added. Permanent
qualification and publication ran from 14:16:31 to approximately
14:21:40 UTC. No performance gain is inferred from a single comparison.

During CI, separate research PR #948 was extended with the P2 result
cardinality and ownership review, P3 distance and extrusion extent
review and P4 connected solid fillet, sheet pocket and projection
review. Each distinguishes existing evidence from proposed scope.
Exact productive elapsed and idle time were not independently measured.

## Remaining limits

The actual 46-hole, eight-slot Simple MFT and eleven-placement assembly
are not qualified by this compact case. The catalog maintainer's
later #433 decision (09:28:10 UTC) explicitly defers 1 mm opening
lead-ins and feature mirrors; current catalog geometry retains
0.5 mm dog-hole lead-ins and sharp slots. The 1 mm geometry oracle is
a deferred target, not a released model. Catalog migration and stable
promotion remain separate. The Flex Bench Dog's existing four sketch
fillets are intentional. P2–P5 implementation is not authorized by
this verification-only step.

This documentation closeout does not modify the accepted snapshot.
