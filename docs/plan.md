# Forge DEV plan

This canonical plan on main contains only unfinished work. Completed
qualification history belongs in log.md; live status belongs in GitHub.

## Current work

### Step0017 — Linked component copy (#93)

S16 integrated in PR #92 at dev e0619ddf; qualification 46638156268 passed every gate. Permanent dev qualification 46638412473 passed; #90 closed. S17 proposal: [change 0040](changes/0040-linked-component-copy.md), approved by maintainer; implement the linked copy contract. No stable CAD promotion yet; temporary branch cleanup remains separate maintenance.

### Subsequent conceptual reviews

| Step | Scope |
| --- | --- |
| 0017 | Linked component copy — proposed (#93) |
| 0018 | Occurrence placement — translation and rotation; relative vs absolute |
| 0019 | Component locking |
| 0020 | Nested components |
| 0021 (provisional) | Mirroring — component/occurrence vs geometry reflection |

The ordering after the decorator is provisional. The S15 native schema review is recorded in change 0037; retain that evidence for copy, placement and locking reviews. See [next modeling use cases](design/modeling-next-use-cases.md).
S18 must distinguish definition-local geometry from occurrence poses and
prove that copy inherits the source pose. Review mirroring alongside S18,
but qualify it separately after rigid placement and hierarchy: a reflection
changes handedness (determinant -1) and is not an ordinary rigid rotation.
SolidCraft 0.50.0 exposes solid.mirror and sketch.mirror; MitCAD 0.77.0
exposes mirror feature and sketch.mirror. No native linked occurrence mirror
contract has been established from those references. Do not promise linked
mirrored occurrences or silently deep-copy geometry. Review whether a
mirrored definition/history feature is needed. Constraints, patterns,
History folders, composite bounds anchors and topology remain separate reviews.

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

S17 copy -> S18 placement, with review and qualification at each boundary. Work in coherent slices, not one PR per operator. Promote dev to main only at an explicitly reviewed meaningful boundary. S1–S16 are qualified and merged to dev; stable CAD source promotion remains separate.
