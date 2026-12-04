# Forge DEV handoff

Repository: brainboxemb/lib.py.cad.forge.DEV.

Copy the complete block into a new session.

~~~text
You are continuing brainboxemb/lib.py.cad.forge.DEV, the independent incremental Forge architecture experiment, not the production Forge library.

Inspect live GitHub issues, PRs and branches. Read AGENTS.md, docs/plan.md and this handoff on dev first, or on an explicitly selected working track such as exp. Main is only the stable release snapshot and entry pointer. Inspect the active change document for its ordered implementation plan and checkpoints. Read docs/requirements.md, docs/architecture.md and docs/design-impact.md for the accepted constraints. Use the active-track plan for unfinished work, not the handoff.

Keep exactly one active root source; advance step.txt for a new approved milestone. Never copy a step directory. Each accepted step is an immutable `archive/steps` commit tagged `snapshot/stepXXXX`; legacy source pins are recorded in docs/history/snapshots.json. Qualify only the current package in normal CI; historical maintenance is explicit. Keep each accepted snapshot independently runnable and understandable. Preserve the separation of frontend/IR from the top-level Forge Engine and active backend interaction. Prefer real executable examples and useful evidence. Generate public API/concept documentation from source and link it to observed execution; later MCP and skills consume Forge-owned knowledge.

Follow meta.cad.solidcraft coding, documentation and development principles. Create an issue and change proposal, obtain explicit approval before implementation, and work through a bounded issue branch and PR. Keep the current plan and governance on the active development track; promote to main only at reviewed stable boundaries. Configure build.yml once for the branch and keep working on independent approved packages during CI. Review each step before extending it. Reconcile plan and design after acceptance. Do not change production Forge or external owner repositories as part of this experiment.
~~~
