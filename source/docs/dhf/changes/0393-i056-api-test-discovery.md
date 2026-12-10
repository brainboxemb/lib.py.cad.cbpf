# Change 0393 — Find test files for a public API change (I056)

Issue: #891; test infrastructure program #374.

## Reason and design impact

A developer needs to know which existing test file owns a changed API
behavior, not merely which test directory to search. Reuse the advisory
impact query from Change 0127 and the existing verification relations.
The accepted I055 evidence in build commit
`5b0dfa12180d21a1d7b40c9ae360e5ca183852de` contains the exact Box
API, specification, verification and test records.

## Ordered work and acceptance

1. Confirm DEV, the adopted evidence tree and nonoverlapping PR paths.
2. Review the existing impact query and read its actual retained inputs.
   The Box API has two explicit and five family-associated test functions.
   SPEC-BOX-DIMENSIONS explicitly identifies the public and direct IR
   rejection matrices (30 cases each).
3. Extend the existing developer guide with the API ID and specification ID
   commands, actual test paths, expected selection boundaries and the
   distinction between running an affected test and editing its expected
   result. Show the limitation of a shared implementation change.
   Explain how the source identity and adoption receipt relate.
4. Review the document against the actual source and evidence, check all
   introduced links and commands, and use the existing documentation-only
   PR classification and owner merge policy.

No new registry, command, report, selection rule or test obligation.
No changes to production code, generated evidence or accepted snapshots.
