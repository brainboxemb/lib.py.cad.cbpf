# Change 0293 — Single archive and history workflow entrypoint

Refs #622, approved CI simplification. Preparation on S121 source
378aacfe; integrate only after its archive and #630 maintenance/Pages
acceptance. No modeling step, no archive implementation or source change.

Move the exact existing archive job from archive.yml to history.yml.
Retain workflow_call for ci.yml's archive-accepted job, with explicit
mode=archive, required source/evidence SHA inputs and the same job
permissions, ancestry checks, archive commands and independent history
append dispatch. Manual recovery moves to history.yml on DEV with
mode=archive and the two exact SHAs; normal history append/bootstrap
remain MAIN-only. Archive uses its original archive-steps concurrency;
PR validation and each publication lane keep distinct groups. Archive
must not execute on a PR or on MAIN. History rendering remains independent
and cannot block the next modeling step beyond the existing archive
barrier. No new scheduler or implementation path.

Update workflow-contract tests and module ownership. Demonstrate that
read-only PR history proof cannot enter any write job, that the existing
CI caller still passes exact evidence and waits for archive, and that
manual/automatic archive use the same commands and frozen guards.
Real next-milestone archive proof is required at the subsequent accepted
modeling boundary; old frozen snapshot tags and evidence must not change.
Do not start a new milestone just to test archiving. Keep recovery through
the previous stable workflow revision until cutover is verified.
