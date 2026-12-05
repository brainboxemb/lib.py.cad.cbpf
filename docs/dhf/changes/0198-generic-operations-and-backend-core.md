# Change 0198 — Generic operations and backend core (M1)

Maintainer authorization 2026-12-05 15:14 UTC: start the architecture/code improvements from the reviewed DSD while the independent DHF/documentation track proceeds. Source baseline: accepted S97 9956a0bac933980c0505c434eaac86f4c48a7cd4, archive ed524849c409654ad65daa7cfc2c1c1c461a89c3, permanent run 47533050875. Design: #477 at 8dd857187d3a675e2d07753ccd5433ba1a9c5bc1, packages L0/A0–A2, implementation plan 06. Issue #475. Production comparison pin 538faa7e999b5b40c111d1a7c105bbceb15c7ce5.

## Scope and design impact

REQ-001/002/006/008/014/015/023: make the existing generic backend contracts/services explicit under backend/core, without adapter imports or duplicated class definitions. Public forge.backend exports and existing adapters remain compatible. No transport/command/result-schema behavior change. Preserve authored source, exact application, and observed realization as distinct identities. One shared operand/history contract for Shape, Hole and native target-dependent features; retain existing API call syntax and old source_step semantics. No new public feature class, generic CAD command framework, native joints, consumer workaround or unsupported native pattern claim.

## Ordered work plan

1. L0: relocate existing general backend contracts/services, retain necessary stable exports, update imports and architecture tests, assert class identity. Pure source relocation, not a feature claim. Cheap source/unit/integration checks only. Keep all existing tests and adapter behavior.
2. A0/F0: freeze exact eligibility/identity and atomic authoring rules from reviewed DSD; establish three independent native feasibility cases for Boss, additive cylinder and attached extrusion patterns, using actual engine schema. No full native suite at this gate. Stop unsupported capability rather than substitute geometry.
3. A1: common operand/application and receiver history; preserve exact ownership, Feature capture, legacy selectors, inspection IR and prior errors. Cheap tests for caught exceptions, foreign/ambiguous/equal-but-distinct sources, lineage boundaries and all four pattern selectors.
4. A2: common native feature source binding and ordered realization spans; generic additive and subtractive Shape and Boss regression coverage. Native evidence: one receiver, exact feature/owner identity, independent geometry, save/reopen and editable dimensions. Focused native checkpoint after source gates; no consumer qualification dependency.
5. Reconcile documentation and test-track changes on current dev; update relocated change and design-impact record to canonical DHF paths. Assign the actual next step number with maintainer/track coordination (S98 sheet-metal slot and concurrent documentation work not silently renumbered). Full exact-head required qualification only at coherent readiness; /merge squash, permanent qualification and immutable archive. Separate Markdown Step Report with measured results and deviations.

## Boundaries

The branch initially retains S97's step marker for exploratory source feedback only; it is not eligible for software merge or publication as S97. No edits to frozen snapshots, no changes to other workstreams, no independent reorganization of docs. Preserve source-only API inventory checks before CAD and existing final evidence gates. Unproved native capabilities are explicit review gates. No B–E implementation until M1 accepted.

## Baseline reconciliation — 2026-12-05

Merged approved DHF integration #469 into this isolated candidate from dev a617a3a440c2aba3826c56410fc0444f79761639. No production source overlaps between L0 and #469. Move the branch-local change record to the controlled DHF location and use 0198 because documentation integration has already allocated 0196; leave 0197 available to the independent infrastructure track. S97 accepted snapshot/evidence remain unchanged. Actual milestone number not allocated. Updated architecture design #477 head cc5b8808 remains the reviewed design source. Initial contracts-only run 47535428115 passed (1281 unit, 68 integration, 228 tooling, 3 architecture; 54.1 s, no native). Repeat cheap checks on reconciled tree.
