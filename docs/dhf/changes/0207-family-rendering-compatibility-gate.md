# Change 0207 — Rendered family compatibility gate

Refs #374/#479 and Change 0203. Before replacing detailed family page
bodies, establish a reproducible compatibility check using two real
current-only Hugo renders from the same source revision and data.

## Contract

- The reference uses the existing legacy family presentation (no native
  data adapter); the candidate uses the current native path. Both render
  the same source-only candidate, with the same Hugo and theme.
- For each canonical family route, compare the rendered content anchors,
  links, image references, highlighted code blocks and local bundle assets.
  Missing legacy anchors, duplicate content IDs, missing links/images or
  altered code/assets fail the gate. Additional native content is allowed.
- Compare content, not theme navigation, timestamps, or generated search
  data. The existing independent link, chapter and search audits still apply.
- No new production API, modeling milestone, evidence or historical
  snapshot change. No CAD or history render needed for this gate.
- A second comparison in the complete Pages preview stages the legacy
  reference directly from the same accepted lane modeling JSON used by
  the native output, including executed verification outcomes, source/report
  links and native capture references. It renders only Current, not History.
- The accepted lanes link capture PNGs by immutable evidence URL; the
  comparison checks these references, not the remote image bytes. Synthetic
  regressions reject changed local asset bytes. Exact-run candidate PNG
  bundle comparison remains required before replacing leaf bodies.

## Acceptance

Add independent parser and comparison tests, and run the actual two-render
comparison in the current-only Pages job. Require exact primary and full
Pages checks before integration. Keep the legacy family renderer available
as a reference until the native migration is fully qualified.
