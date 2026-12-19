# S150 final review — Arc construction

Accepted 2026-12-12. [PR #971](https://github.com/brainboxemb/lib.py.cad.cbpf/pull/971),
[Change 0416](../../changes/0416-sketch-arc-construction.md), #947, #957, #959.

## Functional result and compatibility

Positive origin-relative X/Y coordinate dimensions, connected line/arc
and arc/arc tangency, and point-on-line/arc/circle use the common
related sketch contract. Observed constraint types and operands must
match the actual bound points and curves. The revolved crown is
constructed from numeric seeds and independent driving dimensions,
not a consumer-specific geometry formula. Each parameter is edited
independently, combined edits are saved and reopened, nominal geometry
is restored, and edited dimensions are also constructed from fresh
seeds. Impossible radius/width combinations are refused. No public
modeling signatures or catalog models changed.

## Acceptance evidence

| Check | Result |
| --- | --- |
| Focused [49001236920](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49001236920) | 1700 unit, 479 source integration, 27 selected CAD cases; affected module checks passed |
| Ready [49001423837](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49001423837) | 1700 unit, 479 source integration, 539 tooling, 678 CAD cases passed |
| Permanent [49002012452](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49002012452) | Same counts; primary qualification, evidence publication and immutable archive passed |
| Accepted source | `4a75cb71c01d2b096219bd10681bd0fe6fa2713d` |
| Evidence | `83fce301aa3599ff498cf01f4846c30e85332620` |
| Immutable snapshot | `snapshot/step0150`, `007ce7f4f05aba6c7c37d836c808460d662e9f42` |
| Accepted and archived tree | `4967b086f44a7d80ca39ab1b662b8d5d92ebb110` (exact equality independently verified) |
| Extended | [49002668904](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49002668904) independently requested; not asserted complete |

## Technical incidents and execution efficiency

- Initial import order, formatting and public-before-private architecture
  checks failed and were corrected. The subsequent exact operand verifier
  retained an obsolete call site; commit 423068a corrected it, followed
  by formatter corrections. No acceptance gate or assertion was relaxed.
- Added real point-on-line and point-on-arc cases after the first focused
  pass. Final coverage also includes invalid coordinate targets and units,
  nonadjacent or line/line tangency, restoration and fresh construction.
- Final Ready used four CAD workers, 987 observed CLI launches, 181.4 s
  CAD elapsed and 253.5 s total qualification. Permanent reuse was declined
  by the ordinary-inventory verifier, as expected for a step transition.
  Fresh permanent qualification passed with four workers, 987 launches,
  211.3 s CAD elapsed and 287.9 s total. Parallel stage durations are not
  additive; no performance improvement is inferred.
- Independent S151 design work in #948 covers open/closed three-point
  arc semantics, legacy fixed-endpoint tangent compatibility, a measured
  major-arc sheet roll proposal, and a public relation authoring proposal
  that is not approved syntax. The capability matrix now maps the verified
  S147–S150 subsets to exact tests and evidence.

## Requested work and observed interruptions

| Incident | Requested at (UTC) | Next user message (UTC) | Upper bound on elapsed interval | Work completed before interruption | Independent work still available |
| --- | --- | --- | --- | --- | --- |
| W08 | 16:52:28 | 16:55:36 | 3m08s | Initial exact arc-operand verifier committed; qualification pending | Check and correct candidate, extend real operand witnesses and prepare S151 while qualification runs |

The maintainer had to request continuation again. This is a separate
process incident from the seven recorded in the S149 review. The elapsed
interval includes the user's response time and is not measured productive
time. During the subsequent block, focused and complete qualification,
merge, permanent primary and archive were completed, together with the
independent S151 research described above. No unattended work or exact
net productive duration is asserted.

## Execution efficiency and improvement

### Historical performance comparison (19 December 2026)

| Measurement | [S149](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0149/manifest.json) | [S150](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0150/manifest.json) |
| --- | ---: | ---: |
| Full qualification (s) | 304.4 | 286.7 |
| CAD phase (s) | 220.8 | 211.5 |
| CAD cases | 670 | 678 |
| CAD workers | 4 | 4 |
| CLI launches | 970 | 987 |
| Tooling (s) | 40.2 | 33.2 |
| Unit (s) | 11.3 | 9.2 |
| Source integration (s) | 4.4 | 3.6 |

Qualification was 17.7 s shorter; CAD was 9.3 s shorter. The CAD inventory changes by 8 cases and 17 launches; inspect the added geometry and replay work rather than treating case count as a cost model. The largest recorded CAD case costs were `test_combined_worktop_saved_geometry` (21.9 s) and `test_native_composed_seat_on_orthogonal_arms` (17.6 s). The timings are from separate hosted executions, not a causal benchmark; counts come from the corresponding backend JUnit inventories. No additional active work or interruption duration is inferred.

**CAD workload by exact JUnit identity.** 670 common cases: 761.7 → 660.6 summed case-seconds; 8 added identities (5.9 s), 0 removed (0.0 s). Median matched-case time ratio 0.86 across 664 cases lasting at least 0.1 s in both reports. Largest added-identity module costs: `test_adapter_sketch_dimensions` (8 cases, 5.9 s). These are [predecessor](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0149/tests/backend.xml) and [current](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0150/tests/backend.xml) case observations, not parallel wall time or proof that renamed cases added new coverage.

## Remaining limits

Signed or zero point-coordinate dimensions, automatic free-point merging,
broader open arc sources, public authoring syntax, transformed/repeated
related geometry and associative projected references remain outside this
accepted scope. S151 starts with the shared internal open/closed path
contract after permanent primary and archive. No MAIN promotion, catalog
migration or alteration of immutable snapshots is included.
