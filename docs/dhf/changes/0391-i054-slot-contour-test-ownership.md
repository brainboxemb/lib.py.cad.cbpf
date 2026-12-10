# Change 0391 — Slot and rounded contour test ownership (I054)

Issue: #887. Infrastructure track #374, P1.

## Reason and design impact

The flat slot and rounded contour modules combine public profile validation
with authored models translated into SolidCraft commands. The tests do not
require a running CAD system. Place each function at the source boundary
that proves its existing assertions. Preserve combined authoring/translation
proofs; do not rewrite them as isolated IR tests.

## Ordered work and acceptance

1. Confirm current DEV, live PR ownership and the I051 accepted JUnit cases.
   The three modules contain 26 cases in sixteen functions.
2. Move the authored-only curved-slot cases and the straight slot degeneracy
   case to `tests/unit/frontend/test_slot_intent.py`.
   Specifically, five curved-slot functions cover seven cases and the one
   straight-slot function covers three cases. Move the three rounded contour
   authored-only functions (five cases) to the existing planar primitive
   unit module.
3. Move two curved-slot and four straight-slot translation functions
   (ten cases) to `tests/integration/source/test_slot_translation.py`.
   Move the rounded contour name and fillet command binding function (one
   case) to the existing primitive translation module. Keep exact parameters,
   independent geometry expectations, command values and diagnostic checks.
4. Add concrete descriptions, remove the three flat modules, and review
   all original function blocks and decorators. These functions have no
   explicit TEST/VER markers; do not add new claims.
5. Execute cheap draft feedback and compare all eight full JUnit reports
   after fifteen within-unit and eleven unit-to-integration mappings.
   Preserve the 2,934-case total, all other outcomes, model selection,
   verification relationships, runtime and composition evidence. Qualify
   on current DEV before integration through the owner policy; verify
   permanent and Extended evidence and record it in the central plan.

No product, measured CAD scope, test infrastructure, gate or snapshot change.
I052 and I053 have disjoint paths. Refresh live PR ownership before Ready.
