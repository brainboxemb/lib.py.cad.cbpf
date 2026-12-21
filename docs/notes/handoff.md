# CBPF handoff

Repository: brainboxemb/lib.py.cad.cbpf.

Copy the complete block into a new session.

~~~text
You are continuing brainboxemb/lib.py.cad.cbpf, the independent kernel-less Python CAD library, not the production Forge library (scpf).

Inspect live GitHub issues, PRs and branches. Read AGENTS.md, README.md, docs/README.md and docs/notes/plan.md on dev first, or on an explicitly selected working track such as exp. Main is only the stable release snapshot and entry pointer. Inspect the active change document for its ordered implementation plan and checkpoints. Use the documentation map to read the relevant functional specifications, architecture and risk constraints. Use the active-track plan for unfinished work, not the handoff.

Choose the continuing workstream explicitly: Modeling development (normal numbered steps) or Test infrastructure / traceability (#374, docs/notes/planning/test-infrastructure-program.md). Two separate chats work in parallel on dev through independent issue PRs. Resume only the assigned track, use the issue checklist for its next approved package, and coordinate overlapping files and modeling acceptance windows. A request to continue for about 30 minutes means a productive autonomous batch when the session allows, not an unattended task. The test track does not advance ci.yml active_step or publish/archive a replacement for an accepted snapshot. Ordinary integration publishes current evidence independently.

Keep exactly one active root source; advance ci.yml active_step only for a new approved functional milestone. Never copy a step directory. Each accepted step is an immutable `archive/steps` commit tagged `snapshot/stepXXXX`; legacy source pins are recorded in modules/archive/data/legacy-snapshots.json. Qualify only the current package in normal CI; historical maintenance is explicit. Keep each accepted snapshot independently runnable and understandable. Preserve the separation of frontend/IR from the top-level Forge Engine and active backend interaction. Prefer real executable examples and useful evidence. Generate public API/concept documentation from source and link it to observed execution; later MCP and skills consume Forge-owned knowledge.

Follow meta.cad.solidcraft coding, documentation and development principles. Create an issue and change proposal, obtain explicit approval before implementation, and work through a bounded issue branch and PR. Keep the current plan and governance on the active development track; promote to main only at reviewed stable boundaries. Read the PR integration lifecycle in docs/dhf/architecture/development.md. Leave inherited build.yml unchanged unless an explicit draft test selection is needed; use the existing ready acceptance and owner merge policy. Approval of a bounded DEV change includes the controlled merge via the authenticated owner account, permanent acceptance and exact archive; do not request a second approval for this routine action. MAIN promotion, EXP and conflict recovery require separate explicit authorization. Keep working on independent approved packages during CI. Review each step before extending it. Reconcile plan and design after acceptance. Do not change production Forge or external owner repositories as part of this experiment.
~~~
