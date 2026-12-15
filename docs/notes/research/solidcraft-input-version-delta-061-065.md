# Versioned SolidCraft functional input and 0.65.0 delta preparation

2026-12-15 — #947/#948, continuation #1106. Research and maintenance procedure, not a new numbered milestone or product contract.

## Preserve the baseline

| Identity | Value |
| --- | --- |
| Original upstream release | 0.61.0 |
| Original upstream commit | `4779e45a4dc7e81bded1b43a708281fc55cd3988` |
| Original CBPF input matrix | [160d7527](https://github.com/brainboxemb/lib.py.cad.cbpf/tree/160d7527d1385fab51b2b115b8295188035777cb/docs/notes/research) |
| Original scope | 1134 command IDs, 377 modeling candidates, 41 functional and 30 detailed composition scenarios |
| Qualified CBPF baseline | S178; see [reconciliation](solidcraft-input-matrix-reconciliation-s178.md) for accepted revision, runtime and execution evidence |
| Target release | [SolidCraft 0.65.0](https://github.com/tangency-labs/solidcraft/releases/tag/v0.65.0), published 2026-12-15 00:54 UTC |
| Target upstream commit | `21255f2de0b0f88dd3c46a7cec46fe42fcbf8677` (tag resolved directly) |
| Target runtime qualification | Not performed; ci.yml remains 0.61.0, Docker v0.3.14 |

Finish the original 377-ID review and close or explicitly route its variant obligations. Do not silently substitute evidence from a new release. Preserve the original IDs even if a command is renamed or removed. The target delta can be collected in parallel as research; it must not alter the original completion denominator.

## Measured initial source delta

Both recursive Git trees were read at exact commits and returned without truncation. Counts are blob paths compared by SHA (a rename is counted as a removal and addition; modes and semantic equivalence were not evaluated). The root rows below overlap the all-files row, and the historical test subset overlaps command sources.

| Source scope | 0.61.0 | 0.65.0 | Added | Removed | Modified |
| --- | ---: | ---: | ---: | ---: | ---: |
| All blob paths | 18753 | 19279 | 579 | 53 | 2080 |
| crates/engine/src/cmd/ | 372 | 389 | 17 | 0 | 201 |
| crates/engine/src/schema/ | 209 | 213 | 4 | 0 | 63 |
| crates/engine/tests/unit/ | 228 | 231 | 3 | 0 | 62 |
| crates/sketch/ | 86 | 88 | 2 | 0 | 27 |
| tests/kernel-cases/ | 2497 | 2497 | 0 | 0 | 12 |
| Historical cmd/**/*_tests.rs subset | 120 | 130 | 10 | 0 | 72 |

These are file changes, not command or capability changes. The historical inventory excluded inline tests, schema tests, other engine unit tests and kernel cases. Extend discovery at the original pin first, then use the same discovery rules for the target release so that changes in methodology are not attributed to the release.

## Initial command registration delta

Comparison of both pinned `crates/engine/src/cmd/mod.rs` files identifies four added registered command slices and no removed slice in the line comparison. Read the four target modules; the following eight IDs are declared there. This is a partial registration delta: existing modules can add, remove, rename or change commands, and the complete 1134-ID comparison has not yet been rerun.

| Target module | Declared IDs | Preliminary routing |
| --- | --- | --- |
| [drag_scope.rs](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/drag_scope.rs) | assembly.drag_scope | Host candidate; inline test asserts scope echo, invalid input refusal and unchanged design/history. Not evidence of joint motion. |
| [model_select.rs](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/model_select.rs) | model.select | Associative reference/inspection candidate; handler contract combines filters and requires exact cardinality for mode one. Direct geometry, ambiguity and persistence evidence still needed. |
| [face_dxf.rs](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/face_dxf.rs) | file.export_face_dxf | Export candidate; handler projects a planar solid face and writes exact DXF curves without modifying design; mesh/surface/nonplanar rejected. Tests not yet reviewed. |
| [drawing_centre_circle.rs](https://github.com/tangency-labs/solidcraft/blob/21255f2de0b0f88dd3c46a7cec46fe42fcbf8677/crates/engine/src/cmd/drawing_centre_circle.rs) | drawing.center_circle.add, drawing.center_circle.edit, drawing.center_circle.inspect, drawing.center_circle.remove, drawing.center_marks.from_holes | Drawing/annotation candidates; inspect reference lifecycle and geometry versus paper annotation; tests not yet reviewed. |

Release notes additionally identify leads requiring variant-level delta review: revolve termination by plane/face; straight-line spacing on path patterns; per-bend K-factor or allowance; occurrence move until contact; exploded placement and flexible link references; shell/offset/move face/draft/delete-face corrections; section views; G2 fillet performance. These are release-note leads only, not verified changes relative to 0.61.0. Intermediate releases must be covered by the exact source comparison even when absent from the latest release notes.

## Repeatable maintenance procedure

1. Record immutable previous and target engine commit, release, actual runtime version/digest (if executed), CBPF revision, original matrix revision and discovery rule version. Maintain the existing #947/#948 workstream; do not fork the architecture roadmap.
2. Enumerate the complete registered command slices at each pin. Resolve direct and constant IDs, macros, aliases and placeholders; compare a runtime registry if available. Retain the raw inventory and report unresolved declarations. Check uniqueness and account for every previous ID and every target ID.
3. Enumerate test sources and case manifests under command, schema, engine unit, sketch and relevant kernel roots, including inline tests and referenced fixtures. Record function names and assertion ranges at immutable commits; identify generated tests and unresolved mappings separately. Compare the same rules on both releases. File hash changes are a candidate filter, not evidence that behavior changed; follow shared dependency changes and affected callers.
4. Join by stable command ID and explicit variant identity. Record unchanged, added, removed, renamed, schema changed, behavior changed, evidence changed, or unresolved. Keep prior evidence and mark whether it is historical, revalidated by source, or newly executed. A command with unchanged implementation may change through a dependency. Never auto-close a row merely because its file is unchanged.
5. For each affected functional variant preserve original scenario/composition IDs, input roles, result cardinality, ownership, references, downstream composition, parameter replay and failure behavior. Distinguish genuine engine restrictions, CBPF restrictions, unimplemented cases, unverified cases and approved exclusions. Store the proposed public contract separately from observed backend behavior.
6. Reconcile with current CBPF source and actual accepted runtime. For each actionable change record the proposed roadmap disposition, reason, witness and review trigger. A new upstream release does not approve any public feature or runtime migration.
7. For target runtime adoption use the existing approved compatibility and qualification process, with exact target image/digest and independent geometry assertions. Preserve old accepted snapshots and evidence. Record the new accepted source and evidence only after the existing gates pass.
8. Keep the existing plan closure table authoritative. Each later delta records its predecessor, scope and completeness; carry open rows forward, including removals and changed assumptions. Do not recalculate original completion using the target command count.

For a reproducible future ledger, the minimum row fields are stable command/variant ID, prior and target source pins, source and assertion locators, evidence level, observed behavioral delta, current CBPF revision/contract, functional disposition, remaining witness, roadmap decision and review trigger. A machine-readable implementation of this ledger and automated registry/test discovery is a proposed follow-up only; no new CI or schema is introduced in this research PR.

## Exit criteria

- Original audit retains all 377 candidate IDs without duplicates and separately accounts for all 41/30 scenarios and variant obligations.
- Target delta accounts for every prior/target registry ID, test-discovery coverage and changed functional contracts, including intermediate releases.
- Unresolved registration, dependency or test mappings remain visible; no missing evidence is converted to an engine limitation.
- Maintainer can decide which functional gaps or newly supported variants to implement now versus later without redoing the original audit.

Current status: initial tree comparison and four new registry slices reviewed; full command delta, expanded test inventory, variant assertions, runtime qualification and roadmap decisions remain open.
