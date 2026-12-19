# I010 — Component authoring test ownership

Accepted on DEV on 2026-12-09. Issue [#721](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/721), [PR #722](https://github.com/brainboxemb/lib.py.cad.cbpf/pull/722), Change 0335. Parent program #374 (T09). No modeling step advancement.

## Result and engineering significance

The moved frontend cases retain their existing assertions and verification relationships. Ready took 225.95 s; adoption validation took 38.29 s with no repeated execution. The scheduling experiment modeled only 1.63–4.91 s of maximum worker-load improvement, not an actual runtime saving. Two avoidable source preflight failures remain recorded.

*Retrospective reading note — 19 December 2026.*

## Implementation and scope

Ten direct frontend functions, representing fifteen collected unit cases, moved from four legacy files into three owned frontend modules. Eleven other functions remain in the original modules because they exercise the Forge loader or SolidCraft command translation. All 21 original function blocks, including decorators and assertions, compare exactly after removing only the new Given/When/Then descriptions and formatter-required spacing. The six existing presentation TEST/VER markers are unchanged. Import cleanup is limited to the moved responsibilities. No product, specification, qualification selection, workflow, runtime or historical snapshot change.

## Verification and release evidence

| Check | Run | Result |
| --- | --- | --- |
| First draft | 48249174804 | Lint failed: retained ForgeError import missing |
| Second draft | 48249365932 | Format failed: missing blank lines before two nested decorators |
| Corrected draft | 48249509046 | Source checks passed, 23.61 s |
| Exact Ready | 48249770407 | All five layers passed, 225.95 s |
| Permanent DEV and agent | 48250561232 | Evidence adoption passed, 38.29 s validation, no repeated tests |
| Extended | 48250851712 | Three CAD cases passed, 557 omitted, 72.95 s |
| DEV Pages | 48250976589 | Documents, renderer audit and publication passed |

Base 2a86eec318410db8e2f4072067b81d5242dcb003 differs from accepted I009 1b68e6b1549283228ef319231bfb7422da1f8a38 only in five Markdown paths. Ready head a8c30c9a860199da12e0823f6158f1b2d0cc30cf; tested merge 6878d7af0d080b5e9a362c3bb399304d9f04f72b. Governed squash 42867ccc9423ea34e79ca8b856c7d289fe04bb5a; accepted and tested tree ab752af1cb6295b2cb5d2e528976773fde88fe69 match exactly.

Downloaded actual I009 permanent artifact 16256738625, draft 16257128551, Ready 16258358799 and permanent I010 16258558776. All eight complete JUnit reports match after exactly the 15 declared unit case paths. All 344 logical TEST declarations and their VER relationships, 786 observed passing case/status/artifact records and 257 diagnostic records match. Complete selection and composition evidence are identical except composition execution SHA. Specifications, modeling and API JSON are byte-identical.

| Measure | Before | After |
| --- | ---: | ---: |
| Unit passed | 1656 | 1656 |
| Source integration passed | 164 | 164 |
| Primary CAD passed | 543 | 543 |
| Tooling passed | 392 | 392 |
| Tooling skipped | 2 | 2 |
| Review functions | 1050 | 1050 |
| Documented | 512 | 522 |
| Legacy-pending | 538 | 528 |
| Source legacy-pending | 425 | 415 |
| Primary CAD legacy-pending | 113 | 113 |

All other passing cases retained: six static, one active API, one source documentation contract and one documentation evidence test. Selection remains 560 collected, 543 primary, 17 omitted including 14 retired. The retained review records are equal excluding line shifts; only the ten expected ownership/description changes occur.

## Publication and performance

The permanent evidence archive contains every original Ready step file unchanged, with only the adoption.json receipt added. The receipt binds the tested execution to the exact accepted source and tree, validates 23 checks and 818 CAD sessions, and records zero repeated test executions. Original Ready duration 225.95 s (SolidCraft backend 150.63 s); adoption validation 38.29 s, 187.65 s less than executing that original qualification. This is measured evidence-reuse efficiency, not a speedup from test ownership. The preceding I009 permanent qualification took 154.07 s, including 99.22 s for CAD; independent hosted runners vary, so no causal runtime comparison is claimed.

Durable build/dev 428563e517caabdeeb0c65aa6bd3b55eadde96d0 and doc/dev 920580c96403f632e87b055510e10908f467925f identify accepted I010 source and matching agent inputs without stale status at publication. Renderer audit: 305 verification rows, 184 API destinations, 25 detailed pages, 153 examples, 59 with exact VER links. All 128 historical build step tree IDs match the pre-I010 listing at 05f6ae8dfe36861f808d050795dea0a110db0bbf. Snapshot/step0130 remains 54b90f608bc153d68d276e03a43d355b2fb89919. Archive acceptance correctly skipped. No MAIN promotion.

## Independent preparation and iteration account

During I010 qualification, reviewed the next bounded parameter-authoring slice and compared its actual cases. I011 #723/#724, Change 0336, was documented and implemented on a separate draft branch while permanent publication ran: 11 moved functions in two owned modules, 22 retained functions, exact original blocks after new descriptions, no overlapping changed files with I010. Draft 48251035276 passed in 19.44 s; actual evidence comparison against adopted I010 verifies exactly 11 mapped cases, all other source outcomes, all 344 TEST declarations and 479 observed unit case records. The candidate inventory is 533 documented and 517 legacy-pending. I011 is not yet accepted and does not compete with S131's integration boundary.

Read-only scheduling analysis on three actual full artifacts with the same 543 primary cases and 106 module basenames reproduced the existing four-worker longest-first partitions. Observed worker elapsed ranges 88.55–96.54 s, 124.00–135.81 s and 88.27–96.53 s. Training measured weights on two runs and evaluating the omitted run's case durations modeled reductions in maximum worker summed case time of 1.63, 4.91 and 3.80 s. No actual repartition was run; contention can change. A separate expensive qualification is not justified for this small modeled gain. Record the analysis in #374 for a later compatible slice, not a new performance claim.

The interactive continuation began at 07:03:23 UTC and this retrospective was prepared around 07:22 UTC (about 19 minutes elapsed, not a measured continuous productive duration). The initial missing import and two formatting corrections were avoidable preflight errors; all corrected before expensive qualification. While qualification ran, independently compared evidence, examined the scheduling data, verified publication and prepared I011. No changes to another workstream, repeated full qualification request, artificial waiting or historical rewrite. The requested 30-minute overall continuation was not yet achieved at retrospective preparation; any subsequent work is reported separately.
