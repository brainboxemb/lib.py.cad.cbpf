# Change 0451 — Independent rectangular distance modes (S182)

Refs #947/#948, #1096, #1111 and design #1112. Functional coverage
following accepted S181, not a new architecture correction. The
maintainer's continuation at 09:42 UTC on 2026-12-16 following the
presented contract is taken as approval of the bounded design.
Exact base b1b94d80, permanent 49760495303, archive bcbf6ba3 verified.

## Contract

Shape and Sketch rectangular_pattern retain their existing source,
plane, alignment, reversal and suppression arguments. Count and
spacing become optional. Count, extent and spacing_list use pairs
with None entries for absent axis inputs. Scalar spacing continues
to broadcast to both directions. Copy_at_end is a boolean or pair;
each True must belong to a spacing/extent axis. Each axis uses
one of the four S181 distance choices and their identical validation,
alignment, reversal, and original-inclusive membership semantics.
Explicit omission is supported for the existing applied solid
feature and Sketch circle-grid source scopes. The original stays.
Solid logical omissions survive retirement; Sketch construction
flags stay on surviving IDs only. Automatic suppression is unchanged.

Example: count=(5,None), spacing=(None,30),
spacing_list=([10,20,30],None), extent=(None,80),
copy_at_end=(False,True) yields X=0,10,30,60,70 and
Y=0,30,60,80, 20 total. Initial product limit 500. No existing model
migration. No new occurrence, To Object, arbitrary direction,
extrusion or runtime scope.

## Ordered plan

1. Reuse shared initial linear_row and pattern_counts for both
   axes. Retain the old direct IR constructors and legacy payloads;
   distinguish inherited Sketch second pitch from explicit omission.
2. Share front-end argument normalization and existing dimension
   conversion. Extend existing rectangular_row_fields by axis,
   without duplicating translation or changing source ownership.
3. Extend exact observed station binding for both axes and initial
   suppression mapping. Preserve original seed and exact curve IDs.
4. Add independent four-by-four source contract tests and selected
   measured geometry replay from #1096. Check invalid combinations,
   both axis orders, count product, signed pitch and legacy
   behavior, fixed profiles and omitted logical pairs. Do not
   derive expected geometry from production helpers.
5. Update public API/spec/verification records and changelog.
   Review actual implementation and test evidence. Focused feedback,
   then full exact Draft and Ready, owner-controlled DEV integration,
   permanent qualification and archive. Preserve all gates and
   accepted S181 evidence. Synchronize #1112 documentation first.

No new public class, hierarchy, separate executor or source family.

## Candidate evidence

S181 retrospective #1112 merged at a57fca50 and was synchronized into
the candidate before focused qualification. Run 49769278839 at exact
head dbe3752eebbb90c85ad40958bdd3ee60db855242 passed lint, format, typing,
seven architecture cases, active API, 2560 unit cases, all ten selected
SolidCraft replay cases and the four module checks. Earlier inventory,
format and count-diagnostic failures were repaired without removing
assertions or weakening gates. Allocate step0182 to full qualification;
this focused evidence does not establish acceptance.
