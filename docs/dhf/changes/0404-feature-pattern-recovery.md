# Change 0404 — Feature pattern recovery (#939)

Maintainer requested priority on 2026-12-11. Baseline DEV 3f6aeae2196501c79bfe29f46eea8006ca330cd1, accepted S138 snapshot 7719327bfd2292f112d3172acc262825d6c08ccf, SolidCraft 0.61.0. Proposed S139, subject to the reviewed milestone scope. Do not advance ci.yml during the research checkpoint.

## Objective

Make applied feature repetition consistent rather than solve only the Simple MFT chamfer. Reuse #475, #784, #807 and the exact operation identity already accepted in S136. Consumer: catalog #286. No catalog geometry or source changes in this branch.

## Existing evidence and actual remaining gates

The S135 design record (docs/notes/proposals/s135-operation-composition.md) already contains executed SolidCraft 0.57.0 proof for four small rectangular modifier cases and both MFT chamfer constructions. Research #789 at 690bc2f387f9c7c0bee6ce718d9e96a23e27e4a3, run 48330779800, passed six cases, including saved edits. Reuse these exact independent oracles, not a new feasibility architecture. The MFT repeat omitted twelve stations and retained 51 beveled holes and 16 full-height slot-end cylinders. The direct 51-edge chamfer was also successful (2.842 s versus 6.057 s for seed plus pattern, single observations only).

Current source inspection confirms that the frontend and neutral IR can bind one exact modifier result in all four pattern modes, but SolidCraft pattern_sources.py rejects every operation_ref except the immediate rectangular additive cylinder or attached extrusion. translators/patterns.py separately requires exactly one immediate CylinderCommand/ExtrudeCommand join. Existing negative tests deliberately require modifier rejection. A generic selector is not a qualified feature pattern. The plan/executor already binds ordered distinct observed feature names; reuse that mechanism. Keep shell face survival and cut suppression narrower than generic repetition.

## Ordered work and review checkpoints

1. Requalify the six historical runtime witnesses against the released 0.61.0 runtime in an isolated Draft research PR. Retain the pinned MFT fixture, independent volume and boundary checks and all saved edits. Add only temporary test selection/inventory needed for execution; do not merge the probe. Record actual results and differences.
2. Review exact applied-operation capability and command-span gates. Compare production SCPF at 92a32a8d (existing list/tuple feature source precedent) with the CBPF exact history model. First deliver the smallest coherent rectangular chamfer/fillet-only public case using the existing single-source syntax, then qualify equivalent linear/circular/path combinations only where measured. Preserve existing legacy selectors, direct cuts, additive seeds, owner checks and failures for unsupported operations. Do not globally loosen eligibility.
3. Review explicit source collections in the existing source argument and ordered distinct application offsets (not raw SolidCraft feature names). A dependent hole and modifier repeat in timeline order even when selected in reverse order. Define identity, duplicate, foreign and missing dependency behavior before changing serialization or public signatures. Use existing observed feature span binding, including multi-command authored sources.
4. Review instance omission using the established sketch pattern zero-based grid-index semantics, separately from profile exclusion. Prove mapping to SolidCraft skip slots, alignment/reversal, seed and invalid indices, count-edit behavior. Start with rectangular groups; extend other modes only with evidence. Qualify countersink and positioned revolve combinations with independent geometry.
5. Apply exact generated-edge selection and consumer verification: distinguish semantic top-hole boundaries from slot, bottom and perimeter edges. Compare direct multi-edge chamfer and repeated seed, without requiring the consumer to use feature repetition when the direct construction is simpler. Full current-base, permanent and archive qualification for each accepted milestone; catalog adoption remains separate.

No new public grouping or suppression signature is accepted by this record. Existing single-source behavior, snapshot and qualification contracts stay intact. First checkpoint is a research replay, not an accepted software change.
