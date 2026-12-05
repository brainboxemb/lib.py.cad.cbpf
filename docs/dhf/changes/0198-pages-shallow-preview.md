# Change 0198 — Exact-ref shallow Pages checkout pilot

Maintainer follow-up to #479 on 2026-12-05. REQ-005/022/023: reduce checkout
cost without changing published content or substituting source for accepted
evidence. Baseline dev de9e848a. Final #481 Pages run 47539634404 fetched
all heads and all tags at unlimited depth (16:02:15–16:05:38 UTC, about
203 s of a 302 s run). Earlier full checkouts took about 5–6 minutes.

## Ordered implementation and acceptance

1. Keep the executable renderer checkout pinned to the tested PR merge.
   Fetch depth 1, no automatic tags. Fetch only main/dev, build/main,
   build/dev, optional build/pr and gh-pages tips, plus snapshot/* tags.
   Do not fetch temporary branches, unrelated tags or gh-pages ancestry.
2. Discover exact qualified-source commit IDs from the retained manifests
   and snapshot index. Fetch any missing required commits in one depth-1
   batch. Never replace a missing source with the current branch; fail the
   pilot explicitly on unavailable required source. A published PR candidate
   may be stale/unavailable under the existing candidate policy.
3. Prove with a real local bare Git remote: omitted branch and unrelated tag,
   exact old source resolution, snapshot tag, optional refs, candidate HEAD
   unchanged, and fail-closed missing source. No CAD.
4. Use this checkout in the read-only Pages preview first. Record actual
   checkout/explicit-fetch time and compare source/evidence inventories,
   history routes, search index and local links with the full-fetch baseline.
   Keep the permanent publisher and its freshness guard unchanged until
   equivalence is demonstrated.
5. A subsequent change may enable the same exact-ref bootstrap for permanent
   publication and make the publisher's gh-pages refresh depth 1. Keep
   non-force push and freshness checks; never rewrite published history.

No product/API/test changes, no snapshot/tag changes, no reduction of primary
qualification. No production Forge or main modification. The current module
selection optimization remains a separate follow-up.
