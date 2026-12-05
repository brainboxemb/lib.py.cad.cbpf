# D/E — Detailed design: geometry, units and feature ownership

Status: proposed design; do not implement before approval. Keep existing API and native geometry. D1 is bounded to already qualified frame/datum cases; D2 is independent of native planner extraction. E is staged, not a mandatory expansion of native features.

## D1. Authored references and frames

### File map

- ir/primitives3d/primitive.py: extend existing PrimitiveGeometryIR with optional supported cardinal datum contract. Implement only current Box/Cylinder/Sphere behavior in their existing modules.
- ir/operations/origin.py: use AuthoredOriginIR/SourceOperationIR existing delegation; do not make every operation expose an analytic datum.
- New ir/operations/datum.py: typed SupportDatum, cardinal frame construction, symbolic projection and rigid composition helpers (move existing _extrusion_datum helpers here, not duplicate them).
- ir/extrude.py and ir/loft.py: own their finite analytic support query.
- ir/shape.py: ShapeIR/Reference delegate, BooleanIR and transform nodes own supported composition. Preserve Face as unresolved native selector; do not replace with Reference.
- backend/solidcraft/translators/datum.py and existing faces/shell_faces/named_edges modules: use neutral frame result; retain observed topology binding and native error semantics.

### Interface and formulas

~~~python
@dataclass(frozen=True)
class SupportDatum:
    origin: ScalarXYZ
    basis: Frame

class AuthoredSupport(Protocol):
    def support_datum(self, owner: ShapeIR, normal: XYZ) -> SupportDatum: ...
~~~

The supplied normal is a cardinal direction in the existing reference coordinate convention; use the current Reference behavior exactly (primitive local cardinal axes vs existing extrusion authored datum convention). Do not silently reinterpret normals as world coordinates. SupportDatum.basis.point is zero; origin is separately symbolic; evaluate only when Reference.frame requires concrete point. No backend handles or B-rep assumptions.

Primitive: use existing center/anchor/orientation and qualified cardinal half dimensions, not universal bounding-box inference. Cylinder axis orientation and Sphere reference behavior must match baseline; do not extend Cone/Torus datum eligibility without design approval. Extrude: existing signed extent interval projected onto sketch axis; support point is origin+axis*selected bound; side support uses existing exact simple profile extent only. Loft: preserve matching section-axis and max projection rules. For a qualified rigid translation use origin'=origin+offset. For existing qualified literal rotation around authored pivot P use origin'=P+R(origin-P), basis axes'=R*axes. Preserve the existing supported rotation normal semantics; unsupported oblique/symbolic rotations remain explicit. Rename passes source unchanged. Join: only existing supported matching outward normals; compute max projected support a,b using symbolic maximum, origin left + (max(a,b)-a)*normal. Keep all existing constraints. Do not use a max of arbitrary contour points or infer a surviving face from this analytic plane.

Reference.is_extrusion_datum and extrusion_datum must share capability classification rather than two concrete type lists. Implement a small neutral predicate on supported owner family for the existing extrusion-datum path, distinct from primitive cardinal Reference; do not probe native state. If capability is absent, use existing qualified primitive reference or raise UNSUPPORTED_REFERENCE. If capability exists but input violates conditions, propagate specific error; do not fall back to guessed geometry.

### Sequence and migration

Reference.frame -> owner support implementation -> neutral SupportDatum -> numeric frame if requested. Actual sketch on Face -> backend observed support -> native sketch. These paths do not share a fake face selector. Use common lineage from A to locate prior authored sources but retain strict topology policy. Move helper formulas first without changing them, compare frame/IR values; delegate one operation at a time; remove old dispatch only after equivalence. Retain existing tests for anchors, XZ plane orientation, bottom normal, face lineage and named edge selection. Stop if S97 attachment/align semantics conflict; no new joint design.

## D2. Parameter dimensional roles

### Exact metadata migration

Use dataclasses field metadata key `unit_role` with values "mm", "deg", "" (unitless). Keep current defaults and field order; no new unit class. Mark fields with existing non-length rules:

| File / class | Field | Role |
| --- | --- | --- |
| ir/shape.py BodyRotateIR | angles | deg |
| ir/shape.py BodyPatternIR | counts / angle | "" / deg |
| ir/sketch_pattern.py RectangularPatternIR | count / count2 | "" |
| ir/sketch_pattern.py CircularPatternIR | count / angle | "" / deg |
| ir/primitives2d/slot.py CurvedSlot2DIR | sweep | deg |
| ir/primitives3d/hole.py CountersinkIR | angle | deg |
| ir/revolve.py RevolveIR | angle | deg |
| ir/extrude.py ExtrudeIR | taper_deg | deg |

Before assignment reconcile actual S97 fields and inventory all scalar-bearing dataclass fields. For already supported fields not in above table preserve existing role; additional ambiguous roles (e.g. occurrence or sketch rotations) are separate behavior questions, not silent unit corrections. New non-length fields require explicit metadata. Keep current scalar expression algebra, literal types, aliases and dependency order. A metadata declaration must not change to_dict or dataclass equality.

### Generic collector algorithm

In ir/parameter_units.py retain resolve_parameters/visit and expression handling. Replace _geometry_scalars class-specific imports and checks with generic traversal of scalar, tuple and dataclass fields. At each field choose metadata.get("unit_role", inherited role); validate metadata role is one of three allowed values. ScalarIR yields (value, role) and does not recurse through its dataclass fields; expression visit handles that. Nested dataclass fields may override inherited role. Track visited dataclass/tuple by (id, role), plus active object IDs to reject cycles; never suppress conflict when shared object reached under different role. Keep root default mm. Ignore opaque authored identity tokens and non-scalar values; no backend references. Do not recursively traverse arbitrary Python objects via __dict__. Keep sources dictionary existing declaration identity. New internal identity references from A must not introduce recursive scanning duplicates or cycles; preserve traversal order and use seen by identity/context.

Example test-local dataclass with count: field(unit_role=""), angle field("deg"), length field("mm"), optional tuple count. One instance reaches a shared ParameterIR twice with compatible roles -> one declaration; another case reaches same ParameterIR under mm and deg -> existing unit error. No geometry imports needed to add a test node. Test same-name separate objects remains name conflict. Preserve ratio and atan behavior and native serialization (not just numerical evaluation). Compare prior parameter tables exactly, including order. No new parameter public API.

## E1. Path and sketch

### Path element normalization

frontend/primitives2d/path_elements.py: add internal NormalizedSegment frozen value with end: Point, through: Point|None, radius: ScalarValue|None, name: str|None; Point = tuple[ScalarValue,ScalarValue]. Add internal PathSegment protocol normalize_from(current: Point) -> NormalizedSegment to LineTo/LineBy/ArcTo/ArcBy; Right/Left/Up/Down inherit LineBy behavior. Move existing _point and symbolic _add helpers to this owner or existing neutral coordinate helper, not duplicate. Start/Close stay boundary elements, not ordinary segment. Absolute LineTo returns exact authored point; LineBy adds current; ArcTo returns absolute through/end; ArcBy adds current to both. Line radius applies to previous theoretical vertex; arc radius None. Do not evaluate symbolic expressions except existing validation.

frontend/primitives2d/path.py _normalize: validate Start/Close; call segment.normalize_from once per interior element; assemble current endpoint/through/radii/name lists and existing deterministic allocate_names; reject unknown segment, duplicate radius, invalid symbolic coincident closure as before. Preserve existing ContourIR serialization and names. backend contour translator keeps optimized polyline runs and exact arc command. Do not split runs into individual line commands for OO purity.

Sketch: keep neutral structural invariants in ir/sketch.py (source ordering, owner, profile identities). For existing suppression and text limitations, consolidate duplicated native capability validation into existing backend/solidcraft/translators/sketch.py helper reused by extrude.py when appropriate; keep any existing model_definition errors/eligibility unless approved to change their phase. No blanket new text/suppression combinations. Generic eligibility beyond existing circle suppression requires separate design and native proof. Do not move native limits into public geometry class names. The junior may extract the common helper only after comparing both callers' contexts; if error contracts differ, preserve them explicitly.

## E2. Hole/plastic specification families

In ir/primitives3d/plastic.py add internal PlasticFeatureSpec ABC with semantic kind property and declared neutral dimension/vector fields (class-specific properties, not generated from class name). BossIR, LipIR, RestIR, SnapFitIR implement with existing names and values. Keep frozen dataclasses, same constructor order, validation, serialization kind values (inspect existing SnapFit serialized spelling; preserve it even if native command uses snap_fit). PlasticIR accepts typed spec under existing closed supported set initially; remove catch-all translator assumption. Receiver/face rules remain in PlasticIR where context exists; individual dimensions and optional vectors stay in spec. No new plastic feature family in this refactor.

backend/solidcraft/translators/plastic.py: explicit exhaustive local mapping by spec type or semantic kind to native arguments; unknown spec -> BACKEND_UNSUPPORTED_OPERATION, never else-as-SnapFit. Reuse native_scalar. Keep native command type and parameter names. For Hole options, existing CounterboreIR/CountersinkIR/HoleThreadIR own dimension invariants; move option-specific receiver validation to method `validate_for(diameter, depth) -> None` on those existing specs if it eliminates repeated type checks; no new options hierarchy unless shared interface is demonstrated. Backend _hole_options mapping stays exhaustive and backend-owned. Preserve exact errors for countersink recess, counterbore depth, thread depth/modeling. No change to public Hole placement or composition beyond A.

## E3. Model roots and components (explicit handoff hold)

The contract is fixed: Shape roots, Component definitions, Occurrence references and Placement actions are different kinds with distinct ownership; one owner registration/validation vocabulary, no fake Shape inheritance. AuthoringScope owns authoring membership; ir/component.py owns neutral owner constraints; model_compiler.py orchestrates root selection and must not infer concrete geometry. Preserve compiler AST parsing, root parameter binding, component local names, copied occurrences, ordering and public S97 static assembly syntax. No joints.

Exact class/file diff and tests cannot be frozen against unaccepted S97 changes to component.py, model_compiler.py and model_parser.py. Architect must review accepted S97 and provide a small E3 addendum with actual remaining duplication, exact method changes and evidence before E3 is assigned. If S97 already removed the duplication, close E3 with evidence rather than invent a new abstraction. This is the only explicit design handoff hold for ownership work; it does not block A–D/E1–E2.
