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

An example is identified by its exact canonical source path. Choose its
first declared top-level API category for the index, preserve all API links,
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

Status: approved design, implementation and qualification pending.
