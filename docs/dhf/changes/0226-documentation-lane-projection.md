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
