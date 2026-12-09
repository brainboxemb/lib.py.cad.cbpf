# Change 0357 — Declarative history workflow

Issue #778; parent #374. Baseline DEV d99a63fb. Independent of I027.

## Design

Retain independent read-only preparation, trusted MAIN publication and
bootstrap, exact source/evidence identities, selected history append,
and all current verification. Replace six multiline run programs with
existing module commands. Pass the step to the existing bootstrap parser
so a nonempty step remains invalid. Use two explicit current history
validation commands for MAIN and DEV, followed by the accepted snapshot
render. The hosting refresh is one warning-only command owned by Pages,
which can also serve the current Pages publisher.

Use the existing source dependency helper once per job with the five
declared Pages owners. The trusted jobs execute the exact selected
trusted checkout; read-only PR validation cannot publish. Do not merge
jobs, change permissions, create another dependency manifest, or alter
accepted history.

## Acceptance

1. Verify command wiring, bootstrap rejection and warning-only hosting
   refresh with focused tests; retain existing independent module checks.
2. Run actual history migration/append simulation, accepted snapshot
   render and the primary draft feedback. Measure setup cost.
3. Full Ready acceptance on the exact current DEV; actual historical
   append remains tied to a legitimate new milestone. No new archive or
   modification of an existing accepted step for this change.
