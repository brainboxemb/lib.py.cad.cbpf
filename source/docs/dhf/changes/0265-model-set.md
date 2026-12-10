# Change 0265 — Model-code post-construction parameter edits

Issue #587; maintainer approved implementation 2026-12-06. Prototype on the
accepted S113 source. Maintainer directed integration into S114 on
2026-12-06 at 21:59 UTC, with first priority the mounting rail use case.
This supersedes the exploratory branch isolation; accepted snapshots remain unchanged.

## Design impact

`model.set(length_mm=50)` records a final-root edit, not a Python reassignment
or native call. Implicit and explicit Parameter inputs share identity.
Construction uses original values; the native runtime applies ordered atomic
edit batches after geometry and before final result. Numeric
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
   baseline and run cheap then full qualification. Acceptance belongs to S114, not the exploratory branch. Production SCPF is unchanged; compare its pinned
   contract and decide compatibility in the eventual step design log.

## Production compatibility review

Reviewed SCPF at `538faa7e999b5b40c111d1a7c105bbceb15c7ce5`:
`frontend/shape.py`, `frontend/configuration.py`, and the parameters and
configurations agent topics. SCPF preserves symbolic parameter dependencies,
uses `pv()` for explicit numeric extraction, and attaches configuration metadata
to the final model. No corresponding final-root `set()` operation was found in
that reviewed public Shape interface. This is a CBPF extension, not a claim
of SCPF feature parity; no production SCPF changes are needed.

## S114 minimum optional cut rule

The existing flat rail requires an absent transverse opening group at 50 mm.
Use a separate applied cut with a positive sketch-pattern count and explicit
`model.feature_suppress_when(cutter, length_mm, below=91.7)`, then `model.set(length_mm=50)`.
The threshold is the complete opening boundary. The physical group is
suppressed, not clamped or clipped. Pinned SolidCraft config.rs requires a
configuration row for rules, so the narrow implementation generates one
nominal row and complementary native lt/ge rules. The source does not
need to declare table rows. This slice covers one ordinary solid root with
one nominally present cut; generalized rule expressions, existing user
configuration tables, sheet history and child targeting remain follow-ups.

The optional rail sketch uses a face-relative through-all cut on the stable
web top after the first cut. A detached patterned extrusion would create
a temporary tool body followed by Combine; suppressing Combine can leave
the tool body visible. Restrict this slice to the final directly applied
cut, with no detached tool or later dependent operations. Generalized
suppression belongs to roadmap #594.

## Maintainer-approved final API refinement (2026-12-07)

Replace the provisional suppress_when method with feature_suppress_when.
Resolve an already-applied cutter or placed Hole by the same exact authored
operation identity used by pattern selection. No explicit feature context,
synthetic authored name, or name lookup by the modeler is needed. The
first slice remains the final direct cut on a single ordinary solid body.
Record its stable neutral receiver path and bind its observed native ID
and name only at execution. Keep ordinary named configuration columns
unchanged. Count zero remains invalid; optional cuts are separate from
pattern counts. Requalify the public example, 50–2000 mm rail, negative
source selection and existing configuration contracts. Document the
construction/edit order, minimum size and complete opening threshold,
including a working rail example and limits. No provisional API alias.
