# S175 — Shared material transition validation and P3 exit review

Date: 2026-12-15 UTC. Change 0444, PR #1091, issues #947/#948.

## Implementation and architecture

The executor and transition validator share the bound-command owner
observation decision. Managed single-receiver operations share scope
and component-owner validation; fixed participant cut retains response-
first diagnostic precedence. Scale and retained Move share exact same-
receiver effect validation. Identity Scale can report no changed body;
retained Move cannot. Split retains distinct partition effects. The
existing BodyExecution ledger records only verified results. There is
no new public operation, wire schema, registry or consumer migration.

Actual S175 product diff: two Python files, +74/-126 (net -52).
The combined S173–S175 comparison with S172 fea0ca6d is nine product
Python files, +331/-445 (net -114). This is a source diagnostic, not a
complexity measure. S164 active-source baseline 33250bc6 to S175 is
still +1858/-274 (net +1584); the earlier feature work was not undone.

## Verification and release evidence

| Check | Result |
| --- | --- |
| Candidate | 68012405ffc343a4adb801d3e4a3bb4c65add6c0 |
| Focused | 49546413637, passed |
| Full Ready | 49546748825, passed |
| Merged DEV | 62a9a4e484995fa3c4dac75edecb94e1c01f9723 |
| Permanent | 49549216079, qualification and archive jobs passed |
| Evidence | 7d0e5e0361c52228e87a5c2f6a4a1e0f16d6834a |
| Archive | snapshot/step0175, e4f2ee6260e3bf47479697e8f41ee9b71afdf746 |
| Extended | 49550679276, independent qualification active |
| Exact candidate and DEV tree | 465c3dce825f2f27effd8ef5fbc6d13a3b15114b |

Ready and permanent: 2271 unit, 504 source integration, 539 tooling, seven architecture,
886 measured SolidCraft cases, total 4207. Initial focused 49546292708
failed formatting; corrected without modifying assertions. Ready backend
elapsed 354.5 s, tooling 44.4 s, compared with S174 permanent 349.4 s
and 46.0 s respectively. No controlled performance attribution is
established. Permanent S175 backend 278.1 s and tooling 36.3 s were
lower than Ready. The snapshot tree equals the qualified and merged tree.
Exact active work duration was not recorded.

## Review against original P3 objectives

The material-result basis accepted at S162–S172 is preserved. The audit
at S172 identified repeated implementation of result semantics and
specific continuation paths. Review the actual S175 source, not a
hypothetical universal architecture:

| Audit obligation | Implemented evidence | Remaining explicit scope |
| --- | --- | --- |
| 1 — shared authoring and material demand | S174 shared commit and preflight; S173 exact scalar material binding. Tests: test_material_authoring.py, test_shared_backend_execution.py | Existing frontend/IR history restrictions are not all eliminated; see below. |
| 2 — generic result planning | PlannedCommand.target carries ResultKey; BodyExecution resolves exact roles and complete sets. No target_role field. Tests: test_split_roles_contract.py, test_shared_backend_execution.py | Tool and fixed-target planning still integer-only; no qualified role-valued tool. |
| 3 — shared composition path | Ordinary and role-selected Move both use plan_transform; one exact partition producer. Measured role replay includes linked component definitions, saved edits and distinct equal producers. | Other role consumers and arbitrary transforms are not qualified; no second per-operation route should be built. |
| 4 — neutral ownership and inspection | material_ownership and material_closure shared with planner, which retains its distinct incoming-reference audit. Existing role payload reused. Tests: test_split_roles.py, test_split_roles_contract.py | Inspection encoding supports the qualified Move role chain, not arbitrary future role consumers. |
| 5 — shared observed effects | S175 shared observation decision, scope/owner route and same-receiver managed validator. Tests: test_managed_material_transitions.py and existing geometry replay. | Distinct partition, fixed cut and feature-specific effects remain explicit. |

These witnesses verify exact stale/duplicate/foreign rejection, atomic
root and role transfers, scalar versus complete result demand, both
roles accounted for, symbolic payloads, and unaffected owners. Source
checks alone do not prove all possible combinations.

## Execution efficiency and improvement

### Historical performance comparison (19 December 2026)

| Measurement | [S174](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0174/manifest.json) | [S175](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0175/manifest.json) |
| --- | ---: | ---: |
| Full qualification (s) | 444.9 | 358.3 |
| CAD phase (s) | 349.4 | 278.1 |
| CAD cases | 886 | 886 |
| CAD workers | 4 | 4 |
| CLI launches | 1057 | 1057 |
| Tooling (s) | 46.6 | 36.8 |
| Unit (s) | 14.4 | 11.5 |
| Source integration (s) | 4.7 | 3.6 |

Qualification was 86.6 s shorter; CAD was 71.3 s shorter. The CAD case and launch counts are unchanged; the elapsed difference is not explained by inventory growth. The largest recorded CAD case costs were `test_combined_worktop_saved_geometry` (18.0 s) and `test_native_composed_seat_on_orthogonal_arms` (14.9 s). The timings are from separate hosted executions, not a causal benchmark; counts come from the corresponding backend JUnit inventories. No additional active work or interruption duration is inferred.

**CAD workload by exact JUnit identity.** 886 common cases: 1205.0 → 959.6 summed case-seconds; 0 added identities (0.0 s), 0 removed (0.0 s). Median matched-case time ratio 0.82 across 884 cases lasting at least 0.1 s in both reports. These are [predecessor](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0174/tests/backend.xml) and [current](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0175/tests/backend.xml) case observations, not parallel wall time or proof that renamed cases added new coverage.

## Residual limitations and exit triggers

- Neutral invariants to retain: aggregate/role distinctions, exact
  current receiver identity, full material ownership, no stale or
  ambiguous member binding, and actual required datum availability.
- Forge continuation restrictions remain in frontend
  `_require_scalar_result`, neutral material_ownership and the adapter
  plan. Scale history is limited to a final transform chain and Split
  continuation to relative Move. These are current qualified-scope
  restrictions, not a universal proof of material cardinality or
  SolidCraft inability. Do not replace them with a generic flag table
  that merely hides the same checks. When an approved existing consumer
  contract requires their removal, migrate the exact relevant demand
  to the existing common planner/ledger and retain neutral invariants.
- Concrete Scale Boolean evidence: #1075 run 49502166018 passed all
  six overlapping operand cases (cut/join/intersect, both positions);
  loss of overlap is an explicit intersection edit error
  (49503010010), disconnected join has two shells in one body
  (49504098607). These probes used direct commands, not qualified CBPF
  composition. Review exact authoring rejection timing and result
  demand before permitting this existing generic Combine path.
- Role-valued tools and other role operations need a real approved
  consumer and measured replay contract. Do not infer a neutral
  origin datum from a Split side or use command index metadata to
  silently substitute its aggregate. No speculative registry or
  public selector is required now.
- Measured upstream gaps remain distinct: #1030 generated-name member
  selection after count change; #1032 dynamic material participant
  membership; #1033 later linked occurrence placement. Retain their
  failing evidence and explicit refusals until an upstream change or
  a verified supported alternative. Arbitrary concave Split membership
  and additional associative pivot variants remain parked (#1074/#1080).
- P2 public sketch authoring, P4 distances/extents and P5/P6 coverage
  are unchanged. Neither P3 acceptance nor a successful test total
  authorizes new public behavior.

Conclusion: exact permanent qualification and archive are verified.
Close the bounded P3 implementation program with these limitations recorded;
do not initiate a second architecture program or more feature-specific
Scale/Split steps. The first P4 proposal should reuse existing neutral
quantity semantics and operation binding, with the public extent
contract reviewed before implementation. Independent feasibility
research #1092 is not a product milestone and must not be merged.
