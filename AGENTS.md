# Agent entry point — stable main

Main is the stable release track, not the current development state.

For development, read [dev:AGENTS.md](https://github.com/brainboxemb/lib.py.cad.forge.DEV/blob/dev/AGENTS.md) first, followed by dev's README, docs/plan.md, docs/handoff.md, requirements.md, architecture.md and design-impact.md. If the maintainer explicitly selects another working track (for example exp), read those documents there instead. Inspect live issues, PRs and the active branch's change document.

Maintain current governance, planning, handoff and working state on the active development track. They reach main through reviewed stable promotion. Do not maintain a second live plan on main or synchronize main back into dev merely to copy documentation.

For stable-release model authoring, consult the exact qualified snapshot's API and evidence. Do not assume dev capabilities exist on main.

Ordinary Markdown-only updates, including AGENTS.md, require no software build. Preserve qualification of code changes and branch protection.

## Mandatory merge policy

All PR merges must use the owner-authorized `/merge` command on the PR, handled
by [Merge policy](.github/workflows/merge-policy.yml). Do not use the GitHub merge
button, direct merge APIs, or direct ref updates as an alternative. The repository-owned policy chooses squash for temporary branches and merge commits
only for direct promotion/synchronization between configured permanent tracks.
It requires the successful primary `ci.yml / qualify-read-only` job for the exact
PR head and base, and rechecks freshness. Pages and Extended are independent.
See [the policy contract](.github/merge-policy/README.md).

The workflow dispatches ordinary software qualification on the actual merged
main/dev revision, not on Markdown-only merges. For a reviewed
`/merge-resolved` permanent-track conflict recovery, the maintainer must explicitly
request qualification of any changed software revision. Preserve archives,
build branches and history-repair backups. Repository-level protection is
separate from this workflow; do not bypass the policy even where GitHub still
offers other merge options.
