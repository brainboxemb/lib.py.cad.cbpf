# Change 0340 — I014: reject empty requested test groups

Issue #731, parent #201 and #374 T10. Baseline DEV a1b8b6ceb2f2e55eb16f3e5e99b5f439a2d87e1d, accepted S131. The approved selection contract already requires unknown, unmapped and empty selections to fail closed.

## Defect and design impact

The collection hook checks whether selected items are nonempty before applying the primary/Extended/retired qualification policy. The automatically selected core and smoke groups can keep this set nonempty even when every case in an explicitly requested group is excluded by the scope. In accepted S131, consumer-geometry has only Extended cases and mitcad-feasibility has only retired cases. A primary request for either can pass 79 smoke cases without executing its requested group.

Check every explicitly requested group for at least one collected case eligible for the selected scope, before final filtering. Apply the check only to an actual restricted collection plan with explicit requested and effective groups and an explicit qualification scope. Preserve the existing historical legacy path, conservative escalation to full selection, full Ready/permanent qualification, sharding, ordering, smoke policy, retired exclusion and collection inventory. A group that contains both eligible and excluded cases retains the eligible cases. Explicit core or smoke requests are valid even if the targeted stage is empty. No public API, schema, selection vocabulary, functional test scope, workflow, runtime or modeling step change.

## Ordered acceptance

1. Reproduce the defect against the original hook with real pytest and synthetic test modules; record the exact requested groups and executed nodes. Document this change before implementation.
2. Extend the existing qualification-scope module tests with a parameterized subprocess regression covering unavailable groups (including one of several requested groups), valid core/smoke, partially eligible groups, full primary, Extended/all, legacy and escalated full selection. Verify diagnostics and exact node identities, not merely exit status. Test the original implementation to demonstrate the negative cases fail the new expectations, then the corrected implementation.
3. Run cheap source and module qualification. Keep this independent draft while I011–I013 #724 owns the integration boundary. Refresh against accepted current DEV and perform exact full Ready with identical product cases, selection, semantic evidence and specification output; only new tooling regression cases may be added.
4. Existing governed merge; verify permanent current qualification, Extended, agent and website publication without changing historical trees. Record exact qualification and measured iteration limits. Direct path selection and any smoke policy change remain separate design decisions.
