# Change 0288 — Fixed scalar expressions in automatic sheet switches

Issue #620, follow-up to accepted Change 0283 / S119.
Allocated to S121 by maintainer direction 2026-12-07. Independent of native
Hinge Change 0285; finish and archive S120 first. This is design preparation,
not product implementation or evidence of a fix. Preserve accepted S119.

## Problem and evidence

S119 primary and permanent native qualification passed, but the actual
consumer did not. Catalog PR brainboxemb/2026-011-04.cad.cbpf.catalog#106,
head 9eed1ab532555d11fb022c09c7632a88d0acad49, focused run 47855671810,
pinned to accepted CBPF 180869b7b147f2b4247e4c398eb98d3f3ceeaf30 and
SolidCraft 0.57.0: 18 existing selected variants passed, actual Simple MFT
failed during compilation before CAD execution.

The actual source uses:

```python
SUPPORT_LENGTH_MM = 1000
WORKTOP_DEPTH_MM = 555
PROFILE_DEPTH_MM = 18

rail.instance(name="Upper rail", length_mm=SUPPORT_LENGTH_MM)
rail.instance(name="Lower rail", length_mm=SUPPORT_LENGTH_MM)
rail.instance(
    name="Left rail",
    length_mm=WORKTOP_DEPTH_MM - 2 * PROFILE_DEPTH_MM,
)
```

Inside MountingRailLengthDriven.build(), the same public call is made:

```python
return rail.feature_suppress_when(cutter, self.length_mm, below=91.7)
```

First failure: catalog length_driven.py:63 -> MountingRailLengthDriven.py:79
-> frontend/configuration.py:73, INVALID_CONFIGURATION:
"Expected an editable input or fixed sheet value."

The module loader's bind_parameter() preserves uppercase dimensioned
constants as Expression(DimensionedLiteralIR); arithmetic produces
Expression(BinaryIR). Component argument binding preserves those values.
S119 suppression_configuration() recognizes a literal editable Parameter
or a Python int/float only. The earlier witness used inline numerics and
therefore did not cover the consumer's constant binding path.

## Public contract and design impact

No new public API or modeling syntax. Preserve feature_suppress_when and
its existing sheet-cut, ownership, threshold and native history contracts.
Treat a finite parameter-free scalar expression as a fixed driver using
the existing scalar dependency and canonical unit evaluation contracts.
A valid fixed expression and its equivalent numeric value must have the
same suppression state. Do not equate an Expression with an editable
parameter, or freeze a parameter-dependent derived value. Retain the
existing supported direct editable input behavior and exact identity.
Do not broaden support to arbitrary editable expressions in this change.

Review existing threshold unit semantics before implementation: retain
current editable behavior; do not silently compare display units with
canonical units or accept dimensionally invalid expressions. Reuse
existing dimensional validation and scalar evaluation, rather than a new
expression evaluator. Reject nonfinite, boolean and otherwise invalid
drivers without creating native side effects.

Normalize fixed values at the existing frontend-to-IR binding boundary
only where dependency-free status and dimensional validity are established.
The accepted IR fixed-value representation and backend fixed-state path
remain the intended implementation; no backend changes unless an observed
failure proves they are required. No hidden parameters, no consumer num(),
no hardcoding, no new configuration tables for fixed-only switches.
No zero-count patterns or auto_suppress API extension in this correction.
No changes to S120 Hinge API or shared CI policy.

Production SCPF parity reference for planned S121: 538faa7e999b5b40c111d1a7c105bbceb15c7ce5.
This correction concerns the existing CBPF automatic sheet switch contract,
not restoration of an equivalent legacy production API. Preserve all
unrelated production compatibility decisions.

## Ordered work and acceptance checkpoints

1. Reproduce the exact unmodified catalog source at the pinned accepted
   S119 revision; retain the failing stack and source identity. Inspect
   model loader, component binding, expression dependency traversal, units,
   final configuration collection and native binding end to end. Do not
   stop at the first successful isolated API call.
2. Before changing product source, add a source regression using the real
   reusable component path, imported or module-level uppercase constants
   with unit suffixes, the actual 1000/1000/519 values and linked instance
   identity, including the arithmetic constant expression. Cover equivalent
   numeric, dimensioned literal and parameter-free arithmetic inputs,
   initially suppressed, equal and present states, mixed editable/fixed
   drivers and negative parameter-dependent cases. Demonstrate the new
   positive cases fail on the old binding. Check zero artificial editable
   inputs for fixed rail drivers and exact distinct target identities.
   Test noncanonical length units and dimensional mismatches against the
   existing documented threshold contract. Do not weaken existing tests.
3. After design approval, implement the bounded semantic classification
   using existing dependency and scalar/unit logic. Run source-only checks
   and prove the same previously failing test cases pass. Review the
   complete source/IR contract and retain old editable and fixed witnesses.
4. Before requesting native execution, add a source-to-StubConnector integration
   witness exercising the real reusable component argument-binding path through
   model loading, neutral IR, assembly execution and observed scripted native
   responses. Assert exact definition/occurrence and cut identity, fixed nominal
   suppression state, and absence of artificial parameter/table/rule commands.
   Use independent expected commands and fixtures, not a fixture generated from
   the implementation under test. Cover the actual constant and arithmetic
   forms, alongside existing direct editable cases. No SolidCraft process is
   needed for these binding checks. Reserve native CAD for genuine geometric
   and persisted-motion/state claims.
5. Batch any necessary native confirmation with existing sheet-switch
   tests. Confirm fixed cut identities, nominal states, linked ownership,
   subsequent folds and reopening; no artificial native configuration
   entries or rules for fixed drivers. Avoid another full draft run.
6. Qualify the exact actual catalog Simple MFT source from PR #106, with
   only its CBPF dependency pin updated to the candidate. Verify original
   1000/1000/519 lengths, linked definitions, 40/40/21 complete openings,
   11 closed bodies, original placements/materials, only the two actual
   editable root parameters, four saved native edits, and independent
   historical STEP comparison (17 expected missing/changed cut regions).
   Preserve reference files and tolerances. If it still fails, diagnose
   and extend the same representative regression before another repair.
7. Required current-head/base library acceptance and permanent archive
   remain governed by existing policy. Record exact consumer evidence
   separately from library evidence. Do not describe #620 as resolved
   or close it until the actual consumer is demonstrated working.
   Preserve S119's immutable record and explicitly distinguish the
   follow-up correction from its already accepted library qualification.

## Dependencies and review status

S119 accepted archive, existing scalar and configuration infrastructure,
original catalog source and verification references, SolidCraft 0.57.0.
S120 is accepted and archived; S121 implementation proceeds on its own
issue branch (PR #633). No rail source or regression edits in S120. The
first positive regression reproduced the expected frontend error before
product modification. Candidate implementation and complete evidence remain
subject to the ordered acceptance checkpoints.

## S119 test inventory and missed coverage

Diff S118 ef237a47 to accepted S119 180869b7 added three test-file changes:
- tests/integration/source/test_configuration_source.py: five test functions,
  nine parameterized cases (mixed 3, fixed-only 1, invalid bool/inf/nan 3,
  shared driver 1, duplicate target 1).
- tests/unit/backend/test_configuration_binding.py: one new scripted binding
  test, three depths, including missing native binding and wrong state.
- tests/integration/backend/solidcraft/test_adapter_sheet_continuation.py:
  one new native test with mixed and fixed-only cases (two cases).

Total 14 added cases, 12 without native CAD. The scripted binding test starts
from already constructed neutral IR; it is not an end-to-end StubConnector
source integration. The source witnesses use inline numeric fixed drivers;
none uses the actual uppercase dimensioned constants or arithmetic argument
binding. The missing coverage is semantic breadth and end-to-end composition,
not the number of native tests. New source/stub regressions are planned here,
not yet executed or implemented.

## Applied implementation checklist

Use the [implementation and regression review checklist](../architecture/implementation-checklist.md).
Initial coverage map; the old failures observed in the catalog do not count as
new regression results. Complete test IDs and evidence during implementation.

| Condition | Cheapest layer | Expected observation | Status |
| --- | --- | --- | --- |
| Literal 1000 and 519 | source | Existing supported fixed intent | Existing literal cases green; actual lengths pending |
| Module-level SUPPORT_LENGTH_MM | source | Fixed 1000, no named rail parameter | Actual consumer fails on S119; regression pending |
| WORKTOP_DEPTH_MM - 2 * PROFILE_DEPTH_MM | source | Fixed 519, no named rail parameter | Source audit; regression pending |
| Imported fixed constants and equivalent unit values | unit/source | Same canonical threshold semantics | Pending |
| Editable direct Parameter and shared/independent references | unit/source | Preserve exact editable identities | Existing cases green; mixed expression coverage pending |
| Parameter-dependent derived expression, invalid units and bool/nonfinite | unit/source | Existing supported boundary or explicit structured rejection | Partial existing coverage; new cases pending |
| Short/equal/long fixed values, both representations | unit/source | Exact nominal suppression state | Literal cases green; expression cases pending |
| Linked 1000/1000 and independent 519 through loader and backend | source/stub | Two rail definitions, three occurrences; no extra parameters/rules | Pending |
| Actual physical rail geometry, edits, reopen | native/consumer | Original openings, bodies, identity and STEP oracle | Actual consumer not yet qualified |


## S121 execution checkpoints (UTC, 2026-12-07)

- 16:54:50: draft PR #633 opened with unchanged catalog module fixtures and
  six fixed-expression source cases plus the original three-rail source
  extraction. No product implementation.
- First source-only run 47872289656 failed on two formatter diffs; both
  corrected exactly in one commit. No native CAD was selected.
- Run 47872520340 passed 1556 unit and static checks, but automatic draft
  defaults omit source integration; this is not red/green regression evidence.
- Run 47872806906 rejected a branch-local override because risk_reason is
  valid only with a backend collection selection. Inspected the existing
  selection parser and removed the invalid field, without changing CI policy.
- Red run 47873071963 on b1989d58: static/unit passed, source integration
  failed at the first new fixed constant (50 mm) with the original
  frontend/configuration.py:73 diagnostic. No native worker. Fail-fast did not
  execute the subsequent new cases; original full consumer failure remains
  independently recorded.
- Repair: reuse dependency traversal, length-role validation and canonical
  evaluation at suppression_configuration; preserve direct editable
  declaration handling and the existing fixed-state IR/backend. Negative
  dimension/dependency cases and the editable display-unit witness added.
  The repair is a candidate until source qualification and later gates pass.

- Run 47873547157 found two formatter diffs in the repair/test; applied both.
- Run 47874303718 passed lint, format, API preflight and mypy; architecture
  correctly rejected three newly introduced frontend dependency edges. Permit
  only the existing neutral IR dependency traversal and unit resolver, plus
  the shared diagnostic type, in the explicit module dependency inventory.
  No frontend-to-backend edge or broad exception is introduced.
- Added a source-to-StubConnector regression with independently captured S119
  native responses and explicitly adapted symbolic geometry requests. It
  checks distinct fixed feature IDs, linked ownership and absence of native
  parameter/configuration commands. Replay has not yet been qualified.
