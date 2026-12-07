# Change 0297 — Native exploded views

Status: maintainer approved 2026-12-07; S123 design preparation only.
Issue [#604](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/604).
Integration dependency: accepted S122 source and immutable archive.
No active milestone or product edits in this preparation.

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

- No STEP round-trip, mesh/distance comparison, repeated renders, full
  catalog, parameter edit matrix or separate feasibility run in the normal
  exploded-view verification. STEP is only a direct witness of a specific
  export requirement, not an indirect witness of physical placement. If
  that contract needs independent verification later, use one tiny explicit
  export probe and document the reason separately.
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
