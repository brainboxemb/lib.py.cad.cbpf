# Forge-owned merge policy

Maintainer decision 2026-12-05, issue #470. Replace the external merge adapter introduced by #462. This is repository governance, not a CAD modeling step.

The owner-only issue-comment command runs trusted main source, never PR code, with write permissions. Ordinary /merge validates the current PR head and base, exact successful Step qualification / qualify-read-only from ci.yml on the current head (and current tested PR merge tree), not Pages or Extended. A missing, skipped, neutral, failed or pending primary qualification blocks. A Markdown-only PR still needs the successful classifier/qualification job; no CAD execution is required for a docs-only change. The latest primary run wins; advisory checks cannot replace it. GitHub required checks remain authoritative; do not bypass branch protection.

Temporary branches into main/dev/exp squash; direct main-to-lane or lane-to-main merges retain permanent ancestry. Preserve the existing reviewed /merge-resolved safeguards, expected SHA checks and cleanup rules. Keep the existing permanent qualification dispatch and archive policy. No changes to snapshots, modeling code or runtime. No external tool.cad.ci dependency; the implementation is repository-local and uses only the Python standard library and gh CLI.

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
