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

## Live read-only projection evidence (2026-12-06)

[Pages run 47645237698](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/47645237698)
completed successfully. Artifact `doc-dev-projection-pilot` retains the manifest
and measurement. Tested renderer merge 3aca79d7c3a041df9435ec8a57166c3fd5312b61;
source c63d4242e59439a083ebd3fb648fb578d1390be4; build/dev
999014ffad5b0ea9a4a5149a7ba23c4527c96732. The copied agent source matches the
development source. Content, history content and generated data are byte-equal
to the existing combined Pages inputs for dev. No publishing or branch writes.

| Tree | Files | Bytes |
| --- | ---: | ---: |
| content | 52 | 1,586,470 |
| history-content | 3,058 | 155,601,003 |
| data | 2 | 4,948,320 |
| agent | 821 | 6,620,389 |
| source | 387 | 1,137,617 |
| Total (excluding small manifest) | 4,320 | 169,893,799 |
| build/dev (complete Git tree) | — | 3,961,484,802 |

The projection is 4.29% of the build tree size
(95.71% reduction); these are logical blob/file bytes,
not network transfer or disk usage. The complete local Git tree measurement
supersedes the truncated GitHub listing. History is 91.6% of the
document tree, so keep its existing independent rendering and avoid fetching
native evidence for presentation after the cutover. Generation and
measurement took about 93 s on the real historical corpus; no CAD was run.
The separate read-only module run 47645237652 passed, including Pages
111 passed / 8 skipped. The focused primary run 47645237693 passed.
Remove the temporary live measurement step before final exact-head
qualification. Do not equate this evidence with durable doc/dev publication.

The pilot workflow step was removed at e8d2951f. Full ready-state primary
run 47645807850 and independent module run 47645807765 passed. GitHub
returned stale PR base metadata (17936c58) although the tested synthetic
merge parent was c63d4242. The PR base was refreshed to the current dev
tip; repeat exact-head/base qualification before issuing /merge. Do not
bypass the repository merge policy.
