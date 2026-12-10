# Change 0298 — Backend topology inspection reuse

Approved by maintainer 2026-12-08, #647. Baseline accepted S123
7811650f / snapshot 2d4c1da4. SolidCraft 0.57.0; production
SCPF 538faa7e999b5b40c111d1a7c105bbceb15c7ce5.

## Design impact

No public API, IR, runtime ABI or modeling behavior change.
Existing TopologyExecutor owns observed topology. SolidExecutor binds
semantic edges before executing the mutation; before_operation currently
reads the same target faces again when generated lineage is demanded.
Shell binding already returns the pre-mutation face response. The initial
review considered merging shell and generated lineage observations, but
ShapeIR.operation_name and translators/modifiers.py::_operation_source
permit only named EdgeModifierIR sources. A shell cannot be a demanded
generated-operation source under the existing planner. Do not retain
speculative shell-reuse branches.

Pass the already observed face payload explicitly within the same edge
operation; verify its body identity before reusing it for generated lineage. Never retain a cache across
operations, bodies, owners, parameter edits or document sessions.
Keep existing independent selection, provenance and validation logic.
No extra manager or general caching abstraction.

## Ordered work and acceptance

1. Reuse edge-binding pre-mutation face responses only for the same target.
   Keep shell and post-mutation observations unchanged.
2. Check existing scripted command expectations and add a focused regression
   that proves fewer calls without reusing stale topology across a mutation.
3. Source qualification before expensive CAD. Run existing corner bracket
   provenance, shell and named-operation witnesses; compare command counts
   and report timing with runner variability stated.
4. Audit other workarounds against pinned native behavior; remove only
   demonstrably redundant work. Record deferred findings separately.
5. Full exact-head qualification, policy merge, permanent evidence,
   immutable archive and post-step review. Preserve all existing tests.

Independent CI #641 remains owned by test workstream. Embedded export #645
is parked until an actual guest-side requirement is established.

## Baseline trace audit — 2026-12-08

Accepted S123 permanent evidence 24c01d3daeaf3ea4f9631e63fb6958e31c03aaf5.
Read the three retained corner-bracket session.json traces directly.
All queried model.faces payloads before edge mutations identify the
requested body. Count the extra adjacent same-body face read before
each named generated-lineage mutation, not every matching response
across distinct operations.

| Case | Total calls | model.faces | Removable same-operation reads |
| --- | ---: | ---: | ---: |
| sharp | 28 | 11 | 3 |
| fillet | 33 | 14 | 4 |
| chamfer | 33 | 14 | 4 |
| Total | 94 | 39 | 11 |

An additional 14 equal responses are associated with distinct phase/operation
observations (initial named sketch provenance, post-mutation lineage and
next edge binding). Not removed by this slice. No cross-operation cache.
Shell traces confirm the apparent repeats occur at separate operation
boundaries or in independent verification, not overlapping generated
shell demand. The first source-only run 48006192991 failed formatting
before native execution; corrected in bfda1399. Source-only run
48006295419 then passed 1593 unit, 149 integration, 47.6 s runner.
The final narrowed candidate still needs its own qualification.

## Second bounded simplification — native applied pattern feature results

S118 Change 0280 already replaces an immediate timeline.inspect with
the native feature/name result for root unnamed cylinder/cone cuts.
SolidCraft 0.57.0 structured describe outputs for solid.cylinder,
solid.cone, solid.extrude and solid.revolve all require feature/name
(FeatureResult). S123 retained actual traces confirm matching native
feature IDs/names and immediate inspect readback on applied cylinder
join, extrusion joins (rectangle, annulus, tray annulus), and revolve
cut/join. The four applied-additive witnesses also intentionally perform
a separate test-side inspect after the pattern; retain that independent
oracle. Existing saved edit/volume/station assertions remain untouched.

Extend the existing narrow response-based pattern-source path to these
schema-backed applied operations (cut/join) rather than add another
dispatch or a fallback. Keep all existing constraints: root only,
unnamed, no explicit configuration target, no sheet owner/history,
no initial/deferred suppression. Native feature ID/name must validate;
no guessing or retry through inspection. Preserve all component-local
and explicit configuration/name inspection paths. Test malformed
native result using the existing strict scripted witness; add trace
assertions to the existing applied additive and revolve native cases.
No public API or new native cases. Do not remove independent test-side
inspection. Native face-based fillet remains deferred: the native replay
selection semantics differ from explicit edge picks; no equivalent
coverage yet. Chamfer still requires explicit edge picks.

Focused edge/shell run 48006768358 at a3342629 passed 1594 unit,
149 integration, 92 native (450 deselected); 129.9 s runner,
60.47 s native pytest. Four-worker CI #641 has separately merged
on DEV f87b889c; no changed-file overlap, current PR merge tree
includes that base. Final full evidence remains necessary.

## Combined acceptance candidate

Second source-only run 48007476482 failed at formatting, corrected
without native work. 48007668497 passed at 0a84c2ba: 1599 unit,
149 integration, 38.6 s runner. Existing ten direct cut pattern unit
node identities retained; five additional cylinder join cases prove
valid and malformed replies using the same scripted transport.

Integrate the independently qualified #649 / Change 0300 exact payload
from c8a0198a2ed90f09c587d9e8243905b828d99e39 at the approved
modeling/test boundary. Checked all four paths against current DEV
f87b889c and this candidate: modified original blob identities match;
new paths absent; no conflicts. Preserve the 165 ordered API IDs and
all final generated-document evidence checks. This moves the stale
inventory failure before CAD without new checks or workflows.
Full active primary required for the combined candidate.
