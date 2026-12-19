# S154 — Planned material result semantics

Date: 2026-12-12 UTC. Change 0422, PR #998, issue #997.

## Functional result and compatibility

Derived, nonserialized material result roles on the existing PlannedCommand.
Single body, terminal independent text, terminal whole-body pattern,
variable primitive/Combine result, and removal are distinct. A whole-body
pattern remains terminal at count one. Applied repeats remain a single
receiver. The planner uses the roles in its existing two scalar dependency
refusals; exact messages, independent text root/presentation checks,
response validation and the owner-local execution ledger are unchanged.
Eight new source test cases cover actual plans; existing mirror plan
also checks the removal role. No new public modeling behavior, IR format,
wire command, runtime state, dependency pin or consumer change.

## Verification and release evidence

| Check | Result |
| --- | --- |
| Draft source | 49029087656; 1719 unit, seven architecture checks, static and API/composition/test contracts |
| Full Ready | 49029290048; 1719 unit, 479 integration, 539 tooling, 691 SolidCraft |
| Tested head | b5ae870da6d86c3adaa43d4c8fbe06757e1b8bdb |
| Accepted DEV | cb4b4c08e4c48e9aeeec2c0d6564e5a983806c3c |
| Permanent primary | 49031003565; all layers passed, same counts as Ready |
| Published evidence | cb920e37a1727a399ec3d88635b77822e068a8f8 |
| Immutable snapshot | snapshot/step0154, 2d9ac5065771d4ab2aba1545b70a177e15a6fdb9 |
| Exact tested/accepted/snapshot tree | 081ea0b915374bfaaad786225c0f98786aacdbe3 |
| Independent Extended | 49031453839 requested; not asserted complete at this checkpoint |

## Execution efficiency and improvement

### Historical performance comparison (19 December 2026)

| Measurement | [S153](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0153/manifest.json) | [S154](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0154/manifest.json) |
| --- | ---: | ---: |
| Full qualification (s) | 308.7 | 207.6 |
| CAD phase (s) | 225.8 | 145.5 |
| CAD cases | 686 | 691 |
| CAD workers | 4 | 4 |
| CLI launches | 1003 | 1008 |
| Tooling (s) | 40.0 | 28.6 |
| Unit (s) | 10.8 | 7.1 |
| Source integration (s) | 4.1 | 2.6 |

Qualification was 101.1 s shorter; CAD was 80.3 s shorter. The CAD inventory changes by 5 cases and 5 launches; inspect the added geometry and replay work rather than treating case count as a cost model. The largest recorded CAD case costs were `test_combined_worktop_saved_geometry` (14.9 s) and `test_native_composed_seat_on_orthogonal_arms` (11.3 s). The timings are from separate hosted executions, not a causal benchmark; counts come from the corresponding backend JUnit inventories. No additional active work or interruption duration is inferred.

**CAD workload by exact JUnit identity.** 686 common cases: 779.7 → 502.5 summed case-seconds; 5 added identities (0.9 s), 0 removed (0.0 s). Median matched-case time ratio 0.70 across 678 cases lasting at least 0.1 s in both reports. Largest added-identity module costs: `test_hole_inferred_direction_native` (5 cases, 0.9 s). These are [predecessor](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0153/tests/backend.xml) and [current](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0154/tests/backend.xml) case observations, not parallel wall time or proof that renamed cases added new coverage.

The initial draft request had an invalid backend-only library_tests
selector, followed by one Ruff formatting difference and four explicit
same-layer command imports not yet in the strict plan allowlist. These
were corrected without relaxing any product or test assertion. A complete
source gate then passed. Full Ready backend took 231.8 s; permanent
backend took 145.5 s with four CAD batch containers and 1008 CLI launches.
Permanent evidence reuse was declined with "Not an ordinary complete
modern primary inventory"; a fresh complete run passed. This repeats
the infrastructure finding #623. No wall-clock 30-minute work claim is
made; user-directed work was split across two sessions. The gap between
Ready completion and owner integration was between sessions.

While checks ran, #948 recorded a bounded future ordinary pattern Boolean
tool design (#483) and its real connectivity limits without adding a CBPF
geometry classifier. Maintainer redirected the next priority to selected-face
Draft #999. Isolated research #1000 measured standard and offset planes,
signed draft and reverse pull on rectangular and trapezoidal sections;
a further direct-command experiment tested independent drafted tools,
Combine repetition and cut mirror. These are separate diagnostic results,
not part of accepted S154 and not a public API.

## Remaining limits

No general body-set operand or member selector, no new public related
sketch authoring, no catalog migration. #975 remains parked and its
research retained. Selected-face Draft #999 precedes the next ordinary
pattern Boolean implementation. The exact public feature contract and
composition coverage remain separate review decisions.
