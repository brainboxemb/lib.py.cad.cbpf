# Step0014 design log — Diagnostics and logging

Status: candidate; approved change 0034, #76. S13 base 95874cda; candidate run 46616315919 passed.

## Decisions

- Kernel-owned geometric validation; no new geometry calculations.
- Standard logging with explicit base directory and timestamped sessions.
- Human-readable logs and structured diagnostics are separate from raw native evidence.
- Runtime errors propagate; failed execution cannot be continued in the same native session.
- Existing modeling API and neutral IR unchanged.


- Context-local authoring roots replace a mandatory model variable.
- Boolean operands and transformed children are consumed by identity.
- Existing explicit model selection remains a compatibility override.
- ModelIR is unchanged; native execution plans track final root results.
- Empty and multiple native result identities are represented without guessing.
- A downstream operation still requires one live body per operand.
- No components or copy semantics introduced.
- Shared geometry values, frame math and diagnostics now live in
  `forge/shared/`; top-level public exports remain unchanged. Internal
  module paths change; shared modules never import other layers.

- Frontend primitive families mirror the backend categories: `primitives2d`
  and `primitives3d`. Sketch retains its own context; the primitive classes
  depend on the sketch scope, never the reverse.

## Carried limitations

| ID | Limitation | Trigger |
| --- | --- | --- |
| S6-L01 | Native empty intersection rejected by SolidCraft; downstream multi-body/empty operations unsupported | #44 before broader Boolean support |
| S6-L03 | Primitive placement resolved before native history | Feature reference proof |
| S7-L01 | No general rotate or AxisLine | Transform/pattern use case |
| S8-L01 | Composite bounds anchors deferred | Result bounds/topology |
| S8-L02 | No parameter or persistent native dependency | Parametric proof |
| S9-L01 | Primitive datums; no custom handles/corners/edges | Mounting use cases |
| S9-L02 | Cartesian box rotation; repeated relative placement deferred | Rigid transform proof |
| S9-L03 | Immutable snapshot references, not topology handles | REQ-012/013 |
| S10-L01 | On and align use cardinal construction datums | Actual topology queries |
| S10-L02 | Align requires parallel normals; no axis mask | Alignment use case |
| S11-L01 | Standalone named planes; no attached sketch | Attached sketch proof |
| S11-L02 | Rectangle/circle only; general overlapping planar material regions deferred | S12 review |
| S11-L03 | No user constraints, profile chains or associative patterns | Dedicated proof |
| S11-L04 | Curve IDs checked during execution, not yet exposed as reusable feature bindings | Profile/feature pattern proof |

## Production comparison

Pinned production Forge main: 538faa7e999b5b40c111d1a7c105bbceb15c7ce5.
This step adds implicit script-root collection to the experiment; no
claim of production loader compatibility. Existing explicit selection
and Shape operations remain supported. Component/Occurrence.copy()
remains deferred. All S12 extrusion and earlier deferred gaps remain.

## Native cardinality evidence

Run 46615310221: independent disjoint and overlapping bodies survived
save/reopen; split cut produced two closed 10000 mm³ bodies with the
expected bounds and survived save/reopen. Empty intersection was explicitly
rejected by SolidCraft (`the intersection is empty`), not represented as a
successful zero-body result. Preserve the observed rejection and trace as
an expected native limitation; any other error still fails qualification.
Issue #44 stays open. No geometry emulation or implicit deletion.

## S14 qualification evidence

Initial candidate run 46620491967 passed all five gates: 32 static/tool,
181 unit, 25 integration, 52 native passed and one expected native
limitation, one documentation test. Final acceptance extends the same
native independent-body and empty-intersection cases with library-owned
log assertions, plus deterministic collision, repeated sessions, CLI
failure and malformed-response/cleanup coverage. The empty intersection
is a passed diagnostic test only, never successful geometry (#44).
