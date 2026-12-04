# Change 0109 — Targeted archive fetch

Approved 2026-12-04 as extra maintenance between S85 and S86; #347. No modeling step increment or API change.

Baseline archive checkout: 216.5 seconds, append/push approximately 3 seconds. Replace all-ref checkout with shallow exact source checkout and an explicit, blob-filtered fetch of dev, build/dev and archive/steps. Retain complete ancestry of those refs (required for legacy tree and parent checks), exact source and evidence validation and atomic immutable tag push. Do not fetch unrelated tags or build/main history. Measure checkout and fetch separately; qualify on Actions before merge. Existing snapshots remain unchanged. Other workflows may be audited independently.
