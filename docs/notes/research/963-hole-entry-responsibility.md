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

## Headless observation — 0.61.0, 2026-12-12

Focused CI [49019243810](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49019243810),
head 16593d260cdfad6faeb084c6f62858205c205da2,
artifact 16636295607, runtime image v0.3.14 pinned by ci.yml.
All 13 research cases executed (4.18 s pytest; backend stage 4.7 s).
Five positive checks passed; the other eight recorded behavior rather
than asserting that it meets CBPF semantics.

| Entry or operation | Direct SolidCraft result | Current CBPF contract |
| --- | --- | --- |
| Top, bottom, side face interiors | Correct analytic through-hole volumes | Same |
| Target with touching neighbor | Only Plate changed; neighbor remains 24000 mm³ | Same |
| Symbolic XYZ/diameter, save/reopen/edits | Correct edited volume and bore center (25,10) | Same |
| Off surface, inside, 0.0001 mm above face | Refused; plate unchanged, no Hole feature | Same rejection, different error code |
| Edge [0,20,10] | Accepted; 141.37166941154 mm³ removed, half of bore | Reject |
| Corner [0,0,10] | Accepted; 70.68583470577 mm³ removed, quarter of bore | Reject |
| Curved R10 cylinder side | Accepted; 559.05128701219 mm³ removed | Reject |
| Existing d8 bore mouth, increase to d10 | Accepted; 282.74333882308 mm³ removed | Reject |
| Existing d8 bore rim | Accepted; 164.20338858397 mm³ removed | Reject |

All five newly accepted cases have no feature warning/error and retain a
closed Plate. This is measured proof that direct delegation is not
equivalent to the current inferred-direction contract. No duplicate
check is necessary merely to reject the tested off-surface positions,
preserve expressions or isolate the receiver. The strict edge/corner/
planar-interior policy is a separate CBPF choice, not a SolidCraft
failure. Removing the entire guard would change observable behavior
and diagnostics. Do not silently make that change, even on Desktop only.

Next compare same-version Desktop raw commands and review whether the
strict policy remains desirable. If retained, find the smallest exact
kernel-backed query that can distinguish the required boundary kinds
on each supported transport. Treat Boss independently.

## Decision options after the measured comparison

**A — delegate drilling to SolidCraft in both execution modes.** Prefer
this for a kernel-less library if the strict planar-interior rule is not
a required modeling promise. Preserve target identity, original symbolic
positions, feature type, dimensions, direction and depth fields. Do not
compute or fix a direction in CBPF. A valid existing model needs no source
migration. Explicit direction remains available for an intended drilling
axis, and Hole.on remains the explicit face-relative operation. Document
that SolidCraft resolves an omitted direction, including the cases it can
resolve at boundaries and curved faces. Existing rejection tests for edge
and corner are normative today; change those expectations only under an
explicitly approved contract change, with replacement measured assertions
for the half/quarter bores and retained off-surface refusal. Do not claim
that this has fixed the actual Desktop Bracket before its execution test.

**B — retain the strict entry contract.** Keep an exact check only for
this additional requirement. Desktop and headless may use different
query implementations if both provide the required face-interior
evidence. The existing viewport answer cannot provide it. The exact
inspect.classify_points command supplies inside/outside/on and one
face/normal, but not edge or vertex identity; choosing the face parameter
does not by itself establish an interior. No sufficient equivalent
Desktop query has yet been established. Do not reconstruct trimmed
topology in Python or accept absent boundary identities as an interior.

Do not choose A on Desktop and B on headless as an implicit fallback:
the same model would acquire different semantics. If an execution-mode
distinction is needed, keep it in the existing SolidCraft session/adapter
boundary. The connector type is not proof of host geometry capabilities:
EmbeddedConnector can call a host in either environment, and an MCP
connection may also target either. Use explicit host information for a
specific needed capability; do not infer it from OS, executable name or
an arbitrary command failure. Do not introduce a second backend, IR or
public mode argument for this issue.

Boss remains a separate decision. Its authored shell-floor support must
still be resolved to a real descendant and height; direct plastic.boss
accepts a position/body, not the CBPF support lineage. Do not remove the
point-to-floor check as a side effect of Hole delegation. An exact
classification query may help with named support membership, but must
be tested against an unrelated coplanar face, floor boundary and multiple
descendants before replacing the current check.

Recommendation from the first matrix: A is simpler and consistent with
SCPF's responsibility split, subject to maintainer review of the public
behavior extension and real Desktop evidence. If B is required, prefer
upstream exact-ray dispatch parity or an existing equivalent exact query
rather than a Desktop-only modeling policy. No product implementation is
approved by this note.
