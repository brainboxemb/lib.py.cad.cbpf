# I008 — Batch independent native ray observations

Accepted on DEV on 2026-12-08. Issue [#709](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/709), [PR #713](https://github.com/brainboxemb/lib.py.cad.cbpf/pull/713), Change 0331. No modeling step advancement.

## Result and engineering significance

This is a demonstrated workload correction: 80 to 10 flange pick requests with all 160 rays and ten verified states retained. The complete candidate was slower than the baseline, so the evidence supports fewer commands, not a measured wall-clock speedup. Compare the 35.2 s adoption validation separately.

*Retrospective reading note — 19 December 2026.*

## Implementation and scope

In the existing Bolted Flange library regression, collect all opposing clear-axis rays for each unchanged model state and submit them in one native view.pick request. Retain exact frame, no warnings, hit cardinality and a null result for each ray. All ten physical states, eight individual cumulative edits, 160 independent ray vectors, geometric expectations, command assertions, model saves, previews and original test identities remain. The only other changed file is the change record. No new framework, runtime change, primary/Extended scope reduction, or product/cross-repository edit.

## Verification and release evidence

| Check | Run | Result |
| --- | --- | --- |
| Focused composite-reference + core + primary-smoke | 48151917884 | 83 native passed, 476 deselected; 70.3 s, native 26.2 s |
| Independent build module | 48151917884 | 286 passed, 2 skipped |
| Restored inherited request | 48152631131 | Source qualification passed |
| Exact-head/base Ready | 48152828795 | Full primary passed, 236.1 s, native 153.5 s |
| Permanent DEV | 48153865356 | Adopted original Ready evidence, 35.2 s validation, zero repeated tests |
| Extended | 48154210555 | 3 native passed, 556 deselected, 82.4 s |
| Agent | 48153865356 | Passed |
| DEV Pages | 48154425843 | Documents, renderer audit and lane publication passed |

Final Ready head f25f382050284b9294fac92d8cf7257234e141c6, base 8b8e352201b5e99abaa113c49751a638c26ce8a0, execution df678f89533d93f2a4525a28ea6be1b179d05aca. Governed squash 01f99a81078541a8e6ada2319633df8e18f414a5. Durable current evidence identifies the accepted source separately from the original execution, artifact 16212530365. Final build/dev a5cd715ffa950180436a8bb6a82dce3a20570b4a and doc/dev manifest identify that accepted source and matching agent inputs. Native reader audit verified 303 verification matrix rows and one guide card. The 128 historical step-directory tree IDs match the complete, non-truncated pre-I008 listing at d8d2e9b36be72d4f1c2384619e9641643394fbe3. Snapshot/step0130 remains 54b90f608bc153d68d276e03a43d355b2fb89919. Archive skipped correctly. No MAIN promotion.

## Exact artifact comparison

Downloaded the actual pre-change full primary artifact 16209429231 (#691 Ready), focused artifact 16211990656 and full I008 Ready artifact 16212530365. Compared ordered ray inputs and observed replies independently of the test code.

| Measurement | Before | After |
| --- | ---: | ---: |
| Initial flange pick requests | 7 | 1 |
| Reopened flange pick requests (8 edits) | 73 | 9 |
| Total flange pick requests | 80 | 10 |
| Flange rays | 160 | 160 |
| Verified flange states | 10 | 10 |
| Non-pick flange requests | 71 | 71 |
| All combined trace pick requests | 166 | 96 |
| All combined trace rays | 755 | 755 |
| All combined trace tool requests | 10,128 | 10,058 |
| Native sessions (full primary) | 818 | 818 |

Exact ray vectors, order, body filter and clouds flag match within each physical state. Every actual ray reply has frame rays, no warnings and the expected null-hit count. The other 71 flange request commands and arguments match after normalizing run-local file paths. IR and translated command JSON are identical, and all eight model artifact paths remain. The full comparison includes 734 combined example trace paths; only 20 timestamped log-directory names require normalization. Per-path command counters differ only by six fewer pick commands in the initial flange trace and 64 fewer in the reopen trace. Every flattened ray vector sequence matches, including other cases.

Complete JUnit identity and outcome comparison: 1,656 unit, 160 integration, 542 native, 384 tooling passed (2 existing skips), both documentation cases, six static cases and one API case. Native collection 559/542 selected/17 omitted is identical. 341 TEST records, 257 diagnostic cases, TEST-to-VER relationships, observed node identities, outcomes, native flags and artifact kind/path links remain identical; observed trace hashes can change with the new grouping. API, specifications and modeling JSON are byte-identical. No assertions or independent expected fixture data removed.

## Performance and limits

| Observed measurement | Baseline full | I008 focused | I008 full |
| --- | ---: | ---: | ---: |
| Qualification manifest | 201.9 s | 69.6 s | 235.2 s |
| Native wall | 132.3 s | 26.2 s | 153.5 s |
| Flange JUnit case | 5.815 s | 2.330 s | 6.709 s |

The 87.5% reduction in flange pick transactions (70 of 80) and 42.2% reduction in all traced pick transactions (70 of 166) are measured. Total traced tool requests decrease by 0.69%. The full run is slower, not a demonstrated wall-clock speedup. The full baseline and candidate have the same runner image, Azure kernel, runtime image and four workers, but hosted execution time varies. The median time ratio of other full native cases is 1.155; the flange ratio is 1.154. The 82 unchanged focused comparator cases have median ratio 0.489 to full baseline, illustrating why focused versus full case timings cannot establish causal savings. Permanent validation 35.2 s versus original Ready 236.1 s demonstrates evidence adoption, not ray-batching speed.

## Review and remaining work

The actual catalog Bolted Flange verifier already batches cylindrical bore rays and owns the product's separate 16-edit full model qualification; its repeat regression uses one combined edit. The library's composition contract explicitly requires eight saved edits and generic stepped-Box/offset witnesses, so retain them. The flat Mounting Rail variants prove distinct explicit and automatic suppression mechanisms; the folded catalog model has 28 cumulative transactions and separate short qualification. No flat-model sweep or artifact was moved to Extended (which publishes only workflow artifacts, not current Pages evidence). The latest rail case aggregate cost and potential additional Extended setup do not justify weakening the primary contract.

All 734 baseline session traces were inspected. The flange is the only adjacent equal-context pick sequence candidate. A conservative scan found 72 consecutive identical recognized reads among 10,128 tool calls, but many test separate adapter/selector boundaries. Also found 45 adjacent multi-edit runs among 582 parameter-change requests (67 potential transaction reductions before semantic review); some intentionally prove independent sequential writes. Do not introduce a blanket cache or batch parameter edits without reviewing their contracts. This iteration therefore chose the proven read-only optimization instead of speculative scope changes. The next T09 ownership candidate #621 was inspected read-only: the current retained mixed body-name test uses ExecutionContext/SolidExecutor and must not be replaced by its old S117 version. Its five intended moved frontend blocks remain unchanged; refresh the candidate on the then-current DEV and preserve later mixed-test changes. Coordinate with S130/S131.

## Earlier open follow-ups resolved during this iteration

- [#691](https://github.com/brainboxemb/lib.py.cad.cbpf/pull/691) merged at 8b8e3522. Full Ready 48149828642 passed in 202.9 s. Permanent 48151182773 adopted execution 1083e2af from artifact 16209429231 in 29.6 s, no repeated tests. Extended 48151525726 passed (62.5 s); actual DEV Pages 48151711275 passed renderer audit (303 rows) and publication on adopted evidence, not merely preview. All 128 historical trees retained. This resolves the specific live publication failure recorded in I004 and I006 reviews; the original reviews remain accurate at their dates.
- The earlier I007 runner identity rejection was diagnosed from original Ready artifact 16209750302 and permanent current evidence at 31ba4728. After accounting for the authorized workflow SHA transition, the sole runner-identity difference is kernel 7.0.0-1020-azure versus 7.0.0-1018-aws. Same runner image, architecture and worker setting. Retain the conservative fallback; no validation relaxation.

## Iteration account

The continuation began at 20:10 UTC. Within this interactive interval, finished the live Pages correction, reviewed actual catalog and library contracts, downloaded and compared trace artifacts, documented the change before implementation, qualified the narrow candidate, restored the inherited request, integrated through trusted policy, and verified permanent adoption, Extended and Pages. Coordinated the separate S130 investigation without changing its source or frozen snapshot. There was no deliberate failure in I008; the initial archive-wide connector request exceeded its per-call tool limit and was replaced by bounded requests and local artifact inspection. Full Ready was slower than baseline; no false optimization claim. The actual elapsed interval at report preparation was about 22 minutes, not a measured continuous productive-work duration. No unattended work, history rewrite, extra permanent workflow, or external repository modification.
