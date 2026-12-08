# Change 0301 — Batch complete composed-pattern edit states

Refs #374 (T10), #622, diagnostic #650 / Change 0299 (not merged). Candidate for a compatible milestone after S124; do not merge on a frozen milestone or change its archived evidence.

## Evidence and scope

Same-run native diagnostic 48007673846, artifact 16144327608, measured three complete composed-cut pattern edit states: sequential 10.567656 s and 113 recomputed features; multi-edit 2.250508 s and 26 recomputed features. Both restored 13 features. All analytic geometry checks and exact changed parameter values passed. These are edit-phase measurements, not end-to-end CI savings.

VER-SOLPAT-NATIVE-COMPOSED and SPEC-SOLPAT-EDIT require saved size/depth/pitch/lane edits and independent physical geometry at the resulting states. They do not require a separate native rebuild for every input in a complete configuration. Preserve the first 80->60 transition as the original sequential edit witness (including unchanged pitch/lane requests). Batch only the subsequent 60->100 and 100->80 complete states using the existing native parameters.change {changes} command. Require no errors and exact returned changed values. No shared helper, public API, selection, fixture, runtime pin or geometry assertion change. Preserve all original model save/reopen, command/feature identity, count, position, volume, bounds, cylinder/cone and floor checks, and edited.sc output. No reduction of independent intermediate-state tests elsewhere.

## Ordered acceptance

1. Verify the source and exact baseline case, then implement the bounded existing-test change.
2. Run cheap source gates and the existing composed-cut-pattern focused native collection. Compare actual saved-edit trace and testcase outcome; all original complete geometry states must remain present, and no new native session or diagnostic test enters the permanent inventory.
3. Reconcile onto the next compatible modeling milestone after S124 acceptance; remove any branch-local diagnostic build request before incorporation. Verify current full qualification has identical node IDs, outcomes and verification links (apart from independently approved milestone additions). Do not merge this standalone test candidate on frozen S124.
4. Report measured cost and limitations. The predicted edit-phase saving from the two batched phases is about 7.8 s in the diagnostic sample; no guarantee of equivalent wall-clock gain with four concurrent workers. Retain the unchanged sequential-only tests which verify intermediate states. No blanket batching migration.

## S124 comparison

Independent audit of full native artifacts 16143565828 (S123) and 16144171934 (S124): identical 525 native testcase IDs, 821 CLI launches and 707 canonical example session traces. Across recorded tools/call requests, 7208 -> 7187: 13 fewer model.faces and 8 fewer timeline.inspect, no other command-count changes. S124 draft used fail-fast and observed 215.9 s total / 126.4 s native versus the S123 continue-on-error sample 152.2 / 96.1 s. This proves fewer commands, not a measured wall-clock speedup; runner variation and failure strategy differ.

## Qualified focused candidate

Run 48009371449, head b14483b3, base be7e40e2, artifact 16145490094: 80 native passed, 462 deselected by existing focused selection; static/unit/integration and composition evidence green, independent build owner green. Candidate composed-pattern test passed in 5.872 s, compared with 22.442 s in the preceding four-worker S124 full run and 16.665 s in S123. Different runner/workload conditions prevent claiming these differences as isolated speedup. Actual reopened native trace: 12 -> 6 parameters.change calls, 113 -> 39 recomputed features, same 13 restored features, four model.faces observations, same save/open and final edited.sc evidence. First sequential transition preserved exactly; both multi-edit responses contain all expected values and no errors. Same-run diagnostic #650 establishes the edit-phase performance benefit; the new focused run establishes the actual mixed-strategy contract. Restore the inherited build.yml byte-for-byte before handing off; the test payload remains identical. No standalone merge on frozen S124, full next-step combined qualification still required.
