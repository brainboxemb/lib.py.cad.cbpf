# Step0098 — generic applied operations and backend core (M1)

Change [0198](docs/dhf/changes/0198-generic-operations-and-backend-core.md), issues #475 and #477. Accepted S97: 9956a0ba, snapshot ed524849. Production comparison pin: 538faa7e999b5b40c111d1a7c105bbceb15c7ce5.

## Active decisions

- Backend core owns generic contracts, execution/transport and reference services; stable compatibility imports retain identical class objects. No runtime protocol change.
- One authored operand and receiver-lineage contract separates source identity, applied operation and observed native feature identity. Keep legacy source_step ordering and named selectors. No public new feature type or required feature() context.
- Immediate rectangular repetition of direct cylinder joins and exact face-attached extrusion joins uses one native feature on one receiving body. Existing qualified cut/Hole/revolve modes are preserved. Distinct body patterns remain terminal.
- Native plastic Boss repetition is unsupported in SolidCraft 0.54.1; do not emulate. Other new source/receiver/mode combinations are not qualified. #483 body-pattern composition is separate.
- Current DHF specification/BKS/VER sources and TEST markers describe the changed contract; no Hugo implementation changes. Adopt accepted module and Pages infrastructure from dev.

## Production comparison

The pinned production API and S95 inventory are the compatibility baseline (see [inventory](docs/notes/research/production-parity-inventory-s95.md) and reviewed audit #477). Preserve existing model syntax, backend exports, exact applied cutter/Hole and named selection, parameter expressions and current qualified native behavior. Extend the DEV direct selector to applied additive extrusion/cylinder without exposing native feature identifiers; no existing public argument removed. The optional neutral operation_ref is additive inspection data, not a native ID or protocol change. This is a bounded extension, not blanket production parity: arbitrary feature histories, other new pattern modes, native Boss repetition, patterned-body composition (#483) and mechanical joints remain deferred. No production repository changes.

## Qualification

Focused checkpoint 8c4f1d8d, run 47544311683 passed all four additive fixtures (including rounded shell floor annulus with wall/pitch/height edits), 1341 unit, 68 integration, 265 tooling (9 skipped), 5 architecture and 139 native tests. Full successor #490 / 47547381723 passed; governed squash to dev at 3ae10e9d. Permanent run 47548010284 passed (1341 unit, 68 integration, 265 tooling, 5 architecture and 460 native passes, 193.3 s), published evidence 7ac1be7a, immutable snapshot/step0098 at b0564bcb. Extended 47548411178 passed (3 tests). See [Step0098 report](docs/notes/step-reports/step0098.md). Next #487 and #489 remain separate.
