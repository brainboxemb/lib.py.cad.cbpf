# CBPF evidence site

Hugo extended 0.169.0, Go 1.25 and Hextra 0.13.0 match the CAD library
template. No model execution or CAD qualification is performed by Pages.

## Google Search indexing

The stable site remains eligible for Google Search. The shared Hextra head hook emits `noindex, follow` for Googlebot on DEV and TEST routes, including development history. Legacy TEST and history redirects also emit noindex. Local site search and canonical links are unchanged. The central domain sitemap links to the stable current sitemap only.

## Independent publication (Change 0242)

| Lane | Evidence | Documents | Published route |
| --- | --- | --- | --- |
| Stable | build/main | doc/main | / |
| Development | build/dev | doc/dev | /dev/ |
| Shared test | build/test | doc/test | /test/ |

The existing Pages workflow on trusted main selects one lane. Main and dev
generate a document projection and render HTML using their own exact source
revision in read-only jobs. Trusted publication jobs accept only data and
static files, never run the selected source's code, and advance only that
lane's document/output tree. TEST stages exact claim evidence in a trusted
read-only job, generates the projection and HTML in the exact tested source
checkout, and
accepts only data and static files in a fresh trusted publication job.
Candidate code never runs in a write job.

The static publisher owns the route boundary, not the document structure.
It checks only the lane's source/evidence/document identities, preserves
other lane trees and uses exact Git target leases. Disjoint concurrent
updates may retry; a changed same-lane output must not be overwritten.
A dev reader or template change does not require promotion to main.
During migration only, stable retains missing old fingerprinted shared
assets until the old dev and PR trees have moved to independent output.

Manual recovery: Actions → Pages → Run workflow (main), select the desired
lane. The qualification workflow requests its own lane after durable
evidence delivery. The trusted Pages claim notification requests only the
TEST pipeline. For explicit recovery, dispatch Pages on MAIN with
`lane=claim`.
If hosting refresh is unavailable, the gh-pages branch still retains the
published output. GitHub Pages should use branch gh-pages, folder /(root).

For a read-only local projection on the selected source checkout (dev shown):

```sh
python -m pip install ./modules/{common,verification,documentation,archive,pages}
python -m forge_dev_tools.pages.prepare_checkout --repo . --lane dev
python -m forge_dev_tools.pages.doc_projection --root . --out build/projection --repository brainboxemb/lib.py.cad.cbpf --lane dev --independent
python -m forge_dev_tools.pages.site_build --site site --projection build/projection --build build/lane --lane dev
```

This does not advance output refs. The production renderer consumes the
committed doc projection and resolves copied agent reader links against
that exact document commit, retaining raw evidence at the original build
commit. For stable use main on the main checkout.

## Shared test preview

There is one /test/ lane backed by doc/test and build/test. /pr/ is only a
legacy HTML redirect namespace. The old build/pr ref is not an active input.
Apply the pr-output label to one open same-repository PR targeting main or
dev. Remove it or close the PR to release the slot. Two claims cause a
conflict, rather than choosing a winner. Shared PR output selects the
current claimant's latest completed matching qualification (including
failure), or a status-only snapshot if no current evidence is available.
The candidate's own generator and Hugo project produce TEST. The trusted
publisher accepts the prepared evidence and matching documents atomically,
then publishes only TEST static output. For unavailable evidence the status
page uses trusted source, without substituting its API documentation.
Other PRs retain ordinary Actions artifacts. Claim lifecycle notifications
and successful permanent main/dev qualification trigger reconciliation
using live metadata. Test freshness includes its own claimed base where
applicable. For manual recovery, run Pages on MAIN with lane `test` (or
`claim` to request the same pipeline). PR evidence is not permanent qualification.

## Reader navigation

The lane landing pages distinguish practical walkthroughs, quick lookup,
formal behavior and verification. A Modeling Guide is generated only when
the selected revision has authored family guide metadata and a linked example.
Its cards lead to the same generated family pages; there is no second set of
model scripts or copied contracts. No guide is inferred from old snapshots.

## Examples and optional Workspace

Current modeling data already contains API example declarations, source,
native previews and qualified artifact identities. The native Hugo
`forge/example-catalog.html` partial groups file-backed declarations by
canonical source path; inline snippets remain in the API Reference.
`example_categories.yml` defines presentation-only modeling topic rules.
Multiple operation declarations for the same file produce one canonical
Examples page. The detail view reads declared parameter expressions and configuration
rows from the expected model IR without evaluating them or claiming live
backend values. Current publication enriches those records with existing
geometry reports and session/IR/execution links from the pinned build;
the historical renderer keeps its previous behavior.

A test case is associated with an example only when an explicitly
recorded artifact link matches an artifact published for that example
at the same source revision. All its declared VER IDs are displayed,
together with linked specifications and observed case status; unrelated
test cases and missing links are not promoted to evidence. The
Verification Matrix links back to the same canonical example. The root
requirements table remains authoritative; parent IDs link to its pinned
source where available.

The separate Workspace renders the same records in two independently
scrollable panes. Its scoped JavaScript adds a persistent keyboard/pointer
split and model picker. A related-record picker selects an API, VER, SPEC,
BKS or REQ detail within the right pane using a stable URL fragment. The
left pane can independently show the original model or one of those records
using a separate URL query parameter. Returning to the model restores its
scroll position. Linked requirements come from the pinned controlled source. Regular pages, static links and
small-screen stacking remain usable without JavaScript. Workspace pages are excluded from
search; they do not replace the ordinary documentation or alter History.
No model execution is added to Pages. The rendered reader audit checks
canonical example identities, exact VER joins, direct API links, and
both reading routes. The Pages preview runs an independent Chromium job against its own rendered
artifact (no CAD). A failed browser job can be retried without another Hugo
render. It checks the real development lane, retaining
screenshots as a separate review artifact. Reproduce after rendering:
`python -m pip install playwright==1.56.0`,
`python -m playwright install chromium`, then
`python site/tests/workspace_preview_fixture.py build/site/public build/workspace-preview-fixture brainboxemb/lib.py.cad.cbpf`,
then `python site/tests/workspace_browser.py build/site/public build/workspace-browser build/workspace-preview-fixture`.
The fixture contains only the selected real native PNG extracted from the
exact already-fetched build commit. Chromium receives those bytes locally;
no external network is needed for the screenshot review.

## Current and history sites

Each lane has its own current Hugo base URL, navigation, assets and search.
Stable and development independently render non-searchable history at
/history/ and /dev/history/. Legacy /steps/ and /dev/steps/ HTML routes
redirect to the corresponding history routes, preserving query and fragment.
History navigation is step-local; historical RSS is disabled. Test evidence
is excluded from search. Raw evidence links target exact build commits,
and source examples target the qualified commit. No live plan or other
mutable source from dev is fetched by the stable producer.

The current candidate preview and historical combined renderer remain
read-only during migration. The existing published-history reuse mechanism
in that combined renderer is not yet used by the independent lane render;
measure lane publication before deciding whether to reuse that optimization.
Production does not run the combined renderer after cutover.

The agent reading surface lives at doc/dev:agent/index.json; match its
source_sha to the active checkout. Copied agent baseline raw paths resolve
against agent.build_sha in the same projection manifest, not doc/dev.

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
