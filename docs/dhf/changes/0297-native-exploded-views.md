# Change 0297 — Native exploded views

Status: maintainer approved 2026-12-07; S122 accepted; S123 implementation started.
Issue [#604](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/604).
Integration dependency: accepted S122 source and immutable archive.
S122 permanent qualification and exact snapshot verified before implementation.

## Scope and parity

Restore production SCPF at 538faa7e999b5b40c111d1a7c105bbceb15c7ce5
(`models/exploded-views/scpf/model.py` and
`cadlib/tests/integration/model_objects/test_exploded_views.py`).
Use native SolidCraft v0.57.0 `explode.create` and `explode.show`;
`explode.list` for readback. Reuse existing occurrence identity binding.
No new geometry, duplicate assemblies, local transform solver, runtime
process or CI infrastructure. The first release is fixed XYZ translation
and automatic scale, not a directional DSL, rotation, animation or symbolic
movement.

```python
assembly = first + second + third
assembly.with_exploded_view("Automatic", scale=1.5)
assembly.with_exploded_view(
    "Instructions",
    moves=[(second, (0, 25, 0)), (third, (0, 50, 10))],
)
model = assembly.show_assembled()
```

A named completed final Assembly can also declare views. Omit the
automatic scale when unspecified, preserving the native default of 1.
Explicit translations are relative world XYZ in mm from assembled pose.
Resolve exact occurrence handles, not display names. Unlisted parts
stay assembled. Distinct direct instances may move independently.
Preserve production validation: nonempty named view, positive finite
scale within native bounds, scale versus moves exclusivity, finite
nonzero explicit vectors, no duplicate occurrence moves, no foreign
members, defined active view, compose before presentation declaration.
Do not invent support for independently moving shared internal occurrences
under two copies of a parent; SolidCraft shares their internal placements.
Nested unique authored occurrences may be selected by their exact
identity, subject to ownership validation. Native automatic scope is
the occupied sibling groups in their common enclosing occurrence, not
an arbitrary subtree filter.

## Existing integration points

1. Final assembly authoring and compile: `frontend/components/component.py`
   (Assembly, _compose_assembly, _assembly_members) and
   `model_compiler.py` (named root / explicit unnamed sibling selection).
   Preserve existing assembly composition and register no placement action.
   Neutral ModelIR presentation metadata references exact model-local
   occurrence paths, not native IDs. Validate before any backend call.
2. Native execution: `backend/solidcraft/executors/assembly.py` already
   exposes `AssemblyExecutor.instances`, a map from exact IR object
   identity to native component and occurrence IDs. Reuse it as drawings
   do in `backend/solidcraft/backend.py`. After physical placements, joints,
   configurations and initial edits, send native view definitions once
   and select the requested view by returned numeric ID. No additional
   native request in a model without exploded views.
3. Validate native replies using existing command/execution patterns.
   Create returns view ID, name and occurrence/translation records.
   List returns persistent IDs/names and move pairs. Show changes
   presentation only. Native show state is session-local; saved views
   can be selected again after reopen.
4. Preserve native semantics: `inspect.measure` observes displayed geometry,
   whereas occurrence.properties and persisted occurrence transforms describe
   the assembled design. Do not introduce implicit view switching, a second
   geometry model or custom export handling. A separate export or measurement
   contract change requires observed evidence and review. Use direct native
   state observations rather than STEP as a proxy for placement.

## Efficient verification pilot (maintainer direction 2026-12-07)

Apply the existing test ownership policy to a complete, small feature.
The goal is the minimum sufficient independent evidence, not maximum
native coverage or a new test framework. Each assertion belongs to the
cheapest boundary capable of disproving the requirement.

| Requirement | Cheapest reliable test | Independent oracle |
| --- | --- | --- |
| Public methods, defaults, errors, exact member scope | Frontend/IR unit | Literal authored names, references and vectors |
| Copy/placement before view creation; exact native IDs and arguments | Scripted backend | Literal expected ordered requests, including no-view control |
| Explicit/automatic translation changes displayed position only | Native backend | Simple analytic box bounds and native assembled transforms |
| Persistence of definition and identity | Same native model, one save/reopen | Original IDs and exact move vectors |

Production SCPF tests are actually compiler/validation tests, not evidence
of executed native geometry: reuse their assertions at cheap layers.
SolidCraft upstream runtime tests already prove the native presentation
distinction. CBPF's runtime witness verifies its integration, not the
entire upstream motion subsystem again.

### Minimal native witness

Build one 10 mm cube definition with two linked copies at x=30 and x=60.
Three direct occurrence identities, one definition, volume 1000 mm³ each.
Use one native session and one model execution. Register an automatic
view (scale 1.5) and an explicit view moving only the second and third
occurrences by (0,25,0) and (0,50,10) respectively.

| State | Expected displayed minimum XYZ for first / second / third |
| --- | --- |
| Assembled | (-5,-5,-5); (25,-5,-5); (55,-5,-5) |
| Explicit | (-5,-5,-5); (25,20,-5); (55,45,5) |
| Automatic | (-50,-5,-5); (25,-5,-5); (100,-5,-5) |
| Restored | Same as assembled |

Expected maxima are minima + (10,10,10). Automatic offsets are -45,0,+45
along x because the box centres are 0,30,60 and the native scale multiplies
their displacement from mean x=30. These expectations are authored
arithmetic, never calculated from the measured output or the translator.

Read the exact component/occurrence inventory and persistent transforms
from component.list (or the existing direct placement inspection if needed).
Read explode.list once for exact view identities and stored move vectors.
Use inspect.measure for displayed bounds and unchanged per-body volume.
Verify physical placement is unchanged while a view is shown and after
show(null); no occurrence.move request is allowed as part of explosion.
Where needed for the physical-properties contract, query one moved
occurrence's properties before and during display; do not repeat all BOM
or mass-property tests. Save once and reopen once using the existing
fixture, then verify the saved view definitions and reselect by ID.
Prefer the same session if doc.open supports the required readback.

For unique nested occurrence ownership, use one additional small native
case only if the existing identity/placement tests plus scripted binding
cannot prove the new integration. A rotated parent and one explicit world
translation give a direct analytic witness; no large consumer assembly.
Shared internal child placements remain a documented native limitation.

### Cost discipline and review

- No recurring STEP round-trip, mesh/distance comparison, repeated renders,
  full catalog, parameter edit matrix or separate feasibility run in the
  normal exploded-view verification. STEP is a direct witness of an export
  or independent migration-reference requirement, not a universal proxy
  for physical placement. The separate comparative benchmark below is an
  explicit exception for measuring verification cost, not a permanent gate.
- Screenshot only if needed for existing executable API example evidence;
  never use image comparison as a substitute for numeric assertions.
- Keep trace and numeric expected/actual observations in the existing
  evidence mechanism. No new report format, fixture framework, scheduler
  or additional CI job. Preserve all inherited regression/acceptance gates.
- Record actual incremental native cases, model executions, session starts,
  save/reopen counts, and per-case time using existing evidence. Report
  source-only vs native duration separately; distinguish setup from case
  execution if measured. Target one short main native witness, no arbitrary
  timing assertion. Review any extra case or expensive operation against
  the unique requirement it proves; do not reduce assertions to meet time.
- After S123, use this measured example to propose reusable guidance for
  other modeling features in coordination with test workstream #374.
  Do not modify shared testing policy or CI in this feature branch merely
  to demonstrate the approach.

## Comparative verification benchmark (maintainer direction 2026-12-07)

Do not assume STEP serialization is the bottleneck, and do not replace
existing tests solely on that assumption. Distinguish exporting a STEP
file, importing an independent reference, sampled geometric comparison,
and direct verification of intended properties. Measure cost and
discrimination separately.

### Measured baseline from S122

Audit of full qualification artifact 16093339260 (run 47896867678):
703 unique recorded JSON-RPC session traces (byte-identical duplicates
excluded), across 438 example directories. Observed 1121 measure calls,
265 component.list, 462 model.faces, 149 model.edges, 577 saves,
265 doc.open and 209 screenshots. There are four STEP export requests
across three example directories, one file.insert_step and one
inspect.compare (the retained HUB75 seam-loft case). Three STEP files
remain in the artifact. These are counts of retained trace requests,
not an exhaustive source inventory or per-operation timings. The 523
native JUnit cases have elapsed case durations, but the JSON-RPC traces
do not record individual request durations. This evidence does not
support attributing CBPF's overall native runtime to STEP export.

Catalog evidence is different: catalog issue #10, accepted display
profile changes #111 and #112, recorded 21 -> 9 sampled comparison
calls and 246,960,528 -> 108,262,968 sample points, with 26 independently
verified profile pairs, 0.1473 s profile phase and 102.69 s remaining
sampled comparisons versus 246.37 s original summed compare time.
Different runs/runners, not a controlled speed ratio. MFT diagnostic
47882457668 records 7 -> 4 compare calls and 62.837 -> 29.675 s summed
comparison, with retained edit checks. These are evidence that dense
surface comparisons are a real optimization target, not a measurement
of STEP serialization alone. Preserve the existing reference oracle
and model-specific coverage. Coordinate catalog changes with its owner.

### Controlled experiment

Use the S123 three-cube assembly and a second modest representative
profile with asymmetric holes/slots (independently authored dimensions).
Use the same pinned runtime, runner, model, tolerances and warm
persistent session for comparable methods. No new framework. For each
method, use monotonic elapsed time around existing native calls, excluding
build/setup from the measured operation. Record warm-up separately,
at least five paired repetitions (alternate order where meaningful),
median and range, query count, reference bytes/sample count where
available, and any process/session launches. Reset imported reference
state between repetitions without charging an unrelated model rebuild
to one method only; disclose reset/setup time separately.

| Method | Timed phases | Requirement it can prove |
| --- | --- | --- |
| Direct native placement/measure | component.list or direct pose query; measure; assertions | Identity, transforms, bounds, volume, displayed offset |
| Complete independent profile/topology | model.faces, model.edges; analytic assertions | Specified supported profile geometry, positions and holes |
| Orthographic image / mask | Native snapshot; expected 2D projection; pixel comparison | Visible outlines, holes, positions and silhouette in specified views |
| STEP export only | file.export with format step | Export completion and output bytes; not geometric equivalence |
| Independent reference comparison | file.insert_step; inspect.compare; assertions (separate times) | Agreement with independently sourced geometry |
| STEP round trip | export; import; compare (separate times) | Exchange fidelity; self-export is not an independent design oracle |

Use correct geometry and deliberately incorrect witnesses: moved
occurrence, shifted hole with unchanged volume/bounds, and altered
dimension. Record which method detects each error. Do not equate bounds
and volume with arbitrary geometric equivalence. A failed/discriminating
check must remain mandatory in the corresponding requirement.
A timed self-export/round-trip measures exchange cost, not design
verification strength. Compare against an independently authored profile
or retained reference for design correctness. Use established compare
spacing/tolerance; do not lower accuracy to obtain a speedup.

Run this as a bounded diagnostic, outside recurring qualification cost
where the existing infrastructure permits; no new CI lane. No repeated
large production comparison merely to benchmark a known slow operation.
If the small model does not expose scaling, use existing catalog phase
measurements and one representative focused profile, not a whole catalog.

### Native silhouette API discovery

SolidCraft 0.57.0 already implements `inspect.silhouette` in
cmd/silhouette.rs and schema/silhouette.rs. This returns a calibrated
world-plane `box_mm`, right/up vectors, mm_per_px, dimensions, and
run-length mask rows of projected body meshes, including visible holes.
No GPU screenshot, PNG decoding or additional process required. Benchmark
this before developing a visual verification helper. Verify both absolute
world bounds and the mask; the raster is tightly framed and resolution
is capped at 1024 rows, so a pixel tolerance is not an exact 3D tolerance.
`inspect.compare_picture` is **not** equivalent: it fills holes,
auto-fits scale and slides to best overlap, losing absolute placement
and hole checks. Use silhouette with independent world-coordinate
expectations, not compare_picture for dimensional regression.

### Existing visual verification method

Maintainer recalled the earlier direction-specific screenshot and overlay
method. The existing brainboxemb/lib.py.cad.verification library (main,
README and cad_verification/visual.py) already provides OrthographicCamera,
ExpectedBox, ThroughHole, ThroughSlot, ThroughPathSlot, make_goal_image,
make_overlay_image, compare_images and verify_visual_view. Reuse these
existing mechanics where compatible, without adding a product dependency
or another CAD process. Note the actual contract: compare_images compares
grayscale images to an approved baseline; verify_visual_view generates
independent goal/overlay images but its expected_shape_status=pass means
generation succeeded, not that the actual silhouette matched the goal.
Do not claim automatic expected-mask verification is already implemented.

Include a directional visual comparison in the comparative diagnostic:
fixed orthographic camera, fixed world scale and image bounds, known
background, controlled display settings; independently derive projected
rectangles and through-hole/slot outlines from declared dimensions.
Compare a binary occupancy mask where a reliable render/segmentation
method is available, with explicit pixel-to-mm resolution and tolerance;
otherwise benchmark existing baseline comparison and label the limitation.
Record missing/extra pixels separately and produce overlay/diff evidence.
Time rendering separately from projection and comparison; reuse an
existing screenshot if it has exactly the required camera and settings.
For exploded boxes, a top view detects the Y offsets, while a front or
side view is needed to detect the third box's Z displacement. Include a
shifted visible hole with unchanged volume/bounds and a deliberately
occluded or depth-only error to demonstrate limitations of a single
projection. A silhouette is not a proof of internal or arbitrary 3D
geometry, nor a STEP exchange test. Use one or two relevant directions
only, no full view gallery. Do not silently relax dimensional tolerances
to fit a coarse raster. Reuse existing image utilities; any missing mask
capability is a bounded diagnostic or separate reviewed shared-library
change, not a new verification framework in CBPF.

Source: [existing visual verification](https://github.com/brainboxemb/lib.py.cad.verification/blob/main/cad_verification/visual.py)
and [visual tests](https://github.com/brainboxemb/lib.py.cad.verification/blob/main/tests/test_visual.py).

### Action after results

Classify existing expensive verification by requirement and evidence,
not filename or command alone. Replace a recurring STEP/compare check
only if a cheaper independent oracle demonstrably covers the same
failure modes. Keep exchange tests for export fidelity and immutable
STEP references for unresolved migration parity or unsupported complex
geometry. Preserve all test IDs/assertions or explicitly document
equivalent replacement evidence and qualification. Use actual measured
cost and savings to prioritize the inventory with test workstream #374
and catalog #10. No blanket removal, no unsupported performance claim.

### Supplementary controlled local benchmark — 2026-12-07

Executed on the same local Python 3.13 / CadQuery 2.8 / OCCT environment,
five warm repetitions per method with alternating ordering, first projection
recorded separately. Two plates: 120 x 60 x 3 mm with 12 holes and
120 x 110 x 3 mm with 100 holes, radius 2.5 mm. Candidate Boolean-cut
solid; independent circular-wire profile extrusion exported/imported as
the reference. Common-volume Boolean comparison is **not** SolidCraft
inspect.compare. Actual top mask comes from projected B-rep tessellation,
not a SolidCraft GPU screenshot. These are exploratory local measurements,
not native qualification or a speed claim for SolidCraft.

| Median operation (ms) | 12 holes | 100 holes |
| --- | ---: | ---: |
| Bounds and volume | 1.05 | 7.24 |
| Cylinder/plane topology observations | 0.96 | 2.89 |
| Actual mesh projection, warm | 38.13 | 276.93 |
| Actual mesh projection, first (single observation) | 246.32 | 2940.39 |
| Independent expected mask construction | 0.30 | 0.46 |
| Build expected raster boundary band and compare | 145.61 | 150.65 |
| Compare using already prepared boundary band | 1.15 | 0.80 |
| STEP export | 4.88 | 29.33 |
| STEP import | 12.49 | 86.65 |
| 3D common-volume Boolean comparison to reference | 24.11 | 250.97 |

STEP size 59,706 / 394,351 bytes. Cached boundary preparation itself
cost 156.79 / 159.78 ms median. No geometry rebuild is included in
operation times. The independent profile and candidate also agreed after
STEP round trip. All positive witnesses passed.

| Deliberate error | Bounds/volume | Cylinder centres and face counts | Top mask | 3D Boolean |
| --- | --- | --- | --- | --- |
| Shift one hole 3 mm (same bounds/volume) | Miss | Detect | Detect | Detect |
| Width +1 mm | Detect | Miss | Detect | Detect |
| Thickness +1 mm | Detect | Miss | Miss | Detect |

The top mask uses 1400 x 1200 pixels at 0.1 mm/pixel. First 12-hole
run with one-pixel tolerance failed on the correct raster (180 extra
boundary pixels); a documented two-pixel raster boundary band accounts
for both integer rasterizations and mesh approximation. This is a coarse
visual verification bound (~0.2 mm), **not equivalent to 0.05 mm exact
geometry tolerance**. Shifted-hole image has 1,190 missing and 1,179
extra pixels outside the band for both plates. A top mask cannot
detect thickness. Direct dimensions + analytic topology are both
cheaper and more precise here. An already available screenshot with a
fixed camera can be valuable because the incremental comparison is
sub-millisecond to ~1 ms; obtaining the raster can dominate the cost.
Never infer SolidCraft rendering time from local mesh projection.

Status: actual local controlled supplementary benchmark completed;
the subsequent SolidCraft results are recorded below. S122 permanent qualification 47904612416 passed; source 5964128d
and immutable snapshot ec5d60a1 have identical Git tree. No inherited
checks have been removed or changed.

### Native SolidCraft 0.57.0 results — 2026-12-07

Exact diagnostic source and retained raw samples:
[three cubes, 04454ebc](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/47921054587/job/146983838101);
[plates, 5f98f387](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/47922042964/job/146987372170).
Five paired warm repetitions after an excluded warm-up, one persistent
session per model, alternating query order. RPC and response decoding
are included; build, assertions and local mask sampling are excluded.
The plates were 120 x 60 x 3 mm and 120 x 110 x 3 mm with 5 mm diameter
holes. Reference STEP is a self-export of the correct model, not an
independently constructed design; the comparison tests exchange fidelity
and detects deliberate deviations from that reference. Compare spacing
0.25 mm, tolerance 0.05 mm, measure_regions false.

| Operation (median ms) | Three cubes | 12 holes | 100 holes |
| --- | ---: | ---: | ---: |
| component.list | 0.661 | — | — |
| inspect.measure | 0.930 | 0.905 | 1.018 |
| model.faces | — | 28.334 | 222.521 |
| inspect.silhouette (600 rows) | 5.840 | 16.319 | 15.211 |
| screenshot (700 x 600) | 32.638 | 69.385 | 133.879 |
| STEP export | 1.227 | 2.026 | 7.162 |
| STEP import | — | 72.742 | 604.921 |
| inspect.compare | — | 3770.773 | 7544.050 |
| doc.open reset | — | 4.290 | 12.794 |

STEP bytes: 10,991 / 48,155 / 286,856. Compare ranges: 3239.761–4144.300
ms and 7523.676–7660.420 ms. Full raw repetitions and first timings
remain in the linked logs and step-evidence artifacts. The sampled
native mask checks calibrated bounds and occupancy at each hole centre
and at eight points each 1.5 and 3.5 mm from it. It is not a full-raster
or 0.05 mm dimensional comparison. PNG generation was timed, not
segmented or compared to an independent expected image.

| Deliberate 12-hole deviation | Bounds/volume | Cylinder centres | Sampled top mask | inspect.compare |
| --- | --- | --- | --- | --- |
| Shift one hole 3 mm | Miss | Detect | Detect | Detect |
| Width +1 mm | Detect | Miss | Detect | Detect |
| Thickness +1 mm | Detect | Miss | Miss | Detect |

All positive controls and negative outcomes passed. On these plates,
comparison, not STEP serialization, dominates exchange verification.
The silhouette RPC was about 4.3/8.8 times faster than screenshot
generation, and 231/496 times faster than inspect.compare alone.
These are operation-specific ratios, not end-to-end CI savings.
For simple plate profiles, use independent numeric dimensions plus
the exact cylinder centres, or a calibrated mask when visible
occupancy at its stated sampling resolution is the requirement.
Retain exact geometry checks and independently sourced STEP comparisons
where the cheaper oracle cannot establish the same obligation.
The screenshot and full-mask overlay investigation remains limited
to the prior local experiment; no new shared framework is introduced.

The cube diagnostic passed 80 native cases (30.64 s pytest, 86.0 s
focused qualification). The plate diagnostic passed 82 native cases
(135.54 s pytest, 200.1 s focused qualification). This temporary
research workload is intentionally removed before final qualification;
no inherited verification is removed. Reproduce the research from
the exact diagnostic commits and use the existing native_case runner,
not a new CI lane. First plate run 47921674133 failed at formatting
and missing Given/When/Then documentation before CAD execution;
corrected in 5f98f387. Both were avoidable preflight errors.

### Physical export boundary and remaining acceptance checks

Pinned SolidCraft source review: whole-assembly STEP uses the saved
document plus local model state (file.rs export_to_stamped), whereas
flat STEP/mesh and inspect.interference use displayed world state.
BOM uses document/model state (bom.rs); occurrence.properties reports
physical pose for explosion (motion_tests.rs). Do not silently change
native inspection/export semantics. Extend the existing three-cube
witness with physical occurrence properties, BOM and one whole-assembly
STEP export while exploded, then reopen and check literal assembled
bounds. This is a direct export contract, not an expensive general
geometry compare. Include assembled/exploded PNG evidence and save
while exploded. Add one small rotated-parent child-binding witness
for the approved nested world-axis behavior; preserve existing
physical transforms, masks and saved view checks. No new public API.

### Working-batch efficiency checkpoint

Maintainer explicitly requested approximately 30-minute uninterrupted
work batches; several continuation responses ended early, including
while independent approved work and qualification remained. The
maintainer raised this again on 2026-12-07. Record these deviations,
avoidable formatting/documentation retries, verified durations and
unavailable elapsed-time measurements in the final post-step review.
Do not invent a 30-minute duration or claim that waiting on CI was
a blocker. The present diagnostic results were retrieved and the
temporary loops removed; full acceptance remains outstanding.

## Execution and acceptance

Run frontend/IR and scripted command contracts first. Then run the small
native witness using existing qualification selection; retain full active
qualification, policy merge, permanent acceptance and exact snapshot.
Catalog Simple MFT adoption remains an independent consumer check.

Upstream source: [commands](https://github.com/tangency-labs/solidcraft/blob/v0.57.0/crates/engine/src/cmd/motion.rs),
[schema](https://github.com/tangency-labs/solidcraft/blob/v0.57.0/crates/engine/src/schema/motion.rs),
[tests](https://github.com/tangency-labs/solidcraft/blob/v0.57.0/crates/engine/src/cmd/motion_tests.rs).
Upstream tests already establish native automatic and explicit moves,
rotated nested world-space moves, and presentation-only document placement.
No separate native feasibility milestone is needed.
