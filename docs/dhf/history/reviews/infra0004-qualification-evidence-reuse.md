# I004 — Reuse of qualification evidence

Date: 2026-12-08. Change 0323; issue [#685](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/685). This is the retrospective for the accepted infrastructure iteration, not a new modeling step or a stable product release.

## Result and engineering significance

Exact evidence reuse was demonstrated in a live DEV integration: 153.79 s of original full qualification was followed by 38.05 s of validation with zero repeated tests. That is a reduction in duplicate work, not a faster fresh suite. The Pages reader issue was later resolved in [I008](infra0008-native-ray-batching.md); the original failure remains part of this review.

*Retrospective reading note — 19 December 2026.*

## Scope and accepted revisions

- [#686](https://github.com/brainboxemb/lib.py.cad.cbpf/pull/686), DEV squash `2d59404dd9aadac72399598fad10d478fa90ac44`: validate and reuse exact Ready evidence on ordinary issue-to-DEV squash integration. Preserve original execution evidence and record accepted applicability separately in adoption.json.
- [#688](https://github.com/brainboxemb/lib.py.cad.cbpf/pull/688), MAIN squash `33d2667656c3085e1ab69216c385e9b27f75246b`: deploy trusted policy and compatible infrastructure without promoting product S125.
- [#689](https://github.com/brainboxemb/lib.py.cad.cbpf/pull/689), DEV squash `fd2e6db7c30af0494576da78234baf389ab3d9e1`: regression controls and live adoption witness on S128.

No new workflow, relaxed gate, functional step or historical snapshot was introduced by I004. Promotion, direct push, milestone acceptance, resolved merges and chained adoption remain on the fresh qualification path. Missing or mismatched proof also requires fresh qualification.

## Verification and release evidence

| Check | Result | Run |
| --- | --- | --- |
| #686 Ready (attempt 2) | Passed, 221.3 s; 1,645 unit, 160 integration, 535 native, 365 tooling passed (2 skipped) | [48099388387](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48099388387) |
| #686 permanent fresh DEV | Passed, 202.4 s | [48112792789](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48112792789) |
| #686 Extended / Pages | Passed, Extended 78.6 s | [48113770941](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48113770941), [48114009950](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48114009950) |
| #688 Ready / permanent fresh MAIN | Passed, 211.2 s / 224.4 s | [48120191811](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48120191811), [48121253569](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48121253569) |
| #688 stable Pages | Passed | [48122153209](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48122153209) |
| #689 fresh Ready | Passed, 153.7939 s; 1,656 unit, 160 integration, 540 native, 371 tooling passed (2 skipped) | [48122506329](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48122506329) |
| #689 permanent DEV | Passed, 38.054 s; zero repeated test executions | [48123375938](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48123375938) |
| #689 agent / Extended | Passed | [48123375938](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48123375938), [48123762349](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48123762349) |
| #689 Pages | Documents published; render-lane failed, site publication skipped | [48123954323](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48123954323) |

The issue records all eight independent module owners green for the original implementation and stable rollout. The original implementation retained 125 historical DEV evidence directory identities; the live adoption witness retained all 126 then-existing historical identities. Stable rollout retained all four historical MAIN build trees. S128 was accepted separately by the modeling track.

## Live evidence and performance

The trusted policy run [48123291212](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48123291212) bound the Ready artifact 16196450934 to accepted DEV revision fd2e6db7. The original execution revision was `c020df0bc24dc19c297a5c709cf480199fb78a25`; the Git tree was `314b732d39e27f6e0e8b2d739bcf8517dd955c26`. The issue audit records matching service digests and byte-identical comparison of all 4,487 original archive members; only adoption.json was added. Current agent evidence distinguishes accepted applicability from execution provenance.

| Measurement | Seconds |
| --- | ---: |
| Fresh Ready execution | 153.7939 |
| Permanent evidence validation | 38.054 |
| Difference | 115.7399 |
| Reduction relative to fresh Ready | 75.3% |

This compares the measured validation against the measured fresh Ready run of the same accepted tree. It is not a controlled repeat of the permanent execution or a total CI wall-clock saving; dispatch, publication and independent Extended are excluded. Earlier I002/I003 retrospective comparisons demonstrated equivalence but were not live savings.

## Failures, limitations and follow-up

- The first #686 Ready attempt failed on GitHub HTTP 502 before qualification; retry passed. The first-attempt restriction correctly excluded the retry from adoption, and permanent DEV executed the full fresh path.
- Automated negative controls cover rejected identities/evidence and excluded routes. A real missing-binding fallback was observed on #686. A deliberately corrupted authenticated live dispatch was not performed.
- The live adoption exposed a Pages verification matrix audit mismatch. The independent Python audit compared the accepted SHA instead of the original execution SHA. [#691](https://github.com/brainboxemb/lib.py.cad.cbpf/pull/691) is the existing corrective PR; at report preparation it was open and its live Pages verification was not established. Do not claim green final site publication until this correction is qualified.
- The #686 expanded evidence ZIP was reported as 90.59 MiB against a 100 MiB reuse cap. Retain the safe fresh fallback and monitor actual size.
- No complete iteration-wide wall-clock or productive-work breakdown is available. The earlier implementation checkpoint reported about 19 minutes of a requested 30-minute batch, not the duration of all subsequent rollout and verification work. Reported run timings above are not additive elapsed work time.

## Closeout efficiency

The initial report delivery [#692](https://github.com/brainboxemb/lib.py.cad.cbpf/pull/692) passed its required documentation classification (run 48129587583) and was merged into DEV as `09ce04e4bdcf614fc07ed8e493a2aa2d49d6d7d6` through the trusted merge-policy run 48129792131.

The closeout was interrupted unnecessarily: the assistant stopped after opening the report PR, without checking its required result and requesting the merge. After the maintainer asked again, the assistant verified the green check and submitted /merge, but stopped a second time before confirming the result and closing the issue. The maintainer had to request continuation again and explicitly request this retrospective correction. This was avoidable coordination and documentation rework, not a technical blocker. The exact active work time and avoidable waiting time were not measured.

For subsequent iterations, treat report preparation, required documentation checks, authorized merge request, confirmation of the merged report, and issue closure as one closeout sequence. Do not stop just because a PR has been opened or a check is running; continue the remaining available work and confirm the result within the available session. If a genuine execution limit prevents confirmation, state the precise outstanding action. Do not bypass the trusted merge policy or claim work continues unattended.

## Retrospective conclusion

The accepted implementation and live primary qualification reuse are demonstrated. Stable infrastructure delivery was performed separately without a product promotion. The report closes the development iteration scope as directed by the maintainer; the already-open Pages correction and any unperformed authenticated negative control remain explicit follow-up evidence, not completed checks. No change to historical evidence, active modeling milestone, or release scope is requested by this documentation-only report.
