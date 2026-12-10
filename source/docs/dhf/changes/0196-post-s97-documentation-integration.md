# Change 0196 — Post-S97 documentation integration

Maintainer directed 2026-12-05: finish documentation integration after S97,
then organize Python infrastructure by independently owned modules (as in
Production Forge and the CAD project), before architectural refactoring.
S97 accepted source 9956a0bac933980c0505c434eaac86f4c48a7cd4, permanent
evidence b72b242df4e13908f3f45bd3080761c15d65a24f, archive
ed524849c409654ad65daa7cfc2c1c1c461a89c3, run 47533050875 passed.

## Integration and safety
- Synchronize #469 with S97 without changing its product source, API, examples,
  tests, runtime/qualification configuration or step number. Retain all S97
  policy updates and controlled records. Defer the two Configuration capture
  changes to the next product qualification; do not infer missing pictures.
- Existing CI tries to republish evidence for a frozen active step before
  archive rejects the changed tree. Introduce a narrowly scoped, explicit
  post-archive maintenance boundary: full exact-head qualification still runs;
  compare the candidate's product/configuration tree with the accepted source.
  If active step already has an immutable tag and the source differs, allow
  read-only maintenance only for approved documentation/Pages/infrastructure
  paths and unchanged product/configuration. Reject all other changes until
  a new milestone is selected. Never publish or archive replacement evidence.
  Keep current accepted Pages data, dispatch the independent main renderer.
  Preserve normal qualification/publication for unarchived steps. Test with
  real Git fixtures, including mismatch and unsafe paths. No merge policy
  bypass or classification of executable files as Markdown-only.
- Next module-organization slice: each infrastructure capability under
  modules/<name>/{ci.yml,pyproject.toml,src,tests}; use production and catalog
  conventions. Keep src/forge and product tests at root; modules do not
  provide CAD semantics. Start with Pages; then CI/build/archive,
  documentation/verification and merge policy based on real dependencies.
  Keep both site/current and site/history roots and shared inputs. Record
  dependencies and retain existing test identities or explicit mappings.
  Do not fold product architecture audit #477 into this migration.

## Checkpoints
Synchronize and review tree hashes; focused cheap tests; full primary
qualification and actual Pages preview. Verify unchanged S97 tag and evidence
after any integration. Module relocation is a separate reviewable change,
with explicit import/workflow and packaging tests, no hidden path injection.
