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
4. Important upstream distinction: `inspect.measure` / world_state sees
   displayed geometry when exploded; occurrence.properties and saved
   placement remain assembled. Physical measurement, interference, BOM
   and STEP must not accidentally use displayed offsets. Qualify actual
   CBPF paths first; if needed use assembled presentation for physical
   operations and restore it using the existing session, no geometry fork.

## Ordered acceptance evidence

- Source tests: actual public authoring code, named and unnamed final
  assembly, multiple named views, final selected or assembled view;
  exact local identities and neutral serialization; validation before CAD.
- Scripted transport: same three occurrences with two linked copies,
  final poses already bound. Create two native views; explicit moves
  use observed IDs and exact XYZ, show by observed view ID or null.
  No additional occurrence.move, no changes to no-view trace.
- Native neutral IR: equal boxes with centres x=5 and x=45, scale 1.5
  produces world translations -30/+30 along x. Explicit view offsets
  have independently calculated bounding boxes; unlisted parts unchanged.
  Include independent direct linked occurrences and a rotated unique
  nested parent (world x remains world x). Verify saved view identities,
  assembled placements, save/reopen and show/list, physical geometry and
  STEP/BOM consistency, assembled and exploded PNG evidence.
- Source-only qualification before focused native tests; full active
  qualification, policy merge, permanent acceptance and exact snapshot.
  Catalog Simple MFT adoption remains an independent consumer check.

Upstream source: [commands](https://github.com/tangency-labs/solidcraft/blob/v0.57.0/crates/engine/src/cmd/motion.rs),
[schema](https://github.com/tangency-labs/solidcraft/blob/v0.57.0/crates/engine/src/schema/motion.rs),
[tests](https://github.com/tangency-labs/solidcraft/blob/v0.57.0/crates/engine/src/cmd/motion_tests.rs).
Upstream tests already establish native automatic and explicit moves,
rotated nested world-space moves, and presentation-only document placement.
No separate native feasibility milestone is needed.
