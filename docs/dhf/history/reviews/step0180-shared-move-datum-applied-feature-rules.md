# S180 — Shared Move, datum and applied feature rules

2026-12-16 UTC. Change 0449, PR #1108, audit #1098 R5.
The inventory is complete. This step addresses the three concrete
remaining duplicate decisions in the existing object model.

## Accepted architecture and behavior

- ShapeIR.translated and direct BodyMoveIR now use the same
  `_requires_ordered_literal_move` classification and
  `_move_partition` source validation in ir/shape.py. Primitive
  placement, ordered composite Move, symbolic offsets and selected
  Split-side identity retain their distinct meanings. Both authoring
  paths reject terminal joint and unresolved complete partition
  references. No new continuation family is admitted.
- `_has_extrusion_datum` and `_extrusion_datum` share
  `_rigid_datum_operation` for the existing Move/Rename/Rotate
  history classification. The actual origin/basis calculations and
  join, loft and primitive boundaries remain specific. Unsupported
  symbolic angular orientation remains an explicit refusal.
- Pattern and feature Mirror planning use the same
  `has_applied_feature_targets` predicate next to the existing
  exact span resolver in translators/plan.py. It requires a bound
  target and no tool except the separately validated consuming index.
  The drafted join pattern and drafted cut-row mirror retain their
  own eligibility and material checks; neither substitutes another
  target for a selected result.

No public signature, command schema, new mode, runtime version,
dispatcher or generalized topology hierarchy. The actual pre-formatter
product diff reviewed on #1108 was four files, +104/-95 lines.
The goal is one decision owner, not a smaller source at any cost.
Sixteen new unit cases cover literal/symbolic Move, terminal material
refusal, retained identity, independently expected rigid datums,
unsupported normals/angles and exact applied target/tool eligibility.

R5 implementation is accepted for these concrete duplicated rules.
The remaining source-family restrictions and geometry-specific datum
support are not generic composition promises. The closing verification
of R1–R5 is separate from the numbered step; #1109 adds tests of the
existing signed Sketch replay contract without modifying S180's product.

## Exact acceptance

| Check | Result |
| --- | --- |
| Candidate | e024af8e028636cd217a0d7545e4a5b62aacadfd |
| Focused | 49741867621, passed |
| Full draft | 49742108354, passed, 307.7 s |
| Ready | 49745322845, passed |
| Merged DEV | 30c25f2f85e967483903d9564f75a2e85afe4b3c |
| Permanent | 49745636036, qualification and archive passed, 428.3 s runner report |
| Evidence | 96c108b5ca14b86a1100b9aff2b1b1ee40d015de |
| Archive | snapshot/step0180, 394bbe8a18ffc9afa9f3d2b629b65e8eb5b18efe |

2485 unit, 504 source integration, 539 tooling, seven architecture
and 910 SolidCraft cases passed (4445 across these categories).
The permanent manifest identifies the exact merged source with every
gate passed. Independently fetched source and snapshot trees match
(dafe9ddbb0cbbbdab389390e8a2fb28792bf46fc); the archive links S179
and the accepted S180 source. Neither snapshot nor evidence is changed.

## Efficiency and follow-up

### Historical performance comparison (19 December 2026)

This retrospective uses the published permanent [S179 manifest](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0179/manifest.json) and [S180 manifest](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0180/manifest.json), with the corresponding backend JUnit inventories. It does not replace the original acceptance.

| Measurement | S179 | S180 |
| --- | ---: | ---: |
| Full qualification (s) | 379.1 | 427.0 |
| CAD phase (s) | 301.7 | 342.6 |
| CAD cases | 910 | 910 |
| CAD workers | 4 | 4 |
| CLI launches | 1057 | 1057 |
| Tooling (s) | 34.8 | 38.5 |
| Unit (s) | 12.0 | 13.2 |
| Source integration (s) | 3.7 | 4.1 |

The permanent qualification changed by 47.9 s, of which the CAD phase changed by 40.9 s. The measured CAD inventory changed by 0 cases and the launch count by 0. These are separate hosted executions, not a controlled benchmark; overlapping check durations are not additive. The permanent result does not establish active work time or causation. See the [review index](README.md) for the comparison convention.

**CAD workload by exact JUnit identity.** 910 common cases: 1033.3 → 1171.6 summed case-seconds; 0 added identities (0.0 s), 0 removed (0.0 s). Median matched-case time ratio 1.14 across 899 cases lasting at least 0.1 s in both reports. These are [predecessor](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0179/tests/backend.xml) and [current](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0180/tests/backend.xml) case observations, not parallel wall time or proof that renamed cases added new coverage.

S180 started from merged S179 while its permanent qualification ran,
and Ready was requested only after the S179 archive was verified.
The initial source run 49741723199 stopped at formatting; the correction
fc50f739 changed no assertions. Source feedback preceded full
qualification. The existing qualification route and permanent archive
were retained. Exact elapsed active work and waiting time were not
measured. The independent test-only closing verification is the only
remaining implementation work in this audit scope. No automatic
transition to additional features or a SolidCraft upgrade is approved.
