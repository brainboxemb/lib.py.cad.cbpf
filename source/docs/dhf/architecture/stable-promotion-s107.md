# S107 stable promotion decision

Maintainer approved promotion before Drawing, 2026-12-06. Direct PR #531.
Accepted source: bfc300f6c6aced8dbbc8c9f28967f5ee1e4928d0. Prior stable parent: f8ae84cdb2a23ff91189ecff4fbf24167b5935d7.
The reviewed resolution uses the complete S107 source tree, with only
stable documentation and publication/governance reconciliation. Product
source, tests, API contracts, examples, runtime and step marker remain
identical to accepted S107.

The maintainer requested simpler publication before promotion. Use one
renderer implementation in modules/pages and the existing render-pages action.
PR previews run read-only; publication is dispatched on main after successful
lane output and executes the workflow revision itself, without a separate
renderer SHA or a parallel renderer backport. The publisher stays trusted. Preserve main's explicit captured-ref validation, unsafe-path
rejection, shallow blob-filtered atomic publisher and all its tests
by relocating the publisher and tests to the active modules/pages layout.
The moved classifier, merge policy and PR output implementation already
have equivalents in the active modules. Historical maintenance and
owner-only commands are preserved. The explicit owner-only
/build main qualification command enables permanent qualification after
reviewed conflict recovery; historical all-steps routes remain maintenance.

The prior stable tree, including its legacy step directories, old working
notes and publication decisions, remains accessible in the first parent.
Do not duplicate old tooling or historical step folders in the active root.
In particular, see [pinned renderer decision](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f8ae84cdb2a23ff91189ecff4fbf24167b5935d7/docs/changes/0204-main-pinned-pages-renderer.md)
and [shallow publication decision](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/f8ae84cdb2a23ff91189ecff4fbf24167b5935d7/docs/changes/0208-pages-shallow-publication.md).
These legacy change numbers are not reassigned in the current DHF.

Acceptance: full primary PR qualification of the resolved tree; use
the reviewed two-parent merge policy; qualify and publish actual main;
verify stable installation, build/main, and Pages. No history rewrite,
no change to snapshot/step0107, and no Drawing changes.

The documentation-lane split (`doc/main`, `doc/dev`, `doc/test`) remains
separate #525. This promotion does not introduce new generated branches or
rename the PR claim lane. The common workflow must be synchronized to dev
after promotion; exact input and output freshness checks are retained.
