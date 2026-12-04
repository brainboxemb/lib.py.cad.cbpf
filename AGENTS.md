# Agent guidance

Read README.md, the canonical main-branch docs/plan.md, requirements.md, architecture.md and design-impact.md before implementation. Inspect live issues and PRs. During initial bootstrap, read the pending design PR if these documents are not yet on main.

Follow [meta.cad.solidcraft](https://github.com/brainboxemb/meta.cad.solidcraft/tree/main):
[Python coding style](https://github.com/brainboxemb/meta.cad.solidcraft/blob/main/docs/python-coding-style.md),
[engineering principles](https://github.com/brainboxemb/meta.cad.solidcraft/blob/main/docs/engineering-principles.md) and
[development models](https://github.com/brainboxemb/meta.cad.solidcraft/blob/main/docs/repository-development-models.md).
Engineering text is English; user interaction follows the user's language.

- Document changes and design impact before implementation; obtain explicit approval before implementing the change.
- Public/high-level definitions first; private helpers later. No unnecessary wrappers or speculative managers. Use type hints and Google-style public docstrings.
- Keep frontend and IR free of engine/backend dependencies. Forge Engine owns execution, not frontend semantics.
- Each completed step is a standalone historical snapshot; do not silently rewrite it or import from previous steps.
- Maintain `design-log.md` in each step, separating accepted decisions, temporary limitations and deferred questions. Link unresolved items to issues and review triggers in the canonical main plan; carry them forward explicitly until resolved or superseded. Historical logs are retrospective documentation, not permission to change frozen implementation.
- Prove contracts at the cheapest reliable layer. Use executable user examples and retain useful evidence. Batch compatible expensive runtime tests.
- Follow [test architecture and review guidance](docs/test-architecture.md) for new tests. A backend integration test consumes neutral IR/native commands, not frontend constructors or the Forge engine. Describe the test contract in code before adding expensive native coverage.
- Work on issue branches and PRs into dev; promote dev to main after review. Canonical plan/handoff are on main; initial governance documents may be reviewed directly against main. Never invent merge automation before policy exists.
- Reuse shared CI/template ownership; do not modify production Forge or external repositories without a separate approved change.

## Autonomous development workflow

Maintainer-approved 2026-12-01. The change-driven model remains in force:
approve the public contract and design impact before implementing it. That
approval authorizes the entire implementation and qualification cycle; it is
not necessary to ask again for routine implementation choices.

- Work through an approved step end to end: implementation, tests, documentation,
  qualification, diagnosis and repair, review of evidence, and merge to dev.
  Merge only when the required current-head checks pass and acceptance criteria
  are met. Preserve the existing review requirement for promotion to main.
- Every change document must contain an ordered implementation plan with concrete work packages, dependencies, expected evidence and acceptance criteria. Update its checkpoints as work progresses. Configure build.yml when creating the branch to select the relevant development checks; ci.yml remains the final acceptance contract.
- Treat CI as asynchronous feedback within the current work batch. After submitting a build, continue the next independent approved work package (tests, implementation, review, documentation or diagnosis). Do not repeatedly poll or wait between commits. Only a genuinely dependent acceptance decision requires a completed result. Ordinary Markdown-only changes must not execute software qualification; a triggered workflow may legitimately do no build. Do not invent a separate build-control mechanism.
- Use substantial coherent work batches. Do not stop merely because a commit
  was created, a PR was opened, or CI is running. Correct ordinary bugs,
  formatting, typing, tests and documentation independently. Internal refactoring
  is permitted within the approved design and scope.
- Complete one active modeling step at a time: implement, qualify, merge to dev,
  and publish its accepted evidence before starting the next dependent step.
  Design preparation may continue, but do not stack unaccepted implementations.
  Consumer catalog, Extended and Pages work remain independent; do not wait
  on their PRs or jobs before continuing Forge development. Preserve frozen
  snapshots. Do not hold an accepted Forge step for a consumer migration.
- Run the cheapest reliable checks first (format, lint, types, unit and scripted
  integration); use focused active-step qualification during development.
  Batch native tests, retain command/identity and geometric evidence, and run
  the required final qualification. Keep source-only documentation assertions in
  test_docs_contract.py, separate from actual native evidence in test_docs.py.
  Do not weaken assertions or bypass gates
  to obtain green CI.
- Escalate only material public API decisions, compatibility breaks, architecture
  changes, scope changes, or blockers requiring maintainer input. Do not treat
  design preparation as approval for implementing an unapproved public contract.
- For an approved continuation request, aim for a substantial uninterrupted work
  batch of approximately 30 minutes when the execution environment permits it,
  or the longer duration explicitly requested by the maintainer. This is a
  work-batch target, not a reason to idle, a minimum duration, or a promise of
  runtime beyond the available session.
- Do not end a work batch merely to issue an intermediate status report. Avoid
  routine progress commentary after each commit, PR, test or CI result. Continue
  with the next useful approved task, diagnosis, repair, qualification or
  evidence review instead. Consolidate results into one meaningful report at
  the end of the batch.
- Interrupt only for a material decision requiring approval, a genuinely
  blocking condition, a requested scope change, or an execution limit. Report
  verified milestones, remaining risks and decisions accurately. Never imply
  unattended background progress or claim a duration that was not achieved.

No automatic merge service or change to branch protection is authorized by
this guidance. All merges remain explicit, evidence-based repository actions.
