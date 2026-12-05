# Change 0199 — Exact-ref shallow Pages checkout pilot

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

## First real preview (333fca10)

- Independent module workflow 47541751610 green. Focused primary failed only
  formatting of a new test assertion; apply the exact Ruff diff before native.
- Pages 47541751815 green, 121 s end to end (previous 302 s). Initial Git
  fetch 0.64 s; exact-ref/bootstrap 17.2 s, 103 refs, 167 required source
  commits of which 83 fetched. Combined fetch ~18 s versus 203 s (~91% less).
- Independently CRC-checked both actual preview ZIPs. All 2,495 historical
  HTML pages and 2,489 legacy redirects byte-identical. Same 5,205-file output
  count; only the two content-hashed search asset names differ. Search route
  set identical (64); only dev landing source-revision metadata differs.
  No new stale or unavailable historical source markers. Candidate preview
  is source-only on this draft because its focused run failed formatting;
  repeat with passed qualification evidence before declaring equivalence.

## Extension to permanent renderer after successful preview

The second focused primary (47542114678) and Pages preview (47542114593)
also passed. Historical output and accepted-source inventory equivalence
allow the same fetch bootstrap in the permanent dev renderer. The original
stable main implementation remains unchanged until reviewed promotion.
Refresh the gh-pages publication parent with depth 1, keep its non-force
push, and prove two consecutive publications from a true shallow checkout
preserve the exact preceding gh-pages commit. Also prove optional published
PR source resolution uses the exact candidate commit without fetching its
branch. Final full primary and rendered preview remain mandatory.

Number corrected from provisional 0198 to 0199 to avoid the concurrently
owned modeling Change 0198 (#478).
