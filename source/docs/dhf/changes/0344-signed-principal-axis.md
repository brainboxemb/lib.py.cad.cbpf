# Change 0344 — S133: Signed principal axis directions (#741)

Status: approved design, 2026-12-09. Maintainer approval in #741.
Preparation base CBPF DEV `acd3d10e1e5195470d9926b4390b8c465b9dd155`
(I015 accepted). Production SCPF main
`92a32a8d08ae7dd50579a19f72edfaf21c3ce5f9`.
Refresh the base before integration, after the S132 retrospective #738.
I016 #740 owns Change 0343; do not modify its test migrations.

## Objective and design impact

Let model authors write `-Axis.Z` instead of `Vector(0, 0, -1)`
where an oriented vector is already accepted. Implement unary negation
on the existing Axis enum, returning the existing immutable Vector.
All three enum members and their serialized values remain unchanged.
No direction inference, new geometry, backend command, enum, vector
arithmetic or qualification infrastructure is introduced.

Production SCPF's `cadlib/src/scpf/frontend/selectors.py` defines
the three positive string enum values. Preserve those values and
existing CBPF principal-axis-only operations. Signed vector shorthand
is a CBPF extension, not claimed production parity. Rotation selectors,
Tube and sketch mirror retain their existing Axis-only contract.
Sketch.revolve accepts Axis or AxisLine; use AxisLine(-Axis.Z) only
when appropriate to the sketch and supported by its existing contract.

## Initial impact review

The pinned CBPF source shows the following Axis/Vector consumers:
AxisLine, Cylinder, Cone, all four Hole constructors, Shape.linear_pattern,
Shape.circular_pattern and Sketch.linear_pattern. They already normalize
an explicit Vector through existing paths. Sketch linear patterns require
a direction in the local XY plane; a negative Z vector must still fail.
The existing rotation helper rejects a Vector as a principal rotation axis.
Check remaining public source and API declarations before claiming a
complete inventory.

The motivating catalog screw-seat places drill operations in opposite
directions. The negative Z shorthand is equivalent to the previous
vector and positive Z uses Axis.Z. Composition retains its explicit
direction and free-placement requirements.

## Work plan and acceptance

1. Finish S132 closeout and coordinate I016; refresh DEV without changing
   other workstreams. Complete the public signature audit and record the
   active design comparison before editing source.
2. Add unary negation on Axis. Prove exact negative Cartesian Vector
   components for X, Y and Z, unchanged enum values and positive unit
   directions, and unchanged Axis-only rejection behavior. Compare
   explicit and shorthand directions through the actual frontend/IR
   boundaries, including the four Hole types and planar pattern rejection.
3. Update the existing Axis API description and relevant functional and
   verification records; use existing examples and independently expected
   IR, retaining existing test assertions. Include a screw-seat usage
   example. Do not invent a separate verification framework.
4. Batch the complete small source change into one draft; retain inherited
   build.yml for light static/unit/docs feedback. No extra SolidCraft
   probe unless a concrete evidence gap is identified. Complete the
   required Ready and permanent qualification, publication and exact
   immutable S133 snapshot before claiming acceptance.
5. Record a single final retrospective after acceptance. Catalog
   migration is independent consumer work.

## Efficiency evaluation

Measure this small change as a workflow pilot: actual start/end,
productive work and coordination waits, changed product and contract
lines, each CI trigger, queue and execution duration, selected layers
and cases, backend launches, failures, retries and reuse opportunities.
Compare with S132's measured runner/backend elapsed values without
claiming causality across different scopes. Retain the full acceptance
gates; do not introduce new measurement infrastructure.

S132 software and Extended qualification passed. I015 permanent and
Extended qualification passed; S132's Markdown retrospective needs
fresh exact-head classification after I015. Its original branch role was
rejected; replacement Markdown-only #743 merged at 8f691d1b and #734 closed.
I015 review also merged at dc6edf4e. Source implementation is based on that
DEV revision; active step remains S132 during draft feedback.

## Implementation checkpoint

All 47 frontend modules were screened for Axis/Vector signatures and
normalization paths. No additional oriented vector consumers were found.
Principal-axis-only contour mirror and rotation remain unchanged. Subtract
unit components from positive zero so unused components serialize as zero,
not negative zero. Reuse the canonical hole composition example and retain
its expected IR. Add one explicit drilling specification/verification and
focused source tests for the generic public boundaries. No new CAD test or
backend change. No source qualification has yet been observed.

## First draft feedback and base reconciliation

Run 48269417241 rejected two formatting differences in the changed
example and new unit module; lint passed and the runner stopped after
0.9 s. No SolidCraft execution, no unit results. Four independent module
jobs passed. This was an avoidable agent formatting failure. Apply the
exact reported formatter diff and keep the API example aligned with the
canonical file. The I016 qualification and Extended are green at
57159194; S132's corrected retrospective merged at 441ffcf3. Refresh
against that current DEV tree and preserve I016's test relocations and
qualification inventory without changes. No milestone advance before
successful source feedback. The first draft was opened at 09:18:38 UTC;
continuation resumed at 09:31:41 UTC. The interval is not measured
productive work or CI wait.

Run 48271874175 passed formatting and types, then stopped at the
architecture dependency assertion (runner 14.6 s). The existing exact
module import allowlist permits only enum in axis.py. The approved
return type needs a one-way dependency on the existing shared Vector;
Vector does not import Axis. Record only this specific same-layer edge
in the existing architecture contract and keep all other restrictions.
This dependency was missed in the original impact audit. No unit or
SolidCraft execution in the failed run. No weakening of the dependency
check or new infrastructure.

## Source acceptance and milestone preparation

Draft 48272103925 passed static, unit and source documentation (1680
unit cases, including all 12 new cases; runner 24.3 s). All four
selected infrastructure modules passed; no SolidCraft workers.
The final shared-geometry review found one more public Axis/Vector
consumer, Edges.parallel; add its equivalence and exact direction
assertions to the existing parameterized cases, not another test
matrix. Earlier frontend-only screening missed this shared API.
The selector remains unoriented for actual edge matching: parallel and
antiparallel select the same edges. No product implementation change.
I016 retrospective accepted at 38626eba. I017 #748 has the Ready and
permanent qualification boundary; keep this PR draft until its
accepted evidence is complete. Prepare the milestone in this same
batch, without an extra SolidCraft probe, then reconcile the exact
current DEV before Ready. No competing merge.

Final milestone source draft 48274963081 passed static, unit and docs
at step0133: 1680 unit cases, runner 26.8 s, four independent module
jobs passed. Edges.parallel assertions are included; zero SolidCraft
workers. I017 merged at 53cd6b81 with no overlapping S133 paths.
Reconcile this exact tree while retaining the accepted branch-role
preflight. Keep draft until I017 permanent publication is verified;
no additional exploratory CAD request. During the coordination interval,
reviewed the next catalog owner FlexBenchDog and existing named-edge
selection; a possible S134 scope is exact cut-created edge lineage,
subject to maintainer approval and proof that existing selectors are
insufficient. No S134 implementation or step allocation.
