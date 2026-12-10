# Change 0229 — Documentation-only Pages inputs

Approved #525, independent read-only implementation checkpoint. Once the
three document branches exist, presentation must not fetch source or build
trees. The existing Hugo current/history render and existing Pages publisher
remain the only renderer and site publisher. No workflow activation here.

## Work plan

1. Capture exact remote source/build/document tips with ls-remote. Fetch
   only doc/main, doc/dev and doc/test, verify the advertised identities.
   Do not fetch any source, snapshot or build object in this input step.
2. Check each doc projection manifest against the captured tips and trusted
   main renderer. Main retains the dev-plan dependency. Test records the
   build/test commit and owner state, plus actual current base tip if there
   is a claim. A stale claim can be presented only when the projection
   explicitly reflects that current base; never relabel old qualification.
3. Compose only the existing Pages paths content/, history-content/, data/.
   Main owns the root, dev owns dev/, test owns pr/ during compatibility.
   Enforce disjoint file ownership, reject unexpected files, symlinks,
   traversal and stale manifests. Source/ and agent/ remain independently
   readable in the document branches, not Hugo inputs.
4. Qualify against local real Git refs: compose all lanes, prove source/build
   refs were not fetched, stale identities and missing lanes fail closed,
   candidate cannot replace stable content. Preserve current renderer and
   old publisher behavior until all durable branches are qualified.
5. Integrate with the existing Pages workflow only after #534 and #536
   are accepted and live doc branches/claim ownership are proven. The
   trusted final publisher must verify the complete captured ref set again
   before pushing gh-pages; this checkpoint is read-only.

No CAD changes, no new renderer, no production deployment or historical
snapshot change.

The existing Pages publisher may accept the complete eight-ref document
input identity set in addition to the complete five-ref legacy set during
migration. It must not accept a subset or an optional doc/test/build/test.
Absent stable build refs remain explicit empty strings on the workflow JSON
boundary. All existing freshness and static artifact checks still run.
This compatibility is tested locally but no workflow selects the new mode
until branch activation and reviewed main cutover.
