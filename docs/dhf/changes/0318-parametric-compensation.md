# Change 0318 — Parametric dimensional compensation for joiners

Approved by maintainer 2026-12-08 10:48 UTC, #638 and #598. Start from
S125 stable/dev 20b29090; immutable snapshot f18d8963, permanent DEV
48035562285 and MAIN 48037996541 passed. Preserve independent #374/#622
work; coordinate #672/#673 before final qualification.

## Research and design impact

BOSL2 [constants](https://github.com/BelfrySCAD/BOSL2/wiki/constants.scad),
[joiners](https://github.com/BelfrySCAD/BOSL2/wiki/joiners.scad) and
[issue 1679](https://github.com/BelfrySCAD/BOSL2/issues/1679), reviewed
2026-12-08: global slop primarily adjusts internal geometry, does not
capture every feature size, orientation or material, and joiners use
geometry-specific clearance. Dovetail slop is measured normal to mating
faces; threading uses a different diameter multiplier. Adopt explicit
per-side intent and calibration examples, not global state or BOSL2 code.
Functional clearance is designed gap, compensation is process correction,
tolerance is permissible deviation. Do not equate any of these with
kernel numerical tolerance. No universal printer profile.

Add root exports Compensation, c_grow, c_shrink. Pure frontend scalar
arithmetic using existing Expression, BinaryIR and cadmath.min/max;
no new IR variant, backend command, global config or implicit parameter.
Policy is immutable; fixed (length), relative (dimensionless), optional
minimum/maximum (length), defaults zero/zero/None/None. Policy fields
are finite literal numbers (not bool); explicit scalar correction may
be an editable Expression. Restrict policy bounds to literals so ordering
is known, not an unchecked condition on subsequent native edits.
A policy is callable with Scalar nominal. Helpers accept a policy or
Scalar correction, not arbitrary callable objects in this first slice.
Use signed correction (negative reverses effect); faces must be integer
1 or 2, not bool. Clamp the per-side correction before multiplication.
Nominal/result arithmetic allows signed or zero scalar values; existing
geometry constructors and native edit validation own positive dimensions.
Reject nonfinite input/output and inverted bounds with existing ForgeError
diagnostic convention. Never call num() to freeze dependencies. Literal
zero correction is identity. No promise of arbitrary offset geometry.

## Ordered checkpoints

1. Record approved step, research and public contract before implementation.
2. Cheap scalar tests: fixed, relative, combined, one/two clamps, exact
   thresholds, signed and zero, invalid inputs, native expression lowering
   with length/ratio roles and no added user parameter. No new test framework.
3. Add canonical API records/bindings, requirement/spec/verification links,
   executable examples and independent expected IR. Preserve all previous
   operation and TEST identities; append new ones only.
4. Pin/socket: explicit single functional clearance budget and separately
   calibrated internal/external corrections; independent expected radial
   and diametral gaps. Native representative 10/40/10 mm edits with min
   clamp yielding 10.3/40.4/10.3 mm; upper clamp and save/reopen; inspect
   actual dimensions and visible parameters. Invalid geometry edit must
   not silently yield accepted invalid geometry.
5. Straight symmetric dovetail witness: for flank x=a+k*y, horizontal
   shift = normal clearance * sqrt(1+k*k). Offset only mating flanks;
   independently check perpendicular distance, stop/depth semantics,
   zero and editable clearance. Not a generic contour offset.
6. Printable calibration coupon: several known holes and matching pins,
   explicit dimensions/labels and inspectable gap values, export/geometry
   evidence; real printing/measurement is separate and not claimed.
7. Full current-head/current-base primary qualification, governed merge
   to DEV, permanent verification, immutable snapshot/step0126, completion
   review. MAIN promotion requires separate approval. Catalog/Runtime/
   Remote adoption and CI optimization remain independently owned.

No generic fit framework, global slop, arbitrary profile offset, new
manufacturing process default or drawing GD&T. Existing geometry,
reference STEP, native semantics and historical snapshots unchanged.
