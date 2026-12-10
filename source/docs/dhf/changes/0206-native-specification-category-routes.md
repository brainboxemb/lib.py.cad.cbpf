# Change 0206 — Native specification family category routes

Refs #374/#479, Change 0203 and accepted renderer boundary #497/#498.
Start the detailed family migration with the category navigation pages.
This slice is intentionally small: it moves current category presentation
to the existing native Hugo content adapter and leaves the detailed family
contents, API rendering and evidence transformation unchanged.

## Implementation and compatibility

- Derive categories, ordered child links and titles from the existing
  normalized modeling families and API category metadata; no new YAML
  schema, no hand-maintained duplicate navigation.
- Hugo owns current category section routes and their links. Retain all
  existing route paths, sidebar/search exclusion and direct access.
- Python no longer assembles category Markdown when native current data
  is supplied. Continue the legacy renderer for shared PR and historical
  or standalone callers without native data. Do not remove any family
  page bundles or PNG assets.
- Independently audit category route and child-link completeness for all
  staged lanes. Keep the existing record-anchor, canonical example and
  search audits. Existing test identities are preserved.

## Acceptance

Run independent Pages tests, actual current-only and complete Hugo
preview, exact full primary qualification and permanent qualification
before a normal policy squash. Compare the rendered compatibility
routes and links with the accepted S99 output. Verify the default main
renderer separately when pinning a later renderer. No public modeling
or snapshot/evidence changes.

The next detailed-family slice must cover all existing fragments,
including the non-controlled API and example anchors, native variant PNGs,
qualification warnings and local source/report links. Do not remove the
legacy family body until that full rendered compatibility is demonstrated.
