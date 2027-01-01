# Change 0355 — Readable specifications and verification navigation (#772)

Status: proposed reading and documentation correction, 2026-12-09.
Baseline DEV: `0f4c163a018e9a40813ea685824d7f186974ccfe`. Related #562 (writing quality), #374 (test/documentation), #570 (workspace).
This slice addresses the maintainer's concrete join-edge example. It does not replace the older Box draft #567, advance the product milestone, or change modeling behavior.

## Purpose

A specification is a controlled description of observable required product behavior. A reader must understand the feature, its limits and how to verify it without reconstructing the implementation. API Reference owns syntax and usage; architecture owns responsibilities and interfaces; backend specifications own backend-specific realization; verification defines independent acceptance criteria; test code and observed reports supply evidence. The website presents those authorities and their relationships, not new contracts.

The actual published DEV family at source 97b5eeac has five functional clauses and fourteen family verification obligations. Each VER links to its targets, but the SPEC table has no link in the other direction. The homepage label "Understand expected behavior" hides the recognizable Specifications section. The current join-edge specification starts with implementation terminology instead of its purpose.

## First slice

- Rename the homepage cards to the existing section names: Specifications, Verification, Modeling Guide and Model Authoring. Retain all destinations and the primary API/cheatsheet order.
- Use the existing family guide overview and optional titles to explain a base and a joined lip, name the original solids and state the five existing obligations in clear English. Preserve identities, semantics, supported scope and serialization constraints. Do not silently add an obligation or imply arbitrary cuts are supported.
- Give VER records meaningful titles and clarify the measured acceptance criteria for the existing fillet and chamfer tests. Keep all existing markers, criteria, coverage and tolerances. No changed assertions or fabricated evidence.
- Present each SPEC with its ID, statement and links to directly associated VER records; show additional VER links through backend specifications separately. The relation is derived from existing verifies/realizes records, not another stored mapping. Apply the same visible navigation in chapter and family views; preserve the reverse link to the SPEC and exact-revision test/evidence.
- Retain explicit unmapped/no-evidence states. Existing family-level API associations are not inferred clause-level proof. Use the existing disclosure anchors and browser fragment behavior, not a second navigation framework.

Affected owners: DHF functional/verification YAML and existing Pages generator, Hugo partials and their tests. No product source, IR, transport, public API, data schema, test marker, archived snapshot or release process change. Do not publish draft source over older accepted evidence.

## Acceptance

1. Read the actual join-edge page and explain what can be selected, which face directions refer to which solids, limits and failure behavior. Every clause is recognizable by title and ID.
2. The INTENT row links directly to the four existing direct VER items; indirect BKS obligations are distinguished. The EDIT row directly links to the fillet verification. Every target resolves and the disclosure is readable when followed. Reverse links resolve. Check the existing chapter view as well as detailed family page; retain unknown evidence, not an inferred pass.
3. Existing exact-revision test and result links remain unchanged. Preserve all five SPEC, four BKS and thirteen local VER identities and their relationships. One additional family verification from another source is not discarded.
4. Existing API/cheatsheet entry points remain first, using plain section labels. Test the actual generated content and review a browser rendering; qualify with the existing Pages owner checks. A source-only preview is not execution evidence.

## DHF ownership audit (separate decision)

The current architecture folder contains ten Markdown files:

| File | Actual role | Proposed disposition |
| --- | --- | --- |
| README.md | Current architecture plus S1–S118 history and obsolete paths | Short index; extract a single current product architecture, retain historical records by reference |
| orientation.md | Navigation and source map | Consolidate into architecture index |
| fundamentals.md | Modeling concepts and developer introduction | Modeling guide, not architecture |
| development.md | Setup, workflow, qualification instructions | Developer guide |
| development-policy.md | Governance and approvals | Development policy, retain authority and links |
| testing.md | Test boundaries, layout and operational review rules | Test architecture/verification responsibility; separate operational instructions |
| traceability.md | SPEC/BKS/VER/TEST/evidence relations | Verification/document control, not product architecture |
| documentation.md | Documentation tooling design and dated decisions | Owning documentation/Pages module design; retain relevant controlled publication constraints |
| stable-promotion-s107.md | Dated accepted promotion decision | DHF history, not current design |
| implementation-checklist.md | Proposed development review aid | Development guidance, not a normative product requirement |

The DHF already requires one authority per subject. Avoid inventing another requirements layer or duplicating the current SPEC and API sources. Before file moves, inventory incoming links, Hugo publication inputs, automated checks, actual source owners and historical coverage. Maintain redirects or update all consumers. Move in a separate reviewed slice; no broad relocation in this pilot. The current active architecture cannot be reliably reconstructed by merely deleting historic paragraphs.

Review #567 before any general authoring-policy change: it is an older draft with explicit unmapped obligations, not an accepted writing standard. Coordinate with #374 before integrating overlapping work.

## First implementation review (2026-12-09)

Commit a70eafd1, PR #774. All four affected module jobs passed, and
Pages run 48314340617 passed current-template, publisher, full preview
and existing workspace browser checks. The independent family
compatibility check covered 26 family routes. The qualification runner
48314340554 stopped before product checks at formatting (1.8 s);
correct the exact formatter output. No CAD was requested.

The first actual rendered artifact 16290087946 exposed another
readability problem: the three-column specification table compresses
the requirement and up to nine links into adjacent cells. Raw HTML
line breaks were omitted by Hugo, joining labels together. Inspection
in Chromium of the artifact's HTML with its compiled CSS confirmed the
direct fillet link opens the disclosure and the reverse link returns to
the specification, on both detailed family and solid-modeling chapter.
A local HTTP navigation was blocked by the execution environment, so
the inspection used offline page content; it is not a hosted browser
qualification.

Replace the dense table with full-width titled clauses, a separate
direct verification paragraph and, when applicable, a separate backend
verification paragraph. Keep the existing anchors and avoid adding
controlled record IDs to the table of contents. Retain the source
schema and all relations. The test-specific fillet volume formula,
bounds, radius and axis positions were taken from the existing test,
not inferred from implementation. The saved-edit evidence is for a
fillet; the separate chamfer case proves its initial geometry only.
No claim of a chamfer saved-edit test is made. The tests continue to
own exact comparison tolerances.

Add a small browser regression to the existing Pages browser job,
using the already rendered candidate page and existing Playwright
installation; no extra CAD or Hugo invocation. Check actual
SPEC-to-VER navigation, opening the verification, link to test source
and back, on the family and chapter pages. The rendered source-only
preview must not claim observed success.

## Backlog reconciliation (2026-12-10)

The maintainer identified the same unreadable Intent/Compat labels on the
published DEV family. Reuse this existing approved draft rather than
opening another issue or replacing its work. Its original five authored
and template files are unchanged on DEV; the Pages generator has since
been separated into existing api_pages and specification_pages owners.
Move only the approved reader-route and forward-link edits into those
owners, retaining the current reverse-link, source identity and evidence
behavior. Correct the earlier mypy failure (the local list of navigation
links was reused as a string); use distinct text variables. Adapt the
existing test to write_modeling_pages. Keep the existing Box pilot #567
separate, and coordinate the nonoverlapping hunks in api_pages.py and
test_pages.py with the in-flight API review #846. No new document hierarchy
or modeling changes. The historical DHF relocation proposal above is
superseded by the accepted current architecture in #896; do not execute
those older moves. Keep this PR draft until fresh checks and browser
review of its own candidate pass on the current DEV base.

## Release-freeze completion

After the independent API presentation #846 integrates, preserve its full
reader changes. Reapply only the nonoverlapping route titles and assertions
in the existing Pages owners. Reuse the candidate artifact and Chromium
server already used by the API browser review: navigate the exact join-edge
family and solid-modeling chapter, follow the direct fillet verification
link, assert that the disclosure opens, inspect the test source link and
follow the reverse link to the specification. No new workflow, dependency,
CAD run or preview architecture. Review the current-head checks before
accepting this existing pilot.

## Pages integration (2026-12-11)

Change 0398 / PR #911 has integrated in DEV. Synchronize this existing
pilot with the accepted Pages source tree; retain its input readers,
dynamic preview variants, current route inventory and tests. Apply only
the existing route-label and specification-navigation changes to the
new content owners and the chapter partial. No new behavior or evidence
claim. Obtain fresh exact-head qualification and browser review before
integration.
