# Change 0240 — Independent publication lanes

Maintainer approval 2026-12-06. Refs #525, #549, #550, #551.

## Contract

- `main -> build/main -> doc/main -> /`
- `dev -> build/dev -> doc/dev -> /dev/`
- `build/test -> doc/test -> /test/` (not `/pr/`). Preserve existing
  `/pr/` links with explicit redirects during transition.

Each lane produces its own complete static site with its own source/tooling,
including local assets, search and history. No main renderer interprets dev
contracts. Publishing a lane replaces only its route namespace, preserves
other lane trees byte-for-byte, and checks only its own source/evidence/doc
identities (test also checks the live claim/base where relevant). No CAD
execution, new permanent branches, cross-lane freshness barrier or product
promotion. Use existing workflow ownership. A privileged publisher never
executes candidate code or installs candidate packages: it only validates
and writes lane-scoped static data.

## Ordered migration and acceptance

1. Add lane-scoped replacement to the existing Pages publisher, using Git
   trees and exact target leases. Validate independent real-Git publication,
   stale own-lane input, unsafe paths, reserved namespaces, deletion of old
   own files, disjoint concurrent writes and unchanged unrelated trees.
   Keep the old full publisher callable only during migration.
2. Produce lane-local document projections and HTML from the exact lane
   revision in a read-only job; localize assets, search, history and routes.
   Bind generated output to source/build/doc identities. Preserve current
   API/verification/evidence links and old PR links. Use the existing test
   claim authority; never execute arbitrary PR source in a write job.
3. Wire existing publication workflow to validate the exact read-only
   artifact and publish only that lane; remove combined refresh/composition
   from the production path. Trusted publishing code is layout-agnostic.
   No repeated main bootstrap for a dev reader change.
4. Exercise live dev-only schema/path change (#550), main with failing or
   changing dev/test, and test claim/release at /test/. Verify untouched
   lane tree IDs, actual links/search/assets, freshness guards and no CAD.
   Retire the combined path only after all three live proofs. Do not claim
   independence on the strength of the publisher unit tests alone.

No change to the CAD package, accepted snapshot/evidence or merge security.
