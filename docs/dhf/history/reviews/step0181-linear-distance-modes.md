# S181 — Complete linear distance modes

Accepted 2026-12-16. Change 0450, #1111.

## Functional result and compatibility

The four SolidCraft distance choices are now exposed through the existing Shape and Sketch linear
pattern methods. The ordinary signed count-spacing and count-extent
forms remain compatible. Applied feature omission retains its logical
slot with count-extent and the new modes. Observed nonuniform Sketch
profile selection retains exact curve identities. Automatic suppression
remains limited to the existing count-spacing contract.

The implementation extends the shared neutral quantity owner, existing
row field serializer, initial cardinality and observed grid binding.
There is no new operation hierarchy or separate distance translator.
The strict dependency inventory records one exact additional import
from backend pattern alignment to neutral station ordering. Existing
material and occurrence paths remain unchanged.

## Verification and release evidence

| Check | Evidence |
| --- | --- |
| Candidate | 190f3eb0b05e39d8c2607016f815b7682428aa93 |
| Focused | 49757824757, 2530 unit and 17 SolidCraft cases passed |
| Full Draft | 49758229555, passed, 398.9 s |
| Ready | 49759986436, exact reuse validated in 52.1 s |
| DEV | b1b94d80b6e1274c4bda8dd71e7106bc915c394d |
| Permanent | 49760495303, fresh qualification passed, 413.5 s |
| Evidence | fcc1da624fa2cf5ad09b4286beb3b2cf45531f29 |
| Archive | snapshot/step0181, bcbf6ba32c94c8e54b72ed9b5725ff78dab5bb50 |

2530 unit, 504 source integration, 539 tooling, seven architecture
and 927 executed SolidCraft cases passed in the full qualification.
The permanent manifest identifies exact merged source with all five
gates passed. Independently fetched archive tree
708a3f743d901c3161694dcbb5ede07e44e0ae94 equals the exact accepted
DEV/Ready tree; the archive parents link S180 and accepted S181.
All publication jobs passed.

## Execution efficiency and improvement

### Historical performance comparison (19 December 2026)

This retrospective uses the published permanent [S180 manifest](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0180/manifest.json) and [S181 manifest](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0181/manifest.json), with the corresponding backend JUnit inventories. It does not replace the original acceptance.

| Measurement | S180 | S181 |
| --- | ---: | ---: |
| Full qualification (s) | 427.0 | 412.5 |
| CAD phase (s) | 342.6 | 329.9 |
| CAD cases | 910 | 927 |
| CAD workers | 4 | 4 |
| CLI launches | 1057 | 1057 |
| Tooling (s) | 38.5 | 37.8 |
| Unit (s) | 13.2 | 13.3 |
| Source integration (s) | 4.1 | 4.0 |

The permanent qualification changed by -14.6 s, of which the CAD phase changed by -12.7 s. The measured CAD inventory changed by 17 cases and the launch count by 0. These are separate hosted executions, not a controlled benchmark; overlapping check durations are not additive. The permanent result does not establish active work time or causation. See the [review index](README.md) for the comparison convention.

**CAD workload by exact JUnit identity.** 910 common cases: 1171.6 → 1131.9 summed case-seconds; 17 added identities (14.2 s), 0 removed (0.0 s). Median matched-case time ratio 0.99 across 902 cases lasting at least 0.1 s in both reports. Largest added-identity module costs: `test_adapter_linear_extent` (9 cases, 9.0 s); `test_adapter_pattern` (8 cases, 5.2 s). These are [predecessor](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0180/tests/backend.xml) and [current](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0181/tests/backend.xml) case observations, not parallel wall time or proof that renamed cases added new coverage.

Early runs failed formatting; one strict layer inventory assertion
identified the new shared neutral import. Corrections retained the
assertions and gates. Focused feedback preceded full acceptance.
During CI the two-direction design and independent test oracles were
prepared, and finite extrusion ownership was inspected. Ready reused
the exact successful Draft; permanent ran fresh qualification.
Exact active work time and avoidable waiting were not independently
measured. Parked #1097 is superseded by this change; retain research
and old branch history without merging it. Next bounded package is
independent rectangular distance choices; extrusion and occurrence
scope remain separate. No runtime or MAIN change.
