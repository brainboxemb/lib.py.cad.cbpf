# I015 — Presentation, Loft and Revolve integration test ownership

Accepted on DEV on 2026-12-09. Issue [#733](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/733), [PR #735](https://github.com/brainboxemb/lib.py.cad.cbpf/pull/735), Change 0341, parent #374 (T04/T09). No modeling milestone advancement.

## Result and engineering significance

The eleven relocated CAD cases retain their geometry, persistence and verification obligations. All 544 cases have identical four-worker partitions; the common-case median duration rose 35.0%. This is historical evidence of broad runner variation well before S185, rather than a local test-ownership regression.

*Retrospective reading note — 19 December 2026.*

## Implementation and scope

Three whole public Forge integration modules moved from tests/native_legacy to tests/integration/forge: test_presentation_native.py, test_loft_native.py and test_revolve_native.py. Nine existing functions and eleven collected primary cases, all nine exclusive TEST/VER relationships, and all 39 original assertion statements retained. Shared workspace, query and example fixtures replace cross-test imports and file-depth paths. Explicit independent Forge sessions, saved model edits, trace writing and named evidence workspaces are unchanged. Only the three legacy inventory entries are removed; the primary, Extended and retired lists remain intact. Nine VER owner labels now identify integration.forge; criteria, identifiers and relationships unchanged. The S132 direct path selection change is inherited unchanged, with the old model group registry absent.

## Verification and release evidence

| Check | Run | Result |
| --- | --- | --- |
| Independent draft | 48260898268 | Source 33.00 s; eight module jobs passed |
| Refreshed S132 draft | 48265074447 | Source 17.77 s; eight module jobs passed |
| Exact Ready | 48265709606 | All five layers passed, 209.32 s |
| Permanent DEV and agent | 48266808880 | Evidence adoption passed, 36.99 s validation, no repeated tests |
| Extended | 48267142537 | Three cases passed, 558 omitted, 67.49 s |
| DEV Pages | 48267332269 | Document generation, rendering and publication passed |

Independent head 3abc3c83f7a0dc3e908d797391164c8009101583 based on 60572962901f700b1a7559ec618496e09c523464. S132 DEV 9bb23bdba99ffe8b459ea0006028aadfc33be7f1 was accepted in run 48264754441. The two-parent synchronization 08d8f6f5c30480e05b21d04fae1549c25eda93e5 preserves all 11 physical I015 paths and the 15 disjoint upstream paths. Recursive tree comparison verified all 1784 file entries, with zero unexpected changes. Exact tested merge ef6f2bbe46377511958901ca35138525972785fe and accepted governed squash acd3d10e1e5195470d9926b4390b8c465b9dd155 have identical tree 27b84544e9e39d13c81ba51e7538983880d09221.

Actual S132 permanent artifact 16264202932, I015 refreshed draft 16264793488, Ready 16264349054 and permanent 16265797100 were downloaded and compared. The complete eight JUnit identity and outcome multisets match after only the eleven explicit CAD path mappings.

| Measurement | Before | After |
| --- | ---: | ---: |
| Unit passed | 1668 | 1668 |
| Source integration passed | 164 | 164 |
| SolidCraft integration passed | 544 | 544 |
| Tooling passed | 438 | 438 |
| Tooling skipped | 2 | 2 |
| Review functions | 1051 | 1051 |
| Documented | 558 | 567 |
| Legacy-pending | 493 | 484 |
| Source legacy-pending | 380 | 380 |
| Primary CAD legacy-pending | 113 | 104 |

Six static, one API, one source documentation contract and one documentation evidence test also retained. All 355 TEST declarations and VER relationships, 811 observed case/status/artifact records and 255 diagnostic records match. Complete selection remains 561 collected, 544 primary, 17 omitted including 14 retired. All 26 composition records and runtime identity unchanged apart from source SHA. API/modeling JSON byte-identical; complete specifications equal after precisely nine owner-only corrections. Nine trace paths linked to six moved cases preserved; five other presentation cases still have no linked trace. No additional trace coverage claim.

## Publication and performance

Permanent artifact contains all original Ready step files byte-for-byte, plus adoption.json. The receipt binds accepted source acd3d10e to original execution ef6f2bbe, verifies 23 checks and 819 SolidCraft sessions, and records zero repeated test executions. Validation 36.99 s versus original Ready 209.32 s; difference 172.33 s, not a causal speedup from moving tests. S132 permanent measured 156.19 s (97.47 s SolidCraft) and I015 Ready 209.32 s (132.51 s SolidCraft). The 544 cases have identical four-worker partitions; summed case time rose from 358.622 to 487.188 s, median ratio 1.350 for baseline cases of at least 20 ms. The eleven migrated cases total only 3.608 to 5.196 s. Broad hosted-run variation, not a demonstrated local performance regression.

All 130 historical build step tree IDs match between build/dev 436ab865360ac83643dd260ae415f01f9f75cf04 and 1e21ea6c322b9dec61c4476f0798f8faa05c615c. Snapshot/step0132 remains b4814567113f25744cf1a3805caabdbfdccaed60. Archive acceptance correctly skipped. No MAIN promotion. The successful DEV projection doc/dev 3cadf85c3fa85ed52afb927521e55a4794ec4112 identifies accepted source acd3d10e and matching build/renderer inputs without stale status at publication.

## Independent continuation and iteration account

The prior short iteration refreshed the I015 tree while S132 permanent qualification was running. The current interactive continuation began 2026-12-09 at 08:53:05 UTC; this report was prepared around 09:11 UTC (about 18 minutes elapsed at report preparation, not a measured continuous productive duration). S132 publication and archive were verified before I015 Ready. The S132 Markdown retrospective was coordinated to prevent a competing merge during I015 qualification/publication. No source qualification failed in I015; no repeated expensive qualification was requested. During Ready and permanent execution, independently designed and implemented I016 (Change 0343, #739/#740). Its direct test request exercised exactly 13 existing cases from three moved modules, 548 omitted, no additional smoke; source and targeted qualification 48266157800 passed (71.19 s overall, 6.96 s SolidCraft), all eight module jobs passed. Evidence comparison retained all 59 original assertions, one composition proof and 14 diagnostic trace paths; all 122 ordered requests match after workspace normalization. I016 remains unaccepted; its shared legacy-list delta must be reconciled with I015 and inherited build.yml restored before full Ready. A local comparison initially assumed full-only docs.xml was present in focused evidence; corrected the comparison to actual scoped reports, not the tests. Also reviewed the next bounded parameter-table fixture migration and recorded measured timing comparison in #374. No artificial waiting, unreported background work, production changes, or historical rewrite. The requested 30-minute overall continuation was not yet achieved at report preparation; subsequent work is reported separately.
