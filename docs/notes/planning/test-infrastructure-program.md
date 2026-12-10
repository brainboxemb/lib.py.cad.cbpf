# Parallel test infrastructure program

Status: maintainer-approved direction, 2026-12-04, #374. Implementation details and new architecture remain subject to normal change review. This is a workstream on dev, not a second Git development lane or a modeling step.

## Workstream boundaries and integration

| Workstream | Primary ownership | Delivery |
| --- | --- | --- |
| Modeling development | src/cbpf, public API, new feature tests, modeling change documents, active milestone identity and snapshot acceptance | One active modeling step at a time |
| Test infrastructure | tests/support, shared conftest fixtures, test/traceability tooling, migration of agreed existing test families, test documentation | Small independently reviewed packages T01–T10 |

Use independent continuing chats, one authoritative dev branch and short-lived issue PRs. Read current dev, #374, live PRs and the active modeling plan at the start of each batch. Do not edit another workstream's in-flight test family or shared file without coordination. Neither program is a prerequisite for the other's backlog.

**Snapshot/merge constraint (I001 / #675):** Ordinary test/software changes qualify and integrate independently without creating a functional step. Post-step reports are documentation-only. Only a deliberate change of the resolved active milestone at an integrated revision requests functional archive acceptance; historical and current marker layouts are revision-bound. Preserve accepted evidence and immutable tags; current qualification evidence is published separately. Coordinate an integration boundary with the modeling track and do not race a permanent step acceptance. No branch protection or release-lane changes. The previous maintenance-only integration restriction is superseded.

## Ordered packages

| Package | Deliverable | Acceptance |
| --- | --- | --- |
| T01 | Read-only inventory and baseline | Reproducible source/function/node counts, actual fixture closure, import candidates, explicit distinction between source, collected and executed; no new gate |
| T02 | Traceability design and Sphinx-Needs evaluation | Agreed source of truth, IDs, relation semantics, versioning and reporting boundary |
| T03 | Optional pytest metadata and validated links | Invalid explicit links rejected; unmapped legacy tests visible; no new enforcement on old code |
| T04 | Shared lifecycle fixtures/support | Independent SolidCraft sessions, deterministic teardown and evidence; no cross-test helper imports in migrated examples |
| T05 | Developer impact queries | Explicit vs inferred vs observed links, unknowns, reuse #201; advisory only |
| T06 | Box/Hole/Shell pilot | Existing unique assertions, exact node inventory or reviewed mapping, and independent expectations preserved |
| T07 | Incremental enforcement | Ratchet based on specific IDs/exceptions; new debt forbidden only after qualified pilot |
| T08 | Generated verification documentation | Source/version-bound results, gaps and links on existing Pages; evaluate optional Needs report |
| T09 | Family-based legacy migration | Small PRs, coordinate with feature owner, preserve SolidCraft test scope and evidence |
| T10 | Quality/performance review | Diagnose duplication with proof, measured costs, no silent reduction |

T01 and T04 preparation can proceed independently; T02 approval precedes T03 and traceability architecture. T05/T06 follow a usable index; T07 follows qualified pilot. T08–T10 can be split. Live status and work package ownership stay in #374. Record numbered implementation changes and acceptance evidence; avoid changing existing modeling scope.

## Verified baseline (T01, Step0084)

Source: `3cc6140db2d1a081589ebbca554921af7098b913`, permanent qualification run [47331913397](https://github.com/brainboxemb/lib.py.cad.forge.DEV/actions/runs/47331913397). Evidence read from the pinned build commit `58565e2747dced7212a5cdb43a793fbcc5cb4289`, directory `step0084`. Its manifest names that exact source and reports all five layers passed. Do not treat subsequent S85 source as the same baseline.

| Measure | Observed |
| --- | ---: |
| Unit JUnit nodes (all passed) | 1078 |
| Unit nodes in flat legacy modules | 945 |
| Unit nodes in owned modules | 133 |
| SolidCraft collection including retired | 408 |
| Primary SolidCraft cases selected/executed (all passed) | 391 |
| Primary legacy SolidCraft nodes | 375 |
| Primary SolidCraft nodes in owned modules | 16 |
| SolidCraft cases omitted from primary | 17 |
| Of omitted: explicitly retired | 14 |
| Of omitted: extended | 3 |
| Source integration JUnit nodes (all passed) | 52 |
| Static architecture JUnit nodes (all passed) | 3 |
| Tooling JUnit nodes | 164 (156 passed, 8 skipped) |
| SolidCraft documentation JUnit nodes (passed) | 1 |
| Review inventory function records | 613 |
| Documented/owned function records | 78 |
| Legacy-pending function records | 535 |
| Composition cases / linked operation IDs / distinct proof nodes | 26 / 31 / 28 |
| Runner manifest wall time | 155.42 s |
| Backend check wall time | 105.35 s |
| SolidCraft CLI launches / container starts | 572 / 3 |

Sources: `tests/unit.xml`, `tests/backend.xml`, `tests/model-selection.json`, `tests/integration.xml`, `tests/static.xml`, `tests/tooling.xml`, `tests/docs.xml`, `tests/review-inventory.json`, `composition.json`, `manifest.json`. Node counts are distinct from source functions and from semantic coverage. SolidCraft cases selected + omitted equals collected; retired is a subset of omitted. The existing source review inventory excludes retired and static/tooling tests by design. Documented does not mean reviewed. Do not sum layer durations as wall time.

Legacy proportions: 945/1078 unit nodes (87.7%) and 375/391 primary SolidCraft nodes (95.9%). Prior module-count inventory is not equivalent to node counts. Fixture closure and cross-test imports remain to be collected reproducibly; no claims about full semantic coverage or all code having been audited.

## Current priorities — maintainer direction, updated 2026-12-10

This is the single active plan for #374. The objective is a small,
understandable and verifiable infrastructure, not an unlimited series of
optimization iterations. The product workstream remains independent.

| Priority | Work | Current evidence and remaining acceptance |
| --- | --- | --- |
| P0 | Maintain the central development plan | This table is the current scope and order; update it in place. I041 (#849) reconciled the documentation and baseline in #848 and #850; [Change 0378](../../dhf/changes/0378-i041-development-documentation-reconciliation.md) records acceptance and publication. I042–I051 and I053–I055 acceptance evidence is recorded below. I052 is still open. I056/I057 reading guidance is integrated and published. |
| P0 | Restore and execute existing branch cleanup | Complete. MAIN #844 and DEV #847 use the same shared cleanup workflow. The earlier three duplicate archive staging refs were removed by 48385732273. Subsequently 33 individually reviewed superseded refs were retired in six successful runs, ending with [48395261413](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48395261413); 80 to 47 refs at that readback. I041 reviewed and retired the byte-identical superseded S132 review ref (34 individually reviewed retirements total). Seven additional exact-SHA branches were retired on 2026-12-10 after checking their retained closed PR head refs (41 individually reviewed retirements total). The remaining unique, permanent and active branches are retained pending evidence or owner disposition. #847 passed Ready, permanent validation and Extended. |
| P1 | Review architecture and directory structure | CI, test and traceability diagrams are in the existing DHF architecture documents (#827); module ownership and dependency closure belong in modules/README.md. Historical test migration inventory is no longer in the root. #831/#835 corrected test owners and all mapped VER owners. I041 corrected the CI lifecycle and evidence navigation; I043 (#853, [Change 0380](../../dhf/changes/0380-i043-scalar-test-ownership.md)) consolidated four scalar test modules into two owned modules and preserved all 23 moved cases. I044 (#856, [Change 0381](../../dhf/changes/0381-i044-parameter-source-ownership.md)) placed parameter publication and root binding at the source integration boundary and the public alias check with scalar facade tests. Twenty case identities were mapped; no case was lost. I045 (#858, [Change 0382](../../dhf/changes/0382-i045-loader-compiler-ownership.md)) placed file loading and memory compilation under source integration, preserving all 48 moved cases. I046 (#861, [Change 0383](../../dhf/changes/0383-i046-source-session-ownership.md)) placed authoring, constants, CLI host and session logging at the source integration boundary, preserving thirty cases. I047 (#864, [Change 0384](../../dhf/changes/0384-i047-example-ownership.md)) separated installed CLI and example replay from the legacy integration module, preserving all eleven cases. I048 (#866, [Change 0385](../../dhf/changes/0385-i048-backend-test-ownership.md)) separated Forge collaboration, direct scripted transport and direct response validation, preserving fourteen cases and the existing mirror VER. Corrected the stale CADMath link and actual fixture layout. I049 (#874, [Change 0386](../../dhf/changes/0386-i049-transformation-test-ownership.md)) separated mirror intent from scripted response and rotation collaboration, preserving all 23 cases and five mirror VER criteria. I050 (#878, [Change 0387](../../dhf/changes/0387-i050-primitive-test-ownership.md)) separated primitive constructor validation and collection from authored command translation, preserving all 126 cases. I051 (#881) separated body-copy collaboration and direct executor identity tests; I053 (#886) separated presentation, drawing and exploded-view ownership; I054 (#888) separated slot/contour intent and translation; I055 (#890) removed two legacy test-to-test runtime imports. All four passed permanent and Extended checks. I052 (#883) remains open. |
| P1 | Identify and remove unnecessary infrastructure | Retired the completed S134–136 reconstruction route and two S83/S84 skip-only tests in #838/#839. I042 (#851, [Change 0379](../../dhf/changes/0379-i042-qualification-report.md)) exposes the retained twenty slowest JUnit cases in the existing qualification summary; no extra report or gate. Retain the actual archived source, evidence, validation and ordinary archive/maintenance paths. Do not introduce new frameworks or remove current test obligations. I044/I045 inspection confirmed that the eight DEV workflows and three composite actions contain no multiline shell blocks. MAIN still has 40 multiline workflow blocks and six composite-action blocks; correction belongs to reviewed promotion, not an independent MAIN edit. Retain the migration audit used in qualification and adoption validation; the documented developer smoke and model probe paths are not dead code. |
| P2 | Integrate outstanding test improvements | I038 and I039 integrated. I039 #815 accepted at b6ee7a25; permanent 48389590716 and Extended 48390544264 passed. All 2,934 JUnit identities and outcomes match the exact pre-I039 build. I036/I040 diagnostic PRs #802/#819 are closed without merge; the measured I036 issue is complete and I040 retains the outstanding catalog request under #818. Further performance work is paused. I056/I057 (#892/#895) updated the existing developer guide; incomplete API impact coverage remains an explicit limitation. |
| P2 | Measure performance again | Measurement completed; performance target not met. The I050 full manifest took 192.891 s, including 122.128 s for SolidCraft tests; I049 permanent took 193.769 s and 121.570 s respectively; I048 took 226.432 s and 150.765 s respectively; I047 took 156.386 s and 101.352 s respectively; I046 took 192.341 s and 122.510 s respectively; I045 took 223.496 s and 146.893 s respectively; I044 permanent took 174.611 s and 111.017 s respectively. I043 took 145.595 s and 92.465 s respectively. I042 took 229.629 s and 151.434 s respectively. The same CAD inventory and launch count, and large variation across unrelated checks, show why this is not a controlled optimization result. The earlier I039 comparison shows 24 fewer CLI launches but no demonstrated speedup. Maintainer direction 2026-12-10: suspend further performance optimization. Keep these measurements as historical evidence. |
| Deferred | Further optimization only from measurements | Resume only when the maintainer reprioritizes it. Require a comparable baseline, repeated same-runner measurements and a concrete unnecessary operation. Report full primary elapsed time against the 120 s target; do not use launch count or reuse-validation time as a substitute. Retain all independent test obligations and gates. |

### Measured current baseline

| Full primary manifest | S136 accepted | DEV a48d0972 | Before I039 eabcc3e4 | After I039 b6ee7a25 | #847 Ready 7e93f62f | I042 Ready 8628776 | I043 Ready 98efa70 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Runner wall time | 224.685 s | 236.508 s | 185.713 s | 210.755 s | 232.213 s | 229.629 s | 145.595 s |
| SolidCraft backend check | 149.798 s | 155.912 s | 118.082 s | 137.634 s | 151.884 s | 151.434 s | 92.465 s |
| CLI launches | 807 | 794 | 794 | 770 | 770 | 770 | 770 |
| Workers | 4 | 4 | 4 | 4 | 4 | 4 | 4 |
| All five gates | Passed | Passed | Passed | Passed | Passed | Passed | Passed |

Exact evidence: [S136](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/ee89af50624466d03eab3dc40994c0133157d395/step0136/manifest.json);
[DEV a48d0972](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e3109287ca1fd9c4ca8e8a3cf7916e0d4654c64c/current/step0136/manifest.json);
[before I039](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1bf52f7de878ee575d81f45cec31034af8669950/current/step0136/manifest.json);
[after I039](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a8c35841a4d18343a36f4822af78a6e99331e362/current/step0136/manifest.json).
All eight before/after JUnit sets have identical case identities and outcomes:
1,679 unit, 189 integration, 544 SolidCraft, 512 tooling, 7 static,
3 API/docs; 2,934 passed. The hosted runs have the same full primary scope
and four workers, but are not a paired benchmark. I039 reduces the observed
launch count by 24; its wall time is higher than the immediate baseline.
Do not claim a qualification speedup.

The #847 [full Ready manifest](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4933b7fac4a98db79085fc9b7df1f7f00a2abefb/current/step0136/manifest.json) is bound to accepted DEV `5c8ce232` by the [adoption receipt](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/4933b7fac4a98db79085fc9b7df1f7f00a2abefb/current/step0136/adoption.json). Permanent validation took 27.967 s with zero test executions; it does not replace the full-run measurement. The [permanent run](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48394568150) and [Extended run](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48394918493) passed.

I042 [manifest](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0ff210b71132c7e1394f204bc389995c8b32cbb/current/step0136/manifest.json) and [receipt](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e0ff210b71132c7e1394f204bc389995c8b32cbb/current/step0136/adoption.json) bind Ready 48496718984 to accepted DEV `1a1a0795`; permanent validation 28.945 s, zero test executions. I043 [manifest](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1f445c84b0d6e6c1713fda8bcf05ab1f534431f1/current/step0136/manifest.json) and [receipt](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1f445c84b0d6e6c1713fda8bcf05ab1f534431f1/current/step0136/adoption.json) bind Ready 48498059073 to accepted DEV `5140baa4`; permanent validation 26.757 s, zero test executions. All 2,934 JUnit identities and outcomes match after only the 23 specified I043 path/layer mappings (1,669 unit, 199 source integration, other counts unchanged).

I044 [permanent manifest](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/bd44defff7e6ef8c7dd73a74e424bf5b78a8602b/current/step0136/manifest.json) belongs to DEV `dcd862e5`. Ready 48501760000 and permanent 48502337020 passed; Extended 48502982535 passed. Permanent reuse was declined on a runner identity mismatch: Ready Ubuntu image version 20261207.23.1, permanent 20261129.15.1. Full permanent qualification ran instead, with 770 CLI launches and four workers. All 2,934 JUnit identities and outcomes match I043 after the twenty documented mappings. Unit: 1,650; source integration: 218. Unit-only line coverage changed from 83.41% to 83.28% without loss of a case in full qualification. Pages currently labels that percentage generically; coordinate a label correction with the in-flight Pages PR #774 rather than change overlapping generator code.

I045 [manifest](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1c832372fb9d21212131763fd4456e6ec8fb691f/current/step0136/manifest.json) and [adoption receipt](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/1c832372fb9d21212131763fd4456e6ec8fb691f/current/step0136/adoption.json) bind Ready 48503379939 to accepted DEV `ef575ea8`. Permanent 48504138767 passed with 27.998 s validation and zero test executions. The full primary run took 223.496 s, including 146.893 s for SolidCraft, with 770 CLI launches and four workers. All eight JUnit sets match I044 after exactly 48 path/layer mappings: 1,602 unit, 266 integration, all other counts unchanged; 2,934 passed. The earlier stale-base Ready run was avoidable; refresh and verify the current DEV SHA, PR base/head and merge tree before Ready. Unit-only line coverage is 82.80%; no case was lost. Extended 48504389886 passed.

I046 [manifest](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/bf920a20274355bb132b3044132e5f446794eb18/current/step0136/manifest.json) and [adoption receipt](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/bf920a20274355bb132b3044132e5f446794eb18/current/step0136/adoption.json) bind Ready 48505553044 to accepted DEV `8952f9b0`. Permanent 48506244480 and Extended 48506513545 passed. Permanent validation took 27.018 s with zero test executions. Full primary took 192.341 s, including 122.510 s SolidCraft, with 770 CLI launches. All eight JUnit sets match I045 after thirty explicit path/layer mappings: 1,572 unit, 296 source integration, 2,934 total; unit-only coverage 81.72%.

I047 [permanent manifest](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/79c6141834ac4e3ce144335051ef6b75ef0073bc/current/step0136/manifest.json) belongs to DEV `c486ff46`. Ready 48507802259, permanent 48508682980 and Extended 48509324318 passed. Permanent reuse was declined on runner identity mismatch; both runner logs report Ubuntu image version 20261129.15.1, so that version alone does not explain the mismatch. The fresh permanent run took 156.386 s, including 101.352 s for SolidCraft, with 770 CLI launches. Ready job summary was 238.6 s. All eight JUnit sets match I046 after eleven within-integration path mappings; all 360 logical tests, 826 linked outcomes and 253 diagnostic outcomes are unchanged. Unit-only coverage stays 81.72%. All 73 selected example evidence paths are retained; nine blobs are identical, and five sampled changed execution JSON files differ only in execution_id. Do not claim all evidence is byte-identical.

I048 [manifest](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/adbbfe676822818b5fff1839593d760d06340120/current/step0136/manifest.json) and [adoption receipt](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/adbbfe676822818b5fff1839593d760d06340120/current/step0136/adoption.json) bind Ready 48509723438 to accepted DEV `79f5d299`. Permanent 48510644264 passed with 27.626 s validation and zero test executions; Extended 48510956846 passed. Full primary took 226.432 s, including 150.765 s SolidCraft, with 770 CLI launches. All eight JUnit sets match I047 after exactly fourteen mappings (eleven unit-to-integration, three within unit). Unit: 1,561; source integration: 307; total: 2,934. All 360 logical tests, 826 linked outcomes, 253 diagnostic outcomes, complete model selection and 26 composition records match after the explicit mirror source/node mapping and composition source SHA normalization. Unit-only coverage is 81.51%; no case is lost.

I049 [permanent manifest](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/a89050a0b0930f0a0659767c3c6d30a236ca9d9f/current/step0136/manifest.json) belongs to DEV `003e37e3`. Ready 48520710635, permanent 48521419303 and Extended 48522173841 passed. Permanent reuse was declined on runner identity mismatch; the fresh run took 193.769 s, including 121.570 s SolidCraft, with 770 CLI launches. The earlier Ready 48519909381 became stale after #869. All eight JUnit sets match the accepted reader baseline `f1ef8b6a` (itself identical in cases and outcomes to I048), after six within-unit and seventeen unit-to-integration mappings: 1,544 unit, 324 integration, 2,934 total. All 360 logical tests, 826 linked outcomes, 253 diagnostic outcomes, model selection, 26 composition records and runtime identities match after the explicit path and composition source SHA normalization.

I050 [manifest](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e3467b9ad27a94a2a7e8352628e9a5757bfb0c78/current/step0136/manifest.json) and [adoption receipt](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/e3467b9ad27a94a2a7e8352628e9a5757bfb0c78/current/step0136/adoption.json) bind Ready 48522727314 to accepted DEV `9e4e116c`. Permanent 48523504569 passed with 29.559 s validation and zero test executions; Extended 48523778887 passed. Full primary took 192.891 s, including 122.128 s SolidCraft, with 770 CLI launches. Earlier Ready 48521829982 passed but #876 advanced DEV; reconcile the disjoint changes and repeat exact-tree qualification. All eight JUnit sets match the preceding accepted #876 build `26d63320` after twelve within-unit and 114 unit-to-integration mappings: 1,430 unit, 438 integration, 2,934 total. All 360 logical tests, 826 linked outcomes, 253 diagnostic outcomes, model selection, 26 composition records and runtime identities match after source SHA normalization. Unit-only coverage is 81.13%.

The I050 observed manifest remains 72.891 s above target. The #847 and I042 backend checks alone exceeded 120 s. I043 also shows substantial changes in unrelated checks (tooling 35.5 to 22.7 s in the job summaries). Existing measurements are not a controlled comparison of full builds. Do not claim a causal regression or improvement from them. I036 and I040 remain research evidence, not additional production infrastructure.

### Accepted follow-up packages

| Package | Merged PR / DEV | Permanent / Extended | Evidence and preserved cases |
| --- | --- | --- | --- |
| I051 | #881 / 4885186e | 48524678193 / 48524965619 | [Build c469fa4e](https://github.com/brainboxemb/lib.py.cad.cbpf/tree/c469fa4e209b05c4704df454af27e3c463474f78); 11 unit-to-integration and 2 within-unit mappings; 2,934 passing cases. |
| I053 | #886 / 62b567d9 | 48530310705 / 48531107670 | [Build e25d9e30](https://github.com/brainboxemb/lib.py.cad.cbpf/tree/e25d9e30591b224dbbcd781c6e65a24a58c826ef); 14 unit-to-integration and 2 within-unit mappings; 2,934 passing cases. |
| I054 | #888 / 99775985 | 48531956035 / 48532628486 | [Build c390a796](https://github.com/brainboxemb/lib.py.cad.cbpf/tree/c390a796a91f8e32a2c3261fb46742b475ff624b); 11 unit-to-integration and 15 within-unit mappings; 2,934 passing cases. |
| I055 | #890 / 77837d00 | 48533086431 / 48533356770 | [Build 5b0dfa12](https://github.com/brainboxemb/lib.py.cad.cbpf/tree/5b0dfa12180d21a1d7b40c9ae360e5ca183852de); identical case identities and outcomes to I054; 2,934 passing cases. |

All eight permanent and Extended run states were rechecked on 2026-12-10.
The detailed comparisons remain in issues #880, #885, #887 and #889.
These are accepted S136-era ownership changes, not the current S137
qualification inventory. I052 (#882 / #883) remains open.

I056 (#892, Change 0393) and I057 (#895, Change 0395) are merged
documentation-only changes. Both requested reading sections are present
in the published DEV developer workflow guide. The impact query is
advisory; unmapped dependencies and the unperformed comparative agent
benchmark remain explicit limitations.

### Current closeout order

Maintainer direction 2026-12-10: reconcile existing issues, pull requests
and branches before opening more work. Agent guidance #906 is integrated and published. API presentation #846 is integrated; exact Ready 48602260125, Pages 48602260137 and permanent 48604117892 passed. The S137 release freeze is now tracked in draft promotion #909. The original join-edge
readability PR #774 is restored on the current Pages owners and passed
its draft and Pages checks. Coordinate its exact candidate browser regression (48604419024 passed) and final fresh-base qualification. Changelog and requested milestone marker restoration are in #908; both must be accepted before final promotion. The
older Box pilot #567 is superseded by accepted S131 #719 and was closed
without merge; #562 remains open for Hole/Shell writing review. Do not start new
optimization, configuration migration or documentation restructuring.
Preserve open proposals and unique branch work until their disposition
is verified. Use the existing owner-controlled cleanup policy.

### Completion criteria

Use the current controlled architecture and verification guides as the
authoritative documents. Update them in place. Historical change records
remain history; do not create an additional root report or a parallel plan.
Complete the priority above before opening another optimization. Compare
exact source and test case identities and preserve independently specified
assertions, all required gates, and historical evidence. Maintain readable
engineering English and explicit Given/When/Then descriptions. Remaining
legacy functions are visible review debt, not failed tests and not a
justification for moving every file without a reason.

Initial S136 inventory: 1065 function records; 584 documented owner
structure, 481 legacy-pending. #835 accepted evidence: 622 documented,
447 legacy-pending; 360 logical tests, 826 linked passing cases, no mapped
VER owner mismatch. Two intentionally held Tube obligations remain
unmapped. I043 published inventory: 1,070 functions, 634 documented, 436 legacy-pending in 107 files. The preceding I042 inventory had 622 documented and 448 legacy-pending in 111 files. I044 published inventory: 1,070 functions, 650 documented, 420 legacy-pending in 104 files. I045 inventory: 1,070 functions, 672 documented, 398 legacy-pending in 102 files. I046 inventory: 1,070 functions, 686 documented, 384 legacy-pending in 98 files. I047 inventory: 1,070 functions, 697 documented, 373 legacy-pending in 98 files. I048 inventory: 1,070 functions, 709 documented, 361 legacy-pending in 97 files. I049 inventory: 1,070 functions, 717 documented, 353 legacy-pending in 95 files. I050 inventory: 1,070 functions, 725 documented, 345 legacy-pending in 93 files. These are review counts, not newly proved verification criteria. The current module and test source are the authority for further
review; the earlier detailed migration notes below record reviewed
identity mappings, not additional open work.

### Next bounded ownership review

I046 completed the CLI host, session logging, public authoring and dimensioned constant ownership review. I047 separated six installed CLI and five example replay cases from test_example.py; the remaining 539-line file retains extrusion and component/occurrence checks pending owner coordination. I048 completed the flat backend collaboration, transport and response ownership split. I049 completed the mirror/rotation review. I050 completed the primitive boundary review. I051 (#880) is accepted, as are I053–I055. I052 (#882) remains an unaccepted profile-selection candidate; refresh its source and evidence before acceptance. Further ownership work is deferred during backlog reconciliation. Coordinate overlapping modeling/Pages work and avoid moving purely historical or retired material. The existing diagnostic-only collection plugin is available for fixture closure review; no new gate. Retain the old branch-owned build request because permanent and Ready policy already ignores it; do not remove it without reviewing merge and developer feedback behavior. The embedded connector module mixes direct connector checks with public Forge execution and subprocess import isolation. Keep those different boundaries distinct; coordinate with open embedded export PR #645 before moving its cases. Defer component root/parameter migrations until the modeling ownership work is clear. These are review candidates, not an instruction to move every remaining file. Do not start performance experiments or add a new gate.

### Reviewed case relocation

The Box adapter module previously contained four pattern cases unrelated to
rectangular-solid geometry. Move the unchanged pattern test and its helper
to `tests/integration/backend/solidcraft/test_adapter_pattern.py`. The
logical TEST-SOLPAT-COUNT-ONE-EDIT and its VER identity are unchanged.
All four original suffixes (False-linear, False-rectangular, True-linear,
True-rectangular) map to the same function and suffix in the new module.
The original Box geometry case stays in place. Scope remains primary.
The two scheduling weights are derived from the exact S136 permanent JUnit
report (0.506 s Box; 0.751 + 0.522 + 0.862 + 0.860 = 2.995 s Pattern).
This is an ownership correction, not a performance claim.

The documented Shell example already asserts its IR, body identity,
closed state and independent 22112 mm³ material volume. Link it to an
explicit verification criterion instead of leaving it diagnostic-only.
The Shell lineage criterion must distinguish a unique surviving split
face from an ambiguous split: the existing test intentionally accepts the
former and rejects the latter. No product behavior changes.

### Source owner migration — Box and Hole

The Box dimension matrix currently mixes public construction and direct IR
construction. Separate the two boundaries without reducing its 60 cases:
the existing API test and VER retain 30 public cases; 30 direct IR cases
receive TEST-BOX-IR-DIMENSIONS and VER-BOX-IR-DIMENSIONS. Each retains the
same dimension, invalid value, diagnostic code and phase. Direct IR inputs
use ParameterIR and LiteralIR rather than a frontend Parameter. The literal
Box intent case stays with the frontend test. Update the developer command
and direct specification query to reflect both owners.

The existing four Hole composition functions use public authoring and neutral
IR only: move the complete module to unit/frontend. The first five functions
of the flat Hole module inspect both authored intent and translated commands:
move them unchanged to integration/source/test_hole_translation.py. The last
two functions exercise HoleIR option validation; move them to unit/ir using
a direct ShapeIR(BoxIR(...)) receiver. Do not mix public construction into
these IR tests. Keep all existing markers, parameter values and assertions.
The VER owner fields follow their test source. No modeling behavior or CAD
scope changes.

Acceptance: compare the full baseline and candidate JUnit sets, allowing
only the documented file/layer moves and removal of the Box owner suffix
from each separated matrix. Verify the 30 API and 30 IR cases, four
composition cases, eight translation cases and six option cases.
The old Box owner-specific VER coverage is partitioned, not removed.
All remaining cases and their outcomes must agree.

### Parameter edit and sheet verification ownership

The current evidence has thirteen sheet verification records using the
generic backend-integration label instead of the actual SolidCraft owner.
Use the concrete owner already used by the remaining sheet criteria; do
not change test code or acceptance values.

The flat parameter-edit module has two command-translation cases built
from neutral IR and one direct IR cycle rejection. Move the first two
to unit/backend/test_parameter_edits.py and the third to
unit/ir/test_parameter_edit_cycle.py. Keep all three test IDs and
assertions. The existing VER-PARAM-SET-IR retains the two translation
cases and their neutral input observations. Give the cycle rejection its
own VER-PARAM-SET-CYCLE, linked to SPEC-PARAM-SET and owned by unit.ir.
No change to the modeling contract or runtime; the verification relationship
now identifies the source boundary that can independently reject a cycle.

Acceptance: identical case outcomes and counts after the three documented
path changes, unchanged sheet criteria and primary/Extended selection.
The two explicitly held Tube criteria remain unmapped: retirement is a
prior maintainer decision and is not changed by this ownership correction.

### Backend source and attachment ownership

Review the remaining flat tests of command serialization, attachment
translation, face selection and the execution ledger. These cases do not
require CAD. Move each function to the boundary it actually exercises:

| Former module in tests/unit | Destination |
| --- | --- |
| test_attachment.py; first function of test_native_attachment_plan.py | tests/integration/source/test_attachment_translation.py |
| second function of test_native_attachment_plan.py | tests/unit/backend/test_commands.py |
| test_specialized_translators.py | tests/unit/backend/test_translation.py |
| test_native_edge_adjacency.py | tests/unit/backend/test_native_edge_adjacency.py |
| test_shared_backend_execution.py | tests/unit/backend/test_shared_backend_execution.py |
| test_shared_backend_references.py | tests/integration/source/test_shared_backend_references.py |
| test_backend_core_contracts.py | tests/integration/source/test_backend_core_contracts.py |

Keep the function names and parameter suffixes. The direct backend tests
import Plane and ForgeError from their shared owners, not the public
frontend facade. Preserve public authoring and compatibility import
observations in source integration. Consolidate only the small attachment,
command and translation modules with the existing relevant owner; do not
add new helper layers or remove any assertion. Add concrete descriptions
of the existing behavior, without inventing formal VER relationships.

Acceptance: identical full case identities and outcomes after the stated
path moves and source-layer changes. No change in CAD scope, product code,
formal requirements, or archived evidence.

## Execution

Both chats resume independently with the agreed autonomous roughly 30-minute productive-work target, subject to session limits. Continue independent approved tasks while CI runs. At batch completion report actual evidence, work done, blockers, decisions, necessary vs avoidable waits and the next package. Do not wait merely because a PR exists or claim unattended work.
