# Change 0445 — Linear pattern count and extent (S176)

Refs #947/#948, P4; maintainer approved the public proposal on
2026-12-15 13:34 UTC. S175 accepted and archived; P3 closed.
Extend existing Shape.linear_pattern and Sketch.linear_pattern with
keyword-only extent, mutually exclusive with spacing. Count remains
required and original-inclusive, 1–500; extent is positive first-to-last
station distance in mm. At count one the original remains fixed and
the feature stays editable. Preserve symbolic count and extent, alignment,
reversal and exact existing source selection. No model-source migration.
Pinned production SCPF 0baee90c comparison: preserve existing spacing
syntax; the new keyword is a CBPF extension, production parity not claimed.

## Design and boundaries

Use the existing BodyPatternIR and RectangularPatternIR owners, with
optional authored extent stored separately from spacing; legacy inspection
payloads remain unchanged. The shared neutral pitch calculation validates
the distance choice and distinguishes a zero-gap row from a physical pitch.
Both translators emit the original count expression and count_extent /
extent1, without deriving a frozen wire pitch. Keep existing pattern
source binding, command count, result demand, and execution ledger.
GridBinding handles a collapsed axis without dividing by zero, checking
the observed position instead. No new pattern hierarchy or registry.
The existing rectangular, path, circular and occurrence public APIs
are unchanged. Explicit omission and automatic suppression with extent
are deferred until qualified; reject these combinations explicitly.
Existing spacing behavior, including signed sketch spacing, is preserved.

## Ordered acceptance

1. Record approved change before implementation. Update public signatures,
   neutral validation/serialization, shared distance semantics and existing
   lowering, without adding a separate pattern operation.
2. Test literal/symbolic count, extent, units, exclusivity, invalid counts,
   count-one, actual grid positions, source identity and existing spacing
   command/inspection compatibility. Preserve all prior assertions.
3. Reuse direct backend feasibility #1092 (49550439112: body/sketch,
   count 1→4→3→1→4, extent edits, save/reopen, center/reverse).
   Qualify through existing adapter paths, including a representative
   applied cut using observed feature identity. Update API reference and
   executable examples. Full exact-head Ready, DEV integration, permanent
   qualification and exact archive. Review actual code reuse and limits
   before Ready. No dependent P4 milestone before acceptance.
