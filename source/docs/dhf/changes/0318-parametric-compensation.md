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

## Scope amendment — combined component properties, 2026-12-08 11:05 UTC

Maintainer explicitly requests the proposed S127 component-property work
within S126, as one coherent modeling workflow. No separate S127 is
allocated. The scalar implementation is only the first slice, not a
complete deliverable. This amendment supersedes the earlier narrower
scope. Proposed public names are Compensation, grow, shrink (remove the
unreleased c_ prefix; no aliases), ComponentProperties, and factory
with_properties / with_compensation. Existing with_material and
with_appearance remain supported and retain their semantics.

A typed immutable ComponentProperties value groups material, appearance
and compensation. Do not add a generic dictionary, new fit framework,
global state, automatic geometry modification or speculative RenderDetail
field. Compensation defaults to identity; functional clearance stays an
explicit design parameter. Material and appearance retain existing
post-build behavior and body-local precedence; compensation is available
before build and applies only where the author explicitly calls grow or
shrink. No retroactive compensation on a completed Component/Occurrence.

Proposed authoring:
```python
PRINT = ComponentProperties(
    material=PETG,
    appearance="#404040",
    compensation=Compensation(fixed=0.1),
)
PrintedPin = Pin.with_properties(PRINT)
PrintedPin(diameter_mm=10)
```
An opted-in model reads its selected policy (proposed
self.properties.compensation) during build. Before implementation,
resolve the exact opt-in/binding contract for class-field and explicit
constructor models; do not silently overwrite an existing user property,
reserve a formerly valid field name unconditionally, or publish a policy
as a native editable parameter. Decide whole-object replacement versus
field merge explicitly; chained single-field variants must preserve the
other properties. Use the existing _definition_variant and instance
identity machinery rather than a parallel component factory. Equal
effective properties must allow compatible linked instances; unequal
compensation must not share geometry, and the original factory must
remain unchanged. Default to no implicit inheritance into children;
explicit child variant selection is sufficient for the first slice.
Verify normal standalone root binding, nested model behavior, old
material/appearance variants and assemblies; do not alter existing
assembly semantics without a separate reviewed design decision.

Add specification and independent acceptance criteria before implementation:
no-policy equivalence to S125 geometry, policy affects only explicitly
selected dimensions, grouped and chained selection yield equivalent
effective properties, independent variants do not leak, linked definition
reuse is correctly distinguished, existing material/appearance behavior
and native editable nominal are preserved. Update canonical contracts,
guide and examples; run full S126 qualification only after both slices
are integrated. Pin/socket and dovetail are authoring examples and
qualification witnesses, not public joiner primitives. Calibration coupon
is optional if the other witnesses cover the contract; no physical
printing is claimed or required. No S126 promotion before completion.

## Approved API lifecycle — 11:10 UTC

The maintainer approved the explicit declaration and replacement semantics:
`properties = ComponentProperties()` on the model class opts in. A typed
declaration can carry defaults; ordinary pre-existing attributes named
properties retain their old meaning. Do not inject a field into non-opted-in
models. For opted-in classes, resolve class defaults at decoration time,
bind the selected immutable value to the model instance after construction
and before build/anchors. Constructors continue to receive their existing
arguments; properties are not available as a selected profile inside
__init__. Reject a constructor argument named properties on an opted-in
class, and reject a constructor-created instance value shadowing the typed
declaration rather than silently overwrite it. Legacy classes with other
properties fields remain unaffected.

with_properties replaces the complete profile (None material/appearance
clear those defaults); with_material, with_appearance, with_compensation
replace only one field. Non-opted-in classes may use grouped presentation
properties, but a nonidentity compensation is rejected with a clear
diagnostic instead of silently ignored. Keep existing color normalization
and material validation. Compensation is a frontend-only policy; serialize
only the resulting dimensions plus existing material/appearance IR. No
hidden parameter or new backend schema. Reuse definition keys based on
identity, effective immutable profile and existing argument identity.
Existing child definitions remain independent.

Support explicit model = Variant(...) and model =
Part.with_properties(PROFILE)(...) through existing runtime-checked root
binding; retain instance root semantics and avoid automatically binding
arbitrary local function aliases. No new public aliases for grow/shrink.
Factory methods are documented on the decorator contract, consistent with
existing instance and presentation factory methods; ComponentProperties
gets its own canonical constructor contract.

## Qualification repair, no merge authorization

The maintainer explicitly prohibits merging S126 while repository build and
integration governance are under review. Work only on #674 and qualify it
without publishing. Run 48047562888 failed lint and the build owner: an
unregistered new native module and source-probe failures. Correct the
source circular dependency (public cadmath facade -> frontend component
-> compensation -> facade) by moving the existing scalar function builder
into frontend.parameters, with the public facade delegating unchanged.
Register the new test module in the existing model collection, not a
new framework or relaxed gate. No unrelated build or integration changes.

Run 48049247465 passed lint, format, API preflight, static types,
architecture and composition. Unit failed only because the explicit guide
example inventory still expected 11 rather than 13 snippets. Append the
independent expected input sets for both new snippets. Build owner checks
passed after the dependency and test collection correction. Now request all
five active layers on the S126 draft; this is premerge evidence, not an
authorization to merge, publish, or archive. No independent integration
track changes.

## Integration clearance and I001 reconciliation — 2026-12-08 12:34 UTC

Maintainer authorizes S126 completion. Previous full premerge 48051215455
passed on df618be9 / 20b29090; evidence recorded in #674. I001 #676 is
integrated at f7f2d739; permanent 48057666313 passed without a new archive.
Preserve the complete I001 tree, including removal of step.txt; only ci.yml
advances active_step to step0126. Retain the intentional branch-owned S126
build request for all five layers. Three-way tree comparison found only
build.yml and step.txt overlap. Preserve exact prior S126 product/test blobs
and prior candidate ancestry. Requalify exact current head/base, then
merge through trusted policy, verify permanent evidence and immutable
snapshot, and record final review. No MAIN promotion authorized here.

## Accepted boundary

S126 #674 merged through the trusted owner policy at 3526f7fe, with
ci.yml active_step=step0126 and no active step.txt. Exact ready
48061379248 and permanent primary/archive 48062505850 passed. Snapshot
 e6006399 has the exact accepted tree and the expected S125/source
parents. See [completion review](../history/reviews/step0126-compensation.md)
for the independently compared evidence and iteration account. Preserve
I001 and both immutable snapshots. MAIN promotion is a separate decision.
