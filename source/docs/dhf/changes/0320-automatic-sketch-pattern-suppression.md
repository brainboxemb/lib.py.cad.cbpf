# Change 0320 — Automatic sketch-pattern suppression (S127, #626)

Maintainer requested implementation of S127 on 2026-12-08. Begin from
DEV 9544e8a8bf8ecc456885f56972530c57f45ab2d1, accepted S126 source
3526f7fe28f67d9fa136fbcf1f82a02697f574f8 and immutable snapshot
e600639998b8e515a7698d6ef6d576e418d7e987. I001/I002 and historical Pages
repair #679 remain independent. This is the change-first investigation
record, not a completed or qualified public contract.

## Objective and limits

A modeler authors a valid positive linear sketch pattern and explicitly opts
in to an empty group on subsequent native edits. Candidate spelling from
#626: `sketch.linear_pattern(seed, count=count, spacing=..., direction=...,
auto_suppress=True)`. The logical count includes the seed. Initial zero,
negative, fractional, nonfinite or otherwise invalid counts are errors;
without opt-in behavior is unchanged. Later zero must remove the seed as
well as its copies, not just hide copies. Other profiles and operations in
the sketch must continue to work. Reactivation must retain native ownership
and persisted identities. No hidden user parameter, Python replay, geometry
fork, rail-specific workaround or implicit repair of invalid initial models.
Do not replace or redefine the accepted S119 explicit feature switch.
Rectangular, circular and solid-feature pattern extensions are separate
design questions, not automatically included.

## Source feasibility before public implementation

Runtime.yml pins SolidCraft 0.57.0; tag resolves to
7e2995b7b28dc8bde00ff9159c191839a95634f6. Inspect that exact release,
not the upstream main branch.

- [Native sketch command](https://github.com/tangency-labs/solidcraft/blob/7e2995b7b28dc8bde00ff9159c191839a95634f6/crates/engine/src/cmd/sketch_pattern.rs#L299)
  validates rectangular count as an integer in 1..MAX_COPIES. The saved
  pattern is inserted into the owning sketch's patterns vector, with its
  string ID, source entities, generated instances and expressions.
- [Sketch pattern model](https://github.com/tangency-labs/solidcraft/blob/7e2995b7b28dc8bde00ff9159c191839a95634f6/crates/sketch/src/pattern.rs)
  identifies slot zero as the original and validates positive grid counts;
  generated slots explicitly exclude (0,0). A count of one therefore
  cannot mean an empty source group.
- [Native configuration rules](https://github.com/tangency-labs/solidcraft/blob/7e2995b7b28dc8bde00ff9159c191839a95634f6/crates/doc/src/config_rules.rs#L60)
  expose DriveSuppression { feature: u64, value: bool }, targeting
  document features, not individual string-ID sketch patterns or curves.
  The ordinary parameter-edit path applies feature suppression before
  rebuild (engine cmd/parameters.rs, switch_by_rules). A whole-sketch
  or whole-cut switch does not establish mixed-sketch suppression.
- CBPF RectangularPatternIR validates 1..500 and forbids suppression of
  the original centered seed. Its existing suppress mask is a fixed list
  of grid indices, not a parameter condition. The native translator
  preserves count expressions and binds exact source curves. Do not
  weaken these checks or repurpose the fixed mask.
- Pinned production SCPF 538faa7e999b5b40c111d1a7c105bbceb15c7ce5,
  cadlib/src/scpf/frontend/patterns.py: positive-count pattern contract
  remains the baseline, not evidence for automatic sketch group removal.
  The proposed behavior is an additive CBPF capability. Production code
  and existing API remain untouched.

These source observations are a concrete feasibility concern, not a
runtime observation. Existing S114/S119 native evidence proves positive
counts and explicit feature-level suppression only. Native sketch-local,
parameter-driven group removal is not established by that evidence.
Do not publish an auto_suppress option that merely clamps zero to one.

## Ordered implementation and acceptance gates

1. Reproduce the pinned native boundary using a valid mixed sketch with
   independent mandatory and optional circle groups. Observe original
   curves, pattern IDs, profiles and material volume before edits and
   on 2 -> 0 -> 1 -> 3; record rejected edit/invalid geometry explicitly.
   Inspect available native suppression targets and restoration after
   save/reopen. Use a focused adapter probe, not the public new API.
2. Establish a native representation for removing both seed and copies
   while leaving unrelated profiles active. A manual construction toggle,
   suppressing the entire sketch/cut, or splitting one authored sketch
   into hidden separate cuts does not establish that contract. If the
   pinned engine has no clean representation, stop public implementation
   and report exact evidence and native capability gap. Retain the
   accepted explicit feature-switch API.
3. Only on positive feasibility: review semantic ownership of the opted-in
   pattern, selected profiles, shared sources and dependent extrusions.
   Reuse existing neutral pattern/scalar IR and native rule machinery if
   equivalent; no new parallel evaluator. Record the precise public
   signature and independent specification/verification criteria before
   production changes. Reject unsupported combinations explicitly.
4. Implement the bounded linear case with frontend and neutral validation,
   symbolic dependency preservation, native binding and exact identity
   checks. Add independent unit/adapter and complete-chain examples.
   Preserve existing API IDs, semantics and tests.
5. Native acceptance: initially valid L=250 -> 50 -> 150 -> 350 mm,
   counts 2 -> 0 -> 1 -> 3; include threshold equality and either side.
   Check exact active profiles, centers, independent volume, bounds,
   feature identities, ordinary native save/reopen, linked/independent
   definitions and applicable flat sheet patterns. Mandatory groups remain
   active. Zero at initial construction with or without opt-in and invalid
   later counts remain errors. No new visible parameter or Python replay.
6. Only after design and source/native gates pass, advance ci.yml to S127,
   run exact full qualification and governed merge to DEV, permanent
   qualification and immutable archive. Write the final retrospective in a
   separate Markdown PR after permanent acceptance. MAIN promotion is not
   authorized here. Do not change S126 history or race independent I002.

Status: source audit completed; native feasibility not yet executed.
No production implementation, accepted S127 qualification or merge claimed.

## Iteration — exact native saved-edit path

2026-12-08: verified the pinned release's
[Document::apply_pattern_values](https://github.com/tangency-labs/solidcraft/blob/7e2995b7b28dc8bde00ff9159c191839a95634f6/crates/doc/src/document.rs#L8599).
It evaluates retained count expressions on every solve and rejects values
outside 1..500 or with a fractional part before calling update_pattern.
The native sketch pattern structure validates that instances.len() equals
n1*n2-1. Thus even a *later* logical zero is not represented by this
native pattern contract. The
[construction command schema](https://github.com/tangency-labs/solidcraft/blob/7e2995b7b28dc8bde00ff9159c191839a95634f6/crates/engine/src/schema/sketch_session.rs#L536)
only accepts an optional literal boolean, no parameter expression or
persistent sketch-local rule. The config rule effect enum has no curve or
pattern target. These are source-level blockers, awaiting runtime evidence.

Draft #681 adds an exploratory mixed-sketch probe with a fixed 80x80x4 mm
plate to isolate the count condition from receiver resize. Two mandatory
R2 circles and initially two optional R2 circles share one physical cut.
The independently expected positive states have 4, 3, 5, 3, 4 holes for
L=250,150,350,91.7,250 respectively. At L=50 record actual native
response and geometry if valid rather than calling a rejected edit a
successful suppression. Save/reopen, retained seed/cut identity and
native rule target rejection are inspected. The real length-driven stock,
linked definitions and sheet-specific cases remain acceptance gates, not
claims based on this probe.

First draft run 48073792777 stopped at Ruff format (one long test
signature); lint passed and eight owner modules passed. No native run
occurred. Correct formatting before reattempt. The current impact selector
expands the requested collection to core and primary-smoke too; retain
that existing policy, do not bypass the additional regressions.

## Focused native result (2026-12-08)

Run [48074128761](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48074128761)
passed static and 80 selected native cases (468 deselected, 27.79 s
pytest, 28.0 s backend); all eight independent owner modules passed.
Head 8d89ea23a5276a88c5428c4fdff6c5266e043e5b, tested merge
add252b2f364437b52b02a44eecc1c22dcb58661. Downloaded evidence
artifact 16174945463, SHA256
d97563a2203ee17d24e9f73c633cd65e80aa92e8cffc553664fc7e853379c942.
Inspected observations.json, JUnit, manifest and both saved native
document.json members independently. This is a passed diagnostic probe,
not a pass of S127's desired zero-count behavior.

| Driver length | Requested optional count | Actual total holes | Volume mm3 |
| --- | ---: | ---: | ---: |
| 250 | 2 | 4 | 25398.938070 |
| 50 | 0 | Edit rejected | No accepted zero state |
| 150 | 1 | 3 | 25449.203553 |
| 350 | 3 | 5 | 25348.672588 |
| 91.7 | 1 | 3 | 25449.203553 |
| 250 | 2 | 4 | 25398.938070 |

Expected volume for N holes is (6400 - N*4*pi)*4. The intended zero
state would have two holes and volume 25499.469035 mm3. Native
parameters.change rejected L=50 with:
`pattern \`count\` must be a positive integer from 1 to 500`.
Native config.rule rejected the observed optional pattern ID pat2:
`invalid parameters for \`config.rule\`: there is no feature named \`pat2\``.
The saved documents retain sketch 2, extrude 3, pat1 and pat2 and
original seeds; mandatory generated curve c1 is retained. Removed
optional copy c2 was recreated as c3/c4 and then c5 under ordinary
positive resizing; do not claim stable identities of deleted copies.
The optional count expression persisted unchanged. No Python replay.

A second diagnostic phase is prepared to assert the observed zero
rejection and unchanged accepted state, and directly contrast two
tempting alternatives on the same saved mixed sketch: clamping the
native count to one retains the optional seed; suppressing the entire
dependent extrusion loses the mandatory openings too. This is a
deliberate negative-control experiment, not an implementation workaround.

## Maintainer scope correction — 2026-12-08 14:22 UTC

Supersedes the mixed-sketch acceptance gate and the earlier recommendation to
park S127. The requested functionality is API convenience over accepted
S116/S119 feature suppression: the modeler adds `auto_suppress=True` to
`Sketch.linear_pattern` and **does not** call `feature_suppress_when()` or
author a second suppression condition. No new native sketch-local capability
is required for the existing supported cases. Preserve the above negative
experiments as history; mixed mandatory/optional profiles in one cut remain
unsupported and must be rejected explicitly, not silently split or suppressed.
Do not require an upstream engine change or a new engine release.

Implementation decision: preserve the logical original-inclusive count and
the opt-in in neutral pattern IR, validate initial 1..500 as before. At final
model resolution bind the exclusive sketch extrusion to its exact applied
cut, within the accepted S119 scope (final ordinary cut or eligible pre-fold
sheet cut). Reuse ConfigurationIR and SuppressionSwitchIR and the existing
native rule/feature binding; do not mutate geometry topology, invent a
visible user parameter or require another public statement. A fixed positive
count needs no switch. Manual configuration conflicts and mixed/chained
patterns or explicit selected profiles are rejected.

Native count lowering is `if(count, count, 1)` (exact zero only, unlike
max(1,count), which would also mask negative and fractional invalid counts).
For an inline count expression, the rule schema requires an existing
named comparison operand; compare an existing editable dependency against
a conditional expression of the same unit: `if(count, driver,
driver + max(abs(driver), 1 unit))`, using complementary lt/ge comparisons.
This expresses count==0 without adding a user parameter; both native
branches are evaluated and the original count remains validated by the
sketch engine. The comparison anchor is not an independently authored
threshold and all expression dependencies must be retained. Verify this
native lowering before acceptance, including direct count, multiple
dependencies, invalid negative/fractional values, save/reopen and independent
volume. Existing explicit S119 switches remain unchanged. No promise of
identity resurrection for deleted generated copies.

Acceptance: public source with only the opt-in, no explicit suppression
statement; initial valid count 2; 2 -> 0 -> 1 -> 3 and threshold both sides;
ordinary native changes and reopened file retain cut identity, exact physical
hole counts and volume. At zero the sketch retains its legal seed but the
entire dependent cut is suppressed, as intended. Separate mandatory cuts
remain active. Initial zero/invalid inputs and unsupported usage fail
before native execution. Verify eligible sheet cuts, linked and independent
definitions and fixed positive arguments; full qualification only after the
bounded contract is established. Generic sketch-local suppression is a
separate future capability, not a blocker to this S127.

Status: corrected design, implementation in progress; no S127 merge or
qualification claimed.

## Corrected API first green native witness

Draft head a69ca8f250ac1a3254b5d990aa4b92251ba2e9b1,
[run 48082844624](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48082844624):
static (including architecture and API contract), 1645 unit cases, 81
selected native cases (468 deselected, 38.65 s native pytest), and eight
owner modules passed. TEST-SKPAT-AUTO-SAVED passed on the actual public
API, separate mandatory cut and exact native optional cut, with only
length_mm as user parameter, 250 -> 50 -> 150 -> 350 -> 91.6 -> 91.7 ->
91.8. No explicit suppression statement. Evidence artifact 16178395493.
Earlier corrective implementation runs stopped on formatting, type
inference and exact architecture dependency inventory; all corrected
without weakening checks. This is focused evidence only, not S127
acceptance. Further direct/multiple-dependency, invalid-edit, actual
mounting rail, independent/linked sheet tests are now prepared.

## Expanded native verification and candidate qualification

Run 48084220516 passed the direct and two-dependency count domain tests,
including atomic rejection of negative, fractional and excessive nonzero
counts while the optional cut was off. The assembly test then exposed
an internal ModelIR projection that tried to recreate document-level
configuration on a multi-root local planning group. The implementation
now derives switches once at the final model boundary and forwards those
exact switches through local assembly planning, rather than weakening
configuration ownership validation.

[Focused run 48085020336](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48085020336)
at head 043216c3dfece12ca54b0d5f7572cf8aa32b4f9e passed static, docs,
1645 unit cases, and 88 selected native cases (465 deselected; 45.69 s
native pytest). All eight tooling modules passed. The new public saved
edit, direct and derived count domain, independent folded sheet definitions,
linked occurrences and fixed positive definition, and the actual mounting
rail opt-in example (50–2000 mm) all passed. Both old explicit and new
automatic rail variants are tested. Evidence artifact 16178773142,
SHA256 d4c078d4c3506f0d8a19ed791e0789727ee9bd847cd5003b48584b3f52b0a8b0.

The mixed-sketch native capability probe is retired from the candidate
suite, not made a permanent engine-limitation assertion. Its source and
observations remain in the earlier commits and evidence artifacts; the
public unsupported-context rejection remains covered. The actual contract
is the automatic exclusive-cut API, not native sketch-level suppression.

Advance only the draft branch to step0127 and request all five qualification
layers without a model collection filter. No DEV merge, permanent
qualification, archive or MAIN promotion is claimed by this candidate.

## Accepted outcome

Accepted #681 at ae2c76e7; permanent 48087751264 and immutable snapshot 656e2b6d verified. See [final retrospective](../history/reviews/step0127-pattern-suppression.md).
