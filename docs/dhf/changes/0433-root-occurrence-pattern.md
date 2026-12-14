# Change 0433 — Root occurrence pattern (S164)

Maintainer approval: 2026-12-14 15:08 UTC. Public API extension, bounded root occurrence pattern. Refs #947/#948/#1033/#1040. S163 accepted and archived. Candidate base `61c5a54d1ad07c54336eb721c132c7754bc856d4`.

## 1. Objective

Author a single editable occurrence pattern without creating independent
component definitions, freezing generated placement identities, or
confusing an occurrence result with material. Preserve an exact
authored root placement and its shared definition. Count includes the
source; count one still represents a managed pattern.

## 2. Approved public API

```python
from cbpf import Axis, Box, Component, Parameter

count = Parameter("count", 3, unit="")
pitch = Parameter("pitch", 15, unit="mm")
offset = Parameter("offset", 20, unit="mm")
height = Parameter("height", 4, unit="mm")

with Component("Part") as part:
    Box(6, 4, height)

part.at(x=offset, y=5, rotation=(0, 0, 90))
row = part.linear_pattern(count=count, spacing=pitch, direction=Axis.X)
model = row
```

Approved signature:
`Component.linear_pattern(*, count: Scalar, spacing: Scalar,
direction: Axis | Vector = Axis.X) -> OccurrencePattern`.

The method is a new extension, not existing CBPF support. Use one
small terminal producer handle, not a list, generic collection or
new assembly framework. The handle is not a Component or Occurrence.
It has no indexing, iteration, member selection, copy, move, joints,
metadata or downstream pattern composition in this step.
The earlier alternative returned None and made the pattern an
implicit action of the source. It is not recommended because it
would obscure the independent result identity and explicit model
selection. A Component return would incorrectly imply one placement.

Count is dimensionless, integer and positive, with the existing body
pattern initial limit of 500; spacing is a positive length; direction
uses the existing literal Axis/Vector normalization in parent axes,
not the rotated component's local axes. Symbolic expressions remain
symbolic. The public contract does not promise arbitrary invalid saved
parameter edits are valid. No suppression, alternate alignment, circular
or rectangular two-axis API is included.

Implicit model collection retains the source and pattern action plus
unrelated roots. Explicit model=row selects the source, its preceding
placements and the exact pattern. Explicit model=part intentionally
selects the original placement only. Explicit assembly composition
using the terminal producer handle is deferred; use implicit collection
for the initial model with independent siblings. No generated placement
is a Python-authored component.

## 3. Neutral intent and supported execution

Keep the neutral source type ComponentIR | OccurrenceIR, exact object
identity and owner-local serialization index. Neutral validation
requires an earlier occurrence in the same owner, valid quantities,
and an unambiguous immutable producer. It does not impose SolidCraft's
first-root rule on every future backend. An owner may represent the
intent even when the adapter explicitly refuses it. No engine IDs,
display names, command strings or material operands in this IR.

First supported SolidCraft scope: a single terminal root pattern on the
first occurrence of an authored component definition, with independent
earlier siblings retained. Leaf root proof includes an editable
translation, literal rotation and shared editable body height. No
later linked occurrence source, nested occurrence path, repeated
producer, source-related subsequent placement or copy, relative
placement dependency, joint, configuration, exploded view or drawing
of the generated collection. Reject unverified combinations before
execution. Whole named root subassembly with two independent leaf definitions
and a supported prior local placement now has measured evidence.
The same exact first-root producer mechanism applies. Initial
scope includes this bounded root subassembly case; an
arbitrary nested occurrence path as the source remains unsupported.

The pinned engine's finish_pattern / first_root_placements
implementation resolves exact first root paths to managed component
patterns and otherwise returns free placements with a warning and
no feature. This is a backend limitation (#1033), not a reason to
restrict the neutral type or substitute a definition name. Require
the exact observed source path and a managed feature, even at count one.
Do not use a Python loop or rebuild a document as a fallback.

## 4. Ordered implementation plan

1. After approval, open the numbered change with pinned production
   comparison, public API and acceptance. Activate step0164 only in
   that candidate. Retain all accepted S163 source and evidence.
2. Add immutable OccurrencePatternIR in the existing component IR and
   owner validation/serialization. Reuse scalar and direction
   validation; dimensionless count field, length spacing field.
   Source indices remain authored identities, not runtime IDs.
3. Add the terminal handle and public method in existing component
   authoring. Register one non-consuming producer using existing
   owner collection, with atomic rejection and no generated roots.
   Preserve component sealing, explicit copy and placement behavior.
4. Extend compiler.py implicit roots and explicit producer selection.
   Select the exact prior source and placement actions; prove source
   bytes/file equivalence, units and selection. Existing explicit
   model=Component, model=Occurrence diagnostic and unnamed Assembly
   selection semantics must remain unchanged.
5. Extend AssemblyPlan and SolidCraft AssemblyExecutor with an ordered
   pattern action after existing placement realization. Preflight
   source eligibility, owner and unsupported dependencies before
   any CAD edits. MitCAD must refuse the neutral action explicitly.
   Keep the existing assembly definitions/copies/placements path.
6. In existing commands/pattern.py add a narrowly typed assembly
   command if needed, distinct from material PatternCommand binding.
   Convert expressions through the existing scalar translation,
   bind exactly one observed root occurrence path, and use one
   solid.pattern.rectangular managed feature.
7. Extend existing Design evidence with one producer-level observed
   pattern result (feature, source placement, definition, parent,
   generated IDs). Explicit OccurrenceResult.source still denotes
   an explicit linked copy; do not fabricate one per generated
   member or create a second authored-instance registry. Retain
   the source identity in the existing lookup. Include managed
   feature in existing feature evidence.
8. Validate component.list before/after, exact addition delta,
   root parent links and same definition, no duplicate/foreign IDs,
   unchanged retained transforms and body membership. Account for
   additions in existing verify_assembly_ownership. At initial n,
   observe exactly n-1 additions; require count-one feature even
   with empty additions. Never infer identity by list order.
9. Add cheap unit/architecture/source checks first, then measured
   replay with independent expected geometry. Trace functional and
   backend specifications, specific verification criteria, tests
   and executable example. Full current-tree Ready, owner merge,
   permanent tests and exact immutable snapshot before subsequent
   dependent product changes.

## 5. Acceptance

| Layer | Criterion |
| --- | --- |
| Public/neutral | Reject invalid or nonintegral count, invalid pitch/direction, stale/cross-owner source and incompatible terminal use without modifying collected roots; preserve exact source and independent geometry. |
| Source | Implicit and explicit producer selection retain correct actions, parameter units, original-only explicit selection, neutral serialization and file/memory equality. |
| Translation | Supported exact first root source and expression binding; fail before CAD commands for later linked/nested source and unsupported combinations. MitCAD rejects without altering neutral intent. |
| Adapter effects | Managed feature, count-one empty additions, exact root and definition membership, original plus unrelated transforms unchanged, duplicate/foreign IDs or missing feature refused; no generated authored instance. |
| Geometry/replay | Rotated 6 x 4 x h component, initial counts one/two, signed parent axes and nonprincipal vectors, count growth/shrink, pitch, source translation and definition height edits, saved reopen; exact geometry and poses with independent sibling/definition and root witness. Whole named root subassembly retains its two child definitions and local occurrence poses. |
| Regression | Existing explicit copies, component placements, material patterns, joint cuts, drawings, exploded views and ownership unchanged. No production SCPF changes or consumer migration. |

## 6. Evidence and compatibility

S163 accepted tree 7c0dfe951853c46f97277501ca5fc10233e3ca54,
snapshot/step0163 at 2a335c7b8c2c7e0d6be45de9cece4884898912e9.
Pinned SolidCraft 0.61.0 at 4779e45a4dc7e81bded1b43a708281fc55cd3988.
#1026 run 49296874380 passed seven focused measured occurrence cases.
#1040 runs 49301384463 and 49302546780 passed respectively twelve
signed principal-axis and twenty principal/nonprincipal cases.
Run 49303386759 at ffab1237 passed all twenty direction cases plus
two whole root subassembly cases (52.7 s total, 13.09 s measured).
The root assembly's child definitions and local occurrence identities
remain shared across every generated root placement. Counts one/two,
growth/shrink, source translation, pitch and child height edits and
reopen passed. This does not imply nested child path pattern support.
These are direct-engine results, not public CBPF acceptance.
Pinned production SCPF 0baee90cba948910821673293c2c58b8c58673f5
uses explicit ModelInstance.copy, semantic OccurrenceIR and ordered
Assembly occurrences. No parametric occurrence-pattern method was
found in those component/assembly public contracts. Preserve existing
copy/placement semantics; this is a CBPF extension, not parity.


## 7. Additional observed member identity (2026-12-14)

[49313773260](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49313773260)
on #1040 at `bd0419352e1673165bef15548ea3ea27424a14fc` passed 23
measured cases (16.33 s geometry). The additional root leaf case
records the occurrence ID at each independently verified pattern
station. Counts 2→4→3→1→4, pitch, source translation and definition
height edits retain every surviving station's ID, including across
saved reopening. The source and independently authored linked sibling
remain unchanged as identities, all occurrences share the same
definition, and geometry and root ownership remain exact.

This is evidence for retention within this bounded linear occurrence
pattern, not a guarantee of identity for removed/reintroduced members,
arbitrary nested paths, or material body patterns. No member-selection,
move/copy, indexing, or downstream pattern composition is added to the
proposed terminal public handle. Keep producer-level evidence separate
from future member-selector semantics. The public contract is approved; the implementation still requires full acceptance.

## 8. Candidate evidence before Ready

[49323461766](https://github.com/brainboxemb/lib.py.cad.cbpf/actions/runs/49323461766)
at `3f6cb91a2a657a16102245deaa2c05d397bcbbaf` passed 2118 unit,
487 integration and seven architecture tests, API/source and test
contracts, plus 24 selected SolidCraft cases (14.6 s backend phase).
All affected build, documentation, verification and Pages module jobs
passed. The actual public example and all 23 adapted geometry cases
passed, including count-one creation, every tested direction, saved
edits, subassembly ownership and surviving station identities. This
is focused candidate evidence, not the full Ready acceptance.
Restore the inherited build request before Ready so ci.yml owns the
complete active-step selection. Full regression, owner merge,
permanent evidence and archive remain required.
