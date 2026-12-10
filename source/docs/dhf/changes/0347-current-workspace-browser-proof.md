# Change 0347 — Current workspace browser proof

Issue #751; infrastructure I019. S131 retired repository requirements from current product traceability (#702). The existing browser fixture and picker checks still require retired REQ records. Actual Pages run 48276209013 fails fixture extraction after a successful render and link audit.

## Scope

Use an actual linked functional SPEC and VER record rather than a retired REQ in the current DEV workspace browser proof. Preserve the pinned original PNG, genuine evidence links, exact source revision, picker navigation, independent panes, scroll retention, history, keyboard and pointer resizing, persistence, mobile layout and no-script fallback. Keep historical reader support unchanged. Do not remove browser checks or fabricate records.

## Verification

- Exercise selection against actual rendered DEV examples and their pinned images.
- Run the existing current template, publisher, render and Chromium proof. Check the actual SPEC and VER selection in both panes.
- Retain all existing qualification gates. No modeling behavior or public API change, no new qualification layer.

Coordinate DEV integration after S133 and I018; this change does not advance the modeling step.
