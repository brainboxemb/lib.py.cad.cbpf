# Change 0391 — Complete independent TEST production

Maintainer approved 2026-12-10; refs #873, #868, #869, #846 and Change 0242. The MAIN presentation backport #872 is superseded.

## Design impact

TEST must generate both its documentation projection and its static Hugo site from the exact tested PR merge checkout. MAIN owns only trusted orchestration and publication. A claim notification is a wake-up, not a source of authority. Preserve the existing exclusive claim, exact qualified evidence (including failed qualification), independent lane namespace, atomic build/test and doc/test replacement, stale-input guards and immutable history. No CAD execution or new permanent refs.

## Ordered work and evidence

1. In a read-only trusted checkout, resolve the live claim and collect validated qualification evidence. Stage an immutable evidence commit without publishing it. Transfer only its exact Git objects and the trusted identity record from this preparation job. Pin the build/doc target tips and the claimed base. For waiting, unclaimed or conflict states, select a trusted status-only renderer; for published evidence select its exact tested merge SHA.
2. In a separate read-only job without persisted checkout credentials or secrets, check out that renderer revision. Import the prepared evidence, check its identity and base, generate the projection and render TEST using that checkout's own tools and Hugo project. Return data and static files only.
3. In a fresh trusted checkout, download the trusted preparation artifact separately from the candidate output. Recheck the claim and target/base identities; accept only the matching projection and safe lane-scoped data and static files. Atomically advance build/test and doc/test with the existing leases. Publish TEST through the existing static publisher, including the legacy redirect namespace. Never import or execute candidate code in a write job.
4. Exercise real-Git publication, claim/base/target movement, absent or invalid candidate output and isolated workflow permissions. Prove a candidate-only template change survives the entire publication chain. Verify MAIN and DEV site tree identities before and after the live proof. Do not claim independence on a source-only preview.
5. Activate the reviewed trusted orchestration once through the existing MAIN merge policy (no DEV product promotion). After activation, future TEST renderer changes require no MAIN update. Retire the obsolete trusted candidate projection path only as part of the verified cutover. Keep the #846 claim and coordinate its refresh against the current DEV baseline.

Status: approved correction; implementation and qualification pending. The live TEST site still uses the former trusted MAIN rendering path.
