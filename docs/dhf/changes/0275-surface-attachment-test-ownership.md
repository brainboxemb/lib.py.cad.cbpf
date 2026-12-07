# Change 0275 — Surface placement and attachment source-test ownership

Refs #374 (T09). Accepted S116 source a0ad4a9671e7a16ed09b910b6077c0315fe8f391,
snapshot 516e7a0a8566bd3cfc1756946e321bea00ebd79c; current dev completion
review aad0a931. No CAD behavior or backend architecture change.

## Objective and impact

Move the five offline `test_surface_placement.py` functions and six pure
authoring/neutral-intent functions in `test_attachment.py` to unit/frontend.
They prove explicit frames, immutable owners, independent numeric placement,
alignment and rejection behavior without a runtime. Add precise function
Given/When/Then descriptions only. Retain the existing cross-boundary
`test_attachment_axis_and_native_binding` in its legacy module until a
separate neutral adapter-input review; do not disguise a frontend-to-backend
command test as a frontend unit. No test ID, parameterization, assertion,
expected value, scope, runtime or qualification configuration change.

## Plan and acceptance

1. Inspect both modules, existing frontend ownership rules and concurrent
   modeling PRs. Record old/new module paths; preserve every original test
   function body verbatim apart from the added docstring.
2. Keep the one mixed translator test and its exact body on the old path;
   only trim unused imports. New files have no backend or engine imports.
   Confirm normalized identities: five surface functions and six attachment
   functions move, one mixed function stays, no duplicate or lost test.
3. Run cheap source gates and review inventory. Compare retained baseline
   and candidate exact node/outcome inventories, semantic links and primary
   native membership after the reviewed path-only mappings. No new native
   tests or test removal. Full combined qualification occurs in a compatible
   modeling milestone; do not republish frozen S116 or merge this
   test-software PR onto an archived step.
4. Keep #597 audit independent; no production implementation edits or
   requirement/VER linkage invented by this ownership migration.

Expected change: documented functions +11, legacy-pending −11, equal collected
unit count and all other scopes unchanged. This is a reviewable ownership
migration, not a measured runtime speedup.
