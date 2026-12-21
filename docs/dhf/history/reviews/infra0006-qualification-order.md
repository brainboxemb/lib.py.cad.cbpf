# I006 — Qualification execution order

Accepted on DEV 2026-12-08. Issue [#698](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/698), [PR #699](https://github.com/brainboxemb/lib.py.cad.cbpf/pull/699), Changes 0326 (I005 design) and 0327 (I006 implementation).

## Result and engineering significance

Moving the existing source-contract barrier ahead of CAD avoided 540 CAD tests in the deliberate invalid-source witness (184.7 to 61.9 s). The 221.4 s full Ready and 33.5 s adoption validation have different purposes. Successful fresh runtime was not demonstrated to improve. The Pages failure was subsequently resolved in [I008](infra0008-native-ray-batching.md).

*Retrospective reading note — 19 December 2026.*

## Implementation and scope

The active-root layer list is the order of independent checks. ci.yml controls acceptance; a branch-owned build.yml may select a different exploratory priority. Setup, mandatory source prerequisites and the final observed-evidence phase retain their dependencies. Invalid backend-before-source order is rejected. Historical runner behavior is retained. No additional workflow, configuration file, scheduler or modeling step.

Split the previous mixed documentation test into a source-contract check (55 assertion statements) and final observed-evidence check (10). All 65 previous assertion statements were retained; the independent raw API inventory check also remains. The exact ordered check plan, dependencies, overlap flags and source documentation report now participate in qualification reuse validation.

## Verification and release evidence

| Check | Run | Result |
| --- | --- | --- |
| Source draft on S128 | 48133334730 | Passed, 32.1 s |
| Controlled full-scope source mismatch | 48133598682 | Expected failure, 61.9 s, no native execution |
| Restored source draft | 48133987103 | Passed |
| S128 full Ready | 48134203439 | Passed, 194.4 s |
| S129 exact-head/base Ready | 48140794241 | Passed, 221.4 s |
| Independent build module on S129 | 48140794241 | 284 passed, 2 skipped |
| Governed merge | 48142365589 | Passed |
| Permanent primary and agent publication | 48142446633 | Passed, adopted exact Ready evidence |
| Extended | 48142795888 | Passed, 63.4 s |
| Pages | 48143012997 | Documents published; render-lane failed, site publication skipped |

Ready head 8e1320474b3aaff8be15e3e611e0f2618edbc312 on DEV base 7ea9ff2a555793b502128da6457ab47a166961f9. Governed squash 6d34f389bd88c584d22a1de525b72533b3831adb. Original execution revision 96c7fe78a71fe9d00a3d39f061c17ff20e0d9d24; accepted tree 4b3c56f8130e31bd95d412fac003542ab0c321d1. Durable adoption identifies artifact 16204696471 and 23 checks; 1,656 unit, 160 integration, 541 native, 382 tooling passed (2 tooling skips), plus static and both documentation phases. The original execution contained 814 native sessions. Permanent validation took 33.4557 s with zero repeated tests. Agent index identifies the accepted source.

## Measured failure and reuse behavior

| Measurement | Before | After |
| --- | ---: | ---: |
| S128 missing ConstructionPlane expectation | 184.7 s (48118749750) | 61.9 s (48133598682) |
| Native wall time on that failure | 117.2 s | 0 s |
| Native tests executed | 540 | 0 |

The deliberate negative case failed at api_contract in 0.3 s; runtime_health, backend and composition evidence were blocked. Independent source integration continued under continue-on-error. Final evidence failed without observed CAD results. Correct inventory and inherited build.yml were restored. The 122.8 s difference (66.5%) is an observed comparison of failing runs, not a controlled successful-build speedup. S129 Ready took 221.4 s with native wall time 146.1 s. The permanent reuse result is 33.5 s validation versus 221.4 s original Ready, approximately 84.9% less elapsed runner work on that comparison, excluding independent Extended and publication.

## Acceptance and limitations

Q01–Q06: implemented and qualified, including independent priority dispatch, invalid order, both failure strategies, and source/observed assertion separation. Q07: ordered plan and source-report negative regressions passed; actual permanent adoption succeeded. Q08: S129 remained the active milestone. Its snapshot tag 0f415216a40d7dca447a307b3927acda49a88aa3 and historical manifest blob 3fa2d1bdc986703f32c4232efcce1539f0552c29 are unchanged; archive job skipped as intended. The build/dev comparison returned the first 300 changed files, all under current/ or agent/; this is not an exhaustive historical directory tree audit. No MAIN promotion. Q09: this report records verified outcomes and limitations.

Pages render-lane again failed in reader_audit.py:54 with "Verification matrix rows differ: dev". This reproduces the I004 adopted-evidence publication failure tracked in [#691](https://github.com/brainboxemb/lib.py.cad.cbpf/pull/691); the corrective PR has been informed. Do not claim a green website or complete publication-consumer verification. The primary evidence and independent Extended passed. Historical reader execution was not exhaustively replayed.

## Iteration account

Implementation, source checks and the deliberate negative witness were completed before the initial S128 Ready result. Integration was deferred because the modeling owner explicitly requested an uninterrupted S129 acceptance/archive window. After S129 and its report were accepted, the branch was refreshed against 7ea9ff2a without changing S129 tests, model, report or inherited request. The current Ready result completed at about 19:24 UTC; the maintainer requested continuation at 19:27 UTC, and the trusted merge and permanent qualification followed. This was not a measured continuous productive-work batch. The repeated qualification on the new base was required; no performance credit for idle waiting or full qualification reuse that did not occur. During the final independent checks, the next infrastructure package was investigated read-only. Retain the distinct Pages correction and do not claim its resolution.
