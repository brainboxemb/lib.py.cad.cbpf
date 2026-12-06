# Change 0255 — Examples and dedicated traceability workspace

Issue #570; maintainer-approved direction and scope clarification 2026-12-06.
This is a current reader improvement, not a modeling milestone. The existing
website remains the ordinary reading interface; the workspace is optional.

## Design and inventory

At doc/dev S111 source `75fdccac00035dc041c6128b2e07b7be7781937a`,
157 API operations contain 226 example declarations. There are 142 distinct
nonempty source paths and one group of inline-only declarations without a
file identity. Thirty source-key groups have repeated declarations (including
the inline-only group); the file-backed repeated declarations have identical
code. The initial catalog uses file-backed examples, not inline snippets
and not arbitrary test artifacts. It does not claim to cover every native
test model. Native previews and artifact links already exist in the
revision-bound modeling projection.

An example is identified by its exact canonical source path. Classify it through presentation-only modeling topic rules, preserve all API links,
and keep one detail page per file. Use existing data and Hugo partials; no
duplicate authoring schema, CAD jobs, or historical mutation. Shared artifact
URLs explicitly join example evidence to observed TEST cases; only those
cases contribute example-specific VER links. In the inspected S111 projection
31 file-backed examples have at least one such join; no example has more
than one distinct VER via this strict join. The two-VER
TEST-SHELL-NATIVE-FACE-ATTACHMENT exists but no example shares its published
artifact URLs. Do not equate family/API membership with case evidence.
Report missing mappings, including examples with a native model but no
formal case join. Keep linked specification/refines identifiers distinct
from claims of requirement satisfaction.

## Ordered work and evidence

1. Build a native Hugo catalog from existing modeling projection, canonical
   detail pages with source, preview, artifacts, API and linked cases.
2. Provide an optional workspace subsection with primary example and
   related evidence visible concurrently; normal pages and URLs remain.
   Preserve all linked VER IDs and exact observed case results, with
   diagnostic/source-clean context visible. Add direct links to normal
   specification records and reverse links from the verification matrix.
3. Exercise source-only candidate rendering, link audit and a synthetic
   many-to-many test, then inspect real lane rendering and desktop/mobile
   behavior. Do not claim qualified or published before evidence.
4. Follow up with richer authored design information and explicit source
   mappings if needed, broader workspace navigation and keyboard/pane
   behavior. The first implementation does not synthesize missing
   requirements or run additional CAD. No product, test-contract or
   qualification-policy change.

## Second slice: related record navigation and browser checks

Extend the existing example workspace with independent selection of related
API and VER records in the right pane, preserving the model and left scroll
position. Stable fragments support direct links and browser history. All
mapped records remain readable without JavaScript. No arbitrary document
browser or third pane is introduced in this slice. Verify the actual rendered
lane in Chromium, including resize, persistence, history and mobile fallback.
Use existing Pages output without CAD execution or changes to evidence semantics.

## Third slice: inspect linked requirements and specifications in context

The existing right pane will expose each distinct explicitly linked SPEC,
BKS and parent REQ as a selectable record, with reverse links from VER.
Use the pinned requirements source already read by the generator; do not
invent a mapping or infer complete satisfaction. Missing definitions are
explicit. The current reader-only projection may include the authoritative
requirement title, first-proof phase and acceptance criterion for display;
no historical or qualification schema is changed. Add fixture checks for
exact text, deduplication and absence of unrelated requirements.

## Browser qualification isolation

Keep the actual Hugo render and lane audits unchanged, but make the browser
check a separate dependent Pages job consuming the same workflow's immutable
preview artifact. Pin only that job to Ubuntu 24.04. A browser infrastructure
failure can then be retried without rebuilding all historical HTML; the Pages
workflow still fails when the browser check fails. No publication is performed
by either preview job.

## Fourth slice: independent primary and related selections

Within a selected example, allow the left pane to show either the original
model or any explicitly linked record already present on that page. Keep
the right pane independent. Use a single transient DOM copy of the selected
record (remove copied element IDs; rewrite local record links to pane-local
navigation), not a new data store or full duplicate corpus. Restore model
scroll when returning to the model. The left selection uses a URL query
parameter, the right uses the existing fragment; browser history restores
only changed selections. The normal static model/evidence view remains
unchanged without JavaScript. Switching the example still navigates to its
canonical workspace route. Extend real-browser checks to cover both selectors,
independent scroll, history and reload.

## Fifth slice: reuse authored example intent and independently audit records

The S112 pinned modeling projection contains 142 canonical examples, no
separate example description field or module docstring, and no leading source
comments. For 58 examples the authored API usage code exactly equals the
entire model source; one has two distinct descriptions. Reuse those authored
descriptions when no dedicated family guide exists, deduplicate identical
text, and label the provenance. Do not copy generic API descriptions into
unrelated examples or fabricate design intent. Leave missing authored
information explicit. Add independent rendered checks for the exact related
SPEC/BKS/REQ record inventory, unique anchors and local target resolution.

## Model parameters and configurations

The pinned S112 examples contain 40 expected IRs with named parameters
(97 parameter definitions) and two with explicit configuration tables.
Display these already-declared names, units and symbolic expressions in
the primary view. Render literal, dimensioned literal, parameter reference,
binary and function expressions without evaluating them; unknown expression
forms retain their JSON. Configuration columns, rows and active name come
directly from the same expected IR. Label these as authored/expected setup,
not observed backend values or a live parameter editor. Do not invent
parameters for literal-only models.

## Drawing export reuse

The exact S112 build has 128 native preview.png files for 142 examples.
Of the 14 without that filename, 11 have no directory at their canonical
example artifact path, two have model/session evidence but no picture, and
the technical drawing has a named PNG, PDF and JSON export. Reuse those
existing exports by exact drawing name declared in expected IR, separately
labeled as a technical drawing rather than a 3D model preview. Do not
change test joins, historical rendering or model execution.

## Visual review and exact preview fixture

Reviewed all three actual screenshots from Pages run 47694702479. The
desktop side-by-side layout is readable; the mobile stacked layout works
but the large centered heading wastes vertical space. Scope a smaller
left-aligned heading and shorter spacer to the dedicated mobile workspace.
The old screenshot intentionally blocked all external requests, so it
showed a broken image placeholder rather than the published preview.
Extract one original PNG from the already fetched immutable build commit,
bind it to the real rendered example URL in a small CI-only fixture, and
serve those exact bytes in Chromium. Require a decoded image and choose an
example with explicit VER and REQ links; capture model and two-record views.
This does not change published artifact URLs or add CAD execution.

A separate read-only S112 artifact-path inventory found 49 examples with
explicit observed case paths, all linked to SPEC, 30 to BKS and 44 to REQ
(seven distinct parent requirements). This is an inventory of existing
evidence, not a new verification claim.

## Second-slice qualification checkpoint

At `75262750`, source-only templates, independent Python modules and primary
qualification passed. Actual lane rendering and reader audits passed: main
141 canonical examples (48 exact VER links), dev 142 (49 exact VER links),
and candidate 142 (zero links to stale evidence). Chromium did not launch:
ubuntu-latest moved to 26.04, unsupported by pinned Playwright 1.56.0.
Pin only the preview job to Ubuntu 24.04; preserve all browser assertions.
At `cfd07688`, all five PR workflows passed, including the actual Chromium
check and the desktop/mobile screenshot artifact (Pages run 47694702479,
artifact 16007535153). The third/fourth slices require fresh qualification.
The local JS syntax check matched blob `a35781a6`; local browser navigation
was blocked by the execution environment, so no additional browser pass is
claimed. Dev advanced three commits without touching any of this PR's
22 files; combine the two trees on the issue branch, not on dev.

## Fourth/fifth-slice evidence

At `fec6a648` (current dev base `cfef6bf5`), all five PR workflows passed.
Primary focused qualification included 1,504 unit tests. The separated
Chromium job passed real-Hugo tests for both independent pane selections,
left/right scroll, mouse/keyboard sizing, restart persistence, local record
links, browser back/forward and reload, mobile stacking and no-JavaScript
fallback. The downloaded full preview was independently inspected: 142
development examples and 142 workspace pages, 309 formal record
occurrences on each route, no duplicate record anchors, no broken local
record links, and no missing linked requirement definition. A separate
inventory derived directly from S112 observed case paths and controlled
specification links matched the rendered inventories.

At `cc05f946`, source-only actual Hugo rendering and independent modules
passed. Inspection of the rendered artifact confirmed 58 exact authored
usage descriptions, 40 parameter tables (97 rows), two configuration
tables, and zero links to observed formal evidence in the source-only
candidate. The primary type check found a local variable collision in
the reader's fragment parser; corrected in `caeccf90` without changing
the audit assertions. The exact native preview fixture was also checked
locally against a synthetic immutable Git blob, including a changed
working tree, unrelated case and foreign URL. The real browser/PNG
qualification and final exact-head checks remain required.

## Implementation checkpoint

The first slice is on PR #576. It includes a dedicated optional workspace,
normal categorized visual catalog, pinned geometry reports, source and
artifact links, bidirectional API/matrix navigation, and persisted split.
Hugo uses one canonical file identity and existing data, not a second
catalog. No model or test contract changes.

The original 31 exact artifact joins are limited by the previous API
projection omitting native session traces. A read-only audit found 18
additional examples whose exact case-owned session trace is present in
the matching build. Enriching current publication with existing
`session.json` links should expose 49 explicit joins in that S111 baseline;
actual rendered-lane verification is required. No multi-VER example was
found in that baseline; the synthetic Hugo regression proves all VER
records are retained when one model has several mapped obligations.

The first candidate's source-only Hugo and independent Pages module
checks passed. Two initial primary attempts failed formatter checks;
the next found an inferred fixed-length tuple typing issue. These were
corrected. At `302d8c67`, the focused draft qualification passed (1,501
unit tests; 90.1 seconds), and all four selected independent modules
passed. Full exact-head rendered lane and browser review remain required.
This is not a permanent qualification or publication claim.
