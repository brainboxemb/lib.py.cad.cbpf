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
