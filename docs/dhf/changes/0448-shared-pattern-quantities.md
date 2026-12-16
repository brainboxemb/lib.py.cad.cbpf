# Change 0448 — Shared pattern quantities (S179)

Refs #947, audit #1098 R4. Architecture correction within the active
maintainer-directed audit, not functional coverage. Base merged S178
`ab27b3f2249ccef4ba8e72f0461894c03d492b3c`; permanent qualification 49599187217 is independent of this
branch. Reconcile the accepted predecessor and DEV before Ready.

## Existing defect and intended owner

BodyPatternIR (ir/shape.py), RectangularPatternIR/CircularPatternIR
(ir/sketch_pattern.py) and OccurrencePatternIR (ir/component.py)
independently validate initial counts and pitch. The sketch-owned
linear_pitch is also used by material patterns. One neutral pattern
quantity module should own initial original-inclusive count bounds,
grid cardinality, spacing sign and the existing count/extent pitch.
Preserve domain diagnostics, symbolic intent and occurrence literal
normalization. Do not combine source references, pattern ownership,
suppression or result identity.

The SolidCraft body, sketch and occurrence paths use the same scalar
unit roles but different parameter names and source bindings. Share
only the common quantity lowering; preserve all command fields,
including the sketch auto-suppression expression and existing
count_extent encoding. No runtime change or new public syntax.

## Ordered work and exit evidence

1. Extract the common quantity rules, retain the existing 1–500
   original-inclusive counts and maximum grid product, minimum two
   for circular/path patterns, signed sketch legacy spacing and
   positive body/occurrence spacing. Retain the count-one extent
   initial pitch of zero without authoring a zero spacing expression.
   Preserve expression objects, unit metadata, wire structure and
   existing domain-specific source and ownership constraints.
2. Share first-row command quantity lowering where actually repeated;
   keep the occurrence command's observed source binding and sketch
   grid binding distinct. Review exact field values, not just numbers
   of tests.
3. Add a direct neutral cross-domain matrix for count one, valid and
   invalid counts, literal and parameter pitch, signed sketch spacing,
   original-inclusive limits, grid product and symbolic wire/unit
   preservation. Keep current automatic suppression and saved-edit
   tests. Review actual source diff and focused qualification before
   Ready.
4. Full Ready qualification, controlled DEV integration after S178
   permanent acceptance, exact archive and R4 closure review.

No additional distance modes, occurrence extent, linked/nested
occurrence pattern, topology selection or new modeling capability.
R5 remains separately open. Pages issue #1102 is independent.

## Existing-contract correction — initial grid seed validation (2026-12-16)

The previous Ready assessment is withdrawn. The active scope is OO
consistency of existing commands, not feature coverage. See #1106
at `71216210cf6db52f4c117e7ad00c58a73ecfb252`, section 36.
The separate signed-spacing extension proposal remains pending a
specific public contract decision; preserving the draft's positive-only
Shape/Component guard during this correction is not acceptance of that
divergence.

Both current public rectangular-pattern contracts prohibit omission of
the original seed. Shape rejects it in neutral authoring for every
alignment, while Sketch checks only the odd-by-odd centered layout
and otherwise rejects after observing curve identities. Research #1107
at `127d4d1f3d7e77bf95c0692f8d19b8f07aaf86fd`,
run 49735906766, reproduced 15 failures of this existing prohibition
(seven positive-pitch layouts, eight negative-pitch literal/expression
layouts), with 11 controls passing and all 2355 prior unit cases passing.
No backend change is required to correct the authoring boundary.

Bounded implementation and impact:
- Move the existing neutral grid bounds/uniqueness and original-index
  functions from sketch_pattern.py to pattern_quantities.py. Retain the
  existing error messages and domain codes. Profile selection still
  uses only bounds/uniqueness; selecting the original is allowed there.
- Calculate the physical original index for both domains with one
  neutral helper. Sketch uses validated initial pitch, including the
  inherited second pitch, and sign/reversal; Shape retains the existing
  effective direction from suppression_axes. Remove the special
  odd-centered Sketch check. The observed sketch curve identity guard
  remains as defensive execution validation.
- Preserve all valid authoring, source ownership, symbolic values,
  wire fields, saved-edit behavior, explicit domain limits and
  accepted tests. No new public mode or result lifecycle. The observable
  change is earlier, consistent refusal of an already invalid original
  omission, with INVALID_SKETCH_PATTERN at model_definition.
- Transfer the research frontend witnesses to the existing pattern
  validation test owner; add neutral mixed-pitch and profile-seed
  controls. Run the existing draft source checks and inspect the
  complete candidate diff. This is a bounded internal correction,
  not Ready or acceptance of the overall R4 contract.

Do not mark S179 Ready or merge until the remaining signed-spacing
contract decision and full exact qualification are resolved.

## Final R4 implementation — signed count-spacing consistency

Maintainer continuation on 2026-12-16: finish S179 and then the known R5
corrections, without restarting the completed audit. Interpret the
prior explicit direction that the measured negative-spacing restriction
must not be retained in S179 as approval of this bounded correction.
This supersedes the earlier pending decision for signed count-spacing
only. No new method or distance mode is introduced.

All existing linear and rectangular count-spacing operations accept
finite nonzero signed initial spacing. The sign reverses physical
travel independently of the authored reversal flag. A sign edit moves
the same logical slots; it does not recompute the initial omission
mask. Research #1107 at 32af0ce5, run 49643257105, directly measured
the pinned SolidCraft 0.61.0 behavior for all four domains.

Reuse pattern_scalar for the existing rectangular pitches in
BodyPatternIR and OccurrencePatternIR. Do not change path travel
spacing or positive total extent. Share effective physical reversal
with the existing grid origin and solid skip mapping; preserve the
signed scalar expression and the authored reversal on the wire.
The sketch still binds observed curves; the component still binds its
exact occurrence. Preserve all supported source families, ownership,
cardinality and parameter units. No fallback placement expansion.

Update the existing quantity, wire, omission and saved-edit tests
with independent expected signed positions, including mixed axis signs
and unchanged original identity. Existing valid cases and invalid
zero, nonfinite and count assertions remain. Revise only the previous
draft tests that assert negative pitch is invalid; retain their original
evidence in research history. Update the three affected API descriptions,
existing sketch direction explanations and controlled specifications.
No change to the retired sketch lifecycle, circular count-one boundary,
path or extent behavior. Complete focused and full exact qualification
before controlled DEV integration. R5 remains separate.
