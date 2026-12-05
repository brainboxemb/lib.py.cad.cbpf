# Change 0216 — Accepted evidence navigation

Follow-up to #505 and #514 under the approved #374 developer tooling track.
No product change, new modeling step, accepted snapshot rewrite or new gate.

## Problem and design

Current source-only developer context can differ from immutable accepted
qualification even after tooling-only changes. Exact-revision observed
results must stay separate; do not hide the accepted baseline or attach
historical passes to a current test definition.

Permanent agent publication may project the latest complete published
primary qualification into a separate evidence index, grouped by the
existing TEST-ID prefix convention. Reuse manifest and verification JSON
from the same observed build tree; require matching source, step, clean
non-exploratory primary scope and passing complete gates. Keep test IDs,
source path/function/line, observed node IDs, result and report paths
as recorded. Do not invent missing trace links or case outcomes.
Build-root artifact paths resolve in the same pinned build commit as
the generated index, not dev. Source-only previews have no observed data.
An absent/incompatible manifest or verification file yields explicit
unavailable status, not a pass. No manual evidence registry.

Hugo retains the exact-source join; separately link the accepted baseline
manifest and verification data from the published build revision with its
own source identity. Never render historical cases as current observed
results. Reuse existing modeling evidence and generated baseline metadata;
no CAD or historical republishing to render documentation.

## Acceptance

- Actual S103 baseline and newer source-only revision remain distinguishable.
- Verify missing, stale, exploratory or incomplete evidence cannot be
  presented as a qualified baseline; no false matching observed cases.
- Every advertised report/trace path exists in the same build tree;
  missing historical traces stay absent. Preserve accepted evidence bytes.
- Test publication idempotence and immutable tree boundary, independent
  verification/Pages checks, source-only generation and actual Hugo preview.
- No claim of independent agent benchmark; the existing six-task rubric
  remains unexecuted until independent agent sessions are available.

## Actual S103 preview and refinement

Candidate 50529191, Pages run 47575134557, artifact 15956460752: 238
unique formal records, 546 observed cases and 546 retained report paths;
zero trace links in the accepted pre-#505 S103 inventory. Its source is
34a58bbc, not the current developer revision. No historical trace was
inferred from nearby files. The first prefix-based result projection had
a 1,322-byte root but a 16,364-byte Box shard, and its largest shard was
20,913 bytes. That is excessive for a developer who knows one TEST ID.

Use one small directly addressable record per logical test instead of
embedding case bodies in prefix indexes. Prefixes become discovery-only
pointers; this avoids duplicating the case payload and allows a known-ID
lookup in one read. The separate read-only preview records the pinned
build SHA in preview.json; permanent paths resolve inside the same build
commit, preserving publication idempotence. Validate all records against
the real inventory again, then qualify the final candidate.
