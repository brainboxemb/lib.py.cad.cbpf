# Change 0291 — Reuse one agent/developer bundle in relevant Pages previews

Refs #622, approved Pages simplification. Base S119 maintenance 17a71d77.
Independent of history and maintenance consolidations. No modeling step.

The standalone agent-docs workflow runs on every PR, while the existing
Pages developer preview already renders the same agent/developer bundle.
On existing relevant Pages PRs, retain the standalone agent-documentation
artifact from that one bundle and use its developer-data for the website.
Remove agent-docs.yml without widening Pages PR path triggers. Ordinary
CAD/guide changes no longer launch a standalone preview; full existing
source contracts and agent-bundle tests remain, and accepted agent
publication is unchanged in this slice. The artifact now deliberately
pins the same exact tested merge checkout as the Pages preview, not a
second independent PR-head checkout. No privileged publication from PRs.

Use the existing build_bundle path when an explicit agent output is
requested; reuse its written developer-data, not a second render. Other
existing specification preview callers retain behavior. Preserve clean
checkout and source-identity guards, output directory policy and artifact
name. Add a focused regression and prove real Pages template/agent
artifacts against the same source. Only then integrate and remove the old
automatic trigger; current DEV/MAIN/TEST publishing remains untouched.
