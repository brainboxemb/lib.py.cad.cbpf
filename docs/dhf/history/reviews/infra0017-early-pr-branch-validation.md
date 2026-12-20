# I017 — Early PR branch-role validation

Accepted on DEV on 2026-12-09. [Issue #745](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/745), [PR #748](https://github.com/brainboxemb/lib.py.cad.cbpf/pull/748), Change 0345, parent #374. No modeling milestone advancement.

## Result and engineering significance

The earlier invalid-branch incident consumed 429 runner-seconds across jobs, including 120.7 s of CAD. The correction moves an existing rejection before costly execution. This is a prevented-work mechanism; no deliberately rejected live CAD run or measured counterfactual elapsed saving is claimed.

*Retrospective reading note — 19 December 2026.*

## Implementation and scope

The original incident #738 used a review/ branch contrary to AGENTS.md. The merge refusal was correct. It occurred after software qualification had already run. Move the existing branch-role check to the first step after checkout in both qualify-read-only and module selection. The same merge policy function decides ordinary branch roles. The existing read-only resolution review route remains available only for its existing valid same-repository reference pattern; ordinary merge authorization remains unchanged. Manual dispatch and permanent push behavior are unchanged. No new allowed branch prefix, workflow, configuration file, product behavior or test scope.

The tests cover the actual incident and replacement branch names, permitted permanent lane pairs, resolution-review restrictions, missing/invalid resolution references, and non-PR dispatch. Draft and Ready events are exercised. Existing merge tests still reject review/ and resolve/ as ordinary merge candidates. The two workflow steps passed before installation in the valid PR. No deliberately invalid live CAD run was launched; rejection is established by the actual preflight code and offline tests, not by an observed rejected GitHub job.

## Verification and release evidence

| Check | Run | Result |
| --- | --- | --- |
| Light draft | 48273831537 | Source checks and eight independent module jobs passed; no SolidCraft |
| Exact Ready | 48274309355 | Complete active qualification passed |
| Permanent DEV and agent | 48275247660 | Adopted the exact Ready evidence; passed |
| Extended | 48275561090 | Passed |
| DEV documentation | doc/dev manifest observed after I017 | Fresh agent source and build identities |

Exact Ready head a1f1733542cf4facc30fa4f9341c3d9f0c77dac9, base 38626ebaeb5d9ac1be281a5e4e239b514dd26b45, tested merge 11eb2d5afdd702fa338700be8624294dc40e263d. Governed squash 53cd6b814ff175502c0eef64117025acab0606ea. The accepted and tested Git tree IDs are identical (12a6244035db9c8b3fa3e404c5234977443d5b63). Permanent log confirms adoption from Ready run 48274309355, artifact 16268457460. Published build/dev at c263d567f3269a343766e1d3527499cefc9584fd. The doc/dev manifest observed then named that build revision and accepted source, with agent stale=false.

Ready: 29 governance tests passed, including the two new test functions (22 draft/Ready subcases and two non-PR events); 6 architecture tests, 1668 unit, 164 source integration, 438 tooling passed and 2 skipped, 544 SolidCraft cases, and documentation checks passed. Product case counts unchanged. Snapshot acceptance was skipped as required; snapshot/step0132 remains b4814567113f25744cf1a3805caabdbfdccaed60. No MAIN promotion.

## Efficiency and follow-up

The erroneous #738 run 48267790481 consumed 218 s in the primary job, 7 s in selection, and 204 s summed across eight module jobs (429 runner-seconds). The CAD check alone consumed 120.7 s. These costs are observations of the old incident, not measured savings of a deliberate rejected PR. The I017 valid draft primary job was 48 s, selection 12 s and all eight module jobs 189 runner-seconds. Ready primary job 234 s; SolidCraft phase 120.0 s. Permanent adoption validation 33.7 s; complete permanent qualification/publication job 109 s. Job durations and summed runner cost are not interchangeable with elapsed pipeline time.

The change uses the existing policy rather than a second branch allowlist. Preserving the resolution review path was an independent implementation decision required by the existing conflict-recovery contract. The exact event payload of #738 was unavailable, so no definitive cause for the original software classifier fallback is claimed. I018 #749 addresses that separately. While I017 qualified, the test track audited change detection, module ownership, startup and expensive test cases. The report was deferred to avoid racing S133 acceptance. This record is Markdown-only and does not request software requalification or snapshot replacement. No uninterrupted session duration is asserted; the recorded PR and workflow timestamps provide the observed integration chronology.
