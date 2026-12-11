# Change 0403 — Pages capacity recovery

Issue #936; maintainer continuation approved 2026-12-11. Baseline DEV
`ce6a2b6ea9dc87e1b901057a7c6910fc013dd49e`. Independent infrastructure work;
no modeling milestone, runtime change or qualification policy change.

## Problem and measured baseline

The failing Pages revision `53902f9ac29aa15ee273dde5bcf99bc1c06b5b98`
contains 2,092,624,396 uncompressed bytes and 17,120 files.
GitHub documents a 1 GB site limit and a ten-minute deployment timeout.
The compressed upload succeeded; hosting synchronization timed out.
Server-side causation is not exposed.

History contains 1,823,421,368 bytes. API roots alone account for
306,715,005 bytes; API category/type pages account for 530,106,833 bytes.
The milestone landing pages account for 434,915,798 bytes.
Of 137 common milestone records, 22 have equal explicit snapshot,
source and evidence identities; 115 are legacy tree-bound records.
The matching DEV step trees contain 310,795,343 bytes, before redirects.
Matching routes or qualification totals are not identity proof.

## Ordered work and acceptance

1. Measure the complete published Git tree at the existing trusted hosting
   refresh command, using GitHub tree metadata, not compressed artifact
   size or a single lane. Report path-based totals and the measured tree
   identity. Count identical blobs once per published path. Report a warning
   above 900,000,000 bytes; do not request the optional hosting refresh
   above 1,000,000,000 bytes or with incomplete inventory. Preserve the
   optional refresh failure behavior and distinguish request acceptance
   from actual deployment success. This cannot prevent GitHub-managed
   automatic deployments or establish a hosting result.
2. Compact only the API landing page of newly projected accepted History
   steps. Keep the existing category/type pages, provenance, API root
   operation and category fragments, and cheatsheet routes. The root
   index links to existing detailed pages rather than duplicating examples,
   parameter tables and support evidence. Do not apply current reader
   recategorization to old records. Compare full and compact output
   inventories; exercise real Hugo fragment links. Preserve current and
   TEST presentation. Use the existing history producer and tests.
3. Investigate compact milestone overviews and cross-lane reuse with exact
   identity proof; keep the original historical source and evidence
   available. Resolve legacy records individually before any consolidation.
   No existing historical tree replacement in the initial slices.
4. Compose a complete candidate, including the other lane and TEST. Require
   at most 900,000,000 bytes, retained milestone inventory and exact
   source/evidence access, preserved routes/fragments and browser checks.
   Review the migration design before activation; do not rewrite accepted
   snapshots or generated refs directly. Verify the actual hosting deployment
   for the candidate commit. The current published site stays intact until
   the candidate passes the relevant checks.

Dependencies: existing Pages and documentation modules, trusted MAIN
publication entrypoints and GitHub tree metadata. No new workflow,
permission, external dependency or CAD execution. Preserve existing
qualification and merge gates. Promotion and historical migration are
separate from initial implementation.

## Compact milestone overview — bounded implementation

Measured the published S137 Stable overview at 3,314,724 bytes.
Within its HTML main element, approximately 1.15 MB is the raw evidence
listing, 1.22 MB model results and 0.59 MB individual JUnit results
(character counts, not exact UTF-8 bytes). DEV S113, S80 and S40 show
the same dominant sections. These listings repeat files already retained
at the exact source and evidence commits.

For new accepted projections, retain every model heading, preview,
measured result, direct model/evidence/log link, qualification gate,
JUnit suite totals and suite heading. Replace duplicated inline model
source with its exact source-file link when available; retain source
text when no such link exists. Link each suite heading to the original
JUnit report rather than reproducing every passing case; keep
non-passing cases and their observed details on the overview. Link the
raw-evidence heading to the exact step directory at the retained evidence
revision and show the inventory count. No data is removed from the
source/evidence owners. Preserve all existing overview headings, API
routes and the current/TEST presentation. Test matching qualification
rows, exact links, skipped/failing details, retained previews, and
reduced rendered output. No existing History publication is replaced.

Independent History qualification at initial draft `c2b0b24b` passed
73 tests, real Hugo, both lane append checks and accepted S113 projection
(run 48780171440). The separate primary gate rejected Ruff formatting in
three test files; the reported formatting has been applied without
changing assertions. Current final-head qualification remains open.

## Legacy identity and real render proof

The published index contains 31 Stable explicit records with a matching
DEV legacy row (S83–S115, excluding parked S91 and distinct S107).
The five sampled pairs S90/S100/S110/S113/S115 have the same qualified
source revision and exactly equal per-step evidence Git tree IDs,
despite different enclosing evidence commits. Record comparison must
therefore use the immutable selected evidence subtree, not just the
aggregate build commit. The original source/evidence references must
remain traceable. By contrast, 80 early Stable rows explicitly say
unavailable while DEV says passed, and S107 has different test totals.
These cannot be consolidated or relabeled.

The 22 explicit matches account for 197,753,890 DEV bytes outside API
roots and milestone overviews. The 31 additional candidates account for
223,447,698 DEV bytes outside those same pages. These are non-overlapping
upper bounds for possible duplicate-detail reduction, not a measured
candidate size. All 31 still require individual proof.

Extend the existing read-only real archive rendering qualification to
compare the full and compact projections from identical accepted inputs.
Compare record equality, all output HTML paths, root/overview fragment
inventory, exact retained source/evidence links and measured byte sizes.
Require an actual reduction on the selected real archive, without
changing the existing independent publication workflow or pushing refs.
This is the migration pilot; it is not permission to replace existing
historical HTML or to alter legacy tree-bound records.

At `c60d4cf1`, the independent Pages module passed 355 tests (17
skipped) and History passed 73 tests including real accepted S113.
Primary qualification rejected formatting, corrected in `73efaa82`;
the subsequent run rejected a changed DEV base, not a code assertion.
DEV advanced to `3f6aeae2` via S138's independent documentation closeout
only. No S138 files have been modified by this issue.

## Measured real S113 reduction

Independent History run [48781657408](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48781657408)
passed at `6b84c583`, including 73 tests and the read-only real archive
comparison. Identical accepted source/evidence, qualification record
and 59 HTML paths; root/overview heading fragments and direct API
detail links verified.

| Scope | Full HTML bytes | Compact HTML bytes |
| --- | ---: | ---: |
| Milestone overview | 2,958,931 | 947,147 |
| API root | 2,263,636 | 221,751 |
| Complete step | 14,313,198 | 10,259,529 |

This is 28.32% less HTML for the complete real step. No existing History
tree was replaced.

All 31 additional pairs identified above have now been individually
checked against the published failure revision. The DEV overview's
qualified source matches the explicit Stable record, its manifest link
pins aggregate evidence commit
`8fbf5042d66ec66ea0469d86c6c2a5f2aa77f240`, and the selected per-step
Git evidence subtree matches the Stable evidence commit byte-for-byte.
S107 is excluded. Thus 53 pairs have source/evidence identity support
(22 explicitly matching record triples and 31 matching selected
subtrees). Historical route/anchor equivalence and legacy tree-bound
record migration are still required before sharing rendered pages.

## Additional bounded rendering reduction

The previous two reductions and even all matching duplicate-detail
bytes do not guarantee the 900 MB target: the combined raw size of the
API roots, milestone overviews and duplicate-detail candidates is only
about 1.16 GB. Actual pages retain headings, navigation and summary
content. Measure further lossless presentation savings within the
existing History Hugo root.

Historical fenced code currently repeats Hextra/Chroma token spans
and copy-button markup. Keep the existing code block and copy behavior;
render ordinary unattributed fences as escaped plain code, with their
language class retained. Preserve Hextra's original component for
attributed or option-bearing blocks, where filename, link or line
formatting may be meaningful. Current and TEST use the unchanged shared
theme. Test original code text and escaping in actual Hugo output and
measure the complete real archive comparison again. This is a
presentation-only change (syntax coloring is reduced in ordinary
History code blocks), not a change to the source files or code examples.

## Legacy projection pilot

Early DEV steps cannot use the post-restructuring archive commit
message authority. S40, for example, displays qualified source
`8d66d9e1336317ccb9719e2621427444a665362f` (legacy step directories)
and retained evidence `8fbf5042d66ec66ea0469d86c6c2a5f2aa77f240`.
The actual manifest at that evidence commit binds exactly S40 and
that source, with all five primary gates passed. Stable S40 is
source-only and must stay source-only.

Run an explicit read-only legacy projection comparison for S40 in the
existing History qualification. Read the published legacy tree-bound
record, derive the source and evidence only from its published
qualification and manifest link, validate the retained manifest, and
render the same step using the existing generator and history root.
Require the same displayed qualification row and compare the old
route inventory and fragments to the candidate. A discrepancy is a
migration blocker, not permission to drop old routes or change the
record. No publication or new legacy record is produced by this proof.


## Compact historical desktop table of contents — next pilot

Read-only inspection of published commit `c9ec232c3eee0614511ff69d94254007057861a7`
shows that the Hextra sidebar alone occupies 12,576 bytes on S113 Stable
Modeling Guide, 82,876 on S137 Stable Components, 36,298 on S40 DEV API
and 77,202 on S113 DEV Components. The separate desktop table of contents
also repeats long utility-class strings for each heading.

Start with a bounded History-only override of the desktop table of contents.
Keep the theme heading source, heading order, fragment links, active-link
JavaScript selector, scroll container, and scroll-to-top control. Use short
link styling and nested lists rather than repeated per-heading utility-class
strings. Do not change the mobile sidebar, current/TEST templates, source,
evidence or publication. History has no edit-link or tag configuration.
Compare a real Hugo fixture against the pinned unmodified Hextra partial,
including all TOC link targets and their IDs, and measure the rendered TOC.
This is a presentation pilot, not migration authorization; confirm actual
desktop/mobile browser behavior before acceptance. The full-site capacity
target and historical compatibility requirements remain unchanged.


The History run [48785291854](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48785291854)
passed at `aa9b3047`: 81 tests, the real accepted S113 projection
and legacy S40 comparison. S113 compact HTML is now 7,946,972 bytes
(190,095 fewer than the preceding compact render); S40 is 2,729,375
bytes (94,185 fewer). All 59 S113 routes and exact qualification record,
and all 26 original S40 routes and IDs, remain covered. This is not a
full-site measurement or a hosting deployment.

## Read-only cross-lane detail comparison pilot

The published S137 explicit records are identical across lanes. The
S137 Components and Box specification pages have byte-identical main
content after excluding the step-navigation element, and every DEV
HTML ID exists on Stable. The same holds for the S120 Axis detail.
The S113 legacy DEV Components page has different pinned evidence URLs
even though the selected evidence subtree is identical. A raw equality
rule must not silently rewrite those historical URLs.

Extend the existing independent History qualification with a read-only
S137 comparison. Require equal explicit accepted records before reading
detail pages, list corresponding HTML routes from the exact published
tree, and fetch only the selected HTML blobs in one batch using the
existing evidence transport. Exclude milestone and API root pages from
duplicate-detail accounting. Classify each DEV detail as compatible
only when the Stable route exists, the main HTML excluding the known
step navigation is byte-identical, every DEV HTML ID is retained, and
its step navigation destinations remain available in the Stable page
after lane-prefix mapping. Record incompatible routes and gross DEV
bytes for compatible routes separately. This intentionally conservative
comparison does not authorize redirects, lane-context changes, legacy
record migration or publication. Query/fragment behavior and complete
browser compatibility remain separate acceptance checks.

The independent History run [48787289343](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48787289343)
passed 82 tests at `b4caad69`. All 62 S137 DEV detail routes passed the
conservative comparison (10,357,781 gross DEV bytes). The Pages workflow
also passed. The primary focused gate rejected two formatting differences;
apply its exact diff without changing the assertions. No savings have been
realized on the published tree.

## Full cross-lane inventory proof

Extend the read-only detail comparison to the full inventory of candidate
pairs, without changing any published pages. Select explicit identical
records and legacy DEV records whose displayed qualification row matches
an explicit Stable record. For the latter, recover the original pinned
source and manifest identities from the published DEV overview and prove
the exact selected evidence subtree against the Stable evidence commit.
Fetch the required metadata and HTML in bounded batches. Do not equate
qualification totals or normalize distinct pinned evidence URLs. Keep
investigation closures distinct from qualified software, including
closures with no detail pages. Preserve the existing conservative
content, fragment and navigation comparison. Report the exact published
revision, eligible and rejected steps, route counts, byte totals and
per-route reasons as a read-only JSON artifact. Initially run this full
proof in the independent History qualification for this change; restore
the ordinary single-step regression after obtaining the measurement.
No publication, redirect generation or new write permissions.

The full read-only comparison [48790736895](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48790736895)
passed at `02e6eca0`, including 83 History tests. The pinned published
revision is `c9ec232c3eee0614511ff69d94254007057861a7`. All 53 candidate
step identities passed, including the 31 legacy selected-subtree checks.
The report artifact is 16525761368 (history-shared-comparison).

| Identity | Steps | Compatible detail routes | Total detail routes | Gross DEV bytes |
| --- | ---: | ---: | ---: | ---: |
| Explicit | 22 | 1,194 | 1,211 | 195,544,088 |
| Legacy | 31 | 585 | 1,469 | 68,891,657 |
| Total | 53 | 1,779 | 2,680 | 264,435,745 |

The remaining 901 detail routes differ in main content. The two
investigation closures contribute no detail routes. The other 85 DEV
records have no equivalent Stable record. Gross bytes are the size
before compact rendering or compatibility redirects, not savings.
The primary qualification reported two Ruff formatting changes in the
inventory implementation; apply the exact reported format. Restore the
S137 check for normal independent History feedback and retain the full
comparison under an explicit read-only validate request.

The same published tree contains 2,110,242,005 bytes, including
265,344,731 outside History and its legacy redirects. Even eliminating
all 264,435,745 compatible DEV detail bytes and the complete 747,707,542
bytes of milestone and API landing pages (an impossible zero-size
assumption) would leave 1,098,098,718 bytes. Detail presentation must
therefore become smaller as well. This also establishes why duplicate
sharing alone cannot solve the capacity failure.

## Reduce repeated sidebar and copy-control markup

Measured five detail pages at the same published revision. In the
S137 Stable Components page, 141 code-copy controls occupy 114,915
bytes; on the S40 DEV API root, 326 controls occupy 265,690 bytes.
The S137 Stable Components sidebar contains 82,876 bytes, including
35,865 bytes reducible by replacing repeated link utility-class
sequences with short semantic classes. These are source HTML
measurements, not a rendered candidate.

Use the pinned Hextra sidebar traversal and controls unchanged, but
replace the repeated link and mobile heading-link styling with
History-only CSS. Keep all links, text, hierarchy, active-item and
collapsible selectors, and accessibility attributes. Retain the
existing theme copy-button component for attributed fences; for plain
History fences keep the button, label, icon selectors and DOM
relationship required by Hextra's existing clipboard handler, using
short classes and History-only shared CSS. Use a fingerprinted local
stylesheet so existing immutable History assets do not conflict.
Current and TEST do not import this stylesheet. Compare real Hugo
renders against the original sidebar and copy component for navigation
links, toggle controls, IDs, code text and measured byte reductions.
Browser behavior is still an explicit acceptance obligation; do not
publish this pilot or claim actual site savings.

The History run [48791819761](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48791819761)
passed 84 tests at `566b5da6`. The real S113 compact render is now
6,897,256 bytes (59 routes, unchanged qualification record), and legacy
DEV S40 is 2,246,992 bytes (26 original routes and IDs retained).
Compared with the first full renderer/published legacy baseline these
are reductions of 51.81% and 58.27%. The normal single-step S137
comparison remains 62/62. The full inventory is now explicitly selected
with History mode validate and step shared-all. The primary gate reported
one quotation-style formatting change; correct it without changing
behavior.

## Source-only Stable history pilot and browser proof

Stable S40 is an existing legacy tree-bound source-only record with
qualification unavailable. Its published step design link pins source
`fcc0cde5b52a7511a2739c2e27f0fa55d2ae3133`; its DEV counterpart is
qualified against a different source. Extend the read-only migration
proof to Stable S40. Recover the exact source exclusively from the
published step design link, require the explicit unavailable
qualification, validate the source step, and call the existing generator
without evidence. Require the exact legacy row, original route and ID
inventory and a byte reduction. Do not repair or adopt a qualification
through this presentation migration. Stale legacy records remain a
separate case; their original stale status must be retained.

Use the actual compact S113 render from the existing History proof for
an independent Chromium check with the same Playwright version and
local HTTP serving pattern as the current Pages browser verification.
Check desktop TOC links, copy-button text, sidebar collapse behavior,
mobile menu/heading navigation and the local fingerprinted CSS.
External resources are blocked; no CAD execution or new publication
authority. Retain screenshots as review evidence. This verifies reader
controls, not the full site migration or hosting result.

The first source-only proof (run 48792400562) passed 90 tests but
rejected the exact S40 pin because the standalone legacy archive
contains neither an active-step marker nor a nested step directory.
Its commit explicitly records the original subtree, and the existing
archive register binds S40 to that commit and root tree. Reuse
QualificationInputs.step_source with the exact current checkout's
archive register, requiring its resolved result to equal the published
source pin. Do not change the shared source selection or qualification
logic. The browser job did not run because its render prerequisite
failed. Apply the reported Ruff format changes as well.

The next source-only comparison (run 48793086321) resolved the exact
archive source but found a real route-compatibility issue: the old
S40 source-only root example is headed "Single box" (fragment
single-box), while the current generator calls an evidence-free root
example "Root model". Its published Model source link is the exact
same pinned examples/model.py. Preserve the old root title in the
read-only source-only projection only when that original heading
directly precedes the exact matching source link. Do not infer a case
name or change the shared generator. Require the complete old fragment
inventory again. The static type gate also identified four annotation
issues in the new comparison implementation; correct those without
changing its assertions.

## Complete-tree composition pilot

The complete published inventory includes 72 explicitly qualified lane
records (1,012,203,707 bytes) and 114 legacy passed lane records
(794,867,516 bytes). The 84 source-only records account for 30,859,097
bytes; the stale legacy S1 and four investigation closures remain
separate. Prioritize a data-only composition proof before attempting
the full corpus. Stage the two verified S40 render folders into the
existing Pages tree without advancing any ref; preserve current lanes,
all other step trees, compatibility redirects and exact historical row
text. Record old and new legacy tree identities and the pinned
published commit in a candidate-only migration receipt. Keep the
original records available at that immutable published commit. This
receipt is a proposed migration format, not a change to the trusted
publication contract.

Measure the entire assembled tree by published path, using the exact
GitHub tree inventory for unchanged blobs and local object metadata for
new blobs. Reject missing sizes, unexpected changed paths, missing
legacy routes or record changes. Retain the candidate tree identity
and complete accounting in a read-only artifact. The first pilot is
not expected to reach the 900 MB target; it proves the full-tree
composition and measurement mechanism before scaling to the remaining
records. No actual deployment or generated-ref updates.


### Read-only complete-tree pilot and mobile reader correction

History run 48794042144 verified 93 tests, the S113 and DEV S40
projections, and Stable S40 source-only (409,433 to 100,109 bytes; one
original route retained, no qualification attributed). The complete Git
tree composition with only the two S40 replacements measured
2,110,242,005 to 2,106,800,121 bytes (17,263 to 17,267 paths), candidate
tree `08d6db21fcd78e5b8b17bb4b461ca1ea1dfb8ef4`, report artifact
16527560269. This is a pilot, not the complete migration or deployment.
No publication was performed. The desktop Chromium checks reached
completion, but the mobile menu contained no current-page heading links.
Render the mobile current-page headings once, independently of whether
that page is included in the site navigation tree; retain the existing
anchor and hamburger checks. Correct the reported Ruff formatting without
relaxing any verification gate.


### Qualified reader controls and corpus migration

At `63aa20f1`, independent History 48795139094 passed all 93 tests,
the actual S113/DEV S40/Stable S40 projections, and desktop/mobile
Chromium (review artifact 16528005290). Focused qualification
48795139105 and Pages 48795139091 passed. The mobile heading list
slightly increases output size: S113 6,974,959 bytes, DEV S40
2,293,230 bytes, Stable S40 100,597 bytes. The two-step complete
candidate is 2,106,846,847 bytes, tree
`2f749c7100bdae4f995e2f4d2a3140abf356d9d4`. No refs were moved.

Extend the validated projection/composition path to the historical
corpus. Capture one published parent and read both lane indexes
once. For explicitly qualified records, resolve the exact archive
tag and compare the entire projected record against the published
record; cache the projection for a matching identity across lanes.
For legacy passed and source-only records, reuse the existing
pinned-source/evidence proofs. Do not repair stale qualification or
research closures during migration. Reject any changed qualification
row, missing path or fragment, conflicting asset or non-reducing
render; retain the rejected step in the complete candidate and report
the exact reason. A single failed projection must not hide the rest
of the inventory. No silent source substitution.

Stage only verified replacements, retain original tree-bound legacy
records in the receipt alongside new identities, and retain explicit
records unchanged. Compose both lanes into the same local Git tree,
verify unrelated paths and original compatibility redirects remain
unchanged, and measure every path using the existing size accounting.
Report each step's before/after size, route count and retained reason,
plus complete candidate size and target status. Run the initial
read-only corpus proof in a branch-local qualification job, separate
from ordinary History tests. Subsequently limit the full corpus job
to an explicit validate/capacity-all request; it has read-only
permissions and no publication authority. A partial candidate with
retained blockers is useful measurement, not acceptance. Full
historical compatibility and the 900 MB target remain mandatory.


### Additional intra-milestone detail reuse and retained-page compaction

Published S137 Stable contains 4,319,298 bytes of specification HTML,
4,289,830 bytes of API detail HTML and 662,671 bytes of cheatsheet
HTML. Eight inspected large specification pages include repeated
complete API definitions (for example 154,262 bytes in the sheet-metal
page and 125,560 bytes in the drawing page). The same operation
definitions are already present in the corresponding historical
category pages at the same source/evidence identity. The cheatsheet
also repeats examples; geometry overview repeats individual types.

For compact History only, keep specification behavior, walkthrough,
backend and verification records unchanged. Keep the existing API
definition heading and every operation/type/category fragment, with
direct links to the full definition on its exact milestone category
or type route. Keep cheatsheet syntax and summary tables, original
heading fragments and a link to the full examples, without repeating
the examples themselves. Compact the geometry overview the same way.
Current/TEST and full projection remain unchanged. Compare every
full-render page ID against the compact render, and require every
new intra-step detail fragment link to resolve to an existing page
and identifier. Do not remove historical material from its canonical
detail route.

For a legacy record that cannot be reconstructed without changing
its identity, evaluate a conservative presentation-only fallback:
retain the original HTML verbatim except plain Hextra/Chroma code
blocks. Remove only balanced, allowlisted token spans inside a
recognized plain code block; preserve exact decoded source text,
all surrounding markup, all routes, IDs, qualification wording and
pinned links. Skip attributed/line-number/highlighted or ambiguous
markup. Do not reclassify any stale or unavailable qualification.
The candidate receipt records the original tree and whether a
projection or retained-page compaction was used. This is a read-only
capacity experiment; real browser compatibility remains required.
A fallback is not permission to repair historical provenance.

The initial full corpus run 48796742653 is retained on its original
read-only workflow group while the next reader/fallback proof runs on
this issue branch's temporary independent group. Ordinary PR feedback
uses a bounded sample (S1, S40, S83, S113, S137); the explicit
validate/capacity-all request selects the whole corpus. Restore the
ordinary workflow group and remove the branch-specific sample trigger
when the recovery work is complete. A moved published ref is reported
as a stale baseline, never as publication permission. Progress and the
final complete-tree measurement are separate artifacts within the
report. The initial focused gate reported only formatting differences
in the corpus module; apply those exact corrections.


### Measured ten-record sample and migration compatibility

At `00e1c7ca`, History run 48799395463 passed 101 tests and the
real projections. The accepted S113 compact projection is 5,965,017
bytes (59 routes and all full-render fragments/new local detail links
verified), legacy DEV S40 2,216,580 bytes, Stable S40 100,597 bytes.
The new bounded corpus sample composed 10/10 lane records (seven
reprojections and three retained-page compactions). Complete candidate
size 2,066,722,841 bytes from 2,110,242,005; report artifact 16528273691,
candidate tree `57a6ff3a4ec475fee31f2e28e6481031df4a71aa`. This is a
43,519,164-byte measured candidate reduction, not publication and not
a full-corpus result. The stale Stable S1 row was retained exactly;
legacy DEV S1 was not accepted by the strict manifest check. Its
original HTML was compacted without changing qualification.

S137 DEV has exactly one fewer published path than S137 Stable:
model-authoring/index.html. The otherwise compatible compact projection
introduced that route. Preserve the actual lane-specific published
coverage: omit only a newly generated authoring guide when the exact
old tree has no authoring route, and remove only its generated overview
link before Hugo rendering. Never remove an existing historical route,
nor change the cached accepted projection. The original source and
evidence remain accessible at their pinned revisions.

Batch-prefetch the selected immutable source text needed by the
historical projection (model.py examples, controlled documents, active
step marker). Do not fetch unrelated step directories, model binaries
or all historic source blobs. Reuse the existing evidence transport.
This reduces avoidable per-file lazy network fetches in the corpus
proof without changing source selection, content or qualification.
Apply the remaining Ruff formatting difference.


### Full corpus baseline and current renderer proof

Read-only History run [48796742653](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48796742653)
completed successfully at 14:30 UTC on 2026-12-11. The earlier renderer
replaced 268 of 275 records, reducing the complete candidate from
2,110,242,005 to 1,131,115,542 bytes (979,126,463 bytes saved). The
candidate tree is `b5c2e48e12d451c98459fe598a0cbb3b1618a7b6`, with
17,267 paths; report artifact 16531112137. It exceeds the 900 MB target
by 231,115,542 bytes and the 1 GB limit by 131,115,542 bytes. No
publication occurred. Seven records were retained: MAIN/DEV S1,
MAIN/DEV S134 and S135, and DEV S137. The newer renderer includes
retained-HTML compaction and authoring-route coverage fixes, so repeat
all 275 records using the current source rather than extrapolating
from the ten-record sample.

The primary run 48801108690 rejected only the reported Ruff formatting
in history_verify.py after lint passed; the seven other infrastructure
modules and Pages module succeeded. Apply the exact formatting delta.
Temporarily select the complete read-only corpus on this issue PR;
restore the ordinary concurrency group and explicit maintenance-only
selection before acceptance. Keep the candidate and deployment separate.


### Reference comparison and read-only packed storage experiment

Reference PR #120 at 6d8e34a3 measured a compatible packed Hextra
candidate of 820,644,276 bytes from 3,180,604,311 original bytes in
run 48796982335. Its separate 494,775,097-byte variant changes direct
raw-data URLs. The later exact-head run 48798697945 fails local-anchor
checks, so no successful deployment or final acceptance is established.

CBPF's pinned published tree contains 7,780 distinct historical HTML
blobs (1,838,182,965 bytes). A nine-pair sample from S83/S113/S137
reconstructs all 18 original pages byte-for-byte; six pairs share main
content excluding lane navigation, giving 2,161,242 gross duplicate
bytes in 7,560,111 sampled bytes. This motivates exact fragment storage
rather than browser-side Markdown reinterpretation.

The next bounded experiment compares the identical original and compact
Git path inventory. Split only an unambiguous main/step-navigation pair,
or retain the complete page. Store SHA-256 identified fragments in
deterministic gzip members and bounded 256 KiB packs (a larger member
gets its own pack). Record ordered fragment references, verify every
pack digest, selected range, fragment digest and reconstructed page
length and digest. Measure the actual pack, index and route manifest
files and the standalone per-page gzip alternative. This is a storage
measurement, not a generated website: it excludes route entries,
browser loader and compatibility costs. Do not remove any route or
change production presentation, source or evidence.

Preserve the full proof 48804764602 on its running concurrency group;
temporarily isolate the bounded storage sample. Primary qualification
48804764625 at 9613f4ac succeeded. History browser job 150052680080
failed before assertions during external dependency installation
(HTTP 403); retain the original browser test and repeat it. Before
acceptance restore ordinary concurrency and explicit maintenance-only
corpus selection. Any browser delivery architecture needs design review.


### Qualified storage sample and browser experiment

Run 48806623654, corpus job 150058632534 (artifact 16534173215),
verified both representations of 341 exact routes across ten lane
records. Original 83,577,737 bytes became 5,243,966 bytes in the
fragment store; compact 34,193,967 bytes became 3,660,021 bytes.
All 341 pages in each variant reconstructed with matching length and
digest. The compact store includes 701 unique fragments, 14 packs
(maximum 261,946 bytes), a 106,063-byte fragment index and a
169,060-byte route manifest. The same compact pages need 3,974,091
bytes as individual gzip members, only 314,070 more than the packed
representation. The 107 History tests and ordinary real History
Chromium controls passed; primary qualification rejected only the
two quoted byte literals' Ruff formatting. Apply the exact delta.
The existing complete corpus measurement is written before the
optional storage experiment, so an experiment failure cannot erase
the static measurement.

For the next non-publishing browser experiment, select the simpler
individual compressed HTML objects rather than a global manifest or
several pack requests per page. Copy the real S113 DEV output and
keep the existing URL paths with small entry documents, one local
loader, and content-addressed gzip objects. Fetch from the same
origin, bound decompression to the declared byte count, verify
SHA-256 of the entire original page, and only then reconstruct the
trusted original Hugo document at its existing address. The
experiment must preserve current links, heading identifiers,
desktop/mobile navigation and copy behavior. Test direct deep-link
reload, corrupt same-length data rejection and the explicitly labeled
original published HTML source link when scripting is disabled.
This fallback is not the full rendered reader. No changes to the
production templates, publication entrypoints, current/TEST reader,
historical records or source/evidence. Evaluate browser and hosting
limitations before selecting any production architecture.


### Actual 59-page reader and full original-HTML candidate

Run 48807621523, browser job 150062770154, produced a real
S113 DEV preview: 6,366,443 to 1,152,846 bytes including all
unchanged assets, 59 entry pages (50,768 bytes), 59 gzip objects
(698,164 bytes), and the loader (2,488 bytes). Original selected HTML
was 5,965,017 bytes. Existing desktop and mobile controls, copy,
deep fragment reload and rejection of changed same-length HTML
reached completion. The final JavaScript-disabled message locator
failed. Display the explanation as an ordinary entry paragraph
(replaced on successful load), retain the immutable published source
link, and repeat the original failure case. The primary gate reported
only the formatting delta in the preview fallback URL expression;
apply it without changing behavior.

Measure a complete, separate candidate directly from the published
original HTML rather than depending on reprojected or compact
documents. For each of both exact published record inventories,
read each original page at its pinned Git revision, generate the
same-path entry and verify its gzip object against the original
bytes. Share one object store across lanes, retain non-HTML step
paths, update legacy history tree identities using the existing
read-only replacement receipts, preserve original qualification
rows, redirect trees, explicit records and pinned published parent.
Compose with all unrelated paths unchanged and verify actual staged
Git blob identities and complete candidate sizes. No ref or
production renderer change. This alternative deliberately preserves
all original historical HTML, including previously rejected or
unqualified records; it changes only the proposed delivery format.
The read-only candidate needs its own full browser coverage, future
append/current publication ownership design, JS-disabled access
review, and actual hosting verification before any production
activation. Keep the existing compact full-corpus run independent.


The initial complete gzip candidate job 150065716962 in run
48808621518 is preserved on its existing temporary concurrency group.
The first fixture was missing the published site's existing
.nojekyll marker; the shared composer correctly refused the extra
path introduced by the existing publication helper. Add that
marker to the fixture and assert it is unchanged, and verify no
local ref is created. Extend the existing workflow trust test to
cover the new read-only job explicitly rather than treating it as
a trusted write job. Restore the ordinary History PR concurrency
group now that the two full proofs are running on isolated groups;
future full gzip measurements require explicit validate/storage-all.
The remaining branch-specific compact sample selection still needs
cleanup before acceptance. No test assertion or production gate is
relaxed.


### Complete original HTML candidate measured

The full gzip candidate job 150065716962 in run 48808621518
succeeded on the complete pinned published tree. The actual candidate
has 408,757,240 bytes (down from 2,110,242,005) and 25,046 files
(up from 17,263). All 275 records and 7,780 original HTML pages
were processed using the exact original bytes; the actual composed
Git tree is `209ddd03171fbace6548f33b49332d246e35625b`. Artifact
16534124815 retains the report. The size target is met in this
candidate, not in the live site. No publication or ref update.

Run 48809091354 passed the 110 History tests and both the ordinary
compact and experimental gzip reader checks including the corrected
JS-disabled fallback, direct fragment reload and corrupted-object
rejection. Primary types found a reused path variable in the new
composer; rename it without changing generated content.

Extend the independent browser sample to 18 original published
routes across both lanes and source-only, stale, qualified and
unqualified milestones. Copy the exact existing lane CSS/JS and
other History assets; generate entries with the same helper as the
complete candidate. Compare the original and reconstructed main DOM,
title, IDs, links, TOC and address in Chromium at desktop and selected
mobile widths; verify S137 deep-link reload and navigation in both
lanes. Report any preexisting script errors separately and reject
new errors. This is representative browser qualification, not proof
of every route's interactive behavior or production hosting. The
branch-local sample trigger must be removed or replaced by reviewed
maintenance selection before acceptance.


### History-owned storage and original fragment test

The first original-reader comparison reached S137 on the unmodified
original page. Its first Hextra fragment resolves to a zero-height
absolutely positioned span inside the H2, so the viewport check must
inspect the containing heading while still requiring the original
fragment and address. Preserve partial per-route evidence and retry;
do not change historical markup or the original anchor assertion.

The root-level storage experiment is not a safe rollout design:
publish._owned_entries assigns that root directory to MAIN current
publication, and current-only replacement may discard it. Existing
History ownership already preserves history and steps for each lane.
The measured original HTML blobs are all distinct across MAIN/DEV,
so use separate History-owned object stores for the next read-only
candidate, under history/_history_storage in each lane. Fingerprint
the loader by its exact bytes to make future asset additions
immutable. Use the existing History tree composition helpers; do not
change production publish/append functions. Qualify current-only
replacement of each lane and append composition with real Git trees,
preserving old routes and object identities. The fixture proves
ownership, not the complete production append generation or its
immutable fallback design for newly generated pages. Re-measure the
complete candidate once on this issue branch; restore explicit
maintenance selection before acceptance.


### Qualified History-owned candidate and append rehearsal

Run 48811600615, job 150076112440, composed and measured the complete
lane-owned candidate at 6ec58da0: 409,189,636 bytes (from
2,110,242,005), 25,047 paths, all 275 records and 7,780 exact original
HTML pages. Candidate tree `49b382af952d3910b9e28bcc87806bb6df21198d`;
report artifact 16536583459. The same run's browser job 150076848685
passed all 22 original-vs-gzip comparisons (18 desktop, four mobile),
including both lanes' deep links and navigation, plus the real compact
S113 reader checks. Browser artifact 16535498260. History passed 110
tests and all eight infrastructure modules. Primary reported only the
assertion formatting delta; correct it. Both complete proofs are now
retained, so remove issue-specific full-corpus and full-gzip triggers.

The next read-only rehearsal transforms a newly generated History
append or Stable fill bundle. Unlike a migrated page, a new page has
no immutable published original HTML URL yet. Keep the same rendered
bytes and lane-owned object layout; retain static History overview,
compatibility aliases and all non-step assets. Entry documents expose
a direct exact compressed HTML download and the original source,
evidence and snapshot revisions, without claiming a full rendered
JavaScript-disabled reader. Preserve the actual rendered title.
Validate selected records, exact page inventory, bytes and scope;
exercise the existing Git append/fill composer, including immutable
loader versions and old assets. Test the actual archived S113 render
in Chromium with existing controls, deep links, corrupted data
rejection and JavaScript-disabled download integrity. No production
publication entrypoint or generated ref changes. The design decision
about activation, hosting and the no-script reader remains open.


### Qualified archive append and maintenance selection

Run 48813191243 passed 113 History tests and the existing Git
append/Stable fill composer tests. The real archived S113 render
retained snapshot ab007c5e92d1093656e3a4df6f406f38b6b51a9e, source
da542ecdb8bf229dcaa35ea695b9ebb6873f2e4e, and evidence
b27df4997a4fe6e9bdcfd24414e6267a7bccac85. It has 59 HTML pages and
79 unchanged static paths. The actual archive append preview measured
6,366,443 -> 1,178,982 bytes, including entry pages (76,904), objects
(698,164) and fingerprinted loader (2,488). Report/artifact
16537554128. Browser job 150082481811 passed the static reader,
original-source gzip reader, newly generated archive reader including
the exact no-script gzip download and record-bound links, and all 22
original-vs-gzip comparisons. Browser artifact 16537922462. Pages
module passed 393 tests, 20 skipped. Primary reported three Ruff
formatting differences; apply the exact reported formatting. Restore
original published-page comparison to explicit validate/storage-browser
or validate/storage-all. The bounded real archive append preview
remains in independent History qualification; complete corpus and
gzip proofs require explicit maintenance. No issue branch names
remain in the workflow.

## Production integration proposal — review required

The measured History-owned migration is a candidate, not an enabled
publication mode. The live site still has the original size. The
complete proof at 6ec58da0 is 409,189,636 bytes, leaving 490,810,364
bytes against the 900 MB target. The 25,047-file count is an increase
of 7,784 files. The archive append proof is a separate real generated
bundle, not a published milestone or a measured combined future site.

The following integration should be reviewed before enabling it:

1. Retain the existing static lane History index and compatibility
   aliases. Only milestone HTML routes use exact-byte gzip objects;
   current, TEST, all qualification/source/evidence references, and
   archived snapshots are outside the migration scope. The proposed
   reader requires JavaScript, secure-context SHA-256, and gzip
   decompression. No-script fallback is explicitly original published
   HTML source (migration) or exact gzip download plus original
   archive inputs (new render); neither is a fully rendered offline
   site. The initial migration entries also use a generic title.
   Review discoverability, browser support and whether to add original
   titles/downloads to those entries before activation.
2. Keep the two object stores and fingerprinted loaders within their
   existing History ownership. A future append must preserve the old
   object and loader bytes; if identical decoded content has a
   different gzip representation after a compressor upgrade, do not
   silently replace the immutable old object. Reuse its verified bytes
   or refuse the conflict. The existing Git composer already rejects
   conflicting asset bytes. The local append/fill fixtures prove
   preservation, not the production trigger.
3. Add a reviewed storage-format marker and explicit trusted migration
   operation, not a new unguarded write path. Compose from the current
   observed published revision with the existing Git tree helpers.
   Require full inventory, measured candidate <=900,000,000 bytes,
   verified reconstruction, exact record receipts and explicit owner
   approval. Preserve the old published commit and the original source
   and evidence identities. Recompose if the published tip moves.
   Use the existing exact-lease push mechanism and the trusted MAIN
   entrypoint; no direct API edit of generated refs. The former
   >2 GB tree is a recoverable data parent, not a proven deployable
   rollback site.
4. After the approved mode is installed, existing DEV append and
   Stable fill preparation should transform only newly rendered pages
   when their captured published lane advertises the storage format.
   Bind the representation to the existing bundle digest and history
   lease. The trusted publish step rechecks archive authority, storage
   format and lease; a stale bundle must be prepared again. Retain the
   current static path until migration is explicitly activated, and
   retain the independent current/History publication separation.
   Qualify both lane update paths and conflicting asset handling.
5. The deployment gate is a real successful GitHub-managed Pages
   deployment at the exact candidate revision and live browser
   verification, not the successful tree composition, upload or
   refresh request. If synchronization still fails despite the lower
   size, retain logs and assess file count before retrying. Bounded
   compressed page packs are a measured-storage alternative, but
   require separate browser/download design review; do not activate
   speculative packing or repeatedly retry the same failed payload.

No production activation, merge, or hosting refresh is authorized by
this read-only rehearsal.


### Inline compressed HTML comparison (read-only)

The History-owned external-object candidate meets capacity, but adds
7,784 files to the published tree. The failed deployment stopped at
file synchronization; the server-side cause is not available. Measure
a separate alternative which embeds a single base64 gzip member in
the existing page, using its data URL as the no-script exact download.
The compressed bytes are encoded once; the original title and
immutable published HTML source link remain visible in the entry.
The browser reads the embedded member, verifies compressed length,
decompressed length and SHA-256, then reconstructs the exact original
HTML at its existing address. There is no separate per-page request,
object file, pack or global manifest. Use a separate fingerprinted
loader for this experiment; keep the external-object candidate and
new-archive rehearsal unchanged. Base64 overhead is counted in the
actual complete Git tree. Compare real original browser pages across
both lanes, direct fragments, the actual no-script download and
changed-data rejection. No production mode change or deployment.
Temporarily select the issue-local inline proof, then restore explicit
validate/storage-inline-all and storage-browser selection.


The initial inline comparison at 049406d2 passed 114 History
tests. Browser job 150088852770 in run 48814878475 passed both
22-check original/external and original/inline comparisons, including
an actual JavaScript-disabled data-URL download of the original
S137 page and rejection of changed same-length HTML. Browser
artifact 16539690236. Primary reported a single formatting delta
in the inline entry generator; apply it.

Extend the same inline representation to the read-only archive
append rehearsal. Unlike migrated HTML, use the actual archive,
source and evidence revisions with the embedded exact download.
The existing static overview, aliases and non-step assets stay
unchanged. Exercise DEV append and Stable fill with both
representations, retaining prior loader versions; repeat the real
S113 browser controls, actual download and corruption rejection.
The two delivery alternatives remain distinct, and neither is
activated in production. Restore complete inline and original-page
browser measurements to explicit maintenance selection.


### Complete inline candidate measured

Run 48814878475, job 150087963753, completed at 15:37 UTC.
The actual complete inline tree is
`7d107470107fce8fa5f9733f2a3044392a50c1c1`, report artifact
16539990688. It reconstructs all 7,780 exact original HTML pages in
275 records. Same published parent as the external candidate.

| Representation | Bytes | Paths |
| --- | ---: | ---: |
| Published baseline | 2,110,242,005 | 17,263 |
| Compact static | 1,026,630,134 | 17,267 |
| History-owned external gzip | 409,189,636 | 25,047 |
| Inline gzip | 452,939,048 | 17,267 |

Inline costs 43,749,412 additional bytes relative to the external
variant, but removes 7,780 paths and a separate per-page request.
It leaves 447,060,952 bytes below the 900 MB target. The original
title and exact downloadable gzip are available without scripting,
but a full rendered reader still requires JavaScript. No deployed
hosting behavior or non-Chromium compatibility is established.
Given the original synchronization timeout, prefer reviewing the
inline variant for production rather than adding thousands of
new paths. This is a recommendation, not approval to activate it.

The following append proof at ccf727c6 adds the inline variant to
the existing bounded real archive browser and Git composer tests.
Primary found two formatting differences; apply only the exact
reported Ruff delta. All full-site measurements are explicit
maintenance and the workflow test rejects the former issue-specific
selection. Keep both full measurement artifacts and the original
browser evidence. No generated ref, production publication
entrypoint, or archive has changed.
