# S153 — Integrated Sketch Verification

Date: 2026-12-12 UTC. Change 0419, PR #979.

## Functional result and compatibility

Two independent measured integration cases exercise the existing bounded
related-sketch implementation without changing product source, public signatures
or serialized IR.

- TEST-SKPROJ-MULTIPLE-LINKS: a 10 × 15 rectangle, edited to 12 × 17,
  extruded 2 mm, projects its exact right and top original members into a
  separate receiving circle sketch. Two point-on-curve constraints control
  its center; its independent radius changes from 2 to 3 mm and its extrusion
  is 3 mm in the negative direction. Source volumes 300, 360 and 408 mm³ and
  receiving volumes 12π and 27π mm³ are checked alongside exact source, link,
  curve, point and constraint identities, zero degrees of freedom, independent
  material, saved edits, restoration and reopen. Construction curves remain
  outside the material profile.
- TEST-SKCOORD-INDEPENDENT-ROOTS: a disk centered at (60, 0), radius 5 to 7,
  extruded 4 mm, and an independent XZ crown revolved around Z with radius
  130 to 150 mm retain their exact sketch/curve identities and independently
  calculated volumes through edits, restoration and reopen.

The published session traces independently confirm two sketch creations,
two extrusions and exactly two linked construction projections of original
curves l2/l3 from sketch 1 in the first case; one disk extrusion and one
360-degree crown revolution in the second. There is no duplicate realization
of the source body.

## Verification and release evidence

| Check | Result |
| --- | --- |
| Focused #979 | 49013362038; 1711 unit, 479 source integration, 35 selected SolidCraft; three affected independent module checks passed |
| Full Ready | 49013601113; 1711 unit, 479 source integration, 539 tooling, 686 SolidCraft |
| Tested head | cfad7af7f93d4f08c09647e78d6db1cedbc36cc2 |
| Accepted DEV | 80adec91ac5a3a208325c1bb227b651b0360535b |
| Permanent primary | 49014171986; all layers passed, same counts as Ready |
| Published evidence | 82c113577fa774d61db00f2021abe0ab4ae98ba6 |
| Immutable snapshot | snapshot/step0153, 3ddd986a32575f303e16a972fc55cb25376fc507 |
| Exact tested/accepted/snapshot tree | 6db06cb3d58871b5f5d2259f4a97970834ee0fd4 |
| Independent Extended | 49014847517 passed |

## Execution efficiency and improvement

### Historical performance comparison (19 December 2026)

| Measurement | [S152](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0152/manifest.json) | [S153](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0153/manifest.json) |
| --- | ---: | ---: |
| Full qualification (s) | 280.2 | 308.7 |
| CAD phase (s) | 206.9 | 225.8 |
| CAD cases | 684 | 686 |
| CAD workers | 4 | 4 |
| CLI launches | 999 | 1003 |
| Tooling (s) | 32.4 | 40.0 |
| Unit (s) | 9.0 | 10.8 |
| Source integration (s) | 3.5 | 4.1 |

Qualification was 28.5 s longer; CAD was 18.9 s longer. The CAD inventory changes by 2 cases and 4 launches; inspect the added geometry and replay work rather than treating case count as a cost model. The largest recorded CAD case costs were `test_combined_worktop_saved_geometry` (25.1 s) and `test_native_composed_seat_on_orthogonal_arms` (20.1 s). The timings are from separate hosted executions, not a causal benchmark; counts come from the corresponding backend JUnit inventories. No additional active work or interruption duration is inferred.

**CAD workload by exact JUnit identity.** 684 common cases: 659.5 → 777.4 summed case-seconds; 2 added identities (2.3 s), 0 removed (0.0 s). Median matched-case time ratio 1.15 across 679 cases lasting at least 0.1 s in both reports. Largest added-identity module costs: `test_adapter_sketch_dimensions` (2 cases, 2.3 s). These are [predecessor](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0152/tests/backend.xml) and [current](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0153/tests/backend.xml) case observations, not parallel wall time or proof that renamed cases added new coverage.

Focused verification took 59.2 s (CAD 8.2 s). Full Ready took 203.0 s
(CAD 144.3 s); permanent primary took 309.7 s (CAD 225.6 s). Each full
run used four CAD containers and 1003 CLI launches. Permanent evidence
reuse was declined with "Not an ordinary complete modern primary inventory";
a fresh complete run passed. This is a repeat of the S152 infrastructure
observation tracked in #623, not a reason to bypass any check.

While CI ran, the research branch in #948 was updated with explicit related
sketch public lifecycle/compatibility decisions for review, result-cardinality
and ownership semantics, non-consuming projection dependencies, stable
pattern member identity, and a patterned tool-set design for #483. The separate
applied-operation cut/fillet group problem #975 was also reviewed. No dependent
P3 implementation was stacked on the unfinished step.

## Remaining limits

The accepted P2 sequence S147–S153 is bounded internal implementation and
verification. Public related-sketch authoring, arbitrary transformed/repeated
related sketches, projected arcs/faces/occurrence references, and the actual
Star Knob consumer migration are not delivered. #957 remains open. P3 is next
in the approved program, but exact acceptance scope and any new contract or
step numbering require change-first review. No catalog changes, weakened
checks, or new public modeling behavior in S153.
