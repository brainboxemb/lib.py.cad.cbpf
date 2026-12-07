# Change 0272 — Activate independent history through version control

Issue #590. This is the second deployment phase of Change 0271, superseding
the opt-in repository-variable instructions in the original history migration.
Maintainer direction 2026-12-07: no manual workflow dispatch or repository
administration. Existing owner-authorized requests are the maintenance entry
point. No public CAD, runtime, qualification gate or step change.

## Contract

After the existing stable and development history indexes have been
bootstrapped and verified, permanent Pages for main/dev always projects
current content only. Test Pages and read-only PR validation retain their
existing scopes. The independent append workflow remains trusted-main only;
it still validates the exact accepted source/evidence and indexed history.
Dev archive dispatches only after creation of a new immutable snapshot.
Stable dispatch still requires successful exact primary publication and a
changed milestone. Existing full-lane rejection on indexed history, ref
leases, ownership scopes and immutable history records are unchanged.

Remove the temporary repository-variable dependency from all five workflows
rather than adding another flag or granting repository administration.
Owner-authorized bootstrap, append and current requests continue to route
only exact allowlisted arguments, using the existing actions:write job.

## Deployment and acceptance checkpoints

1. Merge and settle the qualified trigger delivery (#605) on stable main.
   Verify current stable and dev source tools support separate scopes; wait
   only for existing full-lane publication jobs to settle.
2. On issue #590 dispatch bootstrap main and dev through the existing
   dispatcher. Verify successful jobs, the index records and every original
   step/redirect tree identity at the exact published refs. Do not merge this
   activation candidate until both lanes are indexed and no legacy full-lane
   job is in flight.
3. Qualify the exact candidate (all primary gates, independent module and
   actual Pages/history proof); merge through owner policy on main. Verify
   permanent stable publication. Request current Pages on main and dev;
   record both history tree IDs before/after, current document scope and
   actual elapsed stage times.
4. Synchronize exact activation conditions, request routing and regression
   tests to dev at the next compatible modeling boundary. If a new accepted
   dev step arrived during migration, explicitly append its exact snapshot
   through the owner request in order. Never regenerate an old step to
   compensate for a missed trigger. Do not block S116 or mutate its archive.
5. Verify the next new acceptance triggers independent history without
   causing the regular Pages pipeline to generate historical Markdown or
   render historical HTML. Keep explicit full-history maintenance separate.

This candidate does not itself constitute production bootstrap evidence.
No manual variable or admin operation remains after activation.
