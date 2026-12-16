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
