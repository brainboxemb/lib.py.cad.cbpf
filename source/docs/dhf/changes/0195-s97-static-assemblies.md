# Change 0195 — S97 static assemblies and associative positioning

Status: maintainer-directed static-first slice, #412; design #468 accepted as
documentation at 970050d9bc83789338ad2458719c7d80055ef9f5. Baseline S96 source 4b84ba1b,
archive 224c361d. Production parity reference 538faa7e999b5b40c111d1a7c105bbceb15c7ce5.
See [placement and assembly contract](../../notes/planning/s97-placement-and-assembly-contract.md).

## Contract and checkpoints

1. Reuse Component/Occurrence ownership and existing ComponentIR. Named
   Assembly("Frame") uses an explicit authoring scope containing component
   occurrences only. @assembly creates a named reusable assembly using the
   existing component factory binding. Build may return None, a single local
   occurrence, or the complete local composition. Component + Occurrence +
   Assembly creates a document selection of independent sibling occurrences.
   Unnamed sums flatten without native folders; preserve original authoring
   chronology including placement/copy actions. Named subassemblies stay
   nested and support existing placement/copy methods. A bare unnamed sum is
   not a native occurrence; name a group before placing or copying it.
   Reject duplicate/cross-owner members or missing copy sources; no implicit
   material union, joint, or grounding. Named Assembly ownership has a neutral
   IR marker so native group creation can explicitly request grounded=False,
   following Production's browser-group contract. Ordinary Component creation
   remains unchanged. This distinction is internal, not a second geometry IR.
2. Extend exact selected local/imported root parameter binding to @assembly,
   keeping nested defaults and ordinary Python imports unchanged.
3. Qualify linked copies and editable independent native poses, group and
   child paths, parent-relative rotations. Preserve existing symbolic
   expressions and definition identity.
4. Add geometric align/on on accessible member datums, no mechanical joint.
   Bounded candidate: `part.datum(Anchor.TOP)` identifies one direct final
   body (require `body=` if ambiguous), and `group.child(name).datum(...)`
   resolves a nested occurrence path. `receiver.align(target, child)` retains
   its orientation and tangential coordinates. `receiver.on(target, x=..., y=...,
   child=...)` mates a local bottom datum (explicit child datum for a group).
   Keep the semantic support/child paths in placement IR and derive typed
   absolute translation from authored primitive or extrusion datums and
   ordered poses. Reuse existing native occurrence.move; no joint or topology
   guess. First symbolic placement remains the qualified initial boundary;
   fixed literal poses can compose. Reject foreign, ambiguous, unsupported
   composite and stale/omitted support references rather than freeze them.
5. Minimal generic native assembly fixtures: repeated component definitions,
   nested groups, saved parameter edits and measured transforms. No native
   joints. Actual HUB75 model qualification is exclusively consumer-owned
   and is not a Forge step acceptance criterion.
6. Publish qualified matrix, API/examples and accepted evidence.
7. #473 — component-local body labels and observed native identities (maintainer
   added 2026-12-05). Keep authored names owner-local in IR; SolidCraft owns
   physical names. Resolve downstream operations using BodyExecution handles,
   not authored labels. Preserve strict creation/cardinality, owner and live
   identity validation. Cover creation, rename/copy/mirror and subsequent
   modifications with repeated names across distinct definitions; linked copies
   remain linked. Preserve standalone naming behavior where no collision exists.
   Qualify minimal native reproduction and saved edits independently of HUB75.

Shape.attach and Shape Boolean operators remain unchanged. Actual component
attach, rigid/as-built/revolute, motion and limits are a later delivery.
No public Placement and no new solver. Consumer migration independent.
Exact constructor/group selection semantics above are bounded design choices
for this candidate, subject to acceptance review; do not extend silently.

## Governance dependency #470

Carry main-owned local policy files from 5f4cc27b and only the primary job's
governance test/live metadata steps into this next software snapshot. Keep
the active dev archive/publish CI intact. Main is already independent of
tool.cad.ci, verified by real docs-only merges #472 and #468.
No new evidence or snapshot is published for S96 by this change.

## Evidence order

Cheap static/API/unit/integration checks first; focused native cases after
authoring/placement semantics are stable. Final full ci.yml at exact head,
then shared owner command (now Forge-owned /merge) and permanent qualification,
archive before proceeding. No Pages/Extended dependency for modeling acceptance.


## Maintainer delivery order — 2026-12-05

Finish S97 first for consumer adoption, including #473 and complete independent
Forge qualification/archive. Then integrate the existing DHF/documentation
candidate (#469), then Python source organization and Stepdown cleanup, then
the architectural work from audit #477. Do not expand S97 into that refactor.
Consumer HUB75 qualification remains separate. No native joints in S97.

## Current evidence and remaining work

- Exact candidate 49ff60f7, run 47529464711 attempt 2: 1271 unit, 68 integration,
  228 tooling, 93 native (376 deselected). All four #473 cases and three
  assembly native cases passed. Focused only, not acceptance.
- Candidate fd906adc, run 47529939468: same focused counts, explicit ungrounded
  named group verified. Existing Component default preserved.
- Candidate 4c9bf0e7, run 47530642977: relative placement implementation
  present but not accepted. 1279 unit passed, one diagnostic assertion failed;
  two architecture checks, formatting and API name serialization failed.
  Native placement proof not reached.
- Repair these exact cheap gates before further native work. Then qualify
  generic saved-edit align/on fixtures, including explicit support path,
  same-owner identity, fixed rotation and editable first placement.
  Keep native names distinct from semantic references; do not extend support
  beyond demonstrated cases. The new datum spelling is a candidate, not an
  approved permanent API. No new public contract beyond the static slice
  without review. The duplicate symbolic pose implementation is a known
  architecture concern; do not add further parallel abstractions.
- Remove focused selection and run the complete exact-head primary suite and
  API evidence validation. Merge via /merge only when ready and qualified;
  confirm permanent evidence and immutable archive before consumer handoff.
