# Change 0208 — Shallow static-site publication

Refs #479 and Change 0204. First trusted publication run 47554851869
rendered successfully and downloaded its 42 MB artifact in under four
seconds, but the prior gh-pages fetch took about 287 seconds. During that
fetch DEV advanced from 147324b6 to 894c84ee. The final freshness guard
correctly rejected publication; the hosted branch was not changed.

The main publisher still fetches gh-pages without a depth limit. Correct
this separately from the native Hugo migration:

- Fetch exactly the advertised gh-pages tip with depth one, no tags and
  blob:none filtering. Check the fetched identity and all source/evidence
  refs again before doing further work.
- Create the detached publication worktree without checking out the old
  site, populate a clean index from the validated complete static artifact.
  Do not fetch old HTML or image blobs merely to replace them.
- Use tree comparison without rename detection and a non-thin push so old
  blobs are not fetched as delta bases. Preserve the existing parent,
  atomic non-force push, no-op behavior, and final freshness guard.
- Retain the orphan bootstrap for first publication. Do not weaken
  validation or source/evidence freshness and do not write product refs.

Acceptance: local Git server with uploadpack filtering enabled; verify
old unique blob is not fetched by a fresh publisher, parent lineage,
removed files, no-op publication and stale input rejection. Run main
primary qualification and complete Pages preview before policy squash.
Measure actual publication fetch and verify hosted routes after deployment.
This proposal does not claim that a faster live publication has succeeded.
