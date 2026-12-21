# S176 — Linear pattern count and extent

Date: 2026-12-15 UTC. Change 0445, PR #1094, issues #947/#948.

## Accepted scope and architecture

Existing Shape.linear_pattern and Sketch.linear_pattern accept a positive
extent instead of spacing, with original-inclusive count (1–500).
Preserve independent authored count and extent expressions, initial
count one, alignment/reversal, exact source selection and existing
spacing API. An ordinary body pattern still denotes a material set
even if its initial count is one. No model-source migration.

Existing BodyPatternIR and RectangularPatternIR remain the owners.
Shared linear_pitch validates the input choice and determines initial
uniform pitch. The SolidCraft commands retain the count_extent mode
and original expressions rather than a frozen pitch. GridBinding
resolves collapsed axes without dividing by zero, preserving legacy
uniform-grid tolerance. Existing source selection, material result
demand and execution paths are reused. The selected-profile witnesses
bind actual curve identities and prove retained cut positions after
extent edits. No new pattern class, registry, executor or runtime
revision. Product diff: seven Python files, +116/-18 lines (net +98).

Production comparison: SCPF 0baee90c provides count + spacing, not
this extent option. CBPF retains its existing public syntax and result
ownership; the added option is an extension, not a parity claim.

## Verification and release evidence

| Check | Result |
| --- | --- |
| Candidate | 284dd86159235d879b44ba384a51d50c18cc5131 |
| Focused source | 49553854129, passed |
| Focused geometry | 49554922406, eight cases passed |
| Full Ready | 49555436410, passed |
| Tested merge | a08ee052c489aa82dca4f7392ed6e22e4f12b6bf |
| Merged DEV | e3d8dfeaecc0f63b3bf3c03d86f5b90cadcf1534 |
| Permanent | 49557430414, qualification and archive jobs passed |
| Evidence | 3e85eeaa123e190b090a251fd726dd983e722ed3 |
| Archive | snapshot/step0176, cc40e02a342048ff7bde9534ffb1a204c0540b51 |
| Extended | 49558822621, independent qualification passed |
| Exact candidate, merge and DEV tree | eff49bfaf775f005c494b3ecbe073a6a9016c693 |

Full Ready and permanent: 2287 unit, 504 source integration, 539
tooling, seven architecture and 894 measured SolidCraft cases, total
4231. All required checks passed. The archive comparison against the
accepted source reports no changed files. The eight measured new
cases include independent body/sketch/applied-cut rows (start and
centered reverse), saved count 1 to 4 to 3 to 1 to 4 and extent
edits, plus selected profile count-one and four-instance rows.
Existing source examples and spacing inspection encoding remain valid.
The actual accepted changelog and API reference include both extent
forms. The archive remains immutable.

## Execution efficiency and improvement

### Historical performance comparison (19 December 2026)

| Measurement | [S175](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0175/manifest.json) | [S176](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0176/manifest.json) |
| --- | ---: | ---: |
| Full qualification (s) | 358.3 | 307.8 |
| CAD phase (s) | 278.1 | 242.3 |
| CAD cases | 886 | 894 |
| CAD workers | 4 | 4 |
| CLI launches | 1057 | 1057 |
| Tooling (s) | 36.8 | 28.6 |
| Unit (s) | 11.5 | 9.0 |
| Source integration (s) | 3.6 | 2.9 |

Qualification was 50.4 s shorter; CAD was 35.8 s shorter. The CAD inventory changes by 8 cases and 0 launches; inspect the added geometry and replay work rather than treating case count as a cost model. The largest recorded CAD case costs were `test_combined_worktop_saved_geometry` (15.5 s) and `test_native_composed_seat_on_orthogonal_arms` (12.2 s). The timings are from separate hosted executions, not a causal benchmark; counts come from the corresponding backend JUnit inventories. No additional active work or interruption duration is inferred.

**CAD workload by exact JUnit identity.** 886 common cases: 959.6 → 791.9 summed case-seconds; 8 added identities (6.4 s), 0 removed (0.0 s). Median matched-case time ratio 0.83 across 866 cases lasting at least 0.1 s in both reports. Largest added-identity module costs: `test_adapter_linear_extent` (8 cases, 6.4 s). These are [predecessor](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0175/tests/backend.xml) and [current](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/2af438b462796923bda7d83d504ba0325da3e1f4/step0176/tests/backend.xml) case observations, not parallel wall time or proof that renamed cases added new coverage.

Focused runs 49553352394 and 49553579483 failed import order and
formatting respectively; 49554764410 also failed formatting of the
new verification marker. Corrected the exact formatting without
weakening assertions. Cheap qualification 49553854129 passed.
Measured focused run 49554335939 passed six cases; the following
focused 49554922406 added two selected-profile cases and passed all
eight. Full Ready backend elapsed 366.5 s, tooling 45.2 s. Permanent
re-executed the full selected suite: backend 242.3 s, tooling 28.6 s.
No controlled performance attribution is established.

Maintainer continuation at 13:59 UTC: verified full Ready against the
exact current head/base/merge tree, used the owner-authorized merge
command, and verified permanent qualification and archive. During
the permanent gate, reviewed actual row arithmetic and owner paths,
extended isolated #1092 feasibility fixtures for cyclic gap lists,
applied cuts and endpoint identity, and prepared independent finite
and mixed extrusion-side probes. No dependent product implementation
was started. The full elapsed active work duration is not recorded.
There was avoidable CI repetition from connector-authored formatting;
apply exact formatter changes and batch cheap checks before runtime.

## Remaining scope and next proposal

Extent with explicit omission or automatic suppression remains
unqualified. Do not equate this with a general SolidCraft inability.
Two-axis independent distance modes, gap lists and extent-derived
counts are not part of the accepted product. Existing row source
eligibility is unchanged. Review of the next distance contract is
required before implementing it.

Independent research #1092 run 49554791047 passed ten direct cases,
including count + cyclic gap list. Run 49555744681 passed all eighteen
direct cases, including spacing + extent and optional end copies.
These are feasibility, not product qualification. Follow-up research
head f32751ea contains additional unqualified probes and a concrete
next public proposal. Complete the remaining two linear distance
modes through one shared initial quantity/station contract, subject
to approval; retain both existing source owners and result paths.
Do not start a parallel architecture program. Two-axis modes and
extrusion extent work remain subsequent P4 items. No MAIN, production
Forge or runtime changes.
