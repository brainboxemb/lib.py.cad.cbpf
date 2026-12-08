# Change 0299 — Measure existing native multi-parameter edit efficiency

Refs #374 (T10), #622. The fresh S123 CI candidate passes in 152.2 s runner, 176 s event-to-completion; the remaining native stage is 96.1 s. The post-merge run passes in 151.8 s. The 120 s fresh qualification target is not yet demonstrated.

## Observed opportunity
S123 candidate artifact 16143565828: 516 parameters.change calls in 703 retained session traces, reporting 1628 recomputed features. 37 runs of consecutive plain parameter edits (94 calls, 382 recomputed features) contain no intervening native read. This is a screening count, not proof the intermediate states may be skipped. The composed-cut pattern saved-edit test is the largest candidate: 12 calls, 113 recomputed features, geometry checked after each complete parameter set. Three no-op edits report zero recomputed features; deleting these alone is not the useful optimization.

The actual pinned SolidCraft v0.57.0 implements parameters.change {changes: {name: expression, ...}} (crates/engine/src/cmd/parameters.rs, change_many): existing parameters checked together, one rebuild, changed values, recomputed/restored counts and errors. It can intentionally skip intermediate states. Do not equate this with sequential independent edit coverage or add a new public CBPF API here.

## Ordered diagnostic
1. Keep the existing composed-cut-pattern sequential saved-edit witness intact. Time each of its three parameter sets and record the actual reported recomputation counts.
2. Open the identical original saved model in a new native session and apply the exact same three parameter sets with the existing native multi-edit command. Verify every returned parameter value, no errors, and every existing analytic geometry assertion at every measured state, including the final return to the original dimensions.
3. Run only the existing focused model collection and required smoke/core through a branch-local request; retain original trace and a concise timing table as diagnostic artifacts. No new job/workflow, new permanent test or cross-test cache. Compare measured timings on the same runner, not separate runner performance alone.
4. This is an exploratory PR, not an accepted product or test modification. Close the diagnostic without merging the temporary comparison and build request. If the measured saving is meaningful, coordinate a bounded T10 migration for tests whose actual contract is a complete multi-parameter state, preserving independently asserted edit/reopen/intermediate behavior. Any changed product test must enter a new compatible milestone with full qualification. Never weaken the test contract to reach the CI budget.
