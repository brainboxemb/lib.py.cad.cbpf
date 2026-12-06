# Change 0265 — Model-code post-construction parameter edits

Issue #587; maintainer approved implementation 2026-12-06. Prototype on the
accepted S113 source, independent of S114 pattern qualification. No step
number or acceptance is assigned yet; do not merge or publish S113 evidence
from this experimental branch. Integrate at an authorized successor step
after S114, preserving immutable snapshots.

## Design impact

`model.set(length_mm=50)` records a final-root edit, not a Python reassignment
or native call. Implicit and explicit Parameter inputs share identity.
Construction uses original values; the native runtime applies ordered atomic
edit batches after geometry/configuration and before final result. Numeric
values use the input's declared unit; symbolic values retain references and
must pass dimensional and cycle validation. An input used only on the RHS
is declared if it belongs to the source scope. Unknown, derived, foreign
or ambiguous targets fail before geometry. No public host Forge setter.

First isolated proof: final single body/component, neutral compilation and
SolidCraft native edit. Unsupported backends reject. On failed rebuild
the first prototype invalidates execution and must not expose successful
outputs; verified rollback and complete component-target scope remain
qualification obligations. No implicit suppression of failures; existing
S114 optional group research and rail qualification remain independent.

## Work plan and acceptance

1. Preserve construction declarations and ordered typed edit metadata in
   ModelIR; reject invalid names, ownership, units and cycles.
2. Expose one short set method; prove implicit, explicit and RHS-only
   parameters without changing Python loading or num semantics.
3. Translate native change batches only after construction; verify native
   actual values, history and geometry, reject failing rebuilds.
4. Save/reopen and modify the driving parameter again; independently verify
   exact bounds, volume and history. Qualify error handling and components.
5. Update API/specification/evidence, refresh to the authorized accepted
   baseline and run cheap then full qualification. No acceptance on the
   exploratory branch. Production SCPF is unchanged; compare its pinned
   contract and decide compatibility in the eventual step design log.

## Production compatibility review

Reviewed SCPF at `538faa7e999b5b40c111d1a7c105bbceb15c7ce5`:
`frontend/shape.py`, `frontend/configuration.py`, and the parameters and
configurations agent topics. SCPF preserves symbolic parameter dependencies,
uses `pv()` for explicit numeric extraction, and attaches configuration metadata
to the final model. No corresponding final-root `set()` operation was found in
that reviewed public Shape interface. This is a CBPF extension, not a claim
of SCPF feature parity; no production SCPF changes are needed.
