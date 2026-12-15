# Change 0443 — Shared material authoring and ownership (S174 candidate)

Refs #947/#948, accepted S173 and maintainer direction 2026-12-15.
Complete existing P3 obligations 1 and 4; internal consolidation, no
new public API, geometry capability or consumer migration. Pinned
production SCPF 0baee90c remains unchanged. No runtime, CI gate or
immutable history change.

## Design

The frontend already owns atomic root registration and feature capture.
Joint cut, Scale and Split repeat current-root/metadata preflight,
neutral prospective-owner validation, object creation and commit. Reuse
the existing Boolean/application commit path for these operations and
nonzero relative Move; retain the explicit role activation transaction
and zero-offset role behavior. Do not change the ordinary root reuse
policy or the current unsupported-history boundary. Keep preflight
metadata checks outside collectors for exclusive operations, and exact
diagnostics and validation order. Failed registration must restore roots
and feature capture. No new authoring transaction or manager.

The neutral IR owns material identity, dependencies and role accounting.
The SolidCraft adapter currently repeats the material path traversal
and dependency closure in validate_pattern_tool_uses. Return the
transient path counts, exact authored nodes and shared producer identities
from the existing neutral ownership traversal; reuse a common unique
material closure. The adapter may call the analysis again, but does not
implement the neutral walk again. It still owns separate incoming
reference accounting (including non-material references), specialized
lowering eligibility, actual body inventories and response checks.
Do not store analysis in ModelIR or introduce a second graph or registry.

Owner serialization currently serializes a Move chain, then reconstructs
its source and offsets recursively. Bind role declarations in the already
serialized payload instead; preserve exact key order, first-use indices,
symbolic offset encoding, and identity distinctions. Do not add a new
serialization format.

## Acceptance

- Record this design first; trace ordinary Boolean and exclusive
  operations through shared commit. Preserve original public and
  direct IR tests, exact error codes and all qualification gates.
- Test shared commit invocation for existing operations, rollback after
  actual mutation, configured/edited operands inside and outside collection,
  feature capture, role activation/sibling retention and zero-offset behavior.
- Verify neutral path counts for distinct equal partitions and shared
  producers; adapter keeps the distinct incoming-reference check, with
  existing external datum counterexamples and all pattern/tool regressions.
- Verify repeated Move serialization and unchanged first-use declaration
  encoding; do not reserialize source subtrees at each level.
- Review actual code diff and residual history-specific guards before
  Ready; run focused static/unit/source, full exact-head Ready, permanent
  and immutable archive. No dependent milestone before acceptance.

The existing history restrictions are preserved for compatibility in
this slice. Removing artificial continuation restrictions requires a
separate demonstration of the owning invariant and approved scope;
do not silently broaden existing capability. Shared material effect
validation remains the next P3 obligation.
