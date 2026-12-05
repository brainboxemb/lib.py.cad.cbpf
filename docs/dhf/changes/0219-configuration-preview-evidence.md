# Change 0219 — Complete Configuration preview evidence

Complete the already approved Change 0188 / #458 reader task, after
the DHF/Pages payload was delivered through #469 without modifying the
accepted S97 product tests. The original, successfully qualified two
screenshot commands were not carried into the subsequent modeling steps.

## Current observation and scope

S104 source b18e0187 retains the authored Configuration guide and the
existing saved-row geometric assertions in
tests/integration/forge/test_configuration_native.py. Published build
29572fd6 contains no Configuration PNGs. The current reader already
requires both preview-medium.png and preview-small.png from exact
qualified evidence; therefore it correctly shows no native pair.

Reapply only the original #458 screenshot block immediately after the
existing independent size-table checks for Small and Medium. Retain the
existing restored Medium preview.png convention. No geometry, public
API, expected values, test identities, session lifecycle, renderer or
runtime changes. The two captures reuse the same native session; no
additional CAD launch.

## Work plan and acceptance

1. Compare the original qualified #458 block against current source;
   restore it without changing unrelated assertions or parameters.
2. Run the existing targeted Configuration case; inspect both 720 x 540
   PNGs and matching geometry and trace artifacts. The targeted result
   is exploratory, not formal acceptance.
3. Coordinate this product-test evidence addition with the next
   modeling milestone. Do not merge this draft onto archived S104
   independently or republish its immutable evidence. The modeling owner
   retains step numbering and full primary qualification.
4. After the compatible acceptance, check exact source/run provenance
   and actual current Hugo output, including both native PNGs. The
   trusted main renderer adoption remains a separate reviewed delivery.
   Never substitute an illustrative diagram for actual screenshots.

This is completion of the already approved presentation scope, not a
new product test contract. Keep #458's original branch for audit.
