# Change 0282 — Body naming and edge authoring test ownership

Refs #374 (T09). Accepted S117 dev 230e0135. Independent of the
consolidated #616 and S118 #619 changes. No modeling step allocation.

## Scope and design impact

Move five frontend body-name/root tests, three frontend selector validation
tests and seven frontend edge modifier tests from flat legacy unit files
into three owned frontend modules. Retain all mixed translator, scripted
backend, native-provenance and fixture-dependent tests at their original
paths. Only import ownership, module descriptions and function
Given/When/Then descriptions change; keep decorators, names, inputs and
assertions verbatim. No production, test selection, semantic marker,
runtime, API or archive changes.

## Ordered acceptance

1. Read full source and check live PR paths. Review each moved function's
   dependency closure; preserve mixed witnesses without splitting assertions.
2. Compare exact original function/decorator blocks after stripping only
   the newly added docstrings; no duplicate/lost function.
3. Focused source qualification, then compare full primary JUnit identities
   after explicit function path mapping (15 functions, expected 31 unit
   cases); preserve all other outcomes, VER evidence and composition.
4. Review inventory documented +15 / legacy pending -15. Incorporate at
   a compatible new modeling boundary after combined qualification; never
   merge onto a frozen milestone or delay S118.

## Refresh after I008

Refresh this existing T09 candidate on DEV dded55b9. Preserve the later
mixed body-name witnesses using ExecutionContext and SolidExecutor.
The five moved frontend functions remain unchanged. The other six
candidate paths retain their original scope. Under the current I001
integration policy, ordinary test-only DEV qualification does not advance
or replace the accepted modeling snapshot. Coordinate integration with
S130; retain draft status until the refreshed candidate is qualified.
