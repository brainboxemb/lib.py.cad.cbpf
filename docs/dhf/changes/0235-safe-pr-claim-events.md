# Change 0235 — Safe PR claim event notifications

The public CBPF repository has recurring pull_request_target startup failures
before any job starts. GitHub's [December 2, 2026 enforcement notice](https://github.blog/changelog/2026-12-02-github-actions-will-block-pull-request-target-by-default-in-affected-public-repo/)
explains that affected public repositories block this event by default. The
observed timing, public visibility and zero-job failures agree; repository
policy insights are not accessible to the current connector, so the exact
policy evaluation remains unverified.

Preserve the approved #525/#543 contract and do not weaken that policy:

- Replace the publisher's pull_request_target trigger with a read-only
  pull_request notification for label and lifecycle changes. It has no token
  permissions, checkout, artifacts, dependencies, candidate execution or
  authority over the shared slot. Its completion is only a wake-up signal.
- The existing single Shared PR output workflow on trusted main receives
  workflow_run completion for both Step qualification and PR claim change.
  It independently resolves the live exclusive pr-output label and matching
  CI evidence through the API. It does not read or execute notifier content,
  consume notifier artifacts or trust its supplied owner or tested revision.
- Preserve explicit manual recovery, callable Pages refresh, atomic two-ref
  publication, exact leases and all existing data-only validation. No new
  test or qualification path and no additional CAD run for label changes.
- Verify workflow trust boundaries, existing publisher tests, and live label
  and unlabel events after integration. The live proof must include the
  actual notifier and downstream trusted run without a manual rerun. Keep
  untrusted fork PR behavior fail-closed under the existing claim rules.

No product/API/step changes, security policy exceptions, secrets, or changes
to accepted historical evidence. Sync the narrow workflow repair to dev
through normal maintenance qualification.

## Follow-up: frozen milestone publication

Permanent S107 run 47659688133 passed qualification and uploaded evidence, but
`publish_evidence._verify_frozen_maintenance` rejected the new exact path
`.github/workflows/pr-claim-change.yml`. Treat only this additional workflow as
approved read-only infrastructure under Change 0196; do not broaden the workflow
allowlist or relax source, manifest, archive or qualification checks.

Work plan: extend the existing frozen-maintenance integration test to accept the
notification path and reject both an arbitrary workflow and a product change;
run the build module checks before primary acceptance. Verify frozen evidence
and snapshot refs remain unchanged. S108 publication and archival take precedence
before this maintenance PR can be integrated. No new CAD step and no replay of
the obsolete S107 qualification are required.
