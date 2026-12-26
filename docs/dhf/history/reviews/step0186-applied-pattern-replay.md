# S186 — Applied pattern replay

Accepted 26 December 2026 UTC. [Change 0467](../../changes/0467-s186-applied-pattern-replay.md),
[PR #1174](https://github.com/brainboxemb/lib.py.cad.cbpf/pull/1174), #1173, #475.

## Functional result and architecture

The existing applied pattern methods can select an immediate singular
join by its authored operation and exact planned feature span, instead
of excluding tools by concrete geometry class. The linear row covers
direct box, cylinder and straight or rounded detached Path2D extrusion
joins, and the qualified consuming Combine join. Direct cylinder joins
also pass rectangular, circular and path replay. Count and pitch edits
retain the receiving solid and exact source after saving and reopening.
See the S186 changelog for the modeling example and limits.

The 15 product, API, specification, verification and test files are
byte-identical to the reviewed CR 0464 implementation at `52c577245`.
Six production modules change; the existing planner and operation
identity remain responsible. One private demand query and set preserve
the receiver during selected join lowering; the existing extrusion
translator is reused. The consuming join is limited to the supported
default linear row. Shell lineage retains its old guard. No new public
signature, neutral IR, registry, runtime or migration.

This is not closure of #475. Grouped and mirror eligibility, symbolic
cylinder placement and other producer-dependent restrictions remain
for a separately designed change. Boss repetition and unmeasured
combinations are not claimed. No catalog pin or external project changed.

## Qualification and immutable evidence

| Check | Evidence |
| --- | --- |
| Candidate qualification | [51923738685](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/51923738685) |
| Ready, exact validated reuse | [51924424364](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/51924424364) |
| Ready packages | [51924548625](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/51924548625) |
| DEV accepted source | `5e0a0f4f2f20578c2dedc39b7efbfc532195847f` |
| Fresh permanent | [51924852687](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/51924852687) |
| Permanent packages | [51925523470](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/51925523470) |
| Published evidence | [51925729123](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/51925729123) |
| Archived manifest | [step0186](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/464b680e2a9026403d575f447173d78bfe844426/step0186/manifest.json) |
| Archive | [51925945664](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/51925945664), [snapshot/step0186](https://github.com/brainboxemb/lib.py.cad.cbpf/tree/snapshot/step0186) `c24293ff2ef2b66966aec73e04caa7cc39e80821` |
| Extended | [51925948201](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/51925948201) |

The primary manifest identifies the accepted source and all five gates
passed. Fresh tests: 2,787 unit, 518 integration, 980 SolidCraft backend
cases, plus architecture and documentation checks. Source/snapshot
comparison has no file differences. S185 snapshot `3177c3db` is unchanged.

## Process review

CR 0464 was incorrectly released within closed S185. The maintainer
withdrew v0.2.1; CR 0466 restored v0.2.0 on both lanes, with exact
permanent evidence. S186 was designed first and the existing functional
delta reapplied unchanged, independently qualified and archived. The
new policy requires a new step for changed observable CAD behavior.
No historical snapshot or tag was rewritten.

Permanent primary qualification took 289.2 s, above the 180 s objective.
The backend layer took 237.5 s. Additional runner and publication waits
occurred; no end-to-end labor-time estimate is claimed. No test
assertions or gates were removed in recovery. Release packaging and
stable promotion are separate CR 0468.
