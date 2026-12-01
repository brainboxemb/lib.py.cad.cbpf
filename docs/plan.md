# Forge DEV plan

This canonical plan on main contains only unfinished work. Completed
qualification history belongs in log.md; live status belongs in GitHub.

## Current work

### Step0015 — Component context (#84)

S1–S14 full read-only regression passed at dev 2910ab29 (run 46630068173); build request workflow deployed to main and synchronized to dev (#82/#83). S15 design proposed in [change 0037](changes/0037-component-context.md); await explicit public-contract approval before implementation. Native SolidCraft/MitCAD schema review recorded; first native probe belongs to S15 candidate. No stable CAD promotion yet; temporary branch cleanup is separate maintenance.

### Subsequent conceptual reviews

| Step | Scope |
| --- | --- |
| 0015 | Component context (`with Component("Bracket")`) — proposed |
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

S15 component context -> S16 decorator, with review and qualification at each boundary. Work in coherent slices, not one PR per operator. Promote dev to main only at an explicitly reviewed meaningful boundary. S1–S14 are qualified and merged to dev; stable CAD source promotion remains separate.
