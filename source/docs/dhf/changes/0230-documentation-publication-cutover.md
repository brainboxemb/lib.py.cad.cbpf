# Change 0230 — Documentation publication cutover

Approved #525. The accepted read-only projections #534 and atomic test
publication/reader #536 are ported at their exact accepted file identities
to a temporary branch based on stable S107 main. No modeling step, runtime
or API promotion; S108 continues independently on dev.

## Implementation and acceptance

- Share the isolated Git snapshot staging and exact ref lease mechanism
  between stable/development documentation and the existing PR publisher.
  Publish only stale/missing doc/main and doc/dev, using the existing
  trusted source/evidence reader and existing SiteGenerator. Compare
  source/build/renderer identities before publishing. Retain the dev plan
  dependency for the main projection, as in the accepted site contract.
- Reuse the one existing shared PR output workflow as a callable job in the
  main Pages workflow; it refreshes the atomic build/test + doc/test +
  compatibility build/pr slot. The existing label remains its sole claim.
  Callable execution must not dispatch another Pages run. Both entry paths
  share the existing concurrency guard. Install trusted dependencies only.
- Main Pages dispatch refreshes stable/dev documentation and the test
  slot, then renders only exact doc/* inputs in a separate read-only job.
  Fetch the previous gh-pages tip only for existing history reuse. Existing
  PR previews use the old read-only rendering until live cutover proof.
  Keep explicit legacy fallback for Pages rendering during migration; it
  does not disable atomic test-slot publication.
- Validate missing/stale/changed inputs, idempotent refresh, actual Git
  branch isolation, exact-head/base primary and Pages checks before merge.
  After trusted main integration verify actual doc refs, site deployment,
  claimed PR and release. Retire build/pr compatibility only in a later
  reviewed change after all consumers are migrated.
- No new CAD run inside documentation/Pages jobs; existing repository
  qualification policy remains unchanged. Do not copy S108 or modify
  immutable milestone evidence. Synchronize infrastructure to dev through
  a reviewed maintenance PR, not a product promotion.
