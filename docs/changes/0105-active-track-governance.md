# Active-track documentation and no-op CI

Maintainer decision 2026-12-04: dev is the leading current development track,
or exp/another explicitly selected track. Main is a stable release pointer.
Move existing live guidance and roadmap to dev, retain prior unresolved
material, and update the main entry documents without merging main into dev.
Use branch-local build.yml, and work independently during CI.

Ordinary Markdown-only pushes do not trigger Step qualification. PR checks
remain visible; a cheap preflight compares event revisions and skips software
qualification and publication when only Markdown changed. A ready code-changing
PR still runs full acceptance, even after a docs-only last commit. Manual
dispatch and uncertain comparisons build conservatively. Executable YAML
contracts and all non-Markdown changes remain build-relevant. No changes to
the final acceptance contract, historical snapshots or branch protection.
