# Change 0228 — Atomic test slot publication

Approved scope #525, independent implementation checkpoint following the
documentation projection contract in #534. The existing PROutput publisher
remains the only authority for the pr-output label and qualification artifact.
No new claim mechanism, no CAD execution, no change to product or archive.

## Work plan

1. Stage complete build trees using a temporary Git index and commit-tree,
   preserving the previous tip as parent and reusing an unchanged tree.
   Keep the existing default build/pr behavior.
2. Add an explicitly selected migration path that stages the exact same
   evidence commit for build/test and compatibility build/pr, and stages
   doc/test with that evidence identity. All three are pushed together with
   atomic Git push and exact leases after rechecking the live claim and
   all observed target refs. Reject divergent existing test/build/pr tips.
   No force rewrite: each new commit descends from the observed tip.
3. Exercise bootstrap, identical publication, claim loss, conflict,
   failed projection, stale ref and atomic push rejection against a local
   bare Git origin. Legacy tests remain unchanged.
4. Integrate the existing read-only Pages test lane projection as the
   document staging callback after #534 is accepted; validate owner,
   source and build identities and use trusted main code. Activate only
   through the existing shared PR output workflow after reviewed main
   integration. Do not fetch or execute code from the candidate PR.
5. Prove a real claimed PR, release and conflict on the live repository;
   retire compatibility only after Pages consumes doc/test. No claim,
   build/test or doc/test branch is created by this implementation PR.

This checkpoint prepares the transaction; the existing workflow uses the
legacy mode until the projection and trusted publisher cutover are qualified.
No new modeling milestone or change to accepted S107 evidence.

Initial local Git integration evidence: independent Pages module run
47645744668 passed 112 tests (8 skipped), and focused primary run
47645744646 passed. Since each replacement stages a complete new tree,
fetch only the previous commit/tree metadata (blob:none), reuse duplicate
tip fetches, and use a non-thin atomic push as in the existing Pages
publisher. A fresh shallow-checkout regression must prove a removed old
artifact blob is not downloaded. No change to claim or activation policy.

## Integration after #534

The accepted generator is now available on dev at 00b3e485. Consolidate
#537's exact reader/publisher payload into this review to avoid redundant
full qualification. Bind SiteGenerator's test lane to the staged evidence
commit, not an already published ref. The test projection manifest records
the exact owner.json, build/test identity, trusted renderer and actual
current base (if claimed). Copy controlled candidate source only from the
exact tested merge when available; absence is explicit. Recheck renderer,
base, claim and target identities before the atomic push. The existing
workflow remains in legacy mode until reviewed trusted main activation.
A real local Git transaction must exercise the actual generator, not only
a fake projection callback, including stale base and release.
