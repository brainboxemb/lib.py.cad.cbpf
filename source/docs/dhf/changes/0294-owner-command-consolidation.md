# Change 0294 — One trusted owner-command workflow

Refs #622, approved CI simplification. Preparation on merged S121
infrastructure b0a2992b; combine with Change 0293 for one qualification.
Require #630 permanent maintenance success before opening the combined
candidate. No modeling step.

Move the existing non-PR owner command dispatch job from build-request.yml
into merge-policy.yml. Preserve every supported command and target,
including the consolidated maintenance contracts operation. Require both
the event actor and comment author to be the repository owner. No checkout,
candidate code, artifact or write-content permission in the command job.
Keep merge and permanent qualification jobs byte-identical; only actual
owner merge commands share the existing serialized merge-caller group.
Unrelated comments and explicit issue requests use a unique comment group,
so cannot replace pending merge requests via shared concurrency. Delete
unreachable legacy dispatch after the exhaustive case (all arms exit).

Move existing dispatcher tests to the new workflow reference, retain
injection/invalid command cases and add legacy all-steps/maintenance routes
and concurrency isolation assertions. Update module watch and trusted
policy documentation. Default MAIN remains authoritative until normal
reviewed promotion; actual command dispatch and merge recovery after
cutover must be demonstrated. No direct merge or change of required
qualify-read-only context, no weakened gates, no snapshot changes.
Retain permissionless PR claim notifier as an intentional security
boundary; target seven workflows instead of forcing six by erasing it.

## Preparation evidence

Direct source readback confirms original merge and qualification job
bodies are byte-identical. The exact extracted dispatch script was
executed locally with a fake gh command: 12 valid route cases and 13
invalid/injection cases passed, without real GitHub requests. The
canonical development-policy document records the new command ownership;
leave .github/merge-policy/README.md unchanged because it is not in the
frozen maintenance path allowlist. Do not broaden that allowlist solely
for a redundant documentation update. Full repository and live MAIN
cutover validation remain required.
