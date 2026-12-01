# Forge DEV plan

This canonical plan on main contains only unfinished work. Completed
qualification history belongs in log.md; live status belongs in GitHub.

## Current work

### Maintenance before Step0015 (#79)

S14 candidate run 46621600553 passed all five gates; PR #78 merged to dev
at 64dcab1e. Confirm permanent publication, restore Pages and historical
snapshot status, audit issues/branches and run all-step regression.
See [change 0035](changes/0035-pages-maintenance.md). Stable promotion is
a separate review boundary.

### Subsequent conceptual reviews

| Step | Scope |
| --- | --- |
| 0015 | Component context (`with Component()`) |
| 0016 | Component decorator (same context/IR) |
| 0017 | Component copy |
| 0018 | Component placement |
| 0019 | Component locking |
| 0020 | Nested components |

The ordering after the decorator is provisional. Before S15, inspect
native SolidCraft component/occurrence ownership, placement, copy and
locking; compare MitCAD and production Forge without adding speculative
implementation. See [next modeling use cases](design/modeling-next-use-cases.md).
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

S14 integration -> maintenance -> S15 component context -> S16 decorator, with review and qualification at each boundary. Work in coherent slices, not one PR per operator. Promote dev to main only at an explicitly reviewed meaningful boundary. S1–S14 are merged to dev; stable CAD source promotion remains separate.
