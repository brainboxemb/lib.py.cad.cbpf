# Change 0253 — Reuse verified native observations in tests

Refs #374 (T10), accepted S111 source
`75fdccac00035dc041c6128b2e07b7be7781937a`,
working base `da17dcde881fbe34f08d87d6a70ab0acc036af87`. Independent of #571.
No new modeling milestone is allocated.

## Objective and design impact

The retained permanent S111 artifact 16000458935 contains, in each
of the two combined shell selector cases, 14 consecutive identical
model.faces requests and responses with no intervening geometry edit.
Keep a representative positive live _resolve_face call and the
ambiguous-floor live rejection. Reuse a single explicit current topology
observation for the other nine positive and three absent-face selectors
through the existing _select_face method. All fourteen outcomes and
diagnostic codes remain tested against real native topology. This
removes eleven read requests per variant, not thirteen: two live calls
are deliberately retained. No production cache, new abstraction or
backend contract change.

The two documented assembly cases, relative assembly case and two saved
component parameter-scope edit states each measure the same geometry
twice. Return the original measured sequence from the existing geometry
verification helper, preserving the original evidence order and values;
serialize that verified measurement rather than measuring again.
Retain all assertions and new observations after each edit or reopen.

## Ordered work and acceptance

1. Inspect current source and replay the retained request/response pairs.
   Confirm the 14 identical shell responses in each initial phase and
   five identical measure pairs. Keep all other reads, including earlier
   production selector queries.
2. Apply only test-local changes and configure cheap source feedback.
   Preserve test IDs, counts, assertions, all positive/negative outcomes,
   independent coordinates, evidence filenames/schema and native scope.
   Expected reduction: 22 model.faces and five measure requests.
3. Run focused source checks before full primary candidate qualification.
   Compare JUnit identities/statuses, semantic/evidence links, exact
   remaining command sequences and unchanged saved geometry observations
   against S111. Do not equate fewer calls with measured wall-time speedup.
4. Keep accepted S111 immutable. Coordinate inclusion with a later
   compatible milestone alongside independent #571, not a standalone
   software merge on frozen S111.

No new fixtures, production changes, public API changes, selection policy,
or additional tests.
