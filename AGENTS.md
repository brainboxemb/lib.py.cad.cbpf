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
- Each new step's design log must compare public contracts against a pinned production Forge revision: preserved behavior, extensions, deferred compatibility gaps and breaking changes. Do not silently equate deferred features with compatibility or change production Forge.
- Prove contracts at the cheapest reliable layer. Use executable user examples and retain useful evidence. Batch compatible expensive runtime tests.
- Work on issue branches and PRs into dev; promote dev to main after review. Canonical plan/handoff are on main; initial governance documents may be reviewed directly against main. Never invent merge automation before policy exists.
- Reuse shared CI/template ownership; do not modify production Forge or external repositories without a separate approved change.

## Production parity and execution efficiency

Maintainer-approved 2026-12-03. For planned restoration of an existing
production Forge feature with the same public contract, reuse the pinned
production implementation, native command sequence, known limitations,
examples and tests as the baseline. This is standing approval for routine
parity implementation within the existing architecture; document the change
and comparison first, but do not require a separate design-only review or
native feasibility PR for already proven behavior. Escalate actual public
contract changes, new architecture, new behavior, or unresolved incompatibility.
Put optional extensions in separate roadmap items rather than blocking parity.

- Prefer a single implementation PR per step. Reuse existing native evidence;
  use isolated probes only for genuinely unknown or risky native behavior.
- Format/lint/type-check and run targeted tests before expensive CAD runs.
  When local execution is unavailable, use focused cheap CI layers first;
  fix cheap-gate failures before requesting another native run. Batch new
  native cases; retain full exact-head and permanent acceptance gates.
- While CI runs, implement the next approved independent or dependent step;
  prepare the subsequent steps from actual production code, not repeated
  speculative redesigns. Avoid repeated polling without other useful work.
- Measure progress by accepted user-facing capabilities and remaining consumer
  blockers, not number of commits, probes, or inherited regression tests.
- Report only verified execution and qualification. Do not promise unattended
  work. Preserve frozen snapshots, ordered merges, branch protection and all
  required final quality gates.

## Autonomous development workflow

Maintainer-approved 2026-12-01. The change-driven model remains in force:
approve the public contract and design impact before implementing it. For
production parity, the maintainer's 2026-12-03 standing approval below applies.
That approval authorizes the entire implementation and qualification cycle; it is
not necessary to ask again for routine implementation choices.

- Work through an approved step end to end: implementation, tests, documentation,
  qualification, diagnosis and repair, review of evidence, and merge to dev.
  Merge only when the required current-head checks pass and acceptance criteria
  are met. Preserve the existing review requirement for promotion to main.
- Use substantial coherent work batches. Do not stop merely because a commit
  was created, a PR was opened, or CI is running. Correct ordinary bugs,
  formatting, typing, tests and documentation independently. Internal refactoring
  is permitted within the approved design and scope.
- Maintain a rolling pipeline: qualify the current step, implement the next
  approved step where dependencies permit, and prepare designs and technical
  investigations for the next two or three steps. Rebase dependent candidates
  on the accepted predecessor before final qualification. Do not merge out of
  order or modify frozen snapshots.
- Run the cheapest reliable checks first (format, lint, types, unit and scripted
  integration); use focused active-step qualification during development.
  Batch native tests, retain command/identity and geometric evidence, and run
  the required final qualification. Do not weaken assertions or bypass gates
  to obtain green CI.
- Escalate only material public API decisions, compatibility breaks, architecture
  changes, scope changes, or blockers requiring maintainer input. Do not treat
  design preparation as approval for implementing an unapproved public contract.
- Report meaningful milestones, verified results, remaining risks and decisions
  rather than every micro-step. Use the available execution session to complete
  as much useful work as possible. Never imply unattended background progress
  when the environment does not support it.

No automatic merge service or change to branch protection is authorized by
this guidance. All merges remain explicit, evidence-based repository actions.

For generating CAD model files (rather than developing Forge itself), read [model authoring](docs/model-authoring.md) and the qualified snapshot API reference first. Do not assume a proposed or newer contract is available in an older consumer pin.
