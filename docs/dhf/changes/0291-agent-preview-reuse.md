# Change 0291 — Reuse one agent/developer bundle in relevant Pages previews

Refs #622, approved Pages simplification. Base S119 maintenance 17a71d77.
Independent of history and maintenance consolidations. No modeling step.

The standalone agent-docs workflow runs on every PR, while the existing
Pages developer preview already renders the same agent/developer bundle.
On existing relevant Pages PRs, retain the standalone agent-documentation
artifact from that one bundle and use its developer-data for the website.
Remove agent-docs.yml without widening Pages PR path triggers. Ordinary
CAD/guide changes no longer launch a standalone preview; full existing
source contracts and agent-bundle tests remain, and accepted agent
publication is unchanged in this slice. The artifact now deliberately
pins the same exact tested merge checkout as the Pages preview, not a
second independent PR-head checkout. No privileged publication from PRs.

Use the existing build_bundle path when an explicit agent output is
requested; reuse its written developer-data, not a second render. Other
existing specification preview callers retain behavior. Preserve clean
checkout and source-identity guards, output directory policy and artifact
name. Add a focused regression and prove real Pages template/agent
artifacts against the same source. Only then integrate and remove the old
automatic trigger; current DEV/MAIN/TEST publishing remains untouched.

## Consolidate trusted claim reconciliation in the same Pages candidate

Transfer the existing pr-output job into pages.yml on workflow_run from
Step qualification or the permissionless PR claim notifier. Keep the
notifier as a genuine trust boundary, but only run its job for the exact
pr-output label or lifecycle of a currently labeled PR. Skipped notifier
runs must not wake privileged publication. Continue reconciliation for
completed PR qualification and successful durable updates; preserve
all live claim, artifact, source and atomic publication validation.
Manual lane=claim replaces the former explicit pr-output dispatch;
only this operation may invoke the trusted reconciliation job. Other
Pages jobs run only for their original PR or main/dev/test dispatches.
Separate shared-pr-output concurrency from per-lane rendering. Never
execute candidate code or consume notifier artifacts in write context.
Retain trusted MAIN checkout and existing conditional TEST refresh.

Update workflow-contract tests to prove event/permission isolation and
unchanged publication commands. Actual workflow_run is default-branch
owned; DEV candidate is read-only verified, then live label/claim/release
and manual recovery must be demonstrated at the reviewed MAIN cutover.
Old MAIN workflow remains until that cutover. No changes to PROutput
implementation, history, agent durable publication or accepted snapshots.

## Combined acceptance checkpoint

Combined #630/#631 at efca8161 on accepted S120 ebc36ec7. Primary
47876585909, independent modules, Pages, maintenance and history passed.
Compared artifact 16086152076 with S120 permanent 16081855699: exact
1556 unit, 129 integration, 516 native, 663 semantic and 256 diagnostic
case identities/outcomes; two new tooling cases and one dispatch
parameter identity update only. Runtime, selection, specifications,
review and normalized composition evidence preserved. S121 #633 merged
while this candidate was qualifying. Reconcile onto 378aacfef98f915b5409a44dd865249019ebe2f8
without changing implementation blobs. Require fresh exact qualification
and S121 permanent/archive before governed merge. No MAIN cutover yet.
