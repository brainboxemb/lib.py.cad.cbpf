# Change 0315 — Restore the S125 milestone boundary

Refs #654; maintainer correction 2026-12-08. S124 is accepted and immutable. MAIN promotion #662 was premature and was rolled back to eca2da508, with backup of 81cc3219 retained. The source branch DEV still contains S125 work incorrectly integrated as maintenance.

## Recovery scope and design impact

Reverse only the reader and consumer-register payloads #657/#660, retaining independent #653/#659 CI, #658/#661 homepage, S124 review and all archived evidence. Shared generator/CSS changes are reversed by exact hunks; independent homepage additions remain. No CAD behavior, public API, test assertions, runtime pin or snapshot changes. Restore S125 as an explicit active-plan item. Use normal current-head primary qualification and merge policy for DEV recovery; do not rewrite DEV history.

## Ordered checkpoints

1. Review exact selective rollback diff and qualify the recovery PR; leave step.txt at step0124.
2. Start one S125 implementation PR from the recovered DEV baseline, set step.txt to step0125, update design log and replay verified #657/#660 and #665 payloads. Preserve existing independent requirements, operation and test IDs, examples and geometry evidence.
3. Reconcile current consumer issues and API readability. Record Loft #591 as upstream unless a verified supported correction is available; no workaround or implied native acceptance. Coordinate independent CI/test changes at a compatible milestone boundary.
4. Review actual rendered desktop/mobile documentation and run exact current-head/current-base full primary qualification; merge only via Forge policy.
5. Verify permanent DEV qualification, immutable snapshot/step0125, and write final retrospective with the process error and actual evidence. Only then promote S125 to MAIN and confirm permanent publication.

Recovery and S125 are not yet qualified. Never alter snapshot/step0124 or claim publication merely from a ref change.

## S125 implementation candidate

The complete #657 reader source and regression, #660 compatibility/consumer
register, and #665 canonical prose are replayed from exact reviewed blobs,
with shared generator and CSS retaining the independent homepage work.
The prior 11 executable guide blocks are preserved byte-for-byte; canonical
JSON records have identical semantics after excluding only summary, usage
and parameter prose; the on_center caption is the sole mixed-YAML edit.
Consumer catalog pins remain S121 on both lanes, with current DEV 6995b3f2.
The #591 direct native diagnostic is now recorded; no workaround is added.
Advance step.txt, ci.yml and the explicit branch-local full request for S125.
Recovery #668 passed primary 48032614425, Pages 48032614579 and history
48032614539 and merged by policy at 1d2dcf5a. Verified the exact same 12
file patches as ce0f02cb; S124 immutable tag still resolves to 31622656.
Permanent recovery verification 48033658593 is independent of candidate
feedback; do not merge S125 before that finishes. The prepared S125 tree
is rebased on this exact recovered DEV. Extend the existing reader test
with the 11 drawing/presentation usage-order expectations and corrected
caption; no native test or existing assertion removed. Full qualification
and archive remain pending.

## Accepted boundary

Recovery #668 and its permanent verification passed. S125 #669 passed full
primary, Pages and history, merged at 543063d1, and permanent primary plus
archive 48035562285 passed. Exact immutable snapshot f18d8963 verified. See
[completion review](../history/reviews/step0125-stabilization.md) for all
source, evidence, validation and rollback identities. Do not edit the
accepted snapshot; MAIN promotion is separate.
