# Change 0287 — One history validation and publication entrypoint

Refs #622, approved CI simplification. S119 maintenance base 2b36b8ce.
Independent of #627 module-check consolidation. No modeling step.

Move the existing history-validation workflow's exact read-only job,
commands, tool pins and path triggers into history.yml. Manual validation
becomes mode=validate; maintain a separate concurrency group for PR and
manual validation, and preserve per-lane publication serialization.
PR validation has read-only permissions and cannot enter trusted
append/bootstrap jobs; those remain explicitly dispatch-only on MAIN.
Keep history preparation, bundle validation, atomic publishing and all
archive behavior unchanged. No current Pages dependency or CAD invocation.

Prove the transferred job on an actual PR, confirm append/bootstrap are
skipped and no historical refs change. Keep the existing default-branch
entrypoint until normal MAIN promotion; verify manual validate and existing
append/bootstrap dispatch after cutover. No separate history validation
workflow in the candidate; preserve every verification command. Reconcile
against current DEV and qualify before integration; retain old workflow
through rollback if validation or publication fails.
