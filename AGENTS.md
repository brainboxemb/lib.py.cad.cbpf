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
