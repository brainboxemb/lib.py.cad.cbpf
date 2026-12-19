# I018 and I019 — Exact PR classification and current workspace verification

Accepted on DEV on 2026-12-09. [I018 #749](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/749), [I019 #751](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/751), combined [PR #750](https://github.com/brainboxemb/lib.py.cad.cbpf/pull/750), Changes 0346 and 0347, parent #374. No modeling step advancement.

## Result and engineering significance

Exact diff classification and workspace verification retain the full Ready gate. The subsequent I020 draft selected two owners instead of eight and avoided six job executions; their duration was not measured. The 226.66 s Ready and 34.70 s evidence validation must remain separate from total workflow and runner costs.

*Retrospective reading note — 19 December 2026.*

## Implementation and scope

Share the exact PR comparison between software classification and independent module selection. Reject an unprovable full comparison before expensive qualification; an unavailable previous draft revision falls back to the verified complete PR diff. Ready always compares the complete proposal. Preserve manual requests, permanent behavior and merge authorization. Add existing ownership watches for qualification.yml and composition.yml, with reverse dependencies derived from package metadata. Unknown executable paths still select all owners.

The existing browser fixture failed because it required a retired repository REQ record. It now selects the exact original SolidCraft preview PNG and actual linked SPEC and VER records. Both record panes, navigation, scroll behavior, keyboard/pointer resizing, persistence, mobile layout and no-script behavior remain checked. No requirement registry was restored. The separate I019 draft #753 was included byte-for-byte in the combined PR and closed without a second merge.

## Verification and release evidence

| Check | Run | Result |
| --- | --- | --- |
| I018 draft | 48276208822 | Source and all eight owner jobs passed |
| I018 Pages | 48276209013 | Failed obsolete REQ fixture; diagnosed |
| I019 draft and Pages | 48277356332 / 48277356366 | Passed including Chromium |
| Combined draft | 48278719862 / 48278719886 | Source, eight owners, actual Pages and Chromium passed |
| Markdown base refresh | 48279607363 | Software skipped, eight owner jobs passed |
| Exact Ready | 48279879527 | Complete primary qualification passed |
| Ready Pages | 48279879608 | Actual renderer, lane and Chromium checks passed |
| Permanent DEV and agent | 48280826341 | Accepted prior evidence, no repeated tests |
| Extended | 48281136987 | Passed |
| DEV Pages | 48281335615 | Documents, renderer and publication passed |

Exact head 1df66e6c70a5153974b9b20921009d79122266a3, base 44db230968c322ee731db3f3e0777e2542a7ca7d, tested merge 1354b2cf36e46a96b731ae2f785af63330cfb2fb. Governed squash 97b5eeac604b4fdcce0995fe91173678c24364ac. Accepted and tested tree IDs match: e61c32b6a3d95c1e87d1c2db1e51d96f0e9b6758. Adoption receipt in build/dev e37552ec593c640234e13760bf8ec483ae46346a, current/step0133, binds Ready run 48279879527, artifact 16271102886 and policy run 48280731517. Validation took 34.70 s, test_executions=0. The doc/dev manifest observed after publication identifies this accepted source and build, agent stale=false. Snapshot/step0133 remains e516b0b0abac87a47db8391dfc7f788f4bbbefd6. Archive acceptance skipped as intended. No MAIN promotion.

Ready: 29 governance and nine classifier tests passed, six architecture tests, 1680 unit, 164 source integration, 438 tooling passed with two existing skips, 544 SolidCraft integration cases and documentation checks passed. Independent CI module suite: 19 tests passed. Product test counts unchanged from S133; retained verification has 356 TEST declarations, 814 linked passing cases and 255 diagnostic cases. No product, API, runtime, qualification inventory or historical snapshot change.

## Measured efficiency and limits

The incident event payload was unavailable: stale comparison behavior was reproduced with actual Git commits but is not claimed as the proven original incident cause. The new comparison rejects stale metadata without emitting success or a matrix. Tests verify complete and incremental draft comparisons, missing prior revisions, renames, and actual owner metadata. No deliberately invalid live CAD run was launched.

| Measurement | Observed |
| --- | ---: |
| Combined draft Step jobs, summed | 263 runner-s |
| Combined draft Pages jobs, summed | 241 runner-s |
| Markdown base refresh Step jobs, summed | 195 runner-s |
| Of refresh: eight supplemental owner jobs | 174 runner-s |
| Ready primary job | 253 s |
| Ready qualification manifest | 226.66 s |
| Ready SolidCraft check | 144.8 s |
| Ready Pages jobs, summed | 271 runner-s |
| Permanent adoption validation | 34.70 s |
| Permanent qualification/publication job | 108 s |

The S133 Markdown report advanced DEV after combined draft verification. The eleven candidate blobs were identical after refresh; incremental software qualification correctly skipped, but complete-diff module selection repeated the eight jobs. The redundant in-progress draft Pages run was canceled by the Ready event, which performs the complete Pages proof. Combining I018/I019 avoided a second full Ready/permanent qualification cycle; this is a process decision, not a controlled wall-time benchmark. Adoption validation was 191.96 s less than the original qualification manifest, with zero repeated tests. Job durations and summed runner cost are not elapsed pipeline time.

The subsequent I020 draft 48281328838 is a real example of the new owner selection: composition.yml and one test change selected only build and Pages. Both passed (30 and 50 runner-s); primary source checks passed without CAD. Previously composition.yml was an unknown path that selected all eight owners. Six job executions were avoided compared with the previous selection rule; their counterfactual durations are not measured. Historical I016 comparisons identified 101 and 82 runner-seconds of unrelated jobs, not a measured post-change speedup.

## Next work

Current test guide wording is corrected in this Markdown-only report batch: scope, selection, semantic verification, observed results and the four-worker hosted configuration are distinguished. The S133 exact audit identified one real verification gap with already passing evidence (separating cut); I020 #756 links that existing case without adding execution. The two held Tube obligations remain unmapped. Review repeated supplemental proof costs before introducing any reuse mechanism; exact current Pages input identity includes the modules tree. Preserve full acceptance and coordinate with S134. No new cache, workflow, metadata registry or unattended work. The recorded PR/workflow chronology is not a measurement of continuous productive session time.
