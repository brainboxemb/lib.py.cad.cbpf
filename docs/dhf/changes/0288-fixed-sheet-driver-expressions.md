# Change 0288 — Fixed scalar expressions in automatic sheet switches

Issue #620, follow-up to accepted Change 0283 / S119.
Proposed for the active S120 milestone as a bounded correction independent
of native Hinge Change 0285. Design review pending; no product implementation
authorized by this record alone. Preserve the accepted S119 snapshot.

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

Production SCPF parity pin for active S120: 538faa7e999b5b40c111d1a7c105bbceb15c7ce5.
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
4. Batch any necessary native confirmation with existing sheet-switch
   tests. Confirm fixed cut identities, nominal states, linked ownership,
   subsequent folds and reopening; no artificial native configuration
   entries or rules for fixed drivers. Avoid another full draft run.
5. Qualify the exact actual catalog Simple MFT source from PR #106, with
   only its CBPF dependency pin updated to the candidate. Verify original
   1000/1000/519 lengths, linked definitions, 40/40/21 complete openings,
   11 closed bodies, original placements/materials, only the two actual
   editable root parameters, four saved native edits, and independent
   historical STEP comparison (17 expected missing/changed cut regions).
   Preserve reference files and tolerances. If it still fails, diagnose
   and extend the same representative regression before another repair.
6. Required current-head/base library acceptance and permanent archive
   remain governed by existing policy. Record exact consumer evidence
   separately from library evidence. Do not describe #620 as resolved
   or close it until the actual consumer is demonstrated working.
   Preserve S119's immutable record and explicitly distinguish the
   follow-up correction from its already accepted library qualification.

## Dependencies and review status

S119 accepted archive, existing scalar and configuration infrastructure,
original catalog source and verification references, SolidCraft 0.57.0.
Current modeling branch is S120; coordinate this bounded independent
correction with its owner rather than creating duplicate implementation
branches. Change 0288 is a design record pending approval, not a claim
of a passing regression or a completed fix.
