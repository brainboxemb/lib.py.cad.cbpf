# Change 0290 — Consolidate historical contracts and developer diagnostics

Refs #622, approved simplification. Base S119 maintenance 17a71d77 (#627).
Independent of #629 history-validation work. No modeling step.

Move the exact existing historical API validation, developer source-route
and native reproduction jobs into maintenance.yml. The normal route is
explicit dispatch with operation=contracts, developer-source or
developer-native; no extra automatic runs on ordinary modeling or guide
changes. A PR changing the maintenance workflow itself exercises all
three transferred read-only diagnostic jobs as a routing/command witness.
The existing verify/qualify/publish jobs remain dispatch-only, with their
original branch, pinned archive, scope and permissions. PR diagnostics
cannot publish, requalify archives or modify source. Keep all existing
diagnostic commands, assertions, artifact names and pinned legacy corpus.
Do not add another dispatcher or duplicate native tests.

Preserve the existing owner command /maintenance contracts all by
dispatching maintenance.yml operation=contracts; old MAIN workflows
remain until reviewed promotion. Add the retired historical workflow path
to the exact frozen-maintenance allowlist and test its deletion against
an immutable fixture; no broad path exception. Update existing dispatcher
tests and developer instructions. After actual PR diagnostic proof,
qualify and integrate on the current accepted DEV base. Verify manual
dispatch at MAIN cutover, and retain prior entrypoints in the previous
stable tree for rollback. No snapshot/evidence rewrite.

## Actual transferred job evidence

Run 47858858918 passed all three read-only diagnostic jobs. Pinned legacy
contracts: 97 passed; source route: 152.251 s with seeded regression and
restoration verified; native Box/reproduction and impossible-shell proof
passed (expected failure detected, two independent acceptance tests).
Archive select/qualify/publish skipped. Draft primary and all independently
installed modules green in 47858858855. Reconciled onto #629 DEV
28b40240; renumbered to avoid S120 Change 0288. Fresh acceptance required.
