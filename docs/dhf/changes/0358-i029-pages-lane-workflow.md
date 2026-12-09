# Change 0358 — Declarative Pages lane workflow

Issue #782; parent #374. Baseline DEV f3ee37c8. Independent of I028.

## Design

Move four multiline shell programs for document generation, document
publication, lane rendering and lane publication into the Pages module.
Use the existing preparation, projection, composition, rendering and
publication APIs. Retain all scope guards, exact source/document SHA
outputs, expected reference JSON, artifact paths and failure semantics.
Keep read-only selected-lane execution separate from trusted-main
publication. No workflow event, permission, checkout or dependency
installation change. The hosting refresh and pre-checkout notifier are
separate work packages; the latter must not execute untrusted code.

## Ordered acceptance

1. Extract the four operations, retaining the current/full scope and
   required history markers. Validate output identities and do not
   publish a lane with absent or inconsistent scope.
2. Test operation arguments, rejection before publication, and exact
   workflow routing and outputs offline. Retain existing underlying
   publisher tests and read-only Pages rendering checks.
3. Run affected module and primary draft/Ready checks. Review the
   actual Pages browser and lane proofs. The PR must not execute live
   write operations; permanent activation requires reviewed promotion.
4. Integrate through the current merge policy without a milestone change.
