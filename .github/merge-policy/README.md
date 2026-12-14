# Forge-owned merge policy

Maintainer decision 2026-12-05, issue #470. Replace the external merge adapter introduced by #462. This is repository governance, not a CAD modeling step.

The owner-only issue-comment command runs trusted main source, never PR code, with write permissions. Ordinary /merge validates the current PR head and base, exact successful Step qualification / qualify-read-only from ci.yml on the current head (and current tested PR merge tree), not Pages or Extended. A missing, skipped, neutral, failed or pending primary qualification blocks. A Markdown-only PR still needs the successful classifier/qualification job; no CAD execution is required for a docs-only change. The latest primary run wins; advisory checks cannot replace it. GitHub required checks remain authoritative; do not bypass branch protection.

Maintainer clarification 2026-12-14 (#1042): an approved bounded DEV change
includes its ordinary integration. An agent acting through the verified
repository-owner account may issue `/merge` for its accepted same-repository
issue PR into dev without another approval. The command remains explicit;
owner authentication, trusted MAIN source, current-head/current-base checks,
branch protection and permanent acceptance remain unchanged. No unattended
auto-merge, alternative identity or direct API merge is authorized. MAIN
promotion, EXP integration, conflict recovery and trust-boundary changes
require separate explicit maintainer authorization.

Temporary branches into main/dev/exp squash; direct main-to-lane or lane-to-main merges retain permanent ancestry. Preserve the existing reviewed /merge-resolved safeguards, expected SHA checks and cleanup rules. Keep the existing permanent qualification dispatch and archive policy. No changes to snapshots, modeling code or runtime. The merge implementation is repository-local and uses only the Python standard library and gh CLI.

Tests: required gate success while Pages pending or failed; missing/pending/failed/skipped primary; stale PR head/base; owner-only command; squash versus permanent direction; conflict recovery and no destructive ref changes on rejection. Run fast offline governance tests inside the primary qualification job, so governance changes cannot bypass their tests and no extra workflow is required. Bootstrap on main through the existing policy; synchronize governance files onto dev through a separate reviewed PR after S96 archive acceptance, not by merging an old stable source tree into dev.

I004 / Change 0323: an eligible same-repository issue-to-DEV squash may
capture an optional binding from the actual successful fresh Ready run,
strictly after its latest readiness transition, to the verified accepted
commit. The existing trusted MAIN merge workflow uploads this small
binding artifact and passes its ID to permanent qualification only if
the target supports it. Capture or upload failure cannot waive the
existing merge gate or prevent the normal fresh dispatch. The permanent
runner independently authenticates the binding artifact and original
execution, validates actual environment/runtime and full inventory, and
preserves the original execution identity. No chained reuse or historical
acceptance in the initial scope. No change to merge authorization or
required primary success. Main remains the trusted policy owner; review
and normal promotion are required before activation.

## Permanent qualification after promotion

The owner may request `/build main qualification` or `/build dev qualification`
from a non-PR issue. Both use the existing read-only parser and actions-only
workflow dispatch. After a software DEV-to-MAIN promotion, the merge policy
explicitly requests qualification for MAIN and the synchronized DEV revision.
The GitHub Actions token used to fast-forward DEV does not trigger a push
workflow. Each lane retains its own source-bound evidence and publication.
A moved DEV ref is rejected rather than dispatched as the old promotion.
When the synchronized promotion introduces an already archived milestone on
MAIN, DEV publication verifies the existing snapshot and writes current
evidence only; it does not accept or archive the milestone again.
Markdown-only merges still skip software qualification; ordinary DEV squash
merges retain their existing optional adoption path.

## Branch retirement

The maintainer can request the existing shared branch cleanup by commenting
`/cleanup-branches` on an issue or pull request. The separate
[workflow](../workflows/branch-cleanup.yml) calls the pinned
tool.cad.ci branch-cleanup policy; it does not replace the local merge policy.
Only temporary branches proven integrated or matching the exact head of a
merged pull request are eligible. Open PRs, moved tips, unique work, backups,
the archive and permanent source/evidence/publication refs are preserved.
The command posts the deletion and retention audit on the request. Do not
force-move a branch to make it eligible. Unique abandoned branches need an
explicit separate retirement decision; a closed unmerged PR is not proof.
