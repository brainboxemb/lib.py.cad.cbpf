# Change 0398 — Pages responsibility and dependency cleanup

Issue #910. Maintainer direction 2026-12-10: inventory the mixed Pages
module and organize it by responsibility. Baseline DEV `7b1ae1c4`.
This is an infrastructure cleanup, not a new modeling milestone.
Promotion #909 is already open; do not merge this independent change
into its release candidate without a separate scope decision.

## Observed design impact

The [module inventory](../../../modules/pages/README.md) records all
35 source files, actual workflow interfaces and read/write boundaries.
`SiteGenerator` imports the archive-index lookup from the checkout
preparation command. The archive module already owns the same current
and legacy index paths. This is an avoidable dependency from content
generation into orchestration.

## First implementation slice

1. Record the inventory and proposed dependency direction in the owning
   module, leaving the global architecture and site operating instructions
   authoritative in their existing locations.
2. Transfer the existing pure archive-index lookup to the archive
   module, reusing its path constants. Both Pages callers use that
   owner directly. Preserve the existing optional lookup and rejection
   of mixed registers. Keep `verify_legacy`'s mandatory-index validation
   and error behavior unchanged.
3. Move the existing focused mixed-index assertion to archive tests;
   retain every existing checkout/generation test. Exercise each
   supported index path, absent and mixed input in the owner test.
4. Qualify affected archive/Pages modules and the current exact-head
   candidate, including rendered compatibility and trusted publisher
   checks as applicable. Preserve S137 and all accepted snapshots.
5. Review the wider boundary proposal before moving workflow
   entrypoints, publication code or generic CI ownership. Keep the
   independent release promotion and concurrent #774/#908 changes
   outside this scope.

No new package, dependency, workflow, runtime, public CAD behavior,
data schema, page route or historical publication rule. No ref
publication in a read-only job; no candidate execution in a write job.
No change to the required qualification gates.

## Second bounded implementation slice

The trusted static publisher imports the complete document composer
solely for its list of input refs. The same source refs are independently
declared in checkout preparation. Place the existing shared lane names,
source/document ref inventories and pure input identity checks in
`lane_identity.py`. Composition, publication and checkout preparation
consume this shared vocabulary directly. Preserve ref order, optional
stable build identities, required TEST evidence, all rejection messages
and the existing per-lane freshness checks. The Git ref write functions
remain unchanged. Add explicit unit cases and retain every existing
publisher/checkout test. No new dependency or workflow path.

## Third bounded implementation slice

Create a cohesive `pages/inputs` package for the new pure lane identity
rules and read-only TEST claim/evidence source. Transfer `claim`,
`collect`, and their GitHub read helpers and claim validation out of
`PROutput`; retain the existing legacy command and publication methods
using the same reader implementation. Current trusted TEST wake/prepare/
publish call the read-side source directly. Render continues to use the
selected source and must not require the new trusted-only reader: MAIN
copies the trusted test_lane.py driver and can execute it with older
candidate modules. Load the real driver under an import guard in the
existing candidate rendering proof. Move the two focused claim tests
with their owner and add matching/stale artifact and waiting tests.
Keep all legacy publication, evidence validation and security tests,
workflow command paths, permissions and exact ref guards. No retirement
of old publication paths in this slice.

Draft 62ac9592 passed the independent Pages module (301 passed,
13 skipped) and archive module. The primary static gate rejected the
formatting of the new evidence-source test; apply the exact reported
Ruff formatting. Rename the new reader class to ClaimEvidenceSource
before acceptance to avoid pytest treating the imported class as a test
class (two collection warnings). No assertion or scope change.

## Fourth bounded implementation slice

Group the six existing content-generation files under `pages/content`
without changing their code except module import paths. All current
Pages source and test imports were inspected at c551951b; move the
six files, update their exact callers and the current architecture link.
Preserve the existing workflow adapters and CLI paths, all historical
sources, data and tests. Do not introduce wrappers for internal helpers.
The remaining selection logic in SiteGenerator is a later responsibility
split, not part of this move. Coordinate the rename with independent
specification-reading PR #774 before integration; keep promotion #909
unchanged.

## Fifth bounded implementation slice

Separate the pure history record rules from history projection. Both
history rendering and publication currently import the projection
module only to append a record; this loads the entire content generator.
Move `investigation_row` and `append_record` into `history/records.py`.
Preserve schema, ordering, idempotency, accepted-step and investigation
checks, and all existing assertions. Move the pure contiguous-step
test to its new owner and prove that importing the history publisher
no longer loads SiteGenerator. Add the package to the existing history
workflow path filter; do not change commands, jobs or permissions.

## Sixth bounded implementation slice

Separate the permanent lane source/evidence selection and the four source
identity operations from SiteGenerator into `inputs/qualification.py`.
The existing Git reader remains the source of exact revision data. Preserve
current qualification precedence, historical fallback, signature and tree
comparison, adoption validation, and all existing rejection behavior.
Content generation consumes a selected lane record. Retain the existing
source/evidence and rendered output assertions and add focused input tests.
No cache, new qualification policy, workflow or public CAD behavior.

## Seventh bounded implementation slice

Move individual step qualification/source selection into the same input
owner. Preserve the observed manifest, stale status, exact tested-source
resolution and prohibition on candidate source substitution. Move current
document artifact acceptance into `publication/documents.py` unchanged;
the independent workflow uses this owner directly, while the existing
legacy CLI retains its combined refresh and callable. Test the absence of
content/legacy imports in the independent publisher. No change to ref
leases, artifact validation, routes, workflow entrypoints or permissions.

The independent publisher proof uses a prepared Markdown artifact and
a real temporary Git origin without the producer packages. It checks
idempotency, exact lane ownership, unsafe artifacts and stale inputs.
Run it and the import-isolation assertion in the existing lightweight
publisher job (Common and Pages only). No new job or permission.

## Eighth bounded implementation slice

Separate the two search output audits from Hugo staging and execution.
Move their existing tests to the verification owner and retain exactly
the combined and independent route rules, error messages and audit calls.
The existing combined-renderer cache includes the renderer file digest;
this refactor invalidates that key naturally, without weakening reuse
validation or modifying already published history. Apply the reported
Ruff formatting corrections in the earlier selection tests.

## Ninth bounded implementation slice

Group the ordinary lane and preview adapters under `pages/workflow`.
Their original module commands are selected-source/trusted execution
interfaces: retain these as compatibility entrypoints. Move the existing
adapter code verbatim and use its new owner from tests. The copied
`test_lane.py` driver and the separately invoked notification and hosting
scripts stay in place; a candidate checkout may predate the new package.
Do not change workflow commands, permissions, scheduling or the producer
and publisher boundary. Prove the existing command paths dispatch to
the grouped adapters.

## Tenth bounded implementation slice

Transfer the published TEST metadata selection to QualificationInputs.
Read the same owner record, parse the same PR and run identities, compare
the same base revision, request only the exact tested merge and select
only manifest-bearing step IDs. The generator retains its reader text
and links. The separate project_test validation remains unchanged. Add
focused absent, waiting, published and stale cases, including unavailable
exact tested source. No candidate substitution, publication or CI change.

## Eleventh bounded implementation slice

Separate the trusted TEST slot operations from the single-file candidate
renderer. Move the existing preparation, publication, wake selection,
packing and freshness checks into `workflow/test_slot.py`. Preserve the
original command and copied driver path; the driver retains read-only
render and shared exact artifact/digest validation. Trusted operations
import the adapter lazily. The real candidate-render proof denies the
new trusted adapter and Git write module imports in addition to the claim
reader. Keep all Git-origin tests, artifact protocol, authority, job
commands and freshness checks. No change to the publication sequence.

## Twelfth bounded implementation slice — data-driven example previews

Maintainer direction 2026-12-10: example counts, identities and preview
variants must be discovered, not enumerated in Pages. The current generator
only attaches secondary previews to configured_body and requires two named
files. The configuration qualification already writes previews named
preview-<row>.png for several models. Discover all matching direct-child
preview artifacts for each declared example in the exact build inventory,
ordered by filename. Do not infer a verification relationship, inspect
other examples' artifacts or require a particular number of variants.
Keep the primary preview, drawing exports, links, schema and routes unchanged.
Add a focused test with arbitrary example and variant names, one variant,
multiple variants, absent variants and unrelated/nested artifacts. Qualify
Pages and preview rendering at the exact candidate revision. Investigate
legacy root-example artifact identity separately before removing its mapping;
accepted historical snapshots and old artifact layouts must remain readable.

## Thirteenth bounded implementation slice — candidate and family previews

The candidate renderer still copies two named screenshots from one model
into one family page, and both family presentation paths assume two
specific configuration rows. Derive candidate preview bundles from the
existing family primary-example selection and source-relative example
paths. Copy valid direct-child preview-*.png files only from exact passed
run evidence; no new publication permissions or evidence schema. Keep
existing family bundle routes and use the selected bundle location in the
catalog data. Render any nonempty list of captures and derive the visible
row label from each artifact filename. Do not claim that every example has
a capture or that a diagram exists when it does not. Retain the prior
exact/stale evidence test; add arbitrary example and family identities and
one/multiple variants. Coordinate the shared family renderer changes with
open PR #774 before integration.

The first draft qualification after c446f4d0 stopped before software
checks: checkout parents differed from event base/head in both the
software-change check and module selection (run 48641722091). Preserve
these freshness checks; obtain a new current-base/current-head run.

## Fourteenth bounded implementation slice — declared example artifact identity

The root example is explicitly linked to its historical artifact directory
in the existing API concept inventory (api/api-concepts.yml, projected to
qualified docs/api.json). Verified that build/dev step0001, step0005,
step0137 and current/step0137 contain this declaration. The current source
inventory has 56 distinct example identities and no conflicting artifact
mapping; only the root source differs from its evidence directory.

Use the exact qualification's existing API inventory for declared example
artifact directory identities; use source-directory convention otherwise.
Never infer an alias from a model name or unrelated evidence. Preserve the
root-first display rule by source location, not by an artifact case name.
For historical or unqualified inputs without a declaration, present root
source independently instead of guessing its association. Keep existing
artifact paths and published example routes; do not rewrite evidence,
change the producer schema or add an example registry. Cover arbitrary
aliases, missing declarations and ambiguous mapping in focused tests.

## Fifteenth bounded implementation slice — authored example categories

The existing catalog category rules use model source filename prefixes for
some parameter and anchor examples. Comparison against the S137 build
inventory shows that removing those patterns changes six classifications.
Allow an optional catalog_category ID on the existing file-backed example
declaration in api/modeling. Author the six exceptions there, not in the
renderer. Other examples continue to use operation-category rules. Merge
explicit category declarations across repeated references to the same
source file, rejecting conflicting or unknown IDs. Category metadata is
presentation only; it must not affect evidence, model execution or routes.
Old qualified inputs without this field use the operation rules; do not
retroactively modify their evidence or accepted snapshots. Check the six
assignments against the observed S137 grouping and exercise arbitrary
source names, repeated references, missing metadata and invalid categories
in the existing Hugo test. No public CAD API change or new registry.

## Integration checkpoint 2026-12-11

DEV advanced to 8dc0e4f3 with the independent Stable history completeness
repair (Change 0400). The previous Pages candidate passed all draft and
Pages workflows. The new DEV changes conflicted with the extracted history
record owner. Synchronization 63f9217f keeps the DEV repair, its tests and
its publication behavior intact; fill_records moves unchanged to the
existing pure history/records.py owner and the two callers import it there.
No direct change to DEV, MAIN or published history. Requalify the combined
candidate, including the stable backfill tests.

## Sixteenth bounded implementation slice — modeling evidence input

SiteGenerator still reads and validates modeling/specification JSON,
qualifies its source identity, resolves requirement rows, and attaches
example/test artifact links inside the content writer. Move this existing
read-only behavior to inputs/modeling.py. The new reader consumes the
existing QualificationInputs and GitSource; content generation receives
its normalized payload. Share the existing source layout and blob URL
helpers with GitSource. Keep the payload, link semantics, catalog scope,
qualification/adoption checks, stale handling and historical behavior
unchanged. No new data format, workflow command, dependency or publisher.
Move direct reader test calls to the new owner; retain their assertions.
Prove that the reader does not import content generation or publication,
then run the existing module, preview, history and browser checks.

The first extraction exposed a local variable shadowing the shared source
layout helper and an unused import. Both were corrected in a4cab584;
module and draft qualification, history, publisher, template and preview
checks passed at that revision. Preview audits retained 154 examples and
61 exact verification links on DEV. Chromium is not yet confirmed at this
checkpoint.

## Seventeenth bounded implementation slice — developer evidence input

Move the existing developer-data bundle identity check, accepted baseline
linking, and current Markdown guidance selection out of the landing-page
writer. Use one read-only function consuming the already selected
LaneInputs and GitSource. Preserve the separation of retained test evidence
from current guidance; missing bundles remain absent, mismatched identities
remain errors, and a documentation-only change does not require a CAD
build. The page writer stages the returned data and adds navigation only.
Test the reader directly for absent and inconsistent bundles and matching
or mismatched baseline indexes; retain the real source guidance test.

## Legacy combined publication entrypoints

The active MAIN and DEV Pages workflows at 8dc0e4f3 use lane_workflow and
test_lane; neither invokes the combined pr_output or doc_publish CLI.
Their current source callers are compatibility tests or the legacy
entrypoints themselves. The live recovery commands documented in site/README
use independent projection/rendering. Retain the old combined entrypoints
in this change: they are not required dependencies of the current render
or trusted publication stages, and removal before the coordinated MAIN
promotion would create an unnecessary compatibility risk. Review removal
as a bounded follow-up after the current independent pipeline is promoted.

## Eighteenth bounded implementation slice — historical example inputs

Move the historical model inventory, source-to-artifact association and
exact source/report reads out of the Markdown writer into the existing
example_artifacts input owner. Return ordered records containing case,
source path, source code, artifact paths and observed verification data.
Preserve the current preview-first/root-first ordering, historical layouts,
stub association, unqualified source output and evidence paths. Keep
presentation labels and Markdown in the content writer. Do not expand
the supported historical artifact naming convention in this refactor.
Retain history and model-result rendering tests and add direct inventory
coverage with an arbitrary declared alias and source-only results.

## Nineteenth implementation slice — historical test evidence

Synchronize the DEV same-step Stable history repair (eef5711c), retaining
its new current-evidence selection, real gap proof and regression test.
The synchronization preserves the independent history record owner and
workflow path coverage. No stable publication is performed by this PR.

Move JUnit and coverage parsing, report selection and aggregation to
inputs/test_reports.py. The writer consumes a report inventory, counts and
recorded coverage, preserving sorting, missing-data behavior, evidence
links and exact history totals. Retain all parser and rendered output
assertions and add a direct reader test with unrelated and missing files.
No qualification or publication changes.

## Twentieth implementation slice — controlled source documents

Keep controlled source location rules with the input reader, not the
landing-page or history Markdown writer. Read project guide and model
authoring source only at their selected revisions; never read the live
plan prose into the public projection. Resolve milestone headings from
the existing README/design-log precedence. Preserve mixed-layout errors,
legacy paths, link rewriting, navigation, titles and missing-source
behavior. The independent stable plan link remains a presentation rule.
Retain existing source and history tests; exercise direct source
selection and absence without requiring Hugo or CAD. No new document
registry or change to published routes.
