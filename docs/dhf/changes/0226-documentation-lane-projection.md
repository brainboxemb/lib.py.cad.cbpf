# Change 0226 — Single-generator documentation lane projection

Maintainer approved lightweight documentation branches with the existing Pages
structure (#525). The first independent work package exposes each existing
Pages content lane separately, without creating another generator.

The normal combined site remains the reference. The same SiteGenerator must
produce the same content, history and data paths for main, dev and the
exclusive test slot (currently published under /pr/ and build/pr).
The single-lane operation must not generate the other lanes, execute CAD,
or change the claim or any Git refs.

Work order:
1. Expose one public lane operation and use it in the existing combined
   generator. Add an optional CLI lane selector.
2. Test that separately staged lanes compose into exactly the existing
   Pages input tree, including independent history. Keep normal tests.
3. After the stable infrastructure synchronization, add the source/evidence
   manifest and controlled text input projection to the same output layout.
   Move the existing agent reading surface rather than duplicate its generator.
4. Qualify durable doc/main, doc/dev and doc/test publication with exact
   source/evidence identities and freshness checks; preserve historical build
   evidence and the single PR claim authority. Switch Pages to read the
   document branches and retire build/pr compatibility after live proof.

This first package is a read-only projection only. No public doc branches,
new publication workflow, branch rename, product/API change or historical
rewrite. Accept through the current module and primary qualification gates.

## Stable/development projection pilot

After #531 and #533, stage a self-contained doc/main or doc/dev candidate
tree with content/, history-content/, data/, source/ and (on dev) agent/.
Reuse SiteGenerator unchanged. The manifest records exact source and build
tips, the dev plan dependency, renderer identity, and copied agent source
identity separately. The source/ tree is controlled text at the source tip,
not a claim of qualification. Copy existing agent text records verbatim
from the selected build commit; report stale identity explicitly rather
than relabeling them. Do not copy native binaries, screenshots or raw
qualification output. Existing links remain pinned to their build commits.

A fresh destination is required; reject moved local input refs and unsafe
paths. Compare staged content against normal generation, including source-only
and stale-agent cases. This is a read-only candidate for size and content
verification; it neither activates branches nor changes the trusted publisher.
The exclusive test slot still requires a separate atomic claim-aware
integration; do not activate doc/test independently of its build owner.
