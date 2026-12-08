# Change 0330 — S130 rollback

Maintainer decision, 2026-12-08: the desired independent component placement suppression was not demonstrated. Revert the complete S130 squash commit e97048af94b6437e0db173be2c4f7f747fea2e09 (#704). Do not carry the partial pattern experiment as an accepted capability.

## Work and acceptance

1. Restore all seven changed paths exactly to the pre-S130 blobs, retaining the unrelated subsequent I007 changes.
2. Restore the separately authorized S130/S131 planning split, recording S130 as rejected. Keep the existing immutable S129 and S130 tags and historical evidence; do not rewrite history.
3. Correct the existing permanent publication decision for the rollback: only an advance of the active milestone requests new historical acceptance. A backward transition qualifies and publishes ordinary current evidence, never a new archive for the old milestone. Verify forward, unchanged and backward transitions using the existing common layout tests. The rollback must not change any CAD behavior, archive contents or other CI selection.
4. Qualify the exact candidate against current DEV, integrate through the governed merge and verify the resulting permanent evidence and unchanged archive tags.

The first commit is the exact inverse of S130; the publication safeguard and roadmap status are separate rollback-related changes. No further work on S130 or S131 implementation is authorized here.
