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

## Revision after actual workflow startup failure

Combined #636 primary workflow 47880911109 failed at startup, before
any jobs. The connector does not expose the startup annotation. The
mixed reusable history workflow includes unrelated pages:write jobs,
which are incompatible with the narrower archive caller permission
ceiling (likely static validation cause). Do not increase caller
permissions to force that architecture. Instead keep the synchronous
archive barrier inside ci.yml as its existing archive-accepted job;
history.yml owns only independent history rendering and validation.
Retire archive.yml, with exact manual recovery via ci.yml on DEV,
mode=archive and source_sha/evidence_sha. Select manual inputs explicitly,
validate both SHA values before checkout, preserve exact commands and
archive-steps concurrency. Manual archive skips primary, agent and
publication paths; read-only PRs cannot enter the archive job. No
second archive implementation or extra reusable workflow. This still
removes one workflow while preserving the original permission boundary.
