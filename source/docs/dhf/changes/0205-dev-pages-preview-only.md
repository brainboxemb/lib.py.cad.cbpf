# Change 0205 — DEV Pages is a read-only preview entry point

Refs #479 and the trusted main renderer promotion #497 (Change 0204).
The existing permanent qualification and PR-output workflows already
request publication from the default branch. A manual Pages run on DEV
must not bypass that boundary and publish executable, mutable DEV content
with repository write credentials.

## Scope

- Keep the existing independent current-only template qualification and
  normal PR preview, including candidate specification preview.
- Allow a manual DEV Pages run to produce a full read-only preview
  artifact, without publishing or requesting hosting refresh.
- Remove the publication job and its write permissions from the DEV
  workflow. Main owns publication; do not copy this DEV-only workflow
  over the trusted main publication workflow on a future stable promotion.
  Reconcile the workflows as an explicit reviewed promotion step.
- No product or test identity changes, no snapshot/archive changes, no
  change to the permanent qualification or its main publication dispatch.

## Acceptance

Inspect the workflow conditions and permissions, run exact-head Pages and
primary qualification. Confirm that PR checks remain read-only and that
the existing permanent qualification dispatch to main is unchanged.
The trusted main renderer delivery and actual live-site verification
remain separate acceptance steps under #497.
