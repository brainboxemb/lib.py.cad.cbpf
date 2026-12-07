# Change 0286 — Restrict supplemental checks to affected module owners

Refs #622, next CI consolidation slice. Base S119 maintenance 2b36b8ce (#625 merged). No modeling step, acceptance gate or public product change.

The existing selector treats unowned product paths as unknown
infrastructure, and declares all build-owned changes full-impact.
This unnecessarily selects eight independent packages in mixed modeling
PRs. Distinguish known product-only source, tests, examples and step marker
from unknown infrastructure, after evaluating explicit module watches.
Keep build ownership and reverse-dependency closure; changing build's
own package or branch selection files does not modify independent
Archive, Pages, CI or merge-policy packages. Common/CI/merge-policy
full-impact rules remain. Changes to CI workflow itself still select
all through its existing owners. Unknown paths or uncertain diff remain
conservative. Do not remove any tests or alter mandatory acceptance.

Prove product-only, mixed, build-only, API/specification watches,
unknown-path and shared-owner cases. Run independent CI module tests,
then normal governed qualification. Later consolidate the existing matrix
entrypoint; no new workflow or selector is introduced here.

## CI entrypoint consolidation

Move the existing independent selection and test jobs unchanged in purpose
into ci.yml. Remove the separate module-checks workflow in the same
candidate, preserving independent installs, dependency closure and per-owner
artifacts. Run selection on opened/synchronize/reopened, not an additional
ready event; product-only selection yields no module tests. Explicit
workflow_dispatch module choice (default none) runs only the module matrix,
never primary qualification or publication. Keep the primary job/check name
and all existing acceptance conditions. Validate actual PR matrix and primary
checks before merge; manual dispatch on the default branch remains the old
entrypoint until normal MAIN promotion, then use ci.yml. Do not remove
unrelated pilots or change trust boundaries in this slice.
