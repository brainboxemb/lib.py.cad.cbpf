# I016 — Body copy and parameter edit test ownership

Accepted software on DEV on 2026-12-09. [Issue #739](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/739), [PR #740](https://github.com/brainboxemb/lib.py.cad.cbpf/pull/740), Change 0343, parent #374 (T04/T09). No modeling milestone advancement.

## Result and engineering significance

The 13 migrated cases and 59 assertions remain intact. The focused run took 71.19 s, of which only 6.96 s was CAD testing and 21.60 s runtime health. Reducing its case count cannot establish a fix for startup cost. The full Ready and reuse validation remain separate observations.

*Retrospective reading note — 19 December 2026.*

## Implementation and scope

Three existing public Forge integration modules moved from tests/native_legacy to tests/integration/forge: test_body_copy_native.py, test_parameter_transforms_native.py and test_parameter_sketch_move_native.py. Four functions, 13 primary cases and all 59 original assertions retained. Shared workspace, query and example fixtures replace local or cross-test helpers; explicit Forge sessions, saved-model checks, trace paths and measurement expectations retained. One composition proof path changed. Three legacy inventory entries removed; no change to the primary, Extended or retired selection. No new TEST/VER coverage claimed for the four unmarked functions. No product or API change.

## Verification and release evidence

| Check | Run | Result |
| --- | --- | --- |
| Focused draft | 48266157800 | 13 requested cases passed; 71.19 s overall, 6.96 s SolidCraft |
| Refreshed draft | 48269142944 | 21.15 s source checks; eight module jobs passed |
| Exact Ready | 48269445415 | All layers passed; 149.36 s runner |
| Permanent DEV and agent | 48270269161 | Passed; accepted prior evidence, 29.0 s validation |
| Extended | 48270567471 | Passed |
| DEV Pages | 48270729222 | Passed |

Exact Ready head 120a46feb58176dced3e20ef7dacb0dd676c0fa2, base dc6edf4e9ded8021e3e61ae4bea78ef34ccc99e4, execution 1a4d4ef0858b4a772b5b69fc0ed038c578006b3a. Governed squash 57159194aee570ea6f36e6012c84c253dca4a8fb. The permanent job log confirms adoption from Ready run 48269445415. Ready artifact 16267226219, permanent artifact 16267261300. The prior acceptance comparison recorded on #740 reports:

| Measurement | Before | After |
| --- | ---: | ---: |
| Unit passed | 1668 | 1668 |
| Source integration passed | 164 | 164 |
| SolidCraft integration passed | 544 | 544 |
| Tooling passed | 438 | 438 |
| Tooling skipped | 2 | 2 |
| Review functions | 1051 | 1051 |
| Documented | 567 | 571 |
| Legacy-pending | 484 | 480 |
| Source legacy-pending | 380 | 380 |
| Primary CAD legacy-pending | 104 | 100 |

All eight JUnit identity/outcome sets match after precisely 13 path mappings; 355 TEST/VER declarations, 811 observed records and 255 diagnostic records unchanged. Full selection 561 collected, 544 primary, 17 omitted including 14 retired. The focused run exercised 13 selected cases, 548 omitted, no additional smoke. Fourteen linked trace paths retained, all 122 ordered requests match after workspace path normalization. Complete specifications, API and modeling equal; composition differs only by the declared body-copy proof mapping and source revision. These comparisons were recorded before merge; the closeout rechecked the live run results and adoption log, not a second download and comparison of the archives.

Archive acceptance skipped as intended. Verified snapshot/step0132 remains b4814567113f25744cf1a3805caabdbfdccaed60. Published documentation manifest names accepted source 57159194 and build/dev 6262804cc532cfd40dd0d61d08308db5db6e0cce, agent stale=false at that publication. No MAIN promotion.

## Efficiency and follow-up

The original focused evidence was retained while I015 published; then the three distinct legacy-list removals were reconciled and inherited build.yml restored before full Ready. No test assertion changed. The prior focused comparison initially assumed full-only docs.xml was available; corrected the comparison, not the tests. Permanent evidence validation took 29.0 s rather than executing the 149.36 s Ready qualification again (120.36 s difference, not a controlled benchmark). The focused run spent only 6.96 s in SolidCraft tests out of 71.19 s overall; runtime health 21.60 s, with a cold image pull observed but not separately timed. Further narrowing these tests is not a demonstrated solution to startup cost.

During qualification the next seven-case parameter-table migration was prepared, including a recorded local seven-case fixture behavior probe (#374); no implementation claim for I017. The separate incident #738 and early branch validation correction #745 must not be hidden by this closeout. Do not start a competing Ready qualification during S133 acceptance. The closeout used an issue/ branch based on the observed current DEV revision; only this Markdown file is changed.

The recorded PR timestamps span 08:59:29–09:23:18 UTC from opening to merge. This is elapsed PR time, not measured continuous productive time. Permanent and Extended checks followed; the present closeout independently verified their success. No claim of an uninterrupted 30-minute session or unattended work. Next: coordinate #745 and prepare I017 under #374 while retaining all existing acceptance gates.
