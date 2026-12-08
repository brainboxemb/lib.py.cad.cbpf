# Change 0319 — I001: ordinary integration and explicit step acceptance (#675)

Maintainer direction 2026-12-08. Independent infrastructure workstream.
No modeling milestone; ci.yml retains the existing step identity and
build.yml retains its branch binding. Remove duplicate step.txt only
from the active root, as subsequently approved.
Supersedes the previous I001 performance scope (#672), which remains parked.

## Contract
A functional step is offered by the intentional change of ci.yml
active_step in the integrated revision relative to its first parent.
Historical parent revisions use their original marker.
The existing ordered archive and exact-source verification still apply.
A qualification of an unchanged marker is ordinary integration, not
a request to create or replace a snapshot. Explicit archive recovery
continues to require exact accepted source/evidence.
Do not infer acceptance from a green build or an untagged marker alone.

Preserve accepted step evidence at its existing path on build/dev and
build/main. Publish ordinary qualification evidence under current/
in the existing build branch; Git commit identity pins the exact
source and evidence even as the current view advances. Never present
current evidence as historical step evidence. Preserve full qualification
and source/target race checks. No new Git lanes, root settings or
workflow files. Branch-bound build.yml remains intentional.

## Ordered work
1. Add regression cases for ordinary software integration after a
   frozen step, unchanged historical files/tags and exact-source evidence.
2. Decouple publication intent from archive scheduling; verify first-parent
   marker change, existing accepted step, ordinary revisions and recovery.
3. Review all downstream readers (extended, Pages, agent, history) and
   ensure current evidence cannot be mistaken for an accepted snapshot.
   Keep the existing independent extended verification behavior.
4. Qualify affected modules and full primary candidate; confirm exact
   integrated source and permanent acceptance without a new S-step.
5. Record the actual I001 outcome, including remaining gaps, in the
   separate post-integration report. No retroactive tag changes.

## Limits
Initial implementation will be reviewed against existing readers before
merge. No performance work, no product changes or promotion to main.
The marker-change signal and current/ evidence layout are implementation
decisions for review, not new maintainer-approved configuration schemas.

## Scope amendment — maintainer 2026-12-08

Remove the redundant active-root step.txt. ci.yml active_step is the
single authoritative milestone identifier for new revisions. Preserve
its existing schema and selection, and keep historical step.txt and
legacy directory readers intact. Do not edit archived trees. Introduce
shared reading logic before deleting the active marker; migrate Git
readers, workflow shell callers and tests, then prove old/new layout
compatibility. No new configuration file. Determine step acceptance
from the change in active_step, not the presence/removal of step.txt.
The migration itself must not create another S125 snapshot. Coordinate
S126 rebase so it does not reintroduce the removed marker.

Initial regression CI run 48050477953: build owner 217 passed, 2 skipped,
1 failed as expected (publish does not yet accept the explicit intent).
Static format also failed on the new regression test; correct it.
