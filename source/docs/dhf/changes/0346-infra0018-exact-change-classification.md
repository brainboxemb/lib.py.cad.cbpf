# Change 0346 — I018: exact PR change classification and infrastructure owners

Issue #749, parent #374. Maintainer-approved infrastructure reassessment after I016, 2026-12-09. Baseline DEV 53cd6b81, I017 branch-role preflight accepted source. No modeling step.

## Scope and design impact

Correct the existing requirement that ordinary Markdown-only changes do not execute software qualification. A stale event base/head or unprovable checkout comparison is not evidence that the software changed. The primary classifier and module selector currently implement separate merge-parent checks, escalating uncertainty to full qualification/all owners. Share one exact PR comparison in the existing ci module; fail the required check on unprovable full PR metadata with a clear resynchronization message. No success on uncertainty. The normal trusted merge authorization and exact Ready, permanent and archive gates remain unchanged.

Draft synchronize may classify only the previous-to-current head difference after verifying the current checkout parents. If that optional prior revision is missing or cannot be fetched, use the verified complete PR diff instead of treating uncertainty as a software change. Ready and independent module selection always compare the complete checked-out PR merge against its verified base. Preserve manual dispatch and permanent push behavior. Retain NUL-separated paths, no-renames comparison, and conservative behavior for actual unfamiliar paths.

Add root input watches to existing owner files: qualification.yml belongs to verification (and reverse dependencies build/pages); composition.yml belongs to build. Pages stages both inputs, so explicitly watch both. The isolated owner matrix is supplemental; all primary acceptance tests are unchanged. Existing unknown paths and full-impact changes select every owner. No new configuration file or workflow.

## Work and acceptance

1. Reproduce the current stale-base behavior and measure actual avoidable cost; see #749 (3/3 real-Git comparison probes, 8/8 design probes, 7/7 owner-selection probes). Exact #738 event payload unavailable; do not claim a definitive cause.
2. Implement shared comparison in classify.py, reuse from module_selection.py; update only the three owner watch lists. No new public modeling API, runtime or test inventory changes.
3. Exercise real commits for complete Markdown/code, stale base/head, invalid metadata, previous draft revision fallback, ready-vs-draft, rename/deletion and existing push/dispatch. Verify actual I016 path set selects build/pages/verification rather than eight owners; unknown paths still select all. Run cheap source and all affected module tests. No intentionally expensive invalid PR.
4. Keep #748 permanent acceptance and S133 coordination; do not race Ready or change active milestone. Full exact qualification and ordinary permanent evidence adoption still required. Record observed savings separately from historical cost estimates; preserve accepted snapshots.
