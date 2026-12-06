# CBPF evidence site

Hugo extended 0.169.0, Go 1.25 and Hextra 0.13.0 match the CAD library
template. The generator reads exact Git refs and stages normalized evidence data plus
legacy Markdown. Hugo owns new website page composition; it does not
execute Forge models or tests.

For an exact current document-only render, use a shallow checkout of the
current trusted main revision:

```sh
python -m pip install ./modules/common ./modules/verification ./modules/documentation ./modules/archive ./modules/pages
python -m forge_dev_tools.pages.doc_compose --root . --out build/site --repository brainboxemb/lib.py.cad.cbpf
python -m forge_dev_tools.pages.site_build --site site --build build/site
```

The stable landing is /; development is /dev/. The separate history projects
render at /history/ and /dev/history/. Raw evidence links target
the exact build commit, and source examples target the qualified commit.
If a build branch is absent, the page says so.

Pages uses the same render action for read-only PR previews and trusted main publication. No separate renderer commit is pinned. The Pages workflow is independent of CI. It publishes the generated site to
`gh-pages`, including `.nojekyll`, even before hosting is enabled. Configure
Settings → Pages → Build and deployment → Source = Deploy from a branch,
branch = gh-pages, folder = /(root). After pages.yml is on main, use
Actions → Pages → Run workflow (main) to rebuild the branch. CI sends a
dispatch after durable publication but does not wait for Pages. A separate
REST build request refreshes hosting when enabled, because GITHUB_TOKEN
branch pushes do not automatically trigger Pages. The branch remains
available if that hosting request is rejected.

## Shared PR preview

There is one shared /pr/ lane backed by doc/test and build/test.
The old build/pr ref is retired from active publication. Apply the pr-output label
to one open same-repository PR targeting main or dev. Remove it or close
the PR to release the slot. Two claims cause a conflict rather than
choosing a winner. The trusted Shared PR output workflow publishes the
current claimant's latest completed matching qualification (including
failure), or a status-only snapshot if no current evidence exists. Other
PRs retain their normal Actions artifacts. A read-only PR claim change
workflow signals label and lifecycle changes; the same trusted publisher
reconciles live state on completion without consuming signal data or
running CAD. Manual recovery uses Shared PR output → Run workflow (main).
The publisher runs only main
code and does not execute candidate artifacts. Pages independently renders
candidate evidence, including session logs and native preview, with source
and run provenance. Never use PR evidence as a permanent qualification.

## Reader navigation

The lane landing pages distinguish practical walkthroughs, quick lookup,
formal behavior and verification. A Modeling Guide is generated only when
the selected revision has authored family guide metadata and a linked example.
Its cards lead to the same generated family pages; there is no second set of
model scripts or copied contracts. No guide is inferred from old snapshots.

## Independent Hugo roots (Change 0194)

`site/current/hugo.toml` owns the current site and its search;
`site/history/hugo.toml` owns the independent, non-searchable archive.
`site/shared/` owns the pinned Hextra module, styles, shortcodes and common
configuration. The build tool stages the two projects from these sources
without copying generated files back to source. It builds stable and dev
history using the same history project with their own base URLs and content.
Current Markdown contains no historical step pages. Legacy HTML routes
under /steps/ and /dev/steps/ redirect to the corresponding history routes,
preserving query strings and fragments when JavaScript is enabled. Both
history outputs and current content are validated before the existing
atomic publisher is allowed to replace gh-pages. History lanes can be reused independently from the resolved published
`origin/gh-pages` commit when the exact generated content, project, runtime,
base URL and renderer match the lane manifest. No shared Actions cache or
PR output is used as publication input.

History navigation is step-local. The step roots are excluded from
Hextra's global sidebar tree, not from the site; the overview table
and compact step navigation are the entry points. Historical RSS is
disabled because it repeated archived documentation and test tables.
The legacy compatibility routes cover HTML documents and anchors, not
retired RSS feed URLs.

Pass `--repo .` to enable published-output reuse. Missing or incompatible
manifests, incomplete HTML or output digest mismatches trigger a fresh lane
render. Current is always rebuilt, redirects regenerated, and the publication
freshness guard remains authoritative. A new accepted evidence revision can
invalidate the entire history lane; no per-step cache is assumed.

## Publication inputs (Changes 0226, 0228–0231)

Trusted main refreshes doc/main and doc/dev from the exact source and build
identities only when their manifests are stale or missing. The existing
shared PR publisher refreshes build/test and doc/test in one Git transaction.
Pages then fetches just the three doc branches and the previous gh-pages
snapshot for history reuse. The source/build branch identities are checked
without downloading their trees into the renderer. The same Hugo action
renders current and history roots. A stale input aborts publication rather
than overwriting the current website with mixed revisions.

The agent reading surface lives at `doc/dev:agent/index.json`; source_sha
must still match the active checkout. Raw qualification and source links
stay pinned to their original immutable commits. The copied agent baseline
records are unchanged: resolve their relative raw paths against the original
`agent.build_sha` in the same doc/dev projection manifest, not the doc branch.
The composed developer page exposes both the projection and raw evidence root.

Read-only PR previews retain the source/evidence preparation command
`python -m forge_dev_tools.pages.prepare_checkout --repo .` followed by
`python -m forge_dev_tools.pages --root . --out build/site/content --history-out build/site/history-content --data-out build/site/data`.
The active production workflow always renders doc/*. Historical snapshots
retain their original bootstrap.

## Native current presentation (Change 0201)

`site/current/content/_content.gotmpl` creates pages from normalized
revision-bound modeling data. Chapter order/prose is authored in
`site/current/data/forge/specification_chapters.yml`; current layouts and reusable
partials render the data inside the Hextra shell. Python stages JSON, checks
provenance and validates publication, not chapter tables or HTML. The native index and five chapters are the current reading routes; existing
family and category pages are retained as direct compatibility references,
excluded from current search and sidebar. The actual chapter audit checks
search and links. History remains on
the existing presentation during this migration.

The Pages workflow has an independent current-only template job. To reproduce
it locally in a clean checkout, install the Pages packages above and use the
same source-only candidate command and fixture content shown in the
[workflow](../.github/workflows/pages.yml). Run `site_build --current-only`
to render only the current Hugo root, followed by `chapter_audit` and
`link_audit`. This path needs no historical Git fetch and no CAD runtime.
It is a presentation check, not qualification evidence.
