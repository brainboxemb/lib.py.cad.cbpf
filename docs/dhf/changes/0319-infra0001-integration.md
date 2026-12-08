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

## Qualification criteria (fixed I001 scope)

| ID | Acceptance | Verification |
| --- | --- | --- |
| Q01 | Ordinary software integration publishes exact-source evidence, no tag | Local Git remote publication tests; permanent DEV run |
| Q02 | Markdown report does not qualify CAD or archive | Existing event classification and merge workflow checks |
| Q03 | Changed active_step qualifies and archives once, ordered, with exact source/evidence | Common revision tests, archive local Git tests, workflow guards |
| Q04 | Failed or incomplete qualification cannot publish/accept | Negative evidence tests and archive gate tests |
| Q05 | Repeated publication does not move accepted tags | Local Git remote idempotency tests |
| Q06 | Historical S125 tag and accepted evidence tree remain byte-identical | Compare Git object identities before/after permanent DEV delivery |
| Q07 | Active root without step.txt uses ci.yml | Common layout tests and full primary qualification |
| Q08 | Historical marker and directory layouts remain readable | Existing common/archive/Pages regression suites |
| Q09 | Branch-owned build request remains applicable only in its scope | Existing selection tests; no unrelated selection rewrite |
| Q10 | Current evidence and historical evidence use distinct exact-source paths | Publication and verification-link regression tests |
| Q11 | Pages and agent links resolve to appropriate qualified source/evidence | Pages module and preview, published agent/Pages smoke after integration |
| Q12 | Existing product contracts and primary inventory unchanged and all gates green | Full primary run, original test inventory comparison |

Observed run 48054124911: eight independent modules passed; primary qualification
failed static formatting, which prevented native execution and caused missing
observed API evidence. Pages run 48054124957 failed in publisher and preview
because the newly imported common module was not installed in the narrow
workflow entrypoints. Repair those actual entrypoints and formatting; do not
relax the API evidence assertions. Recheck full qualification.
