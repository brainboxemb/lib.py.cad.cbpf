# Change 0358 — Declarative Pages lane workflow

Issue #782; parent #374. Baseline DEV f3ee37c8. First four operations independent of I028; hosting reuse follows I028 integration.

## Design

Move four multiline shell programs for document generation, document
publication, lane rendering and lane publication into the Pages module.
Use the existing preparation, projection, composition, rendering and
publication APIs. Retain all scope guards, exact source/document SHA
outputs, expected reference JSON, artifact paths and failure semantics.
Keep read-only selected-lane execution separate from trusted-main
publication. No workflow event or permission change. Retain the lane checkout and
installation boundaries. After I028 integrates, reuse its warning-only
hosting refresh. Extract the notifier validation into a standalone
standard-library entry point from a sparse checkout of the exact trusted
workflow revision. Only a genuine successful notifier may proceed to the
full trusted main checkout and dependency installation; no candidate
source is executed. Keep the existing fresh main check in the publisher.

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
4. After I028 integration, replace the remaining two multiline scripts.
   Verify exact run/attempt identity, paginated notify results, invalid
   and skipped notifications, trust boundaries and warning-only hosting.
5. Integrate through the current merge policy without a milestone change.
