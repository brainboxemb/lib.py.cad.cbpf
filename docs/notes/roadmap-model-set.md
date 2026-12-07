# Follow-up roadmap — final parameter edits

Owner decision 2026-12-06: integrate the minimum usable setter into S114,
prioritize mounting rail, defer additional generic capabilities.

- Combine set with configuration tables and parameter drives: define precedence.
- Component-local and assembly occurrence edit targeting: define identity rules.
- Native transactional rollback and recovery after rejected geometry edits.
- Additional backend capability and parity, only where proven.
- Expanded native feature/parameter history coverage and user-facing diagnostics.

These are follow-up candidates, not claimed supported. The original #175
rail range/zero-group requirement remains tracked separately until native
geometry proves it; a smaller proven range is not full 50–2000 mm coverage.

## Immediate S114 consumer witness

`examples/mounting_rail_m8_set/model.py` retains the existing proven flat
rail source and sets 150 mm after nominal 250 mm construction. The native
regression checks all opening centers/radii/counts, physical volume,
parameter identity and reopen edits to 2000 and back to 150 mm. The
50 mm case needs the transverse group to disappear; the existing sketch
pattern cannot represent zero. The native sheet group switch has passed
in isolation (47702058277), but the public authored rule and rail
composition are still needed. Do not equate the 150–2000 witness with a
qualified 50–2000 or folded component contract.

The first nominal rail witness passed in run 47707762225, including 150 mm
final geometry and reopened 2000 mm and restored 150 mm geometry. The same
run passed 1517 unit and 87 source integration tests and native backend
qualification; the generated public API inventory required updating for
new set methods. The separate optional-cut model is the next 50–2000 mm
candidate, not yet qualified. It leaves the original proof intact.

Run 47709035166 passed all software gates. The simple optional cut at 50 mm
passed its physical bounds and volume assertions, but the test then used
the authored label as a native feature name, which the runtime rejected.
Use the actual observed configuration target ID, also present in the
execution's created features, for the reopened identity checks. This is a
test binding correction, not a change to the expected physical result.

## S114 final authoring refinement

The owner approved automatic applied-cut selection and the explicit name
`feature_suppress_when` on 2026-12-07. The public pattern count stays >= 1;
no zero-count API or implicit suppression of arbitrary failures. Native
50–2000 mm flat-rail qualification passed on 8d573ea (run 47709533749)
with the provisional named API; the new automatic selector requires fresh
qualification. See the worked example in the API reference and
`examples/mounting_rail_m8_optional_set/model.py`.
