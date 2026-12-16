# Signed rectangular row feasibility

Research for #947 / #948 / #1106, not a change to the public API or a numbered step. Do not merge this branch. See the [decision witness in the functional reconciliation](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/bb93fe6a89bda6ee02a92eaaa4637fc80e4873e9/docs/notes/research/solidcraft-input-matrix-reconciliation-s178.md#30-r4--bounded-executable-decision-witness-r01r02r12r15r19-c10c11c14). Pin the existing S178 DEV source and SolidCraft 0.61.0. Twelve direct command cases compare body, applied bore, sketch and linked occurrence rows under negative/positive saved parameter edits, right/center reversed/grid layout and count shrink/grow. Assert physical stations, unchanged seed and receiver, volume and surviving sketch/occurrence IDs. No public model validation, product sources, qualification gates or runtime versions are changed. Only the branch-local research test is selected. Zero spacing, omission and circular/path modes remain separate questions.

## Source-level OO consistency witness — seed validation

This second request is deliberately source-only, on the same research branch and
accepted S178 product source. The existing public Shape and Sketch rectangular
pattern contracts both forbid omission of the original. The source review shows
that Shape checks every alignment/reversal during model definition, while
RectangularPatternIR only rejects the odd-by-odd centered case. The sketch
executor rejects the other cases after binding observed curve identities.

The new frontend research matrix tests the same already documented prohibition
for eight positive-pitch layouts in each domain, eight signed sketch literal or
parameter layouts, and two valid generated-member controls. These are independent
literal physical seed indices, not values calculated by the implementation under
test. It requests unit feedback only. Preserve previous direct CAD evidence at
exact head 32af0ce5399ba1179528819e5e01f48f4f78b44a, run 49643257105; no prior
CAD result is overwritten or reinterpreted. Expected failures are evidence of
an existing validation boundary inconsistency, not an accepted qualification
result. Do not merge this branch or weaken the tests to obtain a pass.
