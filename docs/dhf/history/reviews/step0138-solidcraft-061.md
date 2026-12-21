# S138 final review — SolidCraft 0.61.0 compatibility

Accepted 2026-12-11. Issue #930, [implementation PR #931](https://github.com/brainboxemb/lib.py.cad.cbpf/pull/931), [Change 0401](../../changes/0401-s138-solidcraft-061.md).

## Functional result and compatibility

- SolidCraft 0.61.0 and Docker v0.3.14 replace 0.57.0 and v0.3.13.
  Runtime identity is centralized in ci.yml and checked before CAD execution.
- Fixed curved-slot width after radius edits. All three straight-slot
  conventions support independently driven defining points, including
  mixed fixed and editable points. Signed cap-center expressions preserve
  overall length; observed point identities replace redundant placement
  commands.
- Regular polygons with editable centers preserve size and orientation
  through saved edits. Explicit fixed-size and orientation constraints
  resolve the observed remaining sketch freedom.
- Standard drawings inherit the selected front occurrence. Two PNG exports
  remain pixel-identical after eliminating redundant source assignment.
  Mixed cm/mm parameter chains pass saved-edit checks without executor changes.
- Existing signatures and geometric tolerances are retained. The neutral
  parameter reference walker is shared; no backend dependency is introduced
  into the frontend or IR.

## Verification and release evidence

| Check | Result |
| --- | --- |
| Ready qualification [48776801366](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48776801366) | 2,999 cases, zero failures or skips; 26 composition rows |
| Permanent [48778459949](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48778459949) | All five gates passed; evidence published |
| Extended [48779268647](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48779268647) | Wall Hook, Corner Bracket and Simple MFT passed; 26 composition rows |
| Accepted source | ce6a2b6ea9dc87e1b901057a7c6910fc013dd49e |
| Published evidence | f47b7f5ce6ec3de34f7a29a1cdb98cb17020a556 |
| Immutable snapshot | snapshot/step0138, 7719327bfd2292f112d3172acc262825d6c08ccf |
| Source and snapshot tree | c92aecc7d71e18f063f27b9209322f654194bfc4 (exact equality independently checked) |

Candidate qualification retained all 547 original SolidCraft cases and
added 32. Candidate Pages and Chromium passed; permanent agent projection
publication passed. DEV Pages and history requests were issued independently;
their final publication is not asserted here.

## Execution efficiency and improvement

### Historical performance comparison (19 December 2026)

This is the runtime upgrade boundary, not a same-runtime test comparison.

| Measurement | [S137](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0137/manifest.json) | [S138](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0138/manifest.json) |
| --- | ---: | ---: |
| SolidCraft | 0.57.0 | 0.61.0 |
| Full qualification (s) | 227.0 | 237.5 |
| CAD phase (s) | 151.2 | 152.5 |
| CAD cases | 547 | 579 |
| CAD workers | 4 | 4 |
| CLI launches | 775 | 838 |
| Tooling (s) | 34.9 | 40.0 |
| Unit (s) | 9.3 | 10.3 |
| Source integration (s) | 4.0 | 4.4 |

The archive manifests and backend JUnit inventories show 32 additional
CAD cases and 63 additional launches, yet the CAD phase changed by
only 1.3 s. The runtime, test workload and host all differ, so this
does not isolate an engine speedup. Later S155–S185 comparisons use
the same 0.61.0 runtime. The earlier workflow summary below uses a
slightly different elapsed boundary.

**CAD workload by exact JUnit identity.** 547 common cases: 544.2 → 541.2 summed case-seconds; 32 added identities (27.3 s), 0 removed (0.0 s). Median matched-case time ratio 1.08 across 547 cases lasting at least 0.1 s in both reports. Largest added-identity module costs: `test_adapter_slot_edits` (19 cases, 17.1 s); `test_adapter_polygon_edits` (12 cases, 9.7 s); `test_adapter_parameter_edits` (1 cases, 0.5 s). These are [predecessor](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0137/tests/backend.xml) and [current](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0138/tests/backend.xml) case observations, not parallel wall time or proof that renamed cases added new coverage.

Permanent qualification took 238.5 s, including 152.5 s for SolidCraft,
40.0 s for tooling, 15.0 s for type checking, 10.3 s for unit tests and
4.4 s for source integration. Overlapping phases must not be summed.
Four batch containers performed 838 CLI launches. Extended took 74.7 s,
including 46.0 s for SolidCraft tests. The measured diagonal-slot sequence
fell from 17 to 13 commands; no total runtime improvement is inferred.

Focused runs exposed a real curved-slot width defect, an overall-slot
creator discrepancy despite zero degrees of freedom, and polygon
orientation drift. Other attempts stopped at formatting, typing,
test-contract and architecture checks, as recorded in Change 0401.
The neutral reference walker was moved rather than duplicated. Retaining
independent geometric expectations was essential: solver status alone
would have missed the overall-slot defect. Next time, run cheap formatting,
typing, architecture and test-contract checks before requesting CAD execution.

The independent test track advanced DEV during development; the candidate
was refreshed and qualified against the actual base. No exclusive DEV
reservation was used during draft work. Exact productive work duration
and avoidable idle time were not independently measured; the follow-up
sessions did not meet the requested 30-minute work-batch target.

## Remaining limits

Curved-slot editable placement restrictions remain; overall slot length
must exceed width. Polygon side count is fixed and even; named contours
remain unsupported. Older SolidCraft saved-file compatibility is unproved.
The separate catalog consumer qualification and stable promotion are not
part of this acceptance. S139–S141 require approval before implementation.
The documentation closeout corrects the changelog on DEV only; the
accepted snapshot remains immutable.
