# S172 — Independent oriented Split results

Date: 2026-12-15 UTC. Change 0441, PR #1084, issue #1044.

## Functional result and compatibility

Two oriented roles of one complete exclusive Box partition are independently
addressable and support ordered relative Move. A single consuming operation
preserves the untouched sibling; duplicate, stale and incomplete material
references are rejected. The neutral role reference binds to the exact
producer, not equal geometry or a SolidCraft body name. Shared component
definitions are realized before occurrence placement. The existing complete
partition, Keep modes, positive/negative orientation and public parameter
semantics are unchanged. Other role consumers, dynamic concave membership
and cross-group scheduling remain outside the qualified scope.

## Verification and release evidence

| Check | Result |
| --- | --- |
| Candidate head | 4fe49ff09e39d0eac0ed9df5c40e13d6a57c9965 |
| Focused | 49524152377 at e850d9e6, passed before the final equal-producer case |
| Full Ready | 49524872532, qualify-read-only success |
| Accepted DEV | fea0ca6da019596d40d6594997fd601890d607f9 |
| Permanent | 49526114308, qualify-and-publish success |
| Ready test counts | 2243 unit, 504 source integration, 539 tooling, 7 architecture, 886 SolidCraft (4179 total) |
| Evidence | b84d3d4f66ed84cb9bd666dd017edad943b51537 |
| Archive | snapshot/step0172, d70d8830687a49d774e380e5ed16eea001f09c19 |

Permanent archive job succeeded and the archive commit explicitly records
the accepted source and evidence above. Comparison of the accepted source
and snapshot reports no file differences. Extended qualification and precise
elapsed/backend timing were not independently confirmed for this review.

## Architecture and execution review

S172 reuses the owner-local BodyExecution ledger and introduces ResultRef
and ResultKey for exact disjoint output identity. Atomic frontend root
registration and complete final material accounting are preserved.
The source audit at S172 identified an incomplete integration: the planner
still carries a separate target_role field and realizes split-side Move
through a separate route; owner validation and serialization also know
specific operation combinations. These are P3 completion obligations, not
evidence of new public capabilities. The accepted behavior and snapshot are
preserved. The maintainer-directed roadmap and code-level acceptance rule
in #1085 supersede the earlier feature-by-feature extension priority.

No test execution was performed for this retrospective. The existing
qualification results were inspected through GitHub Actions. No production
Forge, runtime, MAIN, active_step or historical snapshot change.

## Execution efficiency and improvement

### Historical performance comparison (19 December 2026)

| Measurement | [S171](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0171/manifest.json) | [S172](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0172/manifest.json) |
| --- | ---: | ---: |
| Full qualification (s) | 284.3 | 299.1 |
| CAD phase (s) | 219.2 | 234.2 |
| CAD cases | 876 | 886 |
| CAD workers | 4 | 4 |
| CLI launches | 1056 | 1057 |
| Tooling (s) | 28.0 | 28.4 |
| Unit (s) | 8.8 | 9.0 |
| Source integration (s) | 2.9 | 3.0 |

Qualification was 14.9 s longer; CAD was 15.0 s longer. The CAD inventory changes by 10 cases and 1 launches; inspect the added geometry and replay work rather than treating case count as a cost model. The largest recorded CAD case costs were `test_combined_worktop_saved_geometry` (15.2 s) and `test_native_composed_seat_on_orthogonal_arms` (12.4 s). The timings are from separate hosted executions, not a causal benchmark; counts come from the corresponding backend JUnit inventories. No additional active work or interruption duration is inferred.

**CAD workload by exact JUnit identity.** 876 common cases: 826.4 → 796.4 summed case-seconds; 10 added identities (12.3 s), 0 removed (0.0 s). Median matched-case time ratio 0.97 across 857 cases lasting at least 0.1 s in both reports. Largest added-identity module costs: `test_adapter_split_roles_replay` (9 cases, 12.1 s); `test_public_split` (1 cases, 0.2 s). These are [predecessor](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0171/tests/backend.xml) and [current](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0172/tests/backend.xml) case observations, not parallel wall time or proof that renamed cases added new coverage.
