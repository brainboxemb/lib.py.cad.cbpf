# Hole entry responsibility — Desktop and headless (#963)

Research authorized 2026-12-12. This branch is diagnostic only; it is not
a change to product behavior, a new milestone or a candidate for integration
as it stands. Retain the current public contract, all accepted tests and
the known limitation in CHANGELOG until the research is reviewed.

## Existing responsibilities

- CBPF owns authored receiver identity, expression intent, operation options
  and public entry semantics (SPEC-DRILL-ENTRY and the hole-at API).
- SolidCraft owns trimmed geometry, drilling direction, actual tool
  intersection, operation execution and saved feature evaluation.
- CBPF currently evaluates each symbolic coordinate separately, requests
  model.faces, constructs rays and validates the response. The selected
  face index is discarded for a Hole. solid.hole still receives the original
  coordinates, target and omitted direction. The same guard is not called
  for an explicitly directed Hole or a face-attached sketch-point Hole.
- Point-selected shell-floor Boss is different: the observed face index
  is compared with the descendants of the authored shell bottom, and its
  measured height is used. Do not remove that check by analogy.

Pinned production SCPF 127bfc01a03abe3e3590b6366e44162e8a2c846e,
cadlib/src/scpf/backends/solidcraft/features.py::_absolute_hole_command
already emits solid.hole without a preflight query. It evaluates an inferred
position numerically, whereas CBPF retains the symbolic coordinates.
This is source evidence, not proof of equivalent rejection behavior.

SolidCraft 0.61.0 and 0.62.0 features.rs::hole_with calls
doc/eval.rs::hole_direction_at when direction is omitted. That function
can select the first nearby face (size-scaled tolerance), and it can
consider curved faces. The current CBPF contract instead requires a unique
planar face interior and rejects an edge or corner. A successful direct
operation is therefore not sufficient evidence that the extra guard is
redundant. In particular, a partial bore at an edge can be legal SolidCraft
geometry and still violate the current CBPF contract.

## Ordered work

1. Run a direct-command research matrix using the existing SolidCraft
   backend test fixtures and pinned 0.61.0 image. No calls to the CBPF
   Hole translator or entry guard in this experiment. Measure successful
   planar placements against independently calculated volumes, verify
   target isolation and saved symbolic edits, and record accepted/refused
   boundary, off-surface, curved-face and existing-bore cases. Retain raw
   requests/replies and measured geometry, including unexpected outcomes.
2. Repeat the same relevant cases against the Desktop session, both active
   and explicitly targeted background model, through the existing Remote
   verification owner (#253). Use the same version on both sides; do not
   compare different versions as if they were transport differences.
3. Compare the observed behavior with current public semantics. Evaluate
   direct delegation first. If it is equivalent, remove only redundant
   checks after review. If not, distinguish an intentional change to the
   public contract from a necessary adapter check. Prefer an existing
   geometry query to duplicating kernel algorithms.
4. Only if the remaining obligation requires different queries, consider
   Desktop/headless capabilities at the adapter/session boundary. No
   public mode-specific modeling API, no duplicate IR or geometry code,
   no response relabeling, and no global fallback on failed commands.
5. Verify the unchanged Bracket consumer and all existing Hole/Boss
   obligations; document the final observable behavior and limits with
   examples in CHANGELOG. Do not claim a Desktop fix before both platforms
   have passed.

The first matrix is characterization, not an acceptance gate for a
changed contract. Existing rejection tests remain authoritative. The
draft uses an explicit branch-local build request and must not be merged
with diagnostic-only configuration or unreviewed expectations.
