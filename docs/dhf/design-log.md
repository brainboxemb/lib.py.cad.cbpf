# Step0200 — Geometry-independent extrusion taper (Candidate)

[CR 0483](changes/0483-s200-sketch-taper.md), #450.
SCPF v0.30.9 retains a specialized box taper; CBPF preserves its
existing extrude(taper_deg=...) API and removes the taper-only source
type and sketch-composition guard. Normal source, region, extent and
receiver validation remain in their current owners. The existing
SolidCraft extrusion command carries the angle. No new geometry
translation path or MitCAD coverage change.

# Step0199 — Original profile edge groups (Accepted)

[CR 0482](changes/0482-s199-original-profile-groups.md), #1205.
Compare production SCPF v0.30.9: preserve existing named segment selectors;
add exact original entity references for multiple sketch contours and applied
cut surfaces. No existing model source migration. The existing receiver
history and observed sketch curve groups bind the selected surfaces; no
geometry-class rules or alternate coordinate path. Whole-body copies,
transforms and generated sketch patterns are outside this bounded scope.
MitCAD coverage is unchanged. Primary, Extended and archive acceptance
remain required. Catalog #694 tracks the separate bore corner difference.

# Step0193 — ISO 7200 drawing title block (Candidate)

[CR 0476](changes/0476-s193-iso7200.md), #1197.
Compared with [SCPF v0.30.9](https://github.com/brainboxemb/lib.py.cad.scpf/tree/v0.30.9),
CBPF adds one supported style to the same drawing declaration signature.
The previous choices retain their behavior. DrawingIR validates the style;
the existing SolidCraft drawing adapter forwards it without a new path.
No change to the model geometry, template default or export mechanism.
The focused drawing test passed, including six persisted fields and PDF/PNG.
Full and permanent verification and archive remain required.

# Step0192 — Complete join/cut feature mirror (Candidate)

[CR 0475](changes/0475-s192-join-cut-mirror.md), #475.
Preserve existing mirror source selection and feature semantics; compare
production SCPF at [stable 527b96c](https://github.com/brainboxemb/lib.py.cad.scpf/tree/527b96c03f96021f738b033b36d67062b8e3e8e9/cadlib/src/scpf).
This is a bounded CBPF correction, not a claim of full SCPF mirror parity.
The common semantic source predicate admits a complete consecutive
join/cut suffix across YZ; shared exact span validation confirms each
receiver-bound command, including multiple consumed Combine tools.
No geometry producer whitelist, frontend/IR change, new executor path
or fallback. The focused feature-span tests and actual unchanged clevis
model passed. Full and permanent verification and archive remain required.
The separate ISO 7200 drawing correction is #1197.

# Step0191 — Assembly compatibility / SolidCraft 0.79.0 (Accepted)

[CR 0474](changes/0474-s191-assembly-effects.md), #1191.
Use the exact SolidCraft 0.79.0 runtime. When either of the two measured
operations reports changes to already completed bodies, compare the
creating response with timeline.inspect for the same evaluated feature.
Check the feature identity, active component, evaluated status, complete
body inventory, local changes, creations and removals. Only the false
foreign change reports may be omitted. Keep original response tracing,
existing transition validation, public API and geometry tolerances.
The temporary 0.77 pre/post measurement approach is not integrated.
Full released-tag and permanent verification, Extended and archive passed.
Snapshot `a83e4ca6f822621cd4f6f1822def143cdcf9b485` matches the accepted tree.
[Completion review](history/reviews/step0191-assembly-effects.md).
Upstream SolidCraft #46242 remains open.

# Step0190 — Sweep, Pipe and Coil (Accepted)

[Change Request 0473](changes/0473-s190-profile-path.md), #1190.
The [production comparison](https://github.com/brainboxemb/lib.py.cad.scpf/tree/8eed0fe69f2eae83ab70fa751810389cb067feec/cadlib/src/scpf)
preserves Sketch.line, Sketch.chain, the keyword style of Sketch.revolve
and Tube's outer diameter and inward wall. Production's Sketch and
top-level exports at this revision lack these four entry points. They
are additive CBPF operations. Existing models need no source changes.
No compatibility claim extends to twist, rails, arbitrary spatial
paths, section variants or additional axes.

The original Sketch objects supply section and guide roles to
Shape3DOperationIR. The existing section planner binds closed sections,
while the same ordered curve observation used by path patterns binds
the guide. Pipe and round wire need no fabricated profile. Only the
SolidCraft translator selects diameter, section_size and revolutions.
Saved models retain the requested quantity pair so either input can
change independently. No Pattern, Mirror or result ledger special case
is needed. MitCAD remains experimental.
[Completion review](history/reviews/step0190-profile-path.md).

# Step0189 — SolidCraft 0.77.0 compatibility (Accepted)

[Change Request 0472](changes/0472-s189-solidcraft-077.md), #1187.
Use the released Docker v0.3.20 image and its exact digest. The initial
full run found 14 oriented Split regressions due to changed body naming.
Identify the two validated pieces using their face points relative to
the initial plane. Retain the single Split, exact owner validation,
managed removal and shared Move implementation. The focused run
53121058039 passed all 23 selected backend cases. Permanent verification and Extended passed.
[Snapshot review](history/reviews/step0189-solidcraft-077.md). No new public modeling API, broader
Split scope or changed geometry tolerances.

# Step0188 — SolidCraft 0.74.0 compatibility (Accepted)

[Change Request 0470](changes/0470-s188-solidcraft-074.md), #1181.
Runtime identity remains owned by ci.yml. SolidCraft 0.74.0 / Docker
v0.3.16 passed full qualification, Extended and archive acceptance.
No product source or public signatures changed. Verification retains
the existing geometry oracles and fixed profile identities, including
the new native omission warning and exact remaining material result.
All 4,303 functional test identities match S187. See the
[completion review](history/reviews/step0188-solidcraft-074.md).

# Step0187 — Geometry-independent applied operation composition (Accepted)

[Change 0469](changes/0469-s187-applied-operation-composition.md), #1178/#475.
Patterns and feature mirrors share authored relation and exact SolidCraft
feature-span checks. Receiver-bound lowering uses the existing selected
operation ledger. Primitive placement and shell topology have separate
owners. Public signatures and neutral IR remain unchanged. The accepted
step supports measured Loft rows and dependent box/extrusion groups,
earlier direct joins and consuming cut-row mirrors. The
[completion review](history/reviews/step0187-applied-operation-composition.md)
records the accepted scope and remaining limitations.

# Step0186 — Applied pattern replay (Accepted)

[Change 0467](changes/0467-s186-applied-pattern-replay.md), #1173/#475.
Reapply the reviewed singular applied-join correction from CR 0464
as a functional milestone after closed S185. Exact authored operation,
receiver and realized feature span determine admission instead of
the seed geometry class. Reuse existing extrusion lowering and keep
the bounded consuming-join row, shell, group and mirror restrictions.
No public signatures, neutral IR, consumer migration or runtime change.
Pinned production SCPF `0baee90cba948910821673293c2c58b8c58673f5`:
retain existing CBPF modeling usage; the historical S160 comparison
does not establish this applied-join contract in production. No new
production parity claim. Accepted DEV `5e0a0f4f`, permanent
51924852687 and immutable snapshot `c24293ff` verified. Extended
51925948201 passed. [Completion review](history/reviews/step0186-applied-pattern-replay.md).
Broader geometry-independent composition remains open.

# Step0185 — Semantic revolved edges (Accepted)

[Change 0454](changes/0454-semantic-revolved-edges.md), #968/#972.
Extend existing selectors to surviving full-turn revolved rings. Shared
OperationIR/OperationCollection, exact operands, common authored and
planned receiver history and command material semantics replace competing
selection paths. Five forwarding modules removed. The bounded test
correction and actual source impact are verified. No new public signature,
MitCAD scope or runtime change.

Accepted DEV `65c25d96`, permanent 50474387794 passed 4,744 primary cases
and API evidence; exact snapshot `3177c3db` verified. Extended 50475106507
passed four cases. Catalog diagnostic 50471002480 passed nominal Standard
and Luxury and 12 Standard saved edits; Luxury upper-grip replay and
permanent catalog adoption remain separate. R6 closed within its reviewed
scope. Archived qualification 360.8 s; 180 s objective remains open.
[Completion review](history/reviews/step0185-semantic-revolved-edges.md).

# Step0184 — Blind-hole drill points (Candidate)

[Change 0453](changes/0453-blind-hole-drill-points.md), #967.
Approved public angle parameter, existing Hole ownership and translator.
Direct research #1125 (49834273150) passed all four variants.
Public qualification pending. No new geometry executor or runtime change.

# Step0183 — Independent extrusion extents (Candidate)

[Change 0452](changes/0452-independent-extrusion-extents.md), #947/#1114.
Maintainer approved the public extent API on 2026-12-16 11:40 UTC.
Extend the existing extrusion operation and shared construction-plane
identity path; preserve earlier scalar and through-all contracts.
Direct research #1117 (49782702350) established 50/50 cases; product
qualification remains pending. Face-based termination remains deferred
unless unique exact picks are proven. No runtime or MAIN change.

# Step0182 — Independent rectangular distance modes (Candidate)

[Change 0451](changes/0451-independent-rectangular-distance-modes.md), #947/#1113.
Independent axis choices using the accepted S181 quantity semantics.
Focused 49769278839 passed 2560 unit, seven architecture, active API
and all ten selected measured SolidCraft cases. All module checks passed.
Full qualification on the allocated step is pending. No runtime change.

# Step0181 — Complete linear distance modes (Accepted)

[Change 0450](changes/0450-complete-linear-distance-modes.md), #947/#1111.
Previously approved P4 one-direction distance modes; keep the accepted
S179 neutral quantity and wire owners, exact source and observed identities.
Focused 49757824757 passed 2530 unit, seven architecture and 17 selected
SolidCraft cases, including all nine new replay/profile cases. Full Draft 49758229555, Ready 49759986436 and permanent 49760495303
passed. Exact snapshot bcbf6ba3 verified. [Review](history/reviews/step0181-linear-distance-modes.md).
No runtime upgrade.

# Step0180 — Shared Move, datum and applied feature rules (Candidate)

[Change 0449](changes/0449-shared-move-datum-applied-feature-rules.md), #947.
R5 architecture correction: shared neutral Move and rigid datum rules
and one applied target/tool binding check. Preserve all supported source
families, exact operands and existing command fields. S179 is merged;
reconcile its permanent evidence and exact archive before Ready.

# Step0179 — Shared pattern quantities (Candidate)

[Change 0448](changes/0448-shared-pattern-quantities.md), #947.
R4 architecture correction: shared neutral quantity validation and
existing SolidCraft row fields without unifying result identities or
extending the qualified pattern modes. The existing original-seed
omission prohibition is now checked consistently during model definition
by Shape and Sketch using the neutral grid-index owner. Retain the
observed sketch identity guard and allow profile selection of the seed.
S178 permanent acceptance and exact archive are verified. The prior
Ready assessment is withdrawn; signed count-spacing is now consistent
across the existing Shape, Sketch and root Component operations. Keep
path spacing, positive extent and circular count boundaries unchanged.
No R1–R5 finding is closed by this candidate alone.

# Step0178 — Shared Component and Occurrence placement (Accepted)

[Change 0447](changes/0447-shared-occurrence-placement.md), #947.
Architecture correction against audit #1098 R3. Independent branch
development during S177 permanent qualification is explicitly approved;
acceptance and publication remain serialized. Preserve public operations,
exact placement identity and existing backend behavior.
Accepted DEV ab27b3f2; permanent 49599187217 and exact archive
323e95d6 verified. [Review](history/reviews/step0178-shared-occurrence-placement.md).

# Step0177 — Shared operation and result contracts (Candidate)

[Change 0446](changes/0446-shared-operation-result-contracts.md), #947.
Architecture correction against audit #1098 R1/R2. Preserve existing
public behavior, neutral encoding, ownership and SolidCraft command
schema. One continuation policy and shared exact operand binding;
qualification and finding-level closure pending.

# Step0176 — Linear pattern count and extent (Accepted)

[Change 0445](changes/0445-linear-pattern-extent.md), #947.
Approved 2026-12-15 13:34 UTC. Existing body/sketch pattern owners and
source binding retain authored extent, with shared initial pitch
semantics and the existing result demand. Pinned production SCPF
0baee90c: preserve existing spacing API; extent is a CBPF extension,
production parity not claimed. Ready 49555436410 and permanent
49557430414 passed; DEV e3d8dfea, evidence 3e85eeaa,
exact snapshot cc40e02a. [S176 review](history/reviews/step0176-linear-pattern-extent.md).

# Step0175 — Shared material transition validation (Accepted)

[Change 0444](changes/0444-shared-material-transitions.md), #947.
Internal P3 consolidation of bound-command owner observation, managed
scope and receiver effects. Preserve public behavior, exact diagnostics,
neutral IR and runtime command schema. Pinned production SCPF 0baee90c
unchanged; no new parity or capability claim. Ready 49546748825 and
permanent 49549216079 passed; DEV 62a9a4e4, evidence 7d0e5e03,
exact snapshot e4f2ee62. [S175 and P3 exit review](history/reviews/step0175-shared-material-transitions.md).

# Step0174 — Shared material authoring and ownership (Accepted)

[Change 0443](changes/0443-shared-material-authoring-ownership.md), #947.
Internal P3 consolidation of existing application commit, exclusive
preflight, material ownership traversal and role inspection serialization.
No public geometry capability, syntax, wire schema or runtime change.
Pinned production SCPF 0baee90c has no Split/Scale API; preserved existing
public compatibility boundaries. Ready 49541229299 and permanent
49542554711 passed. DEV 5209f5fb, evidence 5154c3f6, exact snapshot
da2a7c9a. Extended 49544247636 passed.
[S174 review](history/reviews/step0174-shared-material-authoring-ownership.md).

# Step0173 — Material result planning consolidation (Accepted)

[Change 0442](changes/0442-material-result-planning.md), #947.
Internal P3 consolidation: reuse ResultKey in receiver planning and the
existing Move lowering, remove the parallel Split-side command path.
Keep public API, neutral IR, serialization, owner accounting, command wire
schema and qualified scope unchanged. Pinned production SCPF 0baee90c
has no Split/Scale API; no public compatibility change. No runtime or
production change. Ready 49535323427 and permanent 49536349318 passed.
Accepted DEV 6cb020a7, evidence 5a4b0f29, exact snapshot d48c6691.
Extended 49537518086 passed.
[S173 review](history/reviews/step0173-material-result-planning.md).

# Step0172 — Independent oriented Split results (Accepted)

[Change 0441](changes/0441-independent-split-roles.md), #1044.
One shared complete partition, two semantic material roles and bounded
relative Move. Preserve existing Keep and complete-partition behavior.
Owner-local producer identity, exact role accounting and existing execution
ledger; no engine names in neutral intent. Production SCPF 0baee90c has no
Split API. Additive extension; no runtime or production changes.
Full Ready 49524872532 and permanent 49526114308 passed.
Accepted DEV fea0ca6d, evidence b84d3d4f, exact snapshot d70d8830.
[S172 review](history/reviews/step0172-independent-split-roles.md).

# Step0171 — Relative Move after oriented retention (Accepted)

[Change 0440](changes/0440-retained-side-move.md), #1044.
S170 permanent and exact archive verified. Continue the approved
oriented Split composition target through the existing relative
Move method. One retained Box half-space may move repeatedly; no
new syntax, arbitrary scalar use, complete partition side access
or backend-specific IR. Pinned production SCPF 0baee90c has no
Split API; additive CBPF behavior, no production or runtime change.
Preserve existing ownership ledger and partition boundary.
Full Ready 49509659839 and permanent 49511250802 passed: 2223 unit,
500 source integration, 539 tooling, 7 architecture, 876 SolidCraft.
Accepted DEV 39aca410, evidence d9af0124, exact snapshot 54dd5727.
Extended 49512419290 passed.
[S171 review](history/reviews/step0171-retained-side-move.md).

# Step0170 — Terminal oriented Split retention (Accepted)

[Change 0439](changes/0439-oriented-split-retention.md), #1044.
S169 permanent and exact archive verified. Approved Keep modes, initial
exclusive Box/relative Move scope; default BOTH unchanged and all
results terminal. Exact two-piece partition then managed removal,
validated owner inventory and final single ledger transition. No
dynamic side references, arbitrary concave retention or runtime change.
Permanent 49503180832, evidence 51d43def and exact snapshot 70d06091.
[S170 review](history/reviews/step0170-oriented-split-retention.md).

# Step0169 — Receiver-relative associative Scale pivots (Accepted)

[Change 0438](changes/0438-associative-scale-pivots.md), #1048/#1071.
Approved 2026-12-15. Extend Shape.scale(origin=...) with the immutable
ScalePivot.center() and ScalePivot.vertex(Anchor...) selectors. Existing
literal XYZ behavior is unchanged. Box, Sphere, Cylinder and ring Torus
centers; original Box vertices only; stable ordered transforms and
definition-local construction. Pinned production SCPF 0baee90c has no
scale API: additive CBPF extension, no production or runtime change.
Retain existing scalar ownership and reference guards. Frustum
associated center, dynamic sets and post-placement direct editing remain
deferred. Full Ready 49491355270 and permanent 49492648311 passed:
2203 unit, 495 integration, 539 tooling, 7 architecture, 864 SolidCraft.
Accepted DEV 8556c275, evidence b4cefa25, exact snapshot 8ff6ecc4a.
[S169 review](history/reviews/step0169-associative-scale-pivots.md).

# Step0168 — Scale of stable analytic primitives (Accepted)

[Change 0437](changes/0437-primitive-scale.md), #1062.
Extend the existing exact scalar receiver guard to Box, Cylinder,
Sphere, Cone and ring Torus with ordered Scale/Move/Rotate histories.
No public signature, neutral IR or runtime change. Research #1059
run 49369001357 passed sixteen curved affine cases, now replayed through
the neutral adapter. Oriented bounds anchors and public source/example
coverage also passed. Full Ready 49374178099 and permanent 49375899140:
2187 unit, 494 integration, 539 tooling, 7 architecture, 844 SolidCraft.
Accepted DEV 36b60c8d, evidence 4ade6496, exact snapshot d6a720b2.
[S168 review](history/reviews/step0168-primitive-scale.md).
Associative point-only pivots remain a separate contract (#1048).

# Step0167 — Ordered scalar Scale and rigid transformation composition (Accepted)

[Change 0436](changes/0436-scale-transform-composition.md), #1053.
S166 permanent and archive verified. Existing public signatures;
stable box-rooted Scale/Move/Rotate history, affine authored origin
and explicit derived length-by-factor operand roles. Preserve exact
material identity and operation order; no rigid frame approximation,
other geometry consumers, external datums, dynamic sets or runtime
upgrade. Research #1051 run 49352460754 passed six affine replay cases.
Full Ready 49366584450 and permanent 49367910431 passed: 2182 unit,
493 integration, 539 tooling, 7 architecture, 815 SolidCraft.
Accepted DEV 3df9af31, evidence e9fdbc71, exact snapshot 9f9ccef8.
[S167 review](history/reviews/step0167-scale-transform-composition.md).

# Step0166 — Editable positive material scaling (Accepted)

[Change 0435](changes/0435-material-scale.md), #1048.
Maintainer-approved Scale target, first bounded fixed-point scalar
implementation. Same material receiver, uniform or XYZ unitless
positive expressions and fixed owner-local pivot. Box and relative
moves only, terminal use; preserve identity even at factor one.
Neutral ScaleIR, existing material ledger and exact SolidCraft effects
and owner inventory; no new registry. Pinned production SCPF
0baee90cba948910821673293c2c58b8c58673f5 has no equivalent public API;
no production, consumer or runtime changes. General side selection,
associative pivots, downstream geometry and dynamic sets remain open.
Full Ready 49347941817 and permanent 49350892898 passed: 2169 unit,
492 integration, 539 tooling, 7 architecture, 807 SolidCraft.
Accepted DEV 8210b09b, evidence 9fae918a, exact snapshot 492a0b16.
[S166 review](history/reviews/step0166-material-scale.md).

# Step0165 — Editable complete material partition (Accepted)

[Change 0434](changes/0434-material-partition.md), #1044, #1046.
Public `Shape.split(plane)` consumes one exact source and retains the
complete terminal material partition. Standard and transformed planes
retain length and angle expressions, owner-local geometry and linked
definitions. Neutral SplitIR and existing execution ledger; one managed
SolidCraft split and independent owner inventory. Stable box or bounded
single closed XY extrusion histories; no side selectors, keep modes,
scalar continuation or MitCAD lowering. Pinned production SCPF
0baee90cba948910821673293c2c58b8c58673f5 has no equivalent public
contract; no production changes, consumer migration or runtime upgrade.
Ready 49340599061 and permanent 49342210523 passed: 2137 unit,
490 integration, 539 tooling, 7 architecture, 801 SolidCraft.
Accepted DEV fe3ee09f, evidence 5e781f82 and immutable snapshot f0983202
verified. [S165 review](history/reviews/step0165-material-partition.md).
Next: oriented side retention/selection research and fixed scalar Scale;
dynamic side participation remains blocked (#1032).

# Step0164 — Root occurrence pattern (Accepted)

[Change 0433](changes/0433-root-occurrence-pattern.md), #947, #1041.
Maintainer approved the public extension on 2026-12-14 15:08 UTC.
One terminal component or named root assembly row, original-inclusive
count and positive spacing, signed parent-frame direction, shared
definition. Neutral occurrence-pattern producer and exact authored
source; managed SolidCraft root occurrence feature and independent
ownership observations. No generated authored roots or material
operands. Pinned production SCPF
0baee90cba948910821673293c2c58b8c58673f5 uses explicit linked copies;
this is an extension with no changes to existing model code.
Nested source, individual selection, downstream composition,
configuration, joints and other backend support remain deferred.
Focused candidate 49323461766 passed 2118 unit, 487 integration,
seven architecture and 24 measured SolidCraft cases. Full Ready
49324194181 and permanent 49332358945 passed. Accepted DEV 33250bc60,
published evidence ef4559d9 and exact snapshot ba29a81b verified.
[S164 review](history/reviews/step0164-root-occurrence-pattern.md).
P3e Split followed as [Change 0434](changes/0434-material-partition.md).

# Step0163 — Multi-body material operations (Accepted)

[Change 0432](changes/0432-joint-cut.md), #947, #1031.
S162 permanent primary and exact immutable archive verified.
Expose `cut(targets=(a, b), tool=cutter)` for exact current stable
same-owner operands. Reuse Shape and neutral JointCutIR, one material
ledger, ordinary extrusion planning and exact effect/owner validation.
The terminal result may contain zero or several bodies, independent
of initial cardinality. Stable Box/Z-axis Cylinder with supported
relative moves and positive finite default XY rectangle/circle
extrusion only; root or unannotated linked/nested definition.
No individual selector, dynamic upstream participation, subsequent
scalar operation or other-adapter execution. Binary subtraction
unchanged; pinned production SCPF
0baee90cba948910821673293c2c58b8c58673f5 retains its scalar Boolean
contract, and no production parity is claimed for the new joint
operation. No consumer migration. Draft 49289319877 passed 3885
cases including the public example. Ready 49296490847 and permanent
49297727975 passed; exact snapshot 2a335c7b8c2c7e0d6be45de9cece4884898912e9
verified. [S163 review](history/reviews/step0163-joint-cut.md).

# Step0162 — Material result architecture (Accepted)

[Change 0431](changes/0431-material-result-architecture.md), #947.
Consolidate P3a and P3b already integrated through #1028 and #1027.
The current result index owns each live material handle; historical
feature identity remains independent. Distinguish empty material from
no material result. Complete-set repetition binds the exact producer
feature during SolidCraft realization, not frozen body names or a
scalar receiver. No new frontend, IR or public signature. Ordinary
root-owned rectangular-to-circular body pattern composition is
supported with editable quantities, positive Z, start alignment,
no omission or reversal and exclusive unannotated producer use.
Pinned SCPF 0baee90cba948910821673293c2c58b8c58673f5 is unchanged;
production parity of this nested ordinary pattern is not established.
No consumer migration. Member identity, arbitrary set operations,
joint cuts and occurrence-set operations remain outside this step.
Full Ready 49292045898 and permanent primary 49293564272 passed.
Exact immutable snapshot 024337266d0959adf2b191302dfd76fc8247b95e
verified. [S162 review](history/reviews/step0162-material-result-architecture.md).

# Step0161 — Ordinary symbolically moved cylinder pattern tool (Accepted)

[Change 0429](changes/0429-symbolic-pattern-tool.md), #483.
S160 permanent, Extended and exact archive verified. Reuse its structural
move recognition and expression composition and S158's ordinary pattern
ownership and feature binding. Keep exact authored Boolean and pattern,
default XY start grid, join or cut, no reversal or omission. Pinned SCPF
bd9f4a4749c72be115eec78637ebf75667770cb1 does not establish this ordinary
patterned operand contract. No signature, neutral IR, runtime or production
changes. Full Ready 49151328672 and permanent 49151924837 passed;
immutable snapshot 4c3f37f4075fdd241a2285955d31d63e252ea568 matches the
accepted tree. [S161 review](history/reviews/step0161-symbolic-pattern-tool.md).

# Step0160 — Symbolically moved cylinder join repeat (Accepted)

[Change 0428](changes/0428-symbolic-cylinder-repeat.md), #475.
S159 permanent and immutable archive verified. Preserve the existing
singular immediate applied source selection and neutral move chain;
apply the original cylinder on its receiver using the composed
parameter expressions. Reuse the ownership preflight and exact feature
binding. Default XY start alignment only; no reversal, omission,
independent tool, ordinary symbolic patterned Boolean tool or grouped
selection. Pinned SCPF bd9f4a4749c72be115eec78637ebf75667770cb1 does not
establish this exact contract. Existing joins and cuts remain unchanged.
Full Ready 49139666569 and permanent 49148293429 passed; immutable
snapshot 824009c5fee317ff2ebd58142ed0f7354efcefca matches the accepted
tree. [S160 review](history/reviews/step0160-symbolic-cylinder-repeat.md).

# Step0159 — Ordinary attached extrusion pattern tool (Accepted)

[Change 0427](changes/0427-attached-pattern-tool.md), #483.
S158 permanent and exact immutable snapshot verified.
Reuse the existing face extrusion and feature repeat on the exact
receiver for one literal rectangle or concentric annulus, positive
one-sided extent and default XY rectangular grid. No new signature or
neutral contract; no separate tool body or synthetic authored operation.
Pinned SCPF bd9f4a4749c72be115eec78637ebf75667770cb1 does not establish
ordinary pattern consumption. Existing explicit patterns unchanged.
Full Ready 49100184357 and permanent 49100675450 passed; exact snapshot
4f2e2dd7366e5ec91c69a6a9f51372a0ed20874f verified.
[S159 review](history/reviews/step0159-attached-pattern-tool.md).

# Step0158 — Ordinary patterned cylinder as a Boolean tool (Accepted)

[Change 0426](changes/0426-ordinary-pattern-tool.md), #483.
S157 permanent, immutable archive and Extended verified.

Preserve ordinary authored pattern and Boolean operands; internally apply
one exclusive direct cylinder seed and the exact rectangular feature repeat
on one receiver. No new public signature or neutral contract structures,
no fixed tool-name list, no independent tool body creation. Restrict
new support to default alignment, reversal and omission; no separate
selection of the composite Boolean as one feature. Candidate-specific
authored identity preflight across material roots and component owners.
Existing terminal body patterns and explicit applied patterns unchanged.
Pinned production SCPF bd9f4a4749c72be115eec78637ebf75667770cb1 does
not establish this ordinary pattern-tool behavior. No production changes.
Attached sketch extrusion and arbitrary tool sets remain deferred.
Full Ready 49093065899 and permanent 49093637104 passed; exact snapshot 119ffbf189060e3a2e7e3cc53e2098147cd14cdb verified.
[S158 review](history/reviews/step0158-ordinary-pattern-tool.md).

# Step0157 — Repeat applied Draft tools (Accepted)

[Change 0425](changes/0425-drafted-tool-repeat.md), #999.
S156 permanent, Extended and exact immutable snapshot verified.

Extend existing applied source eligibility only for one immediate
linear drafted join and its separate cut-row YZ mirror case.
Use the actual consuming Combine feature and observed repeat names,
preserve receiver ancestry and consumed-tool response validation.
No neutral or public signature changes, no arbitrary Combine
permission. Pinned SCPF bd9f4a4749c72be115eec78637ebf75667770cb1
has no selected-face Draft; existing behavior and production code
remain unchanged. Full Ready 49089236127 and permanent primary
49089796261 passed; exact snapshot 7cde17ecd24600ff372ee3808ff864babefd1994
verified. [S157 review](history/reviews/step0157-drafted-tool-repeat.md).

# Step0156 — Draft from named profile segments (Accepted)

[Change 0424](changes/0424-named-profile-face-draft.md), #999.
S155 permanent and Extended passed; immutable snapshot verified.

Extend Draft's existing face selector with the original straight
contour segment reference. Exact cap observations and existing
SolidCraft Draft binding remain responsible for measured face identity.
No new geometry classifier or selector class. Pinned SCPF
bd9f4a4749c72be115eec78637ebf75667770cb1 has no selected-face Draft.
Existing cardinal behavior, angle, plane and pull remain unchanged.
Named selection initially requires a direct one-sided single unrounded
straight contour extrusion. No pattern/mirror eligibility change or
consumer migration. Full Ready 49086888851, permanent primary
49087586010 and immutable snapshot a346174fd50725a06745efca245bc7840eecd82d
verified. [S156 review](history/reviews/step0156-named-profile-face-draft.md).

# Step0155 — Selected-face Draft (Accepted)

[Change 0423](changes/0423-selected-face-draft.md), #999.
S154 permanent and immutable snapshot verified; Extended passed.

## Design

Add one receiver-preserving Draft operation with an explicit neutral
plane and selected cardinal planar faces. Preserve angle and plane
expressions, use the existing exact face resolver and construction plane
binding, delegate solid geometry to SolidCraft. Pinned SCPF
bd9f4a4749c72be115eec78637ebf75667770cb1 has taper but no selected-face
Draft method. Additive public API; no existing method or default changes.
Raw point selection can draft more than one face at a boundary; exact
inclined contour side selection and applied Boolean repeat eligibility
remain separate review items. No consumer or production SCPF changes.

## Verification

Public/IR validation, exact command and same-receiver contract, independent
volume and section checks including angle, source dimensions and translated
neutral plane edits. Full Ready checks, permanent evidence and immutable
archive verified. Permanent primary 49081606742 passed; exact snapshot
719e993bf06b50774667be893ee8f46449a2bc4e. See the [S155 review](history/reviews/step0155-selected-face-draft.md).

## S0194 — Detached multi-profile join

CR 0477 / #440. Preserve the existing public Boolean and sketch extrusion
contract. Extend the existing detached applied operation path to joins
without separate temporary bodies. Production Forge compatibility is
unchanged at the source API; independent multiple-body result selection
remains deferred. No runtime or experimental MitCAD expansion.

## S0196 — Repeat positioned applied sketch extrusions (CR 0479)

Reuse the existing direct receiver-bound extrusion path for a finite
sketch extrusion selected for repetition. A scalar start offset does not
require a reference plane. Preserve separate-tool ownership and existing
Combine repeat restrictions. Public signatures remain unchanged. Production
Forge v0.30.3 is not changed; full parity is not claimed. Semantic edge
selection and standalone multiple-body extrusion remain separate.

## S0197 — Original and mirrored cut rims (CR 0480)

Reuse exact operation observations and adjacent face selection for directly
mirrored named cut rims. The opt-in retains the exact repeat indices in the
modifier plan; only the backend interprets SolidCraft face identities. Do not
change default selector membership or the original feature sequence. No
production Forge change; other semantic edge selections remain #1205.
