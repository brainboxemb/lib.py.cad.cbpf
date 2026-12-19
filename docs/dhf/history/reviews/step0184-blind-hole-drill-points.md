# S184 — Blind-hole drill points

Completed 2026-12-17 UTC. Change 0453, #967, product [PR #1126](https://github.com/brainboxemb/lib.py.cad.cbpf/pull/1126).

## Functional result

A model author can now specify the real conical point of a blind drilled
hole, independently of its cylindrical depth. Previously these holes
ended in a flat bottom. This matters when modeling drilling clearance,
fastener engagement and the remaining thickness behind a bore.

```python
from cbpf import Box, Hole, Parameter

point_deg = Parameter("point_deg", 118)
stock = Box(40, 40, 40)
model = stock + Hole(d=10, depth=20, tip_angle_deg=point_deg).on(stock.top)
```

The same optional keyword belongs to Hole, CounterboreHole,
CountersinkHole and ThreadedHole. No migration is required: omission
retains the previous flat-bottom geometry and serialized payload.
An explicit 180-degree angle is also flat. The point is restricted to
a blind depth; finite included angles in (0.115, 180] are accepted.

For the illustrated 10 mm drill, the radius is 5 mm. The 118-degree
point extends the cylindrical reach by 5/tan(59 degrees), approximately
3.004 mm. Total reach is therefore approximately 23.004 mm; removed
material is the cylinder plus one-third of the cylinder with the
same base and the tip height. The recess and thread depths keep their
existing meanings. The angle remains an editable degree-valued
parameter in the saved SolidCraft model.

## Implementation and architecture

This is a functional extension, not an architecture correction.
The existing Hole family, typed neutral intent and existing receiver
command are sufficient.

| Product owner | Change |
| --- | --- |
| frontend/primitives3d/hole.py | +30/-2 lines; common initializer and four keyword-only signatures |
| ir/primitives3d/hole.py | +28 lines; one optional angular scalar, shared validation and conditional serialization |
| backend/solidcraft/translators/modifiers.py | +2 lines; existing hole option mapping emits tip_angle |
| Total product delta | +60/-2 lines, three existing source files |

The placed operation retains its source identity and shared application
path. Existing parameter traversal honors the degree role of the field.
No cone primitive, new class hierarchy, selection registry, planner
or executor was introduced. The SolidCraft hole operation constructs
the point; the frontend does not approximate it with a Boolean tool.
Placement and pattern code are reused rather than copied. Validation
at the public construction and direct neutral construction boundaries
uses one helper. The bounds and blind-only condition are explicit,
not deferred until a failed CAD build. The separate physical modeled
thread and advanced runout combinations remain unqualified.

## Verification and release evidence

Direct feasibility [#1125](https://github.com/brainboxemb/lib.py.cad.cbpf/pull/1125)
passed four cases in 8.75 seconds of backend testing. The product test
uses public constructors instead of directly issuing the CAD command.
It covers four families times two placement modes (absolute and
face-relative), and one face-attached three-hole linear pattern.

Each individual case independently calculates cylinder, cone and
recess volume; confirms material at the expected points; preserves the
exact target and the untouched witness; edits depth, included angle
and explicit bore diameter; transitions to 180 degrees and back; and
checks the saved model after each reopen. The pattern test verifies
the three positions, total volume and angle replay. Four additional
source integration cases verify degree units, wire field, unchanged
omission and invalid inputs. Cosmetic M6 uses the standard drill size.

| Gate | Exact evidence |
| --- | --- |
| Focused candidate | [49852962302](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49852962302), 9/9 new CAD cases, all five selected layers |
| Full Draft | [49853614877](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49853614877), all primary and affected module gates passed |
| Ready | [50003199023](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/50003199023), exact Draft evidence reused and validated |
| Candidate head | e2943b5b9a7e3c8b49d9e3a87613239d08b117c3 |
| Tested merge | 489e784d838e953302101eabd39d57a0fc092f94 |
| Accepted DEV | f902da01715c276e981725f3d9adebfd24440119 |
| Permanent qualification | [50003789148](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/50003789148), fresh all five gates passed |
| Evidence commit | 95621ded1c9766fd79a455e024e0dd09e9351ecc |
| Immutable snapshot | snapshot/step0184, eda3921b236bc526911a20e967fb487396420196 |
| Independent Extended | [50004938551](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/50004938551), 4/4 passed, 69.11 s tests |

The permanent manifest identifies exact DEV source, step0184,
non-exploratory full primary qualification and five passed gates.
The immutable snapshot and accepted DEV compare with no file
differences. Permanent counts independently observed from the job log:

| Primary test layer | S183 | S184 | Delta |
| --- | ---: | ---: | ---: |
| Unit | 2587 | 2587 | 0 |
| Source integration | 504 | 508 | +4 |
| Tooling | 539 | 539 | 0 |
| SolidCraft | 955 | 964 | +9 |
| Architecture | 7 | 7 | 0 |
| Total | 4592 | 4605 | +13 |

Extended is an independent gate and is not included in the primary
total. No prior assertions or tolerances were weakened. MAIN and the
pinned SolidCraft 0.61.0 runtime are unchanged. Final DEV Pages
publication is independent of the qualified archive; this review does
not claim a separately observed visual publication.

## Execution efficiency and improvement

### Historical performance comparison (19 December 2026)

This retrospective uses the published permanent [S183 manifest](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0183/manifest.json) and [S184 manifest](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0184/manifest.json), with the corresponding backend JUnit inventories. It does not replace the original acceptance.

| Measurement | S183 | S184 |
| --- | ---: | ---: |
| Full qualification (s) | 313.6 | 368.9 |
| CAD phase (s) | 245.0 | 292.4 |
| CAD cases | 955 | 964 |
| CAD workers | 4 | 4 |
| CLI launches | 1061 | 1061 |
| Tooling (s) | 30.6 | 36.4 |
| Unit (s) | 10.2 | 11.9 |
| Source integration (s) | 2.8 | 3.6 |

The permanent qualification changed by 55.2 s, of which the CAD phase changed by 47.4 s. The measured CAD inventory changed by 9 cases and the launch count by 0. These are separate hosted executions, not a controlled benchmark; overlapping check durations are not additive. The permanent result does not establish active work time or causation. See the [review index](README.md) for the comparison convention.

**CAD workload by exact JUnit identity.** 955 common cases: 859.3 → 1038.1 summed case-seconds; 9 added identities (17.4 s), 0 removed (0.0 s). Median matched-case time ratio 1.18 across 939 cases lasting at least 0.1 s in both reports. Largest added-identity module costs: `test_public_drill_points` (9 cases, 17.4 s). These are [predecessor](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0183/tests/backend.xml) and [current](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0184/tests/backend.xml) case observations, not parallel wall time or proof that renamed cases added new coverage.


S184 is the initial functional-delivery efficiency reference under
the maintainer clarification of 2026-12-17. This section separates
elapsed repository timestamps from actual measured CI execution.
It does not equate time between commits with active development.

| UTC timestamp | Observed phase |
| --- | --- |
| Dec 16 15:34:52 | Direct feasibility geometry passed |
| Dec 16 15:44 (minute precision) | Maintainer approved the public contract |
| Dec 16 15:45:26 | Change-first commit |
| Dec 16 16:49:01 | First product implementation commit |
| Dec 16 16:56:32 | Draft PR opened |
| Dec 16 16:57:02 | First formatter refusal |
| Dec 16 16:58:06 | Second formatter refusal |
| Dec 16 17:00:38 | Focused qualification passed |
| Dec 16 17:08:15 | Complete Draft qualification passed |
| Dec 17 07:43:01 | Ready transition |
| Dec 17 07:43:59 | Exact reuse verified |
| Dec 17 07:46:41 | DEV squash merge confirmed |
| Dec 17 07:53:19 | Permanent qualification passed |
| Dec 17 07:55:22 | Snapshot tag published and exact source tree verified |
| Dec 17 07:56:31 | Extended qualification passed |

Elapsed from approval (minute precision) to verified archive was about
16 hours 11 minutes, including the overnight interval. The change-first
to first-product-commit gap was **63 minutes 35 seconds**. The complete
Draft result to Ready transition gap was **14 hours 34 minutes 46
seconds**. No technical blocker explaining either gap was established.
Neither is a measured duration of active agent work.

| Measurement | Result and interpretation |
| --- | --- |
| Direct CAD feasibility | 8.75 s; backend capability was already established before approval |
| New public geometry | 18.28 s for 9 cases; no geometric failure in the passing focused run |
| Full Draft backend | 298.7 s |
| Ready | About 58 s from transition to reuse confirmation; no duplicate CAD run |
| Permanent | 368.86 s overall, 292.38 s backend, 4 workers, 1061 observed CLI launches |
| Previous permanent S183 | 313.64 s overall; 55.22 s shorter than S184 despite a larger functional change |
| Avoidable CI refusals | 2, both formatting; corrected without relaxing tests |

The change is materially smaller than S183, so the long delivery
interval is not justified by product complexity. Permanent CI is
about 55 seconds longer than S183 with 13 additional primary tests;
runner and workload variation prevent attribution of that difference
to this feature alone. CI acceleration would not explain or recover
the much larger observed implementation and follow-through gaps.

### Interruption register

The following are distinct observable response/phase boundaries, not
inferred uninterrupted sessions or a count of every minute of idle time.

| Observed boundary | Classification | Remaining work and corrective action |
| --- | --- | --- |
| After API approval, status-only response | Avoidable stop 1 | No blocker; proceed from change-first directly to shared implementation |
| After first implementation/test commits, before candidate submission | Avoidable stop 2 | Finish documentation, registration and PR together rather than report an intermediate milestone |
| After focused green and full Draft launch | Required qualification dependency at that moment; subsequent delayed follow-through | Independent revolve research was started; full Draft was later green but not advanced until next morning. Record as an additional avoidable continuation delay, without inventing agent work or idle duration |

Two explicitly observed avoidable response boundaries and one delayed
follow-through are recorded for S184; the earlier S183 interruption
register is separate. Unknown intervals are not counted as work or
invented stops. The pre-Ready review in #1126 recorded this analysis
and the exact source diff before readiness. On the next continuation,
the green Ready was integrated immediately via the existing owner
command rather than left waiting again.

### Useful work during CI

During S184 permanent qualification the independent #1127 revolve
witness was corrected to the proper Forge test layer, synchronized with
accepted S184 DEV and passed 1/1 in 4.34 seconds of backend tests.
It distinguishes the outer and inner annular rims and preserves the
shoulder under a saved chamfer replay. Change 0454 and the first product
implementation for S185 were committed, and public candidate #1128
submitted. This is tangible forward work, not just status polling.
S185 remains subject to its own geometry and full acceptance; its
first format refusal belongs to that step's own retrospective.

### Improvements applied and remaining

- Continue from a verified green gate to the next authorized action.
- Group related source/tests/documentation changes; use the existing
  exact formatter rather than guess its formatting. Connector-only
  editing did not provide a local preflight in this session; the
  formatter refusals are still avoidable rework, not a CAD limitation.
- Keep scope focused on new practical geometry, with no reopened
  solver-authoring or architecture program.
- Record phase timestamps and rework in the current PR and compare
  the next completed step against this reference, adjusting for scope.
  Do not add a new reporting gate.

Improvement is visible in the following continuation (Ready-to-merge
and parallel S185 implementation), but S184 as a whole did not meet
the desired sustained development pace. The next comparison must
demonstrate a reduced delivery gap and fewer avoidable retries,
rather than rely on a promise of improvement.

## Remaining scope

The initial measured public scope is blind drilling including simple,
counterbore, countersink and cosmetic thread cases. Physical modeled
threads and advanced thread runout plus drill point are not separately
qualified. The full-turn named-edge candidate is independently under
development. Sketch relations and associative reference expansion
remain parked. No additional public API is inferred.
