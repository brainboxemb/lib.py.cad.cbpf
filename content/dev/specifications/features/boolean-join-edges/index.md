---
title: "Named Boolean join-edge provenance"
sidebar:
  exclude: true
excludeSearch: true
---

Snapshot **step0130** · passed (adopted)

[API reference](../../../api/) · [Expected behavior](#expected-behavior) · [Verification evidence](#verification-evidence)

## Expected behavior

| Behavior | What Forge must do |
| --- | --- |
| {{< forge-anchor "spec-joinedge-intent" "Intent" >}} | With keyword-only faces, Edges.between retains distinct exact receiver and tool names and two ordered cardinal directions in owning component coordinates after operand placement and before consumption. Compose selectors without changing the original receiver identity. |
| {{< forge-anchor "spec-joinedge-compat" "Compat" >}} | Without faces, preserve the existing two-name and two-Faces semantics and serialization. A scoped pair may use the same direction for distinct operands. |
| {{< forge-anchor "spec-joinedge-roles" "Roles" >}} | Resolve names on the authored ordered join spine, not globally or by inherited intermediate receiver names. A copied tool uses its own visible name. Reject missing, repeated and unrelated roles. |
| {{< forge-anchor "spec-joinedge-scope" "Scope" >}} | Support only an uninterrupted ordered join spine with independently realized operands; do not force materialization of directly lowered primitive or face-extrusion tools. Cuts, intersections and intervening topology operations are outside the scope. |
| {{< forge-anchor "spec-joinedge-edit" "Edit" >}} | Supported named join-root modifiers survive later joins and saved parameter edits with the selected exact material edges retained. |

{{< forge-details "API definition — signatures, parameters and examples" >}}

[Standalone API Reference](../../../api/)

## API definition

Snapshot: **step0130**

Qualified source: `42867ccc9423ea34e79ca8b856c7d289fe04bb5a`

Qualification: **passed (adopted)**

### Geometry

#### Edges {#geometry-edges}

**Type:** Value object

Semantic edge selection in the owning component's coordinates.

```python
Edges(kind: Literal['vertical', 'horizontal', 'all', 'parallel', 'faces', 'pair', 'points', 'vertices', 'profile', 'between', 'join_between', 'at_start', 'at_end', 'union', 'operation'], faces: tuple[Faces, ...], points: tuple[tuple[float, float, float], ...], direction: tuple[float, float, float] | None, names: tuple[str | VertexReference | SegmentReference, ...], sides: Literal['both', 'top', 'bottom'], members: tuple[Edges, ...], VERTICAL: Edges, HORIZONTAL: Edges, ALL: Edges)
```

| Field | Type |
| --- | --- |
| `kind` | Literal&#91;'vertical', 'horizontal', 'all', 'parallel', 'faces', 'pair', 'points', 'vertices', 'profile', 'between', 'join_between', 'at_start', 'at_end', 'union', 'operation'&#93; |
| `faces` | tuple&#91;Faces, ...&#93; |
| `points` | tuple&#91;tuple&#91;float, float, float&#93;, ...&#93; |
| `direction` | tuple&#91;float, float, float&#93; &#124; None |
| `names` | tuple&#91;str &#124; VertexReference &#124; SegmentReference, ...&#93; |
| `sides` | Literal&#91;'both', 'top', 'bottom'&#93; |
| `members` | tuple&#91;Edges, ...&#93; |
| `VERTICAL` | Edges |
| `HORIZONTAL` | Edges |
| `ALL` | Edges |

```python
Edges.from_faces(cls, faces: Faces) -> Edges
```

Select all boundary edges of unique planar faces.

```python
Edges.parallel(cls, direction: Axis | Vector) -> Edges
```

Select straight edges parallel or antiparallel to a direction.

```python
Edges.from_anchor(cls, anchor: Anchor) -> Edges
```

Normalize an orthogonal two-direction edge selector.

```python
Edges.from_vertices(cls, names: str | VertexReference) -> Edges
```

Select extrusion edges from named theoretical vertices.

```python
Edges.from_profile(cls, names: str | SegmentReference, sides: Literal['both', 'top', 'bottom']) -> Edges
```

Select both or one original extent along the source sketch normal.

```python
Edges.between(cls, first: str | Faces, second: str | Faces, faces: tuple[Faces, Faces] | None) -> Edges
```

Select an exact boundary between named or explicit planar faces.

With faces, the names identify the original receiver and one separately realized join tool. Each cardinal is scoped to its operand in component coordinates, before the tool is consumed.

```python
Edges.at_start(cls, segment: str) -> Edges
```

Select the extrusion edge at the authored segment start vertex.

```python
Edges.at_end(cls, segment: str) -> Edges
```

Select the extrusion edge at the authored segment end vertex.

```python
Edges.from_operation(cls, name: str, faces: tuple[Faces, ...]) -> Edges
```

Select current generated-face boundaries of a named operation.

```python
Edges.constituents() -> tuple[Edges, ...]
```

Return the flat ordered selectors composing this selection.

```python
Edges.to_dict() -> dict[str, object]
```

Retain the semantic selection for inspection.

Select groups relative to the owning component.

```python
from cbpf import Axis, Box, Edges, Faces
model = Box(80, 50, 15).fillet(2, edges=Edges.VERTICAL)
model = Box(80, 50, 15).fillet(2, edges=Edges.HORIZONTAL)
model = Box(80, 50, 15).fillet(2, edges=Edges.ALL)
model = Box(80, 50, 15).fillet(2, edges=Edges.parallel(Axis.X))
model = Box(80, 50, 15).fillet(2, edges=Edges.from_faces(Faces.TOP))
```

Select the single shared boundary of two cardinal faces.

```python
from cbpf import Box, FRONT, LEFT
model = Box(80, 50, 15).fillet(2, edges=FRONT + LEFT)
```

Select authored extrusion edges by names or typed references.

```python
from cbpf import Edges, Polygon2D
body = Polygon2D([("a", (0, 0)), ("b", (60, 0)), ("c", (60, 40)), ("d", (0, 40))]).extrude(15)
vertex = body.vertices["b"]
model = body.fillet(2, edges=Edges.from_vertices(vertex))
```

Select matching profile boundary edges on both extrusion ends.

```python
from cbpf import Edges, Polygon2D
body = Polygon2D([("a", (0, 0)), ("b", (60, 0)), ("c", (60, 40)), ("d", (0, 40))]).extrude(15)
model = body.chamfer(1, edges=Edges.from_profile("a", sides="both"))
```

Select one original extent along the sketch normal with top or bottom; the default both is unchanged for solids. Sheet flanges and hems require one explicit skin per named straight base segment.

```python
from cbpf import Edges, Polygon2D, Sketch
with Sketch("Blank") as blank:
    Polygon2D([("front", (0, 0)), ("right", (80, 0)),
               ("back", (80, 40)), ("left", (0, 40))])
sheet = blank.sheet_metal(thickness=2, bend_radius=2)
model = sheet.flange(edges=Edges.from_profile("right", sides="top"), height=20)
```

Named selections follow qualified surviving material edges, not arbitrary 3D topology. Unknown or removed names and ambiguous native lineage fail explicitly.

```python
from cbpf import Cylinder, Edges, Polygon2D
body = Polygon2D([("a", (0, 0)), ("b", (60, 0)), ("c", (60, 40)), ("d", (0, 40))]).extrude(15)
body = body - Cylinder(d=8, h=30).move(30, 20, 7.5)
model = body.fillet(2, edges=Edges.from_vertices("b"))
```

Select the extrusion edge generated by the unique shared vertex of two named profile segments. Segment order is irrelevant; neither name is a wildcard. Actual surviving edge identity is resolved by the backend.

```python
from cbpf import Edges, Polygon2D
body = Polygon2D([("a", (0, 0)), ("b", (60, 0)), ("c", (60, 40)), ("d", (0, 40))]).extrude(15)
model = body.fillet(2, edges=Edges.between("a", "b"))
```

Select the extrusion edge at a directed segment endpoint. Combine selectors with + for one native feature; overlapping selections resolve to one native edge. Exact names only. Fixed point lists are not composable.

```python
from cbpf import Edges, Polygon2D
body = Polygon2D([("a", (0, 0)), ("b", (60, 0)), ("c", (60, 40)), ("d", (0, 40))]).extrude(15)
model = body.fillet(2, edges=Edges.at_start("a") + Edges.at_end("b"))
```

Select generated cap boundaries of a named modifier operation. The body name stays unchanged.

```python
from cbpf import Box, Edges, Faces, FRONT, RIGHT
body = Box(60, 40, 24).chamfer(4, edges=FRONT + RIGHT, name="outer_corner")
model = body.chamfer(0.5, edges=Edges.from_operation("outer_corner", faces=(Faces.TOP,)))
```

Select actual shared edges between a named modifier's generated faces and the surviving side face of an original profile segment. Both operands must resolve on the same material history; stale, colliding or nonadjacent names fail explicitly.

```python
from cbpf import Edges, Polygon2D
body = Polygon2D([("a", (0, 0)), ("b", (60, 0)), ("c", (60, 40)), ("d", (0, 40))]).extrude(15)
body = body.chamfer(2, edges=Edges.between("a", "b"), name="bevel")
model = body.chamfer(0.5, edges=Edges.between("bevel", "a"))
```

Select the single outer rear rim edge of an open shell by exact source-face lineage. Both selectors are Faces values; mixing names and Faces is invalid.

```python
from cbpf import Box, Edges, Faces
tray = Box(95, 66, 24).shell(2, open=Faces.TOP)
model = tray.fillet(1, edges=Edges.between(Faces.OUTER_BACK, Faces.RIM_TOP))
```

Select one exact new join edge using the original named receiver and independently realized named tool. The ordered cardinal directions are scoped to the two operands in component coordinates, not to the final composite. Only an uninterrupted ordered join history of separately realized operands is supported; missing, ambiguous or split lineage fails explicitly.

```python
from cbpf import Edges, Faces, Rectangle2D
base = Rectangle2D(10, 10).move(-5, -5).extrude(20, name="Base")
lip = Rectangle2D(6, 3).move(2, -6.5).extrude(16, name="Lip").move(z=2)
model = (base + lip).fillet(0.8, edges=Edges.between("Base", "Lip", faces=(Faces.RIGHT, Faces.BACK)))
```


{{< /forge-details >}}

{{< forge-details "Backend specification — how the contract is realized" >}}

#### solidcraft · Plan {#bks-sc-joinedge-plan}

Bind exact ordered Combine join command indices and operand cardinals. Preserve direct primitive lowering for ordinary selectors and omit join-edge requests when not demanded.

Realizes: [`SPEC-JOINEDGE-INTENT`](#spec-joinedge-intent), [`SPEC-JOINEDGE-ROLES`](#spec-joinedge-roles), [`SPEC-JOINEDGE-SCOPE`](#spec-joinedge-scope)

#### solidcraft · Observe {#bks-sc-joinedge-observe}

Capture unique exact receiver faces before the first join and exact tool faces before consumption. Reject missing, ambiguous, nonexact or overlapping input identities.

Realizes: [`SPEC-JOINEDGE-INTENT`](#spec-joinedge-intent), [`SPEC-JOINEDGE-ROLES`](#spec-joinedge-roles)

#### solidcraft · Survive {#bks-sc-joinedge-survive}

Bind each requested singleton adjacency by its exact observed source faces through later joins, using the current native index only to bind the modifier. Reject missing, split, nonexact or unrelated adjacency instead of falling back.

Realizes: [`SPEC-JOINEDGE-INTENT`](#spec-joinedge-intent), [`SPEC-JOINEDGE-EDIT`](#spec-joinedge-edit)

#### solidcraft · Demand {#bks-sc-joinedge-demand}

Do not issue join-provenance topology queries on ordinary join histories without the scoped selector.

Realizes: [`SPEC-JOINEDGE-SCOPE`](#spec-joinedge-scope), [`SPEC-JOINEDGE-COMPAT`](#spec-joinedge-compat)

{{< /forge-details >}}

## Verification evidence

**14 verification obligations** · 5 functional specifications · 4 backend specifications

Snapshot: **step0130** · Qualification: **passed (adopted)**

Qualified source: `42867ccc9423ea34e79ca8b856c7d289fe04bb5a`

Expand a check to see its acceptance criteria, test implementation and observed cases. A declared test is not evidence that it passed or that its assertions are sufficient.

Native runtime: solidcraft-cli 0.57.0.

[Full verification matrix](../../verification-matrix/)

{{< forge-record "ver-joinedge-intent" "Intent" "Frontend unit" "ok" "1 passed" >}}

Build the named join spine with moved and mirrored copied tools and combine two scoped selectors.

**Acceptance criteria**

- Receiver name is Base; exact first serialized selector and ordered member serialization agree.

Verification ID: `VER-JOINEDGE-INTENT`

Verifies: [`SPEC-JOINEDGE-INTENT`](#spec-joinedge-intent)

Owner: unit.frontend

Test: **[TEST-JOINEDGE-INTENT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/42867ccc9423ea34e79ca8b856c7d289fe04bb5a/tests/unit/frontend/test_join_edge_intent.py#L9)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_join_edge_intent.py::test_join_between_retains_order_and_original_receiver | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/428563e517caabdeeb0c65aa6bd3b55eadde96d0/current/step0130/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-joinedge-overloads" "Overloads" "Frontend unit" "ok" "1 passed" >}}

Construct old name/name and cardinal/cardinal selectors and a scoped pair of equal directions.

**Acceptance criteria**

- Both old serializations are unchanged and the scoped selector retains equal cardinal directions.

Verification ID: `VER-JOINEDGE-OVERLOADS`

Verifies: [`SPEC-JOINEDGE-COMPAT`](#spec-joinedge-compat)

Owner: unit.frontend

Test: **[TEST-JOINEDGE-OVERLOADS](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/42867ccc9423ea34e79ca8b856c7d289fe04bb5a/tests/unit/frontend/test_join_edge_intent.py#L36)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_join_edge_intent.py::test_old_between_overloads_are_unchanged | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/428563e517caabdeeb0c65aa6bd3b55eadde96d0/current/step0130/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-joinedge-invalid" "Invalid" "Frontend unit" "ok" "8 passed" >}}

Construct eight invalid scoped names and cardinal combinations.

**Acceptance criteria**

- Every combination raises the expected ForgeError.

Verification ID: `VER-JOINEDGE-INVALID`

Verifies: [`SPEC-JOINEDGE-INTENT`](#spec-joinedge-intent)

Owner: unit.frontend

Test: **[TEST-JOINEDGE-INVALID](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/42867ccc9423ea34e79ca8b856c7d289fe04bb5a/tests/unit/frontend/test_join_edge_intent.py#L71)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_join_edge_intent.py::test_invalid_scoped_selector_fails&#91; Base-Lip-faces2&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/428563e517caabdeeb0c65aa6bd3b55eadde96d0/current/step0130/tests/unit.xml) |
| tests/unit/frontend/test_join_edge_intent.py::test_invalid_scoped_selector_fails&#91;-Lip-faces1&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/428563e517caabdeeb0c65aa6bd3b55eadde96d0/current/step0130/tests/unit.xml) |
| tests/unit/frontend/test_join_edge_intent.py::test_invalid_scoped_selector_fails&#91;Base-Base-faces0&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/428563e517caabdeeb0c65aa6bd3b55eadde96d0/current/step0130/tests/unit.xml) |
| tests/unit/frontend/test_join_edge_intent.py::test_invalid_scoped_selector_fails&#91;Base-Faces.BACK-faces7&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/428563e517caabdeeb0c65aa6bd3b55eadde96d0/current/step0130/tests/unit.xml) |
| tests/unit/frontend/test_join_edge_intent.py::test_invalid_scoped_selector_fails&#91;Base-Lip-faces3&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/428563e517caabdeeb0c65aa6bd3b55eadde96d0/current/step0130/tests/unit.xml) |
| tests/unit/frontend/test_join_edge_intent.py::test_invalid_scoped_selector_fails&#91;Base-Lip-faces4&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/428563e517caabdeeb0c65aa6bd3b55eadde96d0/current/step0130/tests/unit.xml) |
| tests/unit/frontend/test_join_edge_intent.py::test_invalid_scoped_selector_fails&#91;Base-Lip-faces5&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/428563e517caabdeeb0c65aa6bd3b55eadde96d0/current/step0130/tests/unit.xml) |
| tests/unit/frontend/test_join_edge_intent.py::test_invalid_scoped_selector_fails&#91;Faces.RIGHT-Lip-faces6&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/428563e517caabdeeb0c65aa6bd3b55eadde96d0/current/step0130/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-joinedge-roles" "Roles" "Frontend unit" "ok" "3 passed" >}}

Request three reversed, missing or unrelated receiver/tool pairs.

**Acceptance criteria**

- Every request raises the unique named receiver and tool diagnostic.

Verification ID: `VER-JOINEDGE-ROLES`

Verifies: [`SPEC-JOINEDGE-ROLES`](#spec-joinedge-roles)

Owner: unit.frontend

Test: **[TEST-JOINEDGE-ROLES](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/42867ccc9423ea34e79ca8b856c7d289fe04bb5a/tests/unit/frontend/test_join_edge_intent.py#L85)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_join_edge_intent.py::test_join_requires_exact_source_roles&#91;Base-Missing&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/428563e517caabdeeb0c65aa6bd3b55eadde96d0/current/step0130/tests/unit.xml) |
| tests/unit/frontend/test_join_edge_intent.py::test_join_requires_exact_source_roles&#91;Lip-Base&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/428563e517caabdeeb0c65aa6bd3b55eadde96d0/current/step0130/tests/unit.xml) |
| tests/unit/frontend/test_join_edge_intent.py::test_join_requires_exact_source_roles&#91;Other-Lip&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/428563e517caabdeeb0c65aa6bd3b55eadde96d0/current/step0130/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-joinedge-history" "History" "Frontend unit" "ok" "1 passed" >}}

Request a repeated tool label and a join followed by a cut.

**Acceptance criteria**

- Each fails with its explicit identity or uninterrupted-history diagnostic.

Verification ID: `VER-JOINEDGE-HISTORY`

Verifies: [`SPEC-JOINEDGE-ROLES`](#spec-joinedge-roles), [`SPEC-JOINEDGE-SCOPE`](#spec-joinedge-scope)

Owner: unit.frontend

Test: **[TEST-JOINEDGE-HISTORY](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/42867ccc9423ea34e79ca8b856c7d289fe04bb5a/tests/unit/frontend/test_join_edge_intent.py#L101)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_join_edge_intent.py::test_join_rejects_repeated_roles_and_intervening_cut | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/428563e517caabdeeb0c65aa6bd3b55eadde96d0/current/step0130/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-joinedge-plan" "Plan" "Backend unit" "ok" "1 passed" >}}

Plan three separately realized joins and two root selectors, then plan an ordinary selector.

**Acceptance criteria**

- Exact join ordinals, predecessor targets and ordered cardinals agree; no named picks; ordinary plan has no join-edge requests.

Verification ID: `VER-JOINEDGE-PLAN`

Verifies: [`BKS-SC-JOINEDGE-PLAN`](#bks-sc-joinedge-plan)

Owner: unit.backend

Test: **[TEST-JOINEDGE-PLAN](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/42867ccc9423ea34e79ca8b856c7d289fe04bb5a/tests/unit/backend/test_join_edge_binding.py#L15)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/test_join_edge_binding.py::test_join_plan_binds_ordered_command_dependencies | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/428563e517caabdeeb0c65aa6bd3b55eadde96d0/current/step0130/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-joinedge-direct" "Direct" "Backend unit" "ok" "1 passed" >}}

Plan scoped and ordinary selectors on a directly lowered primitive join.

**Acceptance criteria**

- Scoped selector fails with the separately realized operands diagnostic; ordinary lowering has no CombineCommand.

Verification ID: `VER-JOINEDGE-DIRECT`

Verifies: [`SPEC-JOINEDGE-SCOPE`](#spec-joinedge-scope), [`BKS-SC-JOINEDGE-PLAN`](#bks-sc-joinedge-plan)

Owner: unit.backend

Test: **[TEST-JOINEDGE-DIRECT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/42867ccc9423ea34e79ca8b856c7d289fe04bb5a/tests/unit/backend/test_join_edge_binding.py#L56)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/test_join_edge_binding.py::test_direct_primitive_join_does_not_change_existing_lowering | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/428563e517caabdeeb0c65aa6bd3b55eadde96d0/current/step0130/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-joinedge-observe" "Observe" "Backend unit" "ok" "1 passed" >}}

Observe two operand pairs and their topology through two joins with a mirrored identity and distractor.

**Acceptance criteria**

- Exact receiver and tool identities survive, pending pair remains unresolved before its join, and each pair binds its current expected index.

Verification ID: `VER-JOINEDGE-OBSERVE`

Verifies: [`BKS-SC-JOINEDGE-OBSERVE`](#bks-sc-joinedge-observe), [`BKS-SC-JOINEDGE-SURVIVE`](#bks-sc-joinedge-survive)

Owner: unit.backend

Test: **[TEST-JOINEDGE-OBSERVE](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/42867ccc9423ea34e79ca8b856c7d289fe04bb5a/tests/unit/backend/test_join_edge_binding.py#L75)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/test_join_edge_binding.py::test_observation_retains_original_face_through_later_join | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/428563e517caabdeeb0c65aa6bd3b55eadde96d0/current/step0130/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-joinedge-bad-input" "Bad input" "Backend unit" "ok" "4 passed" >}}

Supply four invalid pre-join source-face observations.

**Acceptance criteria**

- Missing, ambiguous, nonexact and overlapping identities all raise ForgeError.

Verification ID: `VER-JOINEDGE-BAD-INPUT`

Verifies: [`BKS-SC-JOINEDGE-OBSERVE`](#bks-sc-joinedge-observe)

Owner: unit.backend

Test: **[TEST-JOINEDGE-BAD-INPUT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/42867ccc9423ea34e79ca8b856c7d289fe04bb5a/tests/unit/backend/test_join_edge_binding.py#L108)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/test_join_edge_binding.py::test_observation_rejects_invalid_original_operand&#91;ambiguous&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/428563e517caabdeeb0c65aa6bd3b55eadde96d0/current/step0130/tests/unit.xml) |
| tests/unit/backend/test_join_edge_binding.py::test_observation_rejects_invalid_original_operand&#91;missing&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/428563e517caabdeeb0c65aa6bd3b55eadde96d0/current/step0130/tests/unit.xml) |
| tests/unit/backend/test_join_edge_binding.py::test_observation_rejects_invalid_original_operand&#91;nonexact&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/428563e517caabdeeb0c65aa6bd3b55eadde96d0/current/step0130/tests/unit.xml) |
| tests/unit/backend/test_join_edge_binding.py::test_observation_rejects_invalid_original_operand&#91;overlap&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/428563e517caabdeeb0c65aa6bd3b55eadde96d0/current/step0130/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-joinedge-bad-result" "Bad result" "Backend unit" "ok" "4 passed" >}}

Supply four invalid subsequent topology results.

**Acceptance criteria**

- Missing, split, nonexact and unrelated adjacency all raise ForgeError.

Verification ID: `VER-JOINEDGE-BAD-RESULT`

Verifies: [`BKS-SC-JOINEDGE-SURVIVE`](#bks-sc-joinedge-survive)

Owner: unit.backend

Test: **[TEST-JOINEDGE-BAD-RESULT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/42867ccc9423ea34e79ca8b856c7d289fe04bb5a/tests/unit/backend/test_join_edge_binding.py#L133)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/test_join_edge_binding.py::test_observed_join_pair_must_survive_exactly_once&#91;missing&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/428563e517caabdeeb0c65aa6bd3b55eadde96d0/current/step0130/tests/unit.xml) |
| tests/unit/backend/test_join_edge_binding.py::test_observed_join_pair_must_survive_exactly_once&#91;nonexact&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/428563e517caabdeeb0c65aa6bd3b55eadde96d0/current/step0130/tests/unit.xml) |
| tests/unit/backend/test_join_edge_binding.py::test_observed_join_pair_must_survive_exactly_once&#91;split&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/428563e517caabdeeb0c65aa6bd3b55eadde96d0/current/step0130/tests/unit.xml) |
| tests/unit/backend/test_join_edge_binding.py::test_observed_join_pair_must_survive_exactly_once&#91;unrelated&#93; | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/428563e517caabdeeb0c65aa6bd3b55eadde96d0/current/step0130/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-joinedge-native-fillet" "Native fillet" "Forge native" "ok" "1 passed" >}}

Execute two root fillets after four joins, reopen and edit height from 20 to 22.

**Acceptance criteria**

- One modifier has exactly two references; one closed named body retains independent volume and bounds and two radius 0.8 cylinders with exact expected centers and vertical axes throughout.

Verification ID: `VER-JOINEDGE-NATIVE-FILLET`

Verifies: [`SPEC-JOINEDGE-INTENT`](#spec-joinedge-intent), [`SPEC-JOINEDGE-EDIT`](#spec-joinedge-edit), [`BKS-SC-JOINEDGE-SURVIVE`](#bks-sc-joinedge-survive)

Owner: integration.forge

Test: **[TEST-JOINEDGE-NATIVE-FILLET](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/42867ccc9423ea34e79ca8b856c7d289fe04bb5a/tests/integration/forge/test_boolean_join_edges_native.py#L13)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_boolean_join_edges_native.py::test_mirrored_join_roots_survive_later_joins_and_saved_edit | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/428563e517caabdeeb0c65aa6bd3b55eadde96d0/current/step0130/native-workers/worker-2/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-joinedge-demand-runtime" "Demand runtime" "Backend unit" "ok" "1 passed" >}}

Execute an ordinary join history with a scripted runtime and inspect the join-provenance observation calls.

**Acceptance criteria**

- No join-provenance topology query is issued; the existing pure planning assertion alone is not runtime proof.

Verification ID: `VER-JOINEDGE-DEMAND-RUNTIME`

Verifies: [`BKS-SC-JOINEDGE-DEMAND`](#bks-sc-joinedge-demand)

Owner: unit.backend

Test: **[TEST-JOINEDGE-DEMAND-RUNTIME](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/42867ccc9423ea34e79ca8b856c7d289fe04bb5a/tests/unit/backend/test_join_demand_runtime.py#L13)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/backend/test_join_demand_runtime.py::test_ordinary_combine_does_not_query_join_provenance | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/428563e517caabdeeb0c65aa6bd3b55eadde96d0/current/step0130/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-record "ver-joinedge-native-chamfer" "Native chamfer" "Forge native" "ok" "1 passed" >}}

Execute a scoped native chamfer with independent asymmetric join-edge geometry expectations.

**Acceptance criteria**

- The exact selected root bevel is independently measured; the native fillet test is not a chamfer proof.

Verification ID: `VER-JOINEDGE-NATIVE-CHAMFER`

Verifies: [`SPEC-JOINEDGE-INTENT`](#spec-joinedge-intent), [`BKS-SC-JOINEDGE-SURVIVE`](#bks-sc-joinedge-survive)

Owner: integration.forge

Test: **[TEST-JOINEDGE-NATIVE-CHAMFER](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/42867ccc9423ea34e79ca8b856c7d289fe04bb5a/tests/integration/forge/test_boolean_join_edges_native.py#L67)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/integration/forge/test_boolean_join_edges_native.py::test_scoped_join_root_chamfer | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/428563e517caabdeeb0c65aa6bd3b55eadde96d0/current/step0130/native-workers/worker-2/tests/backend.xml) |

{{< /forge-record >}}

{{< forge-record "ver-shell-pair-intent" "Pair intent" "Frontend unit" "ok" "1 passed" >}}

Construct the neutral shell-relative edge pair.

**Acceptance criteria**

- Exact pair is retained and invalid cardinal-only usage raises ForgeError.

Verification ID: `VER-SHELL-PAIR-INTENT`

Verifies: `geometry.edges`, `SPEC-SHELL-RIM-EDGE`

Owner: unit.frontend

Test: **[TEST-SHELL-PAIR-INTENT](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/42867ccc9423ea34e79ca8b856c7d289fe04bb5a/tests/unit/frontend/test_shell.py#L53)**

| Exact pytest case | Outcome |
| --- | --- |
| tests/unit/frontend/test_shell.py::test_shell_relative_edge_pair_is_explicit | [passed](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/428563e517caabdeeb0c65aa6bd3b55eadde96d0/current/step0130/tests/unit.xml) |

{{< /forge-record >}}

{{< forge-details "Controlled specification references" >}}

| Identity | Contract | Refines / realizes |
| --- | --- | --- |
| [`SPEC-JOINEDGE-INTENT`](#spec-joinedge-intent) | Intent | `REQ-002`, `REQ-012` |
| [`SPEC-JOINEDGE-COMPAT`](#spec-joinedge-compat) | Compat | — |
| [`SPEC-JOINEDGE-ROLES`](#spec-joinedge-roles) | Roles | `REQ-014` |
| [`SPEC-JOINEDGE-SCOPE`](#spec-joinedge-scope) | Scope | — |
| [`SPEC-JOINEDGE-EDIT`](#spec-joinedge-edit) | Edit | `REQ-013` |
| [`BKS-SC-JOINEDGE-PLAN`](#bks-sc-joinedge-plan) | Plan | [`SPEC-JOINEDGE-INTENT`](#spec-joinedge-intent), [`SPEC-JOINEDGE-ROLES`](#spec-joinedge-roles), [`SPEC-JOINEDGE-SCOPE`](#spec-joinedge-scope) |
| [`BKS-SC-JOINEDGE-OBSERVE`](#bks-sc-joinedge-observe) | Observe | [`SPEC-JOINEDGE-INTENT`](#spec-joinedge-intent), [`SPEC-JOINEDGE-ROLES`](#spec-joinedge-roles) |
| [`BKS-SC-JOINEDGE-SURVIVE`](#bks-sc-joinedge-survive) | Survive | [`SPEC-JOINEDGE-INTENT`](#spec-joinedge-intent), [`SPEC-JOINEDGE-EDIT`](#spec-joinedge-edit) |
| [`BKS-SC-JOINEDGE-DEMAND`](#bks-sc-joinedge-demand) | Demand | [`SPEC-JOINEDGE-SCOPE`](#spec-joinedge-scope), [`SPEC-JOINEDGE-COMPAT`](#spec-joinedge-compat) |

{{< /forge-details >}}

