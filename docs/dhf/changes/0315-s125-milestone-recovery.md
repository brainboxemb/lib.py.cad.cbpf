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
