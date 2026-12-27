# S188 — SolidCraft 0.74.0 compatibility

Accepted 27 December 2026.
[Change Request 0470](../../changes/0470-s188-solidcraft-074.md) ·
[Implementation PR #1182](https://github.com/brainboxemb/lib.py.cad.cbpf/pull/1182) ·
[Issue #1181](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/1181)

## Functional result

Existing CBPF models can use the new SolidCraft 0.74.0 runtime
without changing their Python modeling source. The complete
existing qualification, including saved-model edits and the S187
pattern/mirror compositions, passes. This is a runtime compatibility
step, not a feature expansion. The public signatures, neutral IR,
production code, geometry tolerances and required qualification
layers are unchanged.

The runtime pin changes in ci.yml from SolidCraft 0.61.0 /
Docker v0.3.14 to SolidCraft 0.74.0 / Docker v0.3.16. The exact
released image digest is
`sha256:b3c43db3082fe9731f0892b3a304fbd293c82eec9a161a5a18daf53d357c88f3`.
The permanent CBPF runtime health check observes this digest and
CLI version; no mutable edge image is used. Managed fonts and
host path policy are unchanged.

### Changed behavior and verification

| Case | 0.61.0 | 0.74.0 and accepted checks |
| --- | --- | --- |
| Saved scale factor outside allowed range | Invalid factor reported as nonpositive | Nonpositive and exclusive endpoint errors distinguished. All four invalid values, recovery and geometry assertions retained. |
| Invalid rounded-corner parameter edit | Structured per-feature error | Tool-level rejection now reaches the existing ForgeError diagnostic. Exact failing sketch, orientation refusal and unchanged material geometry are checked. Positive edits must still succeed. |
| Fixed grid selection after a selected curve is deleted | Feature or change error | Explicit warning naming the deleted curve; the omitted region is no longer cut. Original selection identity is retained and no substitute is selected. |

For the third case, a three-position circle grid initially selects
the first and third curves. Growing the grid to five preserves those
two selected IDs; the new members do not become selected. Shrinking
to two deletes the third selected curve (`c3`). The native feature
definition still refers to `c1` and `c3` and explicitly warns that
the latter region is left out. A 100 × 30 × 4 mm plate with two
diameter-4 mm bores initially has volume
12,000 − 2 × π × 4 × 4 mm³. After deletion the single bore at
(-20, 0) remains, with independently measured volume
11,949.734517542563 mm³. The unchanged authored profile IDs,
omission warning, exact remaining bore and material volume are
checked again after saving and reopening. The other surviving
grid member at (-10, 0) must not be used as a replacement.

This is a real native behavior difference, not a CBPF code fix.
The public selection contract already states that deletion can
invalidate the extrusion rather than guaranteeing a particular
native error envelope. The verification criterion and the select/
exclude API descriptions now state the measured warning behavior.
The previous immutable S187 test still records the former error
contract. No silent reselection or new tolerance allowance is
introduced.

## Implementation and scope

The initial candidate changed only ci.yml, build.yml and the
change design. Its first full qualification retained all previous
software and assertions. Nine of ten failed backend cases concerned
diagnostics of deliberately invalid edits; the tenth concerned
the deleted profile. No positive geometry failure remained after
the diagnostic checks and explicit profile observation were
corrected. The initial generated-API evidence failure was a
consequence of the failed native verification, not a separate
product failure.

The accepted change touches 11 files relative to the preceding
DEV: two runtime/build configuration files, two API descriptions,
one verification definition, three integration test files and
three Markdown documents. Production source changes: zero.
Test delta: 62 added and seven removed lines, retaining the same
case identities. Existing session diagnostics, geometry oracles,
composition specification and backend translators are reused.

The focused probe retained the old explicit-error assertion while
collecting the unexpected success response and actual material
result. Only then was the measured warning-based criterion adopted.
No conditional skip, expected failure, deleted test, relaxed
geometry tolerance or transferred SCPF acceptance exception.

### Production comparison and remaining limits

Production SCPF v0.30.4 is pinned at
`3cca596aa456f6c1fa94b1ddc43ce3fd6a2bd50a`. Its separate
0.74 candidate qualification still reports a saved Slot Family
deviation of +0.10667646235378925 mm³ against the 0.02 mm³
analytical tolerance. Earlier bracket/rail failures were reproduced
in independent consumer replays. Those are diagnostic findings
in other repositories, not exceptions to CBPF qualification.
No catalog dependency, production Forge or Docker source changes
are included in S188. Optional newly available SolidCraft commands,
further pattern/topology generalization and the exact #988 clamp
remain outside this step. Backward compatibility of 0.74-generated
saved files with older SolidCraft versions is unverified.
A warning on one omitted selected region is not a claim about
deletion of every selected region or arbitrary profile edits.

## Qualification and immutable evidence

| Check | Result |
| --- | --- |
| Released runtime | [Docker v0.3.16 tagged build](https://github.com/brainboxemb/docker.cad.solidcraft/actions/runs/52065171773), all three roles passed |
| Ready and dependent packages | [52067279452](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/52067279452), [52068113637](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/52068113637) |
| Accepted DEV | `c5e52d375e73936564864b62bc656a71dd563c46` |
| Permanent qualification | [52068474621](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/52068474621) |
| Permanent packages and publication | [52069106077](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/52069106077), [52069331531](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/52069331531) |
| Archived evidence | [step0188 manifest](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/de7ab30902df8ea123e171c017da9a65fe65417b/step0188/manifest.json) |
| Immutable snapshot | [snapshot/step0188](https://github.com/brainboxemb/lib.py.cad.cbpf/tree/snapshot/step0188), `0c9e5b2d43de9e3f48be681be4ac00c749b208e6` |
| Archive | [52069565195](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/52069565195), verified exact source and evidence |
| Extended | [52069567373](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/52069567373), four models and 26 composition cases passed |
| Agent publication | [52069627867](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/52069627867) |
| History | [52069616508](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/52069616508) |

The primary manifest identifies the accepted source and all five
gates passed. Primary qualification: 2,795 unit, 518 integration
and 990 SolidCraft backend cases, plus 13 architecture and API/
documentation checks. The four backend partitions passed 221,
198, 242 and 329 cases. Comparing archived S187 and S188 JUnit
identities by classname and test name found zero added and zero
removed identities in each of the three functional layers.
The snapshot has no file differences against the accepted DEV
source. S187 remains `a5c39605`. MAIN remains S186/v0.2.2.
Stable promotion and package release are outside this review.

## Execution efficiency and improvement

### Timeline and comparison

All times are UTC on 27 December 2026. PR #1182 opened at
05:58:05. The unchanged baseline completed its qualification
at 06:04:16, focused verification passed at 06:10:41, Ready
qualification passed at 06:19:46, DEV merged at 06:23:34 and
the permanent qualification passed at 06:29:13. The snapshot
tag was created at 06:34:49 and Extended passed at 06:36:14.
PR-open-to-archive elapsed time was 36 min 44 s; this includes
CI execution, dependency delays and human/agent activity and
is not an active-work duration.

| Same functional test inventory | S187 / 0.61.0 | S188 / 0.74.0 |
| --- | ---: | ---: |
| Permanent primary manifest duration | 433.3 s | 276.3 s |
| Permanent backend phase | 362.9 s | 221.9 s |
| Ready backend phase | 237.6 s | 346.3 s |
| Unit / integration / backend identities | 2795 / 518 / 990 | 2795 / 518 / 990 |

Permanent execution is about 36% shorter than the previous
step, but Ready execution was slower. These are different
runtime versions and uncontrolled runner measurements;
no controlled engine speedup is established. The 180 s target
was not reached. S188 has a smaller code delta than S187
and used two focused native runs rather than repeated full
runs for diagnosis. Comparable hands-on labor measurements
remain unavailable.

### Interruption register

- Two failed Draft runs: the deliberately unchanged runtime
  baseline identified all ten deviations, and the focused
  observation isolated the profile omission while preserving
  the earlier assertion. These were useful compatibility
  investigations, not discarded evidence.
- One cancelled Draft full run: making the final candidate
  Ready superseded its automatic Draft trigger. No completed
  duplicate full qualification was needed. Future submissions
  should avoid redundant requests where the existing workflow
  allows it.
- One response boundary after requesting Ready, before DEV
  integration. The user's continuation resumed the existing
  run. The available record does not establish avoidable
  unattended time; no separate feasibility gate or new user
  decision was needed for ordinary integration.
- Required waits: exact Ready package evidence before merge;
  permanent qualification, packages and publication before
  archive; archive and Extended completion before this final
  review. Archive and Extended ran concurrently. Work during
  earlier qualification included inspection of native command
  contracts, diagnosing test errors, and preparing focused
  corrections and documentation. Later intervals included
  repeated status polling and retrospective evidence collection.
- No failed static check, speculative production workaround,
  new runtime build or unnecessary separate product step was
  required. Improve CI transition visibility and reduce polling
  without bypassing the required source and artifact gates.

### Actions run review

Intervals are observed first and last job-log timestamps,
rounded to seconds. They exclude unobserved queue time.
The connector does not expose runner assignments or all
workflow timestamps. The primary job is qualify-read-only;
full runs have four backend partitions, focused runs select
only three relevant modules. Extended is independent.

| Run | Source | Job log interval (UTC) | Elapsed | Outcome |
| --- | --- | --- | ---: | --- |
| [52065814551](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/52065814551) | 389eb55f | 05:58:15–06:04:25 | 370 s | 980/990 backend, ten failures; backend 278.7 s |
| [52066745001](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/52066745001) | 41320a8a | 06:07:15–06:08:19 | 64 s | 14/15; observed omitted profile; backend 11.8 s |
| [52066988956](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/52066988956) | 5bcef254 | 06:09:42–06:10:45 | 63 s | 15/15 focused; backend 12.1 s |
| [52067251633](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/52067251633) | 21d59704 | unavailable | — | Cancelled Draft, superseded by Ready |
| [52067279452](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/52067279452) | 21d59704 | 06:12:32–06:19:58 | 446 s | Ready all gates; backend 346.3 s |
| [52068474621](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/52068474621) | c5e52d37 | 06:24:09–06:29:21 | 313 s | Permanent all gates; backend 221.9 s |
| [52069567373](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/52069567373) | c5e52d37 | 06:34:30–06:36:17 | 107 s | Extended four models, backend 56.6 s; composition 26 |

| Dependent run | Job and source binding | UTC interval | Elapsed |
| --- | --- | --- | ---: |
| [52068065776](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/52068065776) | PR follow-up dispatch; MAIN, exact Ready parent | 06:20:12–06:20:28 | 16 s |
| [52068113637](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/52068113637) | PR packages; exact Ready parent | 06:20:36–06:22:03 | 87 s observed span |
| [52068388122](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/52068388122) | Merge policy, MAIN, exact approved PR | 06:23:10–06:23:39 | 28 s merge |
| same | permanent qualification dispatch | 06:23:48–06:23:53 | 5 s |
| [52069071857](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/52069071857) | DEV follow-up, exact permanent parent | 06:29:56–06:30:07 | 11 s |
| [52069106077](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/52069106077) | permanent packages; c5e52d37 | 06:30:16–06:31:29 | 73 s observed span |
| [52069265618](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/52069265618) | publication dispatch | 06:31:48–06:32:05 | 18 s |
| [52069331531](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/52069331531) | publish-results; exact DEV | 06:32:21–06:34:22 | 121 s |
| [52069565195](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/52069565195) | archive-accepted; exact DEV/evidence | 06:34:27–06:34:57 | 30 s |
| [52069627867](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/52069627867) | publish-agent; exact DEV | 06:35:05–06:36:43 | 98 s |

PR packages: selector 12 s, followed by parallel common
20 s, pages 57 s, build 31 s, verification 41 s, documentation
19 s, archive 33 s and merge-policy 14 s. The dispatch-next
job was skipped. Permanent packages: selector 9 s, then
parallel build 44 s, pages 18 s, verification 40 s, common
19 s, documentation 22 s and archive 16 s, followed by
dispatch-next 1 s. The main merge workflow's parse-dispatch
and dispatch jobs were skipped. These are individual observed
job durations, not additive workflow wall times.

#### Associated trigger and publication inventory

The following automatic runs are observed on the stable base
during this PR and acceptance. They are not additional native
qualification results. Per-job elapsed times, runner assignments
and parent relations for every ancillary trigger were not exposed
in the summarized connector response. Their individual links
preserve the details.

| Type and outcome | Run IDs |
| --- | --- |
| PR claim change, skipped | [52066744983](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/52066744983), [52066988973](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/52066988973), [52067251634](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/52067251634) |
| PR follow-up trigger, success | [52067121778](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/52067121778) |
| PR follow-up trigger, skipped | [52066474804](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/52066474804), [52066867969](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/52066867969), [52067287234](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/52067287234) |
| Pages workflow_run, success | [52066474831](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/52066474831), [52066868081](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/52066868081), [52067121801](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/52067121801), [52067287231](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/52067287231), [52068065758](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/52068065758) |
| Pages workflow_run, skipped | [52066749070](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/52066749070), [52066992933](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/52066992933), [52067270652](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/52067270652) |
| Owner-command listeners, skipped | [52067328527](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/52067328527), [52067328760](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/52067328760), [52067328447](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/52067328447), [52068388451](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/52068388451), [52068388056](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/52068388056), [52068386280](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/52068386280), [52068386170](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/52068386170), [52068386781](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/52068386781) |
| Independent History Update, success | [52069616508](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/52069616508) |
| DEV Pages publication | [52069808305](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/52069808305); document publication passed, lane rendering still in progress at review preparation |

The already released Docker image and independent command
reference are infrastructure inputs, not new CBPF changes:
[Docker issue #58](https://github.com/brainboxemb/docker.cad.solidcraft/issues/58)
and [reference #130](https://github.com/brainboxemb/tool.cad.reference/issues/130).
The tagged build passed all role smoke tests. Other SCPF and
catalog qualification, prior S187 acceptance and unrelated
maintenance runs are not counted as S188 development runs.

The Markdown-only completion PR follows this review; it does not
replace the accepted software or historical snapshot. Its own
qualification and merge record remain separate. Exhaustive runner
allocation, queue timing and per-job measurements of the ancillary
triggers are a reporting limitation, not missing software gates.
