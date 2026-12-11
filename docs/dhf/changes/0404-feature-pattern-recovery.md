# Change 0404 — S139 feature pattern recovery

Issue #939; maintainer approved the SolidCraft-led implementation direction on 2026-12-11. Baseline DEV 3f6aeae2196501c79bfe29f46eea8006ca330cd1, accepted snapshot S138 7719327bfd2292f112d3172acc262825d6c08ccf; SolidCraft 0.61.0. Preserve S138 and independent test/Pages work.

## Objective and public behavior

Close the gap between exact authored feature selection and actual SolidCraft repetition. Use the existing source argument and exact operation references, not a feature-ID API or MFT-specific implementation. Source review: #475, #784, #807, catalog #286, and SolidCraft revision 4779e45a4dc7e81bded1b43a708281fc55cd3988, patterns_tests.rs. The upstream grouped circular bore + top/bottom chamfers and timeline-order tests (4206, 4226), groove/fillet (5300), skips (2234, 2390, 5811) and existing executed S135 rectangular tests (#789, run 48330779800) are the implementation reference. The independent non-mergeable replay #940 checks the retained witnesses on 0.61.0; it is not a prerequisite for implementing the existing source selector.

First implementation slice: rectangular repetition of the immediate exact fillet/chamfer result on pre-existing corresponding edges. No new public signature or IR serialization. Existing explicit edge picks can prove the repetition mechanism independently; generated cut-edge selection remains separate from pattern eligibility. Existing Python source selection is already supported; only backend realization is missing. Other modifier modes, earlier operations and grouped source collections remain explicit staged work. Do not claim arbitrary geometry is valid or introduce coordinate-derived consumer workarounds.

## Design

1. Preserve exact receiver history, legacy source selectors, existing additive subset and shell lineage predicate. Extend the operation-reference backend eligibility to the immediate rectangular modifier case. Recognize the actual EdgeModifierCommand realization at the existing demanded-span gate. Reuse the same PatternCommand and observed ordered feature identity binding. Keep one immediate target-bound feature without a separate tool. Do not make the shell predicate more permissive.
2. Use the existing backend-neutral HoleIR/BodyPatternIR/EdgeModifierIR to qualify one hole grid followed by one modifier and one modifier pattern; verify source identity, no body copies, exact stations, boundaries, independent volume and saved parameter edits. Preserve the S135 analytic oracle, including sharp bottom rims. Existing explicit seed edge picks are the test input, not a new selector mechanism. Add a public usage witness once backend proof passes.
3. Review the existing grouped source collection precedent in SCPF and SolidCraft timeline ordering. Propose a collection of exact authored sources in the same argument, preserving single selector serialization and rejecting duplicate/foreign/ambiguous applications. Review before changing public signatures or wire format.
4. Review instance omission using existing sketch-pattern index semantics and upstream skip mapping; preserve seed, surviving stations and regeneration behavior. Review before introducing new public parameters.
5. Apply exact generated-edge selection and actual MFT consumer verification. Compare one semantic multi-edge chamfer to repeated seed. Do not change catalog geometry here.

Qualification: focused static/unit/source/backend, then complete current-base Ready qualification and normal owner integration, permanent qualification, archive and separate Extended. No history or gate weakening. The initial candidate remains Draft; full S139 scope is not declared complete by the first slice.
