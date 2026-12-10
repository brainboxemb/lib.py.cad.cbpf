# Change 0392 — Remove test-to-test runtime imports in a bounded pilot (I055)

Issue: #889. Infrastructure track #374, P1.

## Reason and design impact

The I051 inventory contains 45 legacy CAD modules; 34 import the runtime
workspace helper from the parameter test module, and 33 import its
command query helper. The shared fixtures already provide the same workspace
construction and query behavior. The legacy directory requests the same
session-scoped runtime batch through its existing autouse fixture.

Remove that dependency in two modules without adding infrastructure or
changing the runtime session, test boundary or qualification scope.

## Ordered work and acceptance

1. Confirm current DEV, nonoverlapping PR paths and the six existing
   primary cases (one modeled thread and five datum through-cut cases).
2. In `test_modeled_thread_native.py` and
   `test_cardinal_datum_through_all_native.py`, use the existing
   `native_case` and `native_query` fixtures instead of importing private
   helpers from another test module. Pass the query callable into the
   existing datum geometry verification helper. Keep all evidence directory
   names, command calls, parameter edits, independent geometric expectations,
   session lifetimes and trace writes unchanged. Do not remove the legacy
   autouse fixture or change the parameter module.
3. Review the exact code diff and qualify the affected CAD cases using the
   existing draft selection mechanism. Verify their exact identities and
   existing evidence paths. No new test or new runtime strategy.
4. Qualify on current DEV before integration through the owner policy.
   All eight primary JUnit sets must match with no path or layer mapping.
   Compare model selection, 770 observed CLI launches, runtime identity,
   all linked and diagnostic outcomes and composition evidence. Verify
   permanent and Extended results before closing the change.

The remaining dependency cleanup is separate. This pilot does not claim
a speedup and does not change S136 or accepted snapshots.
