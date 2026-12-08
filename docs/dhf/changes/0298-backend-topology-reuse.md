# Change 0298 — Backend topology inspection reuse

Approved by maintainer 2026-12-08, #647. Baseline accepted S123
7811650f / snapshot 2d4c1da4. SolidCraft 0.57.0; production
SCPF 538faa7e999b5b40c111d1a7c105bbceb15c7ce5.

## Design impact

No public API, IR, runtime ABI or modeling behavior change.
Existing TopologyExecutor owns observed topology. SolidExecutor binds
semantic edges before executing the mutation; before_operation currently
reads the same target faces again when generated lineage is demanded.
Shell binding already returns the pre-mutation face response.
observe_transition may read identical post-mutation faces twice when
shell and generated lineage are both demanded.

Pass already observed face payloads explicitly within the same operation,
with separate pre- and post-mutation variables. Never retain a cache across
operations, bodies, owners, parameter edits or document sessions.
Keep existing independent selection, provenance and validation logic.
No extra manager or general caching abstraction.

## Ordered work and acceptance

1. Reuse edge-binding and shell-binding pre-mutation face responses only
   for the same target; consolidate post-mutation reads in observe_transition.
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
