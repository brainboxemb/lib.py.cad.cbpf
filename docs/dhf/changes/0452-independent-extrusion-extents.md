# Change 0452 — Independent extrusion extents (S183)

Refs #947/#948, #1114, #1117. Approved by the maintainer on 2026-12-16
at 11:40 UTC (proposed public API accepted). Base DEV 022d1739; accepted
S182 archive 4408399e. Functional extension, not an architecture correction.
The [design](../../notes/planning/p4-extrusion-extent-contract.md) records
the actual source owners, production comparison and 50 direct witnesses.

## Public contract

Keep existing scalar, symmetric, literal interval and through_all=True
behavior. Both Shape2D and Sketch accept independently authored finite
signed endpoints. Sketch additionally accepts None for an unbounded
side, ToObject(reference, offset=0) using reusable parallel planes,
start_offset, from_object, and one-sided to_next=True. Retain the exact
support-body subtraction rule for unbounded tools. To Next is standalone
or exact receiver cut, never an implicit join. Exact planar face end/start
is conditional on a proven unique pick; otherwise refuse that reference.
Symmetric clearance, arbitrary occurrence targets, taper combinations
and dynamic material participants are not included. No model migration.

## Ordered implementation and acceptance

1. Extend ExtrudeIR, shared frontend extent conversion and parameter
   reachability; retain old payloads. Validate conflicting modes, signed
   sides, numeric versus symbolic zero, and exact material eligibility.
2. Extend the existing ExtrudeCommand and translator; bind reusable planes
   via ExecutionContext.plane_reference. Map a single unbounded side as
   primary. Do not copy reference coordinates into frozen scalar lengths.
3. Preserve existing finite-only datum, lettering, draft, sheet, joint
   and pattern restrictions and exact receiver planning.
4. Qualify public source and neutral lowering, then measured independent
   edit/reopen geometry, exact participants and saved feature identity.
   Use actual analytic expectations, including asymmetric stock and
   zero-side transitions. Preserve all earlier assertions.
5. Update API/specifications, examples, verification, changelog and design
   log. Full Draft and Ready on exact head; owner-policy DEV integration,
   permanent acceptance and exact archive. MAIN unchanged.


## Candidate review before full qualification

Focused run 49793182799 at 4d4c67c1 passed all five selected layers,
including 2,587 unit cases, 504 source integration cases and all 14
selected SolidCraft cases. The new tests prove saved independent
endpoint, reference-plane, offset, stopping-body switch and exact
receiver behavior. The full primary gate is still required.

The actual diff retains one ExtrudeIR, one ExtrudeTranslator,
one ExtrudeCommand and the existing observed sketch and plane binding.
The new frontend extent conversion is shared by Shape2D and Sketch;
the existing dataclass traversal retains scalar dependencies without
a new registry. The scalar and literal interval cases still use the
same planner. Finite intervals are converted once into primary and
secondary distances; no artificial infinity or measured length is
introduced. Attached material operations use the existing
_emit_face_extrusion path; the additional standard/construction-plane
branch binds that same emitter to the exact receiver instead of creating
a separate temporary tool. Reference-based extents remain outside
unqualified finite-only consumers.

Review identified additional measured receiver cases needed at the
adapter boundary: an outward-open extent with a finite inward side,
a mixed plane/open cut, exact-receiver To Next and a plane-limited cut.
These supplement the passing tests without changing public scope or
removing existing assertions. Axial witness slabs must retain identity,
bounds and volume. The primary unbounded-side rule is checked in both
directions through the neutral command tests and these measured cuts.

Body-face termination remains deferred: the direct reference pick
protocol does not accept a body-qualified face identity. No frozen
point fallback is introduced. Parallel reusable plane identity and
explicit receiver ownership remain the qualified candidate scope.
