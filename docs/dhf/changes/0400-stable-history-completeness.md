# Change 0400 — Complete Stable history

Issue #918; maintainer-approved correction after S0137 promotion. Stable contains 87 historical step pages; development contains 137. The independent append accepts only the current stable milestone and cannot repair earlier gaps. No modeling change or new step.

1. Keep exact current stable qualification as the visibility boundary. Determine every missing historical step through that boundary, excluding parked steps; preserve existing legacy entries. Resolve immutable archive evidence for each missing step; investigation closures are historical records, not qualified software.
2. Reuse the independent read-only projection and Hugo renderer, producing a single batch overview and only missing step pages. Validate exact archive identities, full expected inventory, and output digest again in trusted publication. Preserve existing history and redirect trees and current/dev/test output using the existing lease and publication path.
3. Keep ordinary DEV append and existing single-step behavior unchanged. Test gap repair, no-op, evidence boundary, preservation and completeness. Qualify, promote the correction, and verify Stable contains all 137 step pages and a parked S0091 row. No historical CAD execution, snapshot changes, or extra workflow.

## Same-step publication correction

After #920, permanent MAIN qualification preserved the original accepted step manifest and published the current qualified source under `current/step0137/manifest.json`. Stable visibility must select the current step evidence when present, as the current Pages projection does. Reject invalid current evidence rather than falling back to an old snapshot. Retain both manifests; no changes to historical evidence.

The existing read-only MAIN history verification now exercises the real missing inventory if there is a gap, composing the resulting Git tree without publishing. Once complete it returns to the small incremental append proof. This catches archive/projection failures before another promotion and adds no workflow job.


## Completion review — 2026-12-11

The Stable History repair is published through S0137. The existing independent
History workflow generated the 50 missing step trees, then published them
in one commit, without rerunning historical CAD models.

| Check | Observed result |
| --- | --- |
| Stable history records | 87 before, 137 after; no missing or unexpected steps |
| Stable step landing pages | 137 |
| Stable step redirects | 137 |
| DEV step landing pages | 137 |
| Previously published Stable records | All 87 unchanged |
| Previously published Stable step and redirect trees | All 174 identical Git tree identities |
| Publication scope | Only root `history` and `steps` changed compared with the publication commit's immediate parent |
| S0091 | Parked (not accepted) in the overview; no step page |
| S0134 / S0135 | Research / design closure, respectively; both explicitly not qualified |
| Original Stable S0137 manifest | Blob `21767c37cbc4b8cfe0da00ab6d3f508ee1435e93` unchanged |
| S0137 snapshot | `a85f37be275d3af4dd7a8292c718a80f94101e04` unchanged |

The expected inventory is step0000 through step0137 excluding parked S0091.
The observed archive includes the two investigation closures, rather than
claiming qualification for them. The 48 other missing entries are qualified
historical milestones. No acceptance gate or source snapshot was relaxed.

### Evidence

- [Initial implementation #919](https://github.com/brainboxemb/lib.py.cad.cbpf/pull/919) and [promotion #920](https://github.com/brainboxemb/lib.py.cad.cbpf/pull/920).
- [Same-step evidence correction #921](https://github.com/brainboxemb/lib.py.cad.cbpf/pull/921), DEV `eef5711ca9c4fbabf509f3fd089042575a4735ad`; [permanent DEV qualification](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48739015180).
- [Promotion #923](https://github.com/brainboxemb/lib.py.cad.cbpf/pull/923), MAIN `269c2ba9fcc64a343ec54f6918c6a42934d9eee0`; [Ready qualification](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48739638047), [read-only real gap proof](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48739637827), and [permanent MAIN qualification](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48741436137). The current Stable manifest binds this exact source revision and all five primary gates passed.
- [History production run](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48742607862): prepare and publish passed; 50 actual step preparations logged.
- [Published commit](https://github.com/brainboxemb/lib.py.cad.cbpf/commit/390ea8af20cdf8590caedcba56141729d39530a9), parent `50089c2060c837e75c17eee74a7da312ca8c4865`.
- [Hosting deployment](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48743786853) reported success for that exact publication commit at 08:20:42 UTC. The [Stable History URL](https://brainboxemb.github.io/lib.py.cad.cbpf/history/) could not be opened by the reviewer's web tool; independent HTTP/browser inspection of the deployed site is therefore not claimed. Git tree and deployment verification passed.

### Execution review

The initial repair promotion revealed a second visibility defect: a
same-step qualification stores new evidence under current/ while the
original archive remains immutable. Correcting that selector required a
second DEV integration and Stable promotion. One intermediate Ready run
failed on Ruff formatting of the regression test; a formatter-only fix
resolved it. The repeated qualification was required by the existing
merge policy. The production-input, read-only gap proof was added to the
existing History check to catch this class of projection failure before
promotion.

On 11 December the final DEV merge completed at 07:45:37 UTC; the final
Stable source was qualified at 08:07:31 UTC. The production History run
logged its first and last step preparations at 08:11:44 and 08:16:01 UTC.
The actual publication push completed at 08:19:24 UTC; hosting reported
success at 08:20:42 UTC. These are observed CI timestamps, not measured
continuous agent work time.

The review was interrupted across several short sessions while exact
qualification or publication jobs were active. The requested continuous
30-minute batches were not achieved. Repeated status checks and additional
handoffs were avoidable overhead; actual elapsed active agent time was not
measured. Use the existing real gap proof, exact evidence check, and one
publication verification at future repairs; do not introduce another
workflow or requalify historical models solely for documentation repair.

The repair is complete at the source, Git publication and hosting
deployment levels. This Markdown-only closeout does not republish S0137
qualification evidence or change any accepted snapshot.
