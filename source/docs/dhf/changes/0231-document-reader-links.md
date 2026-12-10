# Change 0231 — Document reader links

Approved #525 follow-up to the live publication cutover #538. This work
must not be merged until the new doc branches and actual Pages deployment
are verified. The current agent bundle continues to be published in
build/dev during the transition; the documentation projection copies its
exact text records and their source/build identities.

The document-only composer may relocate only the agent bundle and
agent evidence index links to the exact doc/dev commit being composed.
Check the recorded source/build identities and the copied target paths.
Do not relocate raw native artifacts, qualification manifests, verification
reports or qualified model source links. These retain immutable build/source
commit identities. The generated developer JSON has the same content
except for the explicitly relocated reading links; the raw projection
and legacy reader remain unchanged.

Update the active agent entrypoint to doc/dev/agent/index.json only after
that branch exists; retain the explicit source_sha freshness rule. Update
site/README.md to describe the actual trusted refresh and document-only
rendering workflow, the temporary legacy fallback and atomic test slot.
No new generator, no changes to historical evidence, no product changes.

## Live record provenance review

The actual copied agent baseline index and TEST-ID records retain the
original path_base (root of the same build revision). They are byte-identical
and must not silently resolve step*/ paths against doc/dev. The composed
reader data additionally exposes the exact projection manifest and the
original raw evidence root when relocating the selective index link. The
site explains this split and AGENTS points to the doc manifest's build_sha
before following raw evidence paths. No raw record is rewritten.
