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
