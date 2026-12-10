# Change 0324 — General reusable construction planes (S128, #297)

Maintainer approved S128 on 2026-12-08 15:02 UTC. Baseline accepted
S127 ae2c76e7, immutable 656e2b6d, permanent evidence 584653e6 and
retrospective merged fc198697. No changes to historical snapshots or
independent test infrastructure.

## Public objective and design impact

Preserve the named Plane enum and S92 Sketch(plane=..., offset=...,
origin=..., rotation=...) compatibility. Introduce immutable reusable
plane intent via Plane.XZ.rotate(z=45) and Plane.XY.move(z=20).rotate(x=30).
Use the same value in Sketch(plane=...) and Shape.mirror(...).
Translation is along owner XYZ axes; rotation is positive right-handed
about owner axes X then Y then Z through the plane's own origin. Chaining
is ordered; an earlier translation is not rotated around the owner origin.
Existing standard frames keep their exact handedness, especially XZ
local Y=+Z, normal=-Y. Reuse scalar dependency and frame mathematics;
no backend imports in public or neutral geometry. No global plane registry
or native feature ID in public values. A plane is a value, not a solid
or automatic component root.

First qualify the actual #297 consumer pattern: named independent shape
copies mirrored directly across x=y, preserving source and downstream
Boolean semantics. Then qualify reusable planes in multiple sketches and
mirrors, with symbolic translations and rotations, and component-local
coordinates. Face-derived planes are a separate investigated extension,
not implicitly promised. Existing operation-specific support limits for
loft, revolve, path patterns and datum references must not be bypassed.

Production SCPF pinned 538faa7e999b5b40c111d1a7c105bbceb15c7ce5:
cadlib/src/scpf/backends/solidcraft/sketch.py _sketch_plane_frame retains
fixed Euler rotation in owner axes, X then Y then Z. S92 already restores
that constructor contract in CBPF. The reusable plane value and arbitrary
mirror are additive CBPF authoring intent, not claimed production parity.
No changes to production.

## Native source review and ordered gates

S92 Change 0143 and run 47397224004 established root-level native
explicit diagonal mirror and symbolic explicit sketch origin with fixed
rotation. Reuse those results; no need to re-prove the basic fixed mirror
in isolation. Existing CBPF BodyMirrorIR and MirrorCommand accept only
the named enum and currently reflect the authored datum by sign changes;
general planes require an exact neutral affine reflection, not a
rotation/mirror/rotation approximation. SketchIR already provides the
standard origin and basis.

Pinned SolidCraft v0.57.0 commit
7e2995b7b28dc8bde00ff9159c191839a95634f6:
- crates/engine/src/schema/types.rs PlaneParam/Direction3: explicit plane
  origin supports length expressions, but x_dir/y_dir/normal are numeric.
  Therefore evaluating a symbolic angle once into numeric directions
  would freeze the model and is not acceptable.
- crates/engine/src/schema/features.rs and cmd/features.rs:
  construct.plane.at_angle accepts an angle expression, a plane reference
  and an explicit axis line with symbolic origin; construct.plane.offset
  accepts a length expression. solid.mirror accepts the resulting plane
  reference. Check full axis-line rotation (not direction_only, which
  projects onto the base) and exact pivot semantics. A native named
  construction plane may allow persistent shared consumption.
- crates/engine/src/tests/mirror_planes.rs proves a native named offset
  plane drives a mirror on later parameter change. This is source-level
  evidence for reuse, not current CBPF acceptance of arbitrary rotation.

1. Establish focused native command evidence of a shared angled and
   offset plane with a symbolic angle and offset, consumed by a sketch
   extrusion and a separate body mirror. Verify independent exact frame,
   bounds, volume, feature IDs, save/reopen and edit both inputs through
   positive, negative and zero angles. Use owner-native feature IDs only
   internally. Distinguish genuine native behavior from assumptions.
2. Select the least complex shared representation after the witness:
   use existing explicit frame for fixed orientations when equivalent;
   named native construction features only when needed for associative
   angles/reuse. Verify that native XZ orientation and origin exactly
   match CBPF, including a rotation axis not lying in the base plane.
   Test chained noncommuting angles and translated pivot, and separate
   component definitions and linked instances. Never bake symbolic
   direction values or silently change operation topology.
3. Keep the public Plane enum intact. Introduce typed immutable plane
   intent at a neutral boundary, preserving scalar units and ordered
   operations. Review dependency direction explicitly (shared geometry
   currently may not import IR/frontend). Reuse existing Sketch origin
   and basis code where equivalent; no parallel geometry math or
   implicit coercion of unsupported consumers. Preserve old IR output
   and native command sequence for standard plane users.
4. Implement Sketch and Shape.mirror consumers, including exact neutral
   reflected datum and owner-local native binding. Add specification/API
   and verification records, independent unit/adapter/public witnesses
   and actual MFT Rail Corner Insert representative geometry. Consumer
   catalog adoption and STEP comparison must use its existing reference,
   unchanged tolerances and separate repository workflow; do not claim
   acceptance based on a representative box.
5. Full S128 qualification, exact ready gate, governed merge, permanent
   qualification and immutable archive; separate post-merge retrospective.
   Do not advance ci.yml before the native and product gates pass.
   MAIN promotion separate.

Status: approved design started, prior evidence reviewed, symbolic
native shared-plane probe prepared. No new public contract implemented
or qualified yet. If arbitrary symbolic rotations have a native
restriction, retain the useful fixed and supported symbolic slices and
report exact boundary before proposing a reduced contract.

## First native result and next design gate

Focused run [48089950697](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48089950697)
on 778775b3 passed static, 80 native cases (473 deselected, 31.36 s)
and all eight owner modules. Actual native shared plane, offset and angle
edits through -45, 0, 30, 45 degrees and signed offsets passed independent
frame, bounds, volume, identity and save/reopen checks. Evidence artifact
16181600794. No product API changes yet.

Second witness tests a translated pivot, sequential X/Z axes (including
zero), a symbolic elevation, a component definition and linked placed
occurrence. This probes whether native construction plane binding can
preserve CBPF owner axes and handedness without special case geometry.
The public value will preserve a standard enum, an owner-local origin
and ordered rotations. The shared geometry layer cannot import IR or
frontend: keep authored-value conversion at the frontend boundary and
typed scalar intent in IR, rather than opening that architecture boundary.
Fixed rotations can reuse existing explicit frames; symbolic angles
must retain native references, not numeric directions. Native reuse
must be scoped to each execution/owner, not global state.

## Native chained-owner proof and public implementation

Run [48091640101](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48091640101) passed
81 selected native cases (473 deselected, 26.07 s), static and eight owner
modules. The chained X/Z rotation about a translated symbolic pivot, shared
native sketch and mirror, linked rotated occurrence and signed edit states
passed exact bounds, volume and local frame checks. Artifact 16182526421.
The earlier run 48091380938 stopped at formatting before native execution.

The draft now introduces immutable public construction-plane values, frontend
scalar normalization and neutral ConstructionPlaneIR. The existing shared/IR
layer boundary is retained. The native execution context binds one shared
plane per owner and typed intent; ordered angle commands use the observed
previous feature ID and retain angle expressions. Reflected origin uses exact
symbolic sine/cosine internally (not new cadmath public functions). Existing
standard-plane serialization and commands remain unchanged. The first public
implementation run stopped at unused import and stale Sketch API contract;
corrected and adding explicit public method bindings and verification.
No public qualification claimed yet. Consumer catalog comparison remains open.


## Public API focused qualification — 2026-12-08

Exact candidate 0544e2fba91f3773c65ba88a22b45b34e76daac3, run
[48096199675](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48096199675):
static, documentation/API checks, 1656 unit tests, 160 integration tests,
82 selected native tests (473 deselected, 25.91 s) and all eight tooling
owner modules green. Artifact 16182303542. The public native test confirms
two sketches and one named reflected body share the same final plane
identity, with exact component-local geometry, linked occurrence placement,
symbolic X/Z angles and elevation edits after save/reopen. The unit test
retains the existing literal-only origin_position guard and independently
evaluates symbolic coordinates and resolves their dimensional dependencies.
No engine/runtime upgrade, standard-plane representation change or
unqualified face-derived plane API.

Iteration corrections: unused import/stale API signature, Ruff formatting,
mypy scalar typing, Stepdown declaration ordering and protocol docstrings,
explicit length coefficients in reflected coordinate expressions, and a
test incorrectly calling literal-only origin inspection with a symbolic
coordinate. The failed fail-fast runs were not full qualifications.
The focused product run is now green.

Catalog handoff remains separate: current MFT source blob eb49349a and
expectations d8584346 in catalog DEV use two rotate+mirror chains.
Replace them with a single reusable Plane.XZ.rotate(z=45) and two native
mirrors. Keep production STEP blob 60d3707736ea6243d167d3044b3b696f681ac056,
all geometric/material checks, eight cumulative edit states and existing
tolerances unchanged. Expected intentional command delta: two fewer
solid.move commands, one shared construction plane (verify actual trace).
Catalog still pins S121; no catalog source or dependency changed in this
iteration. Full library regression, additional independent-owner/translation
and consumer Boolean/STEP proof remain open. No merge requested.

## Independent-owner regression and DEV refresh

I004 was integrated on DEV at 2d59404d. Its accepted Change 0323 is preserved;
this draft is renumbered to 0324. The two file sets are disjoint.
Run 48115483984 passed static, unit and integration, then failed the
independent-owner native witness: SolidCraft retains the removed source name
in Remove history, so a second component cannot rename a body to that same
physical name. Retain observed removed names for subsequent physical-name
allocation, without treating removed bodies as live or completed geometry.
The original identical authored names, geometry and parameter-edit assertions
remain unchanged. A new focused run is required; no acceptance claimed.

## Expanded focused qualification and full candidate

Run [48118039829](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48118039829)
on refreshed 9acfa9808 passed all five selected layers and all eight tooling
owners. Native: 84 passed, 473 deselected, 37.76 s. Both independent owner
translation edits and the direct diagonal named-copy Boolean union passed
unchanged assertions. Artifact 16194900081. Advance the candidate ci.yml
marker and request every primary model on S128; the permanent DEV marker
remains S127 until governed integration. The catalog pins an accepted S121
snapshot and has an independent active delivery; no candidate dependency or
catalog source has been changed. Keep real STEP proof open separately.

## Full candidate feedback

Run [48118749750](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/48118749750)
passed static, 1656 unit, 160 integration, 540 primary native (117.2 s
backend wall time) and 365 tooling tests (2 existing skips). The final
observed-documentation gate failed because its exact public geometry type
inventory still omitted the newly approved ConstructionPlane. Update that
single expected entry; preserve the exact set check and every geometry,
evidence and other API assertion. The full qualification is not accepted;
rerun the same full candidate gate.
