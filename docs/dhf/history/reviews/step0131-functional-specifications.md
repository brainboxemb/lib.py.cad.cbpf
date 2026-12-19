# Step0131 — Functional specifications and verification

Accepted on DEV on 2026-12-09. Issue #702, PR #719, Change 0334.

## Delivered

Retired the 28 initial repository development requirements from current
product traceability. The original table and phase gates remain in
docs/notes/archive/repository-requirements.md. Removed 94 REQ parent
lists across 22 specification files without removing functional clauses,
API links, backend realization links, verification obligations or
existing test identities. Historical inputs with REQ links still load.
Current guidance starts with functional specifications; no replacement
requirements layer.

| Current declaration inventory | Before | Accepted S131 |
| --- | ---: | ---: |
| Functional families | 25 | 26 |
| Functional specifications | 136 | 144 |
| SolidCraft specifications | 75 | 79 |
| Verification obligations | 305 | 317 |
| Active REQ parent links | 94 | 0 |

The Box pilot describes rectangular solid geometry, valid dimensions,
origin selection and fixed-anchor resizing. The existing measured Box
test now checks all six planar faces, normals, centroids and areas.
The existing dimension test now also rejects initially zero and negative
parameters at both construction boundaries (60 cases in total).
The existing all-27-anchor and literal translation assertions are linked.

The new shape composition family documents independent solids, explicit
Boolean operations, placement, exact reference ownership, highest
planar top selection and the supported saved offset edit. The complete
public modeling sequence is verified:

~~~python
from cbpf import Anchor, Box, Hole

base = Box(60, 40, 10, anchor=Anchor.BOTTOM)
upper = Box(20, 20, 8).on(base.top)
joined = base + upper
model = joined + Hole(d=4).on(joined.top)
~~~

The placed upper Box has bottom and top at Z 10 and 18 mm. The drilled
model is one closed solid with bounds (-30,-20,0) to (30,20,18) mm,
volume 27200 - 72*pi mm3, top area 400 - 4*pi mm2 and a centered
radius-2 mm cylindrical wall of area 72*pi mm2. The undrilled volume
27200 mm3 is an analytic expectation, not a separately measured model.
The saved offset test proves its specific joined child and tangential
parameter change, not general persistent constraints.

No CAD implementation, public Python signature, test-runner mechanism
or runtime change. SCPF main 92a32a8d was read for comparison, not
modified. The existing differences in Box parameter naming and
relative placement remain documented in design-log.md. The existing
Hugo solid-modeling chapter includes the pilot and links through
SPEC, API, BKS, VER and TEST. Rendered candidate link and browser
checks passed.

## Qualification and archive

| Gate | Run | Result |
| --- | --- | --- |
| REQ retirement, focused source | 48248769424 | Passed |
| Box source pilot | 48249396061 | Passed |
| Relative placement pilot | 48251215620 | 93 selected CAD cases, 43.5 s |
| Expanded Box and placement pilot | 48251969276 | 93 selected CAD cases, 43.1 s |
| Final source wording | 48252907883 | Passed |
| Final Ready | 48253669028 | All five layers passed, 116.5 s CAD checks |
| Permanent | 48257268631 | All five layers and archive passed, 116.9 s CAD checks |

Final Ready head b8fa8d95a0e5a1c2f57e12e807c3e8ab76e968f3, base
774730316f230ef054c02b2d1fd5a8a999f092e2. Evidence artifact
16260530436; Pages 48253669006 passed. Governed squash merge
a1b8b6ceb2f2e55eb16f3e5e99b5f439a2d87e1d. Permanent qualification
passed 1668 unit, 164 integration, 544 SolidCraft and 392 tooling
cases; two tooling skips. Static and documentation checks passed.
Permanent evidence a8fee9a6bc52f7c7c4d2e7323b0851a0e33d446e
at step0131; its manifest source matches the accepted merge.
Immutable snapshot/step0131 69989ce02db80aaf03249e7c80962f5a69887b2e
has exactly the tested and accepted tree
2ab932a9ea0992f12fddd6b5fa63179169901b77. The archive commit records
the accepted source and evidence. The earlier rejected S130 snapshot
54b90f608bc153d68d276e03a43d355b2fb89919 remains unchanged.

Retained evidence contains 355 logical TEST identities. All 15
Box/shape pilot TEST identities passed (including parameterized
cases). Compared exact JUnit CAD case names with accepted I009
evidence at 05f6ae8d: all 543 earlier cases remain and exactly the
new relative stepped-block case was added. 212 of 544 CAD cases
have explicit verification links. Three VERs have no TEST mapping:
VER-SHAPE-SPLIT-CUT, VER-SC-TUBE-FACTORY-EXAMPLES and
VER-SC-TUBE-FACTORY-SAVED-EDITS. The split-cut measurement already
exists in a mixed test covering a successful split and an empty
intersection diagnostic; do not attach a marker to unrelated cases.
These declaration counts are not a percentage of proven product behavior.

Permanent primary qualification, archive, agent publication and the
DEV Pages request all passed in 48257268631. Actual Pages deployment
and Extended qualification are independent; MAIN promotion was not
performed.

## Iteration account

S131 opened at 06:55:28 UTC. The final Ready run ended at 07:41:46
UTC; the governed merge and permanent run followed in the next work
session at 08:03 UTC. The archive tag was written at 08:08:07 UTC.
These are elapsed checkpoints, not continuous productive labor.
The requested 30-minute work batches were not achieved; no unattended
development is claimed.

Five unsuccessful qualification runs preceded acceptance. The initial
REQ retirement found stale document links and reader assertions
(48248150635). Three later runs failed formatting on modified tests
(48248490927, 48250485644, 48250902151), blocking CAD where selected.
The wording-only run 48252592695 failed an existing reader assertion
expecting the original sentence about unsupported origin/center
placement. The corrections retained assertions and meaning.
Those five workflow intervals total 391 seconds, measured from run
start to final update, not summed worker CPU time. One 14-second
draft workflow was canceled when the Ready run began.
The two successful focused CAD runs totaled 86.6 seconds of CAD checks.
No STEP import/export regression or unnecessary extra CAD model was
added. The Box face query reused the existing model.

Permanent qualification declined reuse with
"Not an ordinary complete modern primary inventory" despite the
trusted candidate being located and the merge tree matching. The
ordinary fallback ran the complete qualification (188.84 s measured
runner duration, 116.94 s CAD checks, four batch containers, 819 CLI
launches and 986.27 cumulative CLI seconds). This refusal is expected under the current policy: runner.py's
_reuse_permanent explicitly requires the first-parent active step to
match the accepted step (S130 to S131 is a milestone transition).
Keep this gate; any proposed reuse for milestone transitions belongs
in #623 and needs separate review. Ready and permanent CAD checks
total 233.4 seconds of elapsed check time. Earlier formatting and
reader-text mistakes should have been caught by cheap checks before
requesting CAD; combine compatible source changes and validate the
exact formatter output first.

During the permanent run, reviewed the existing SCPF direct-path
selection and current CBPF collection hook, handed the proposal to
#201 and coordinated with #374. Reviewed the older Box draft and
remaining Hole/Shell wording and evidence gaps in #562. No additional
implementation, new modeling step or policy approval assumed.

## Follow-up

Retain S131 as the bounded pilot. The accepted proof does not establish
all saved anchor edits, arbitrary multi-solid operations, successful
empty intersections or arbitrary reference constraints. #44, #249,
#349, #307 and #705 retain their independent scope. The old Box draft
#567 is superseded for the delivered pilot, not authority to replace
the accepted specifications. Continue family reviews only after scope
review (#562). Test-selection simplification remains a separate
decision under #201: consider SCPF's existing library_tests concept,
explicit draft selection and full Ready/permanent qualification.
No new registry or automatic exclusion of unmarked tests.

## Execution efficiency and improvement

### Historical performance comparison (19 December 2026)

| Measurement | [S130](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0130/manifest.json) | [S131](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0131/manifest.json) |
| --- | ---: | ---: |
| Full qualification (s) | 196.7 | 188.8 |
| CAD phase (s) | 123.6 | 116.9 |
| CAD cases | 542 | 544 |
| CAD workers | 4 | 4 |
| CLI launches | 818 | 819 |
| Tooling (s) | 26.7 | 24.7 |
| Unit (s) | 9.4 | 9.0 |
| Source integration (s) | 2.7 | 2.4 |

Qualification was 7.9 s shorter; CAD was 6.7 s shorter. The CAD inventory changes by 2 cases and 1 launches; inspect the added geometry and replay work rather than treating case count as a cost model. The largest recorded CAD case costs were `test_native_composed_seat_on_orthogonal_arms` (19.7 s) and `test_hub75_exact_seam_loft_and_saved_edits` (11.1 s). The timings are from separate hosted executions, not a causal benchmark; counts come from the corresponding backend JUnit inventories. No additional active work or interruption duration is inferred.

**CAD workload by exact JUnit identity.** 537 common cases: 445.0 → 420.4 summed case-seconds; 7 added identities (8.5 s), 5 removed (7.2 s). Median matched-case time ratio 0.95 across 537 cases lasting at least 0.1 s in both reports. Largest added-identity module costs: `test_composite_reference_native` (5 cases, 6.4 s); `test_configuration_native` (1 cases, 1.2 s); `test_native_configuration` (1 cases, 0.8 s). These are [predecessor](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0130/tests/backend.xml) and [current](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0131/tests/backend.xml) case observations, not parallel wall time or proof that renamed cases added new coverage.
