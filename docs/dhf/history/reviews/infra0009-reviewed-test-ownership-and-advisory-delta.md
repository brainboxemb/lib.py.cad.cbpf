# I009 — Reviewed test ownership and advisory evidence comparison

Accepted on DEV on 2026-12-09. Issue [#717](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/717), [PR #621](https://github.com/brainboxemb/lib.py.cad.cbpf/pull/621), Change 0333, parent program #374. No modeling milestone advancement.

## Result and engineering significance

This iteration corrects ownership and evidence comparison rather than CAD geometry. The complete permanent CAD phases were 99.21 s before and 99.22 s after; the separate Ready took 139.46 s. No speedup is established by moving tests. The documented early stops and Pages retry remain delivery issues distinct from CAD execution.

*Retrospective reading note — 19 December 2026.*

## Implementation and scope

Combine three independently reviewed changes in one integration: 15 frontend test functions (31 collected cases) from three legacy unit modules, four existing public composite TOP tests from the legacy CAD test directory to Forge integration, and the advisory case comparison from Change 0281 with the existing evidence adoption reader. The accepted source identity and original execution identity remain distinct. The advisory report exposes lost or changed parameterized observations without introducing an acceptance gate, exception schema or product behavior.

All original assertions and qualification scopes remain. The three explicitly referenced composition nodes receive path-only mappings. The four composite cases use the existing shared workspace and query fixtures; no new abstraction, change to SolidCraft behavior, workflow, runtime, public API or historical snapshot.

## Verification and release evidence

| Check | Run | Result |
| --- | --- | --- |
| Isolated naming/edge ownership Ready | 48157279332 | Passed |
| Isolated advisory draft | 48158493471 | Passed |
| Isolated composite focused | 48159983651 | Passed |
| Combined draft | 48161550581 | 23.04 s, source checks and eight affected infrastructure modules passed |
| Combined draft Pages | 48161550800 | Preview and workspace browser passed |
| Exact combined Ready | 48245828799 | Full qualification passed |
| Ready Pages preview | 48245828983 | Passed |
| Permanent DEV and agent | 48246677522 | Full qualification, evidence publication and agent job passed |
| Extended | 48247197863 | 3 CAD cases passed, 557 omitted, 67.73 s |
| DEV Pages | 48247337537 | First attempt failed on a moving source ref; retry passed document generation, rendering and publication |

Accepted S130 baseline f8c6121c35adb67c94fc561f1ccd20356825d5fb. I009 refreshed head 37d2c35c7801ac20c5b95394433ac45121cd114f, tested merge 9ca1fef4c7e34f537c0f72cef7a40d7201c3e576, governed squash 1b68e6b1549283228ef319231bfb7422da1f8a38. Tested and accepted tree e82e0c2377d2f7edab8100658823d95a4ba4ab11 exactly match. The complete refreshed tree contained 1,759 file entries with no unexpected differences; 16 I009 and 23 S130 physical paths were disjoint.

The 128 historical step-directory tree IDs are unchanged between build/dev 1fae96657182e9ddf2d6d21290642b1553af7af2 and 76afbe6880137a1399147c47f7f1eb58183b570b. Snapshot/step0130 remains 54b90f608bc153d68d276e03a43d355b2fb89919. Archive acceptance correctly skipped. No MAIN promotion.

## Exact evidence review

Downloaded accepted S130 artifact 16256710277, combined Ready artifact 16256956940 and permanent I009 artifact 16256738625. Compared complete JUnit classname, case name and outcome multisets with only the declared 35 path mappings.

| Measurement | Accepted S130 | I009 |
| --- | ---: | ---: |
| Unit passed | 1656 | 1656 |
| Source integration passed | 164 | 164 |
| Primary CAD passed | 543 | 543 |
| Tooling passed | 384 | 392 |
| Tooling skipped | 2 | 2 |
| Review inventory functions | 1050 | 1050 |
| Documented functions | 493 | 512 |
| Legacy-pending functions | 557 | 538 |
| Source legacy-pending | 440 | 425 |
| Primary CAD legacy-pending | 117 | 113 |

All other JUnit cases remain: six static, one active API, one source documentation contract and one documentation evidence test. The eight added tooling cases are exactly the approved advisory comparison and evidence adoption cases. The earlier combined draft inventory contained 1047 functions; S130 added three documented functions before this integration, so the accepted comparison uses 1050.

All 344 logical TEST IDs, 345 TEST/VER links, 786 observed passing case links, 257 diagnostic cases, 337 mapped and 385 diagnostic artifact kind/path references are preserved after applying the reviewed moves. Full CAD selection remains 560 collected / 543 selected / 17 omitted, including 14 retired. All 28 observed composition links and composition records agree after the three path mappings and execution SHA. Specifications, API and modeling JSON are byte-identical. All 19 moved function names match and the retained review records are unchanged except line offsets.

Compared the source of the three frontend families: all 15 moved function bodies match after removing their added docstrings, and 26 retained bodies match exactly. In the Bolted Flange evidence, IR and command JSON are byte-identical; all 81 ordered tool calls and arguments match after worker path normalization, all 160 ordered rays retain the expected null hits, no warnings and matching frame. The actual command responses contain some run-specific differences; no claim of byte-identical replies. The other three composite cases retain their passing geometry, ambiguity and saved-offset assertions and the same evidence workspace inventory.

## Performance and limits

| Observed measurement | S130 permanent | I009 Ready | I009 permanent |
| --- | ---: | ---: | ---: |
| Qualification manifest | 156.15 s | 212.79 s | 154.07 s |
| SolidCraft backend | 99.21 s | 139.46 s | 99.22 s |

Ready used the same runner image, Azure kernel, SolidCraft image and four workers as S130. The median case-time ratio across 539 other CAD cases of at least 20 ms was 1.367; the overall run was slower. These independent hosted measurements do not establish a performance effect from moving tests. Consolidation avoided separately qualifying and integrating the three residual payloads again.

Permanent evidence adoption was attempted and declined with “Previous runner identity is not equivalent”. The Ready and permanent artifacts have identical interpreter distributions and SolidCraft runtime; the runner records differ in the permitted workflow SHA transition and kernel 7.0.0-1020-azure versus 7.0.0-1018-aws. The conservative fallback executed the full qualification, preserving the existing trust rule. No tests were bypassed.

The first DEV Pages attempt failed because the separate S130 Markdown retrospective #718 changed DEV from 1b68e6b to a7371284 between checkout and exact-ref fetch. The independent projection rejected the source/renderer mismatch as designed. Retrying failed jobs after the four Markdown-only changes settled succeeded; no guard or software changes were required. The published doc/dev projection 7a4cb2d506906384c006c0e106407dd331a4f7b6 names a7371284 as source and renderer, and build/dev 05f6ae8dfe36861f808d050795dea0a110db0bbf contains agent evidence for the accepted I009 source 1b68e6b. The projection honestly marks those records stale relative to the subsequent Markdown commit. Renderer audit: 305 verification rows, 184 API destinations, 25 detailed pages, and 153 examples, 59 with exact VER links. Static lane publication passed.

## Integration reconciliation and remaining work

The accepted tree contains all three exact #715 residual paths and all five #716 physical paths including the old file deletion. Of the stale #616 aggregate, ten replacement paths are already byte-identical, and the old surface placement path is absent. Three residual files are accepted through #715; the original scheduler weights have been superseded by measured S122 weights and the Pages canonical input fixtures remain present with later changes. Do not copy the stale aggregate or merge it separately. #615 was already closed.

T07 mandatory enforcement remains unapproved. T09 has 538 remaining legacy function records, not 538 missing proofs. S131 owns the separate modeling specification and traceability redesign; preserve its ownership and do not confuse test migration with functional specification completeness. A subsequent small component-authoring ownership slice was assessed read-only in #374: ten direct frontend functions, 15 actual collected cases, with mixed Forge loader and SolidCraft translator witnesses retained for separate review. No implementation of that slice has been accepted.

## Iteration account

The prior checkpoint recorded roughly 27 minutes of work on 2026-12-08; no independent continuous-work measurement was retained. The next session had several prematurely ended status checks before preparing the exact synchronized tree and requesting Ready. The productive continuation began at 06:42:39 UTC on 2026-12-09; this retrospective was prepared around 06:58 UTC (about 15 minutes elapsed, not a continuous measured work duration). The requested 30-minute batch was not yet achieved at report preparation. During CI, compared actual artifacts, reviewed function bodies, traced flange requests, checked historical trees, investigated the adoption fallback, reconciled superseded candidates and prepared the next independent migration. The initial prior advisory typing error was fixed before consolidation. One draft run and Pages preview were cancelled when the PR changed to Ready. The Pages race required one publication retry; no repeated CAD run was requested for that failure. No artificial waiting, unreported background work, history rewrite, or changes outside the test workstream.
