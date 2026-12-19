# I007 — Active-root model selection cleanup

Accepted on DEV on 2026-12-08. Issue [#707](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/707), [PR #708](https://github.com/brainboxemb/lib.py.cad.cbpf/pull/708), Change 0329. The S130 modeling milestone is unchanged.

## Result and engineering significance

The 47 collections and 542 selected CAD identities were retained while obsolete dependency declarations were removed. Focused feedback (90 CAD cases) must not be compared as full acceptance. The Ready/permanent timing difference is not a measured selection speedup. [I008](infra0008-native-ray-batching.md) subsequently isolated the runner-identity difference to the Azure versus AWS kernel.

*Retrospective reading note — 19 December 2026.*

## Implementation and scope

All 47 collection definitions and memberships are byte-identical. Removed 135 obsolete source dependency declarations (including 37 old src/forge paths). Schema 1 and its empty dependencies mapping remain compatible. The active-root planner now explicitly selects requested groups plus core and primary-smoke only for exploratory draft feedback; otherwise it conservatively retains full scope. Historical adjacent-directory inference is unchanged. No qualification scope, model geometry, public API, workflow, runtime or stage-order change.

## Verification and release evidence

| Check | Run | Result |
| --- | --- | --- |
| S129 focused draft | 48144293605 | 90 passed, 468 deselected, 109.0 s; native 43.1 s |
| Independent modules on focused draft | 48144293605 | All eight green; build 286 passed, 2 skipped |
| S130 refreshed draft | 48145637070 | Source 25.0 s; all eight independent modules green |
| S130 exact-head/base Ready | 48146784861 | Full primary passed, 228.5 s; native 151.3 s |
| Governed merge | 48147657487 | Passed |
| Permanent primary | 48147737937 | Fresh qualification passed, 153.0 s; native 96.5 s |
| Extended | 48148466946 | Passed, 75.8 s; 3 native passed, 556 deselected |
| Agent | 48147737937 | Passed |
| Pages | 48148657817 | Publisher, documents, render and lane publication passed |

Final Ready head a0151267a94a6bc5d93131d27922fcb58c31b18f on DEV e97048af94b6437e0db173be2c4f7f747fea2e09. Accepted squash 5a428fe0543df4242f569b1d28a573cbc17cfab9, tree c99622b8db1802854fe701ab61e93d50143f3a91. Permanent manifest records 152.568119236 s elapsed, 96.482733655 s native wall time and 818 native sessions. Reuse was declined with "Previous runner identity is not equivalent"; a fresh full run followed. Both runner logs display the same release and runner version, but the precise differing identity field has not been established. The conservative validation is retained. The differing runner durations are observations, not a controlled I007 speedup.

## Exact selection and outcome comparison

The focused witness used configurations with core and primary-smoke. All 90 passing node IDs match the expected set derived from the unchanged memberships and pinned S129 primary inventory at build/dev 9b6003539051e06da91f84ae9856587a15e096b0; none missing or extra. The inherited build.yml request was restored.

The permanent S130 comparison uses build/dev before I007 dfd093600f68ea0916fee1c419988df08cd032b5 (step0130) and after I007 31ba4728406c15c5d5186bd28c18792800fac93b (current/step0130). All 559 collected native IDs, 542 selected and 17 omitted IDs are identical. Compared complete JUnit identities and outcomes in each suite:

| Suite | Before | After | Change |
| --- | ---: | ---: | --- |
| Unit | 1656 | 1656 | None |
| Integration | 160 | 160 | None |
| Native primary | 542 | 542 | None |
| Tooling | 384 | 386 | Two new passing active-root regressions |
| Documentation contract | 1 | 1 | None |
| Documentation evidence | 1 | 1 | None |
| Static | 6 | 6 | None |
| API active | 1 | 1 | None |

Tooling after: 384 passed, 2 skipped. The new parametrized cases are test_active_root_model_selection_does_not_infer_dependencies[False/True]. No old JUnit identity or outcome was lost, changed or duplicated. All 128 historical step-directory tree IDs match exactly using complete top-level Git tree listings; neither listing was truncated. S130 snapshot 54b90f608bc153d68d276e03a43d355b2fb89919 (tree 8f552f3c913ba041d83a706410bf3b44320f164a) remains unchanged. Archive skipped correctly. No MAIN promotion.

## Iteration account and follow-up

S130 was integrated and permanently archived by the modeling owner while focused I007 qualification ran. Refreshed I007 against the accepted S130 base without altering its files or inherited request. After S130 archive and primary acceptance completed, proceeded with Ready rather than waiting idly for its still-open review; coordinated the remaining report boundary with the modeling track. The current website is green on fresh primary evidence, not proof of the distinct adopted-evidence reader correction #691. During independent qualification, refreshed that two-file corrective PR and verified its draft source checks, Pages module (230 passed, 12 skipped) and full Pages preview; live adopted-evidence proof remains separate.

I008 (#709) records a read-only cost and test ownership investigation, comparing exact native case durations, representative regression proof and catalog model verification. No primary or Extended test was removed or moved. Exhaustive model sweeps cannot be reassigned without reviewing both verification obligations and publication evidence, because Extended currently publishes workflow artifacts only. No replacement dependency graph or speculative savings are claimed.

The iteration was performed in successive interactive work intervals; continuous productive time was not measured. CI durations above are observed runs, not summed working time. The conservative fallback, exact test parity and immutable historical trees are the acceptance evidence for this cleanup.
