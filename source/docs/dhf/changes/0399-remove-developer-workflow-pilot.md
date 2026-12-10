# Change 0399 — Remove the developer workflow pilot

Issue: [#913](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/913). Maintainer direction: 2026-12-10. Supersedes the repair proposed in #914.

## Objective and scope

Remove the experimental script that deliberately edits CBPF dimension validation, checks hard-coded pytest identities, and restores the source in a disposable checkout. Normal product tests already verify the dimension boundary. This scripted simulation adds maintenance without being a required product qualification gate. No new modeling step, public API or CAD behavior change.

## Plan and acceptance

1. Remove the source-only pilot implementation, its self-tests and the `developer-source` maintenance operation and job. Retain the documented direct development commands and the regular Box and BoxIR tests unchanged.
2. Update the existing maintenance workflow test and current development guide. Keep historical maintenance, the pinned legacy API corpus check, and the independent actual SolidCraft diagnostic route. The latter verifies real diagnostic artifacts and errors rather than editing product source; its independent evidence must not be silently discarded.
3. Review adjacent developer tooling and current references for redundant pilot orchestration. Preserve historical change records and immutable snapshots.
4. Review the complete candidate diff, execute affected build/archive module checks and the configured full Ready qualification on the exact candidate. Check the historical maintenance workflow proof. Integrate through the existing owner-authorized merge policy, then verify permanent evidence before refreshing the S0137 promotion candidate.

Dependencies: current DEV S0137, existing maintenance and module selection infrastructure. No change to `ci.yml`, regular product test assertions, required qualification gates or archived snapshots.
