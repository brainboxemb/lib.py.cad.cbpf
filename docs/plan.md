# Forge DEV plan

This canonical plan on main contains only unfinished work. Completed
qualification history belongs in log.md; live status belongs in GitHub.

## Current work

### Step0016 — Component decorator (#90)

S15 integrated in PR #88 at dev 13d99398; final ready-for-review run 46635880233 passed every required gate. Permanent dev qualification 46636144138 passed; #84 closed. S16 approved and implemented in candidate PR #92; qualify before integration. See [change 0039](changes/0039-component-decorator.md). S17 linked-copy proposal [change 0040](changes/0040-linked-component-copy.md) (#93) is prepared for review after S16 acceptance. No stable CAD promotion yet; temporary branch cleanup is separate maintenance.

### Subsequent conceptual reviews

| Step | Scope |
| --- | --- |
| 0016 | Component decorator (same context/IR) — candidate (#90) |
| 0017 | Linked component copy — proposed (#93) |
| 0018 | Component placement |
| 0019 | Component locking |
| 0020 | Nested components |

The ordering after the decorator is provisional. The S15 native schema review is recorded in change 0037; retain that evidence for copy, placement and locking reviews. See [next modeling use cases](design/modeling-next-use-cases.md).
Constraints, patterns/mirror, History folders, explicit composite bounds
anchors and topology queries remain separate reviews.

### Deferred Boolean result cardinality (#44)

S13 qualified independent roots, native split cut and save/reopen.
SolidCraft explicitly rejects empty intersection. Preserve this failure;
no kernel emulation. Downstream operations on multi-body or empty results
remain unsupported. Keep #44 open and carry the limitation forward until
broader Boolean support is needed and qualified.

### Deferred catalog implementation strategy

Keep direct typed code for now. Compare handwritten code, generation,
interpreted declarative mappings and hybrid approaches when the basic
modeling semantics are clear and a catalog of roughly ten shapes makes
repetition measurable. No generator or mapping interpreter yet.

### Later

Further transforms, parameters, configurations, assemblies and other
requirements retain separate proofs. PythonSCAD is a semantic reference,
not a replacement for the existing Forge operator API.

### Focused CI follow-up (#22)

Draft-PR focus has passed live qualification. Verify manual Actions
dispatch step/layer inputs after the workflow is available on main.
The shared PR preview remains full-qualification-only; any extension
to exploratory evidence requires separate review.

## Ordering

S16 decorator -> S17 copy, with review and qualification at each boundary. Work in coherent slices, not one PR per operator. Promote dev to main only at an explicitly reviewed meaningful boundary. S1–S15 are candidate-qualified and merged to dev; stable CAD source promotion remains separate.
