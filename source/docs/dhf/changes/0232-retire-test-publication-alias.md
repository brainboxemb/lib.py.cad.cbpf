# Change 0232 — Retire the shared test publication alias

Approved #525 follow-up. Begin only as an unactivated candidate. Merge is
blocked on successful document-only site deployment, actual exclusive
claim and release with matching build/test/doc/test, and synchronization
of #538 infrastructure to dev. Do not remove any immutable historical
source, snapshot, or evidence commit.

The final shared test publisher always stages build/test and doc/test
together under the existing single pr-output claim. Remove the optional
legacy writer and its environment flag. Active preview/legacy read-only
generation uses build/test, not build/pr; update active requirements and
tests to the same contract. Production Pages always consumes doc/* after
the cutover proof; retain the existing read-only candidate rendering for
PR checks, with no CAD in Pages.

The previous build/pr ref is a frozen compatibility reference until every
live reader has migrated and its last tip is proven reachable from
build/test. Deleting that reference is a separate verified cleanup, not
a destructive part of the recurring publisher. Retain the old commit URLs
and historical source unchanged.

Qualify actual local Git atomic bootstrap, unchanged output, replacement,
claim loss, failed document push, stale/moved refs, and frozen alias
isolation. No geometry, API, runtime, or modeling step changes.
