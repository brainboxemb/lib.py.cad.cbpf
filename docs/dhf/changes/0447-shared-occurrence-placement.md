# Change 0447 — Shared Component and Occurrence placement (S178)

Refs #947, audit #1098 R3. Approved direction 2026-12-15 16:30–16:33 UTC.
Branch preparation and implementation may overlap S177 permanent
qualification, per maintainer clarification; dependent acceptance and
publication remain serialized. Base merged S177 b60fcbd5; reconcile
accepted source and closure evidence before Ready.

## Objective and scope

Internal architecture correction, not new modeling capability. Nine
methods copy, child, datum, attach, align, on, move, rotate and at have
near-identical signatures and bodies in Component and Occurrence
(component.py, approximately 102 lines per class). Their action and
validation helpers are already shared. Put the common facade in one
private base in that module; use receiver-relative Self for fluent
methods and overloads, and keep exact concrete IR accessors. No public
base export, additional CAD operations, IR changes, command changes,
or runtime change. Component definition/configuration/sealing and
Occurrence placement/identity remain distinct; Assembly inherits
Component, with named versus unnamed restrictions unchanged.
Feature lookup and managed root-only occurrence pattern remain separate;
the proven linked/nested pattern limitation is not removed.

## Ordered work and evidence

1. Record this change before implementation. Move the nine methods to
   the private common owner, preserving helper behavior, validation,
   action order and exact reference identity. Do not combine unrelated
   Shape/Sketch material and placement semantics.
2. Preserve public API discovery: explicit binding of inherited methods
   on each documented receiver, recognize the actual effective source
   member and receiver-relative overload returns. Keep old operation
   IDs, parameters, defaults, overloads and return contracts. Do not
   silently omit inherited public members or duplicate already
   documented public-ancestor methods; add negative validator tests.
   Historical metadata and archives remain unchanged.
3. Prove common implementation identity and existing ordered actions,
   copy/reference identity, invalid owner/refusal, placement and joint
   behavior on both receivers. Use existing source and geometry
   witnesses. Review exact diff for removed duplicated bodies.
4. Focused cheap qualification, then reconcile S177 permanent evidence
   and exact archive. Full Ready gate, controlled DEV integration,
   permanent qualification, archive and R3 closure. No change to MAIN.

The source-order architecture check distinguishes a required private
base from a trailing helper. Its generic prerequisite rule is tested
against unrelated private classes and functions; no per-class waiver.
