# Change 0286 — Restrict supplemental checks to affected module owners

Refs #622, next CI consolidation slice. Base S119 180869b7; independent
of #625. No modeling step, acceptance gate or public product change.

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
