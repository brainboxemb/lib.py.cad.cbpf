# Change 0283 — Independent automatic sheet switches (S119, #620)

Maintainer approved S119 on 2026-12-07. S118 accepted at
`ef237a47d2b0c41e32fa2d1aef39cc1b9d746f02`, permanent primary and archive
run 47843387741, snapshot 98b99a93. SolidCraft 0.57.0 unchanged.
Production parity pin: 538faa7e999b5b40c111d1a7c105bbceb15c7ce5.
SCPF supports explicit multiple configuration columns and named child
features; automatic threshold-driven sheet cuts are a CBPF extension.
Existing single dynamic switch, manual rows/drives and ordinary solid
behavior remain compatible. Hinge #412 and selectors #595 remain separate.

## Design and ordered checkpoints

1. Retain feature_suppress_when(source, parameter, *, below=...). A finite
   fixed numeric sheet driver determines nominal state at authoring time;
   retain the actual cut history, not a separate geometry fork. No hidden
   editable parameter or native rules for a fixed value. Equality is present.
   Reject bool, nonfinite, foreign or derived editable declarations.
2. Collect exact automatic targets across independent component definitions;
   linked occurrences share their source. Combine dynamic input columns
   by exact declaration identity, one nominal row, unique suppression
   targets and complementary rules. Fixed-only intent needs no native
   table. Manual/automatic combinations remain deferred.
3. Route the switch collection through the existing assembly and solid
   executors to the local translator; match the exact target and prove one
   direct operation. Keep native initial-absence insertion and binding
   validation. SolidCraft config.configure supports multiple columns and
   config.rule accepts numeric feature identities. Native multi-definition
   rebuild is an acceptance question, not assumed from source.
4. Cheap frontend, IR and translator tests first: fixed short/equal/long,
   invalid values, independent inputs and shared inputs, linked definitions,
   exact identity, legacy serialization. Native witness: independent
   present/absent definitions and linked copies, threshold changes both
   directions, stable native feature/owner identities, flat pattern,
   save/reopen, unchanged fixed state and no fake parameters.
5. Actual Simple MFT handoff: 1000/1000/519 mm, 40/40/21 complete openings,
   unchanged placements and historical STEP delta oracle. Consumer
   qualification remains independent of upstream permanent acceptance.
6. Source-only draft checks; targeted native evidence, then mandatory
   exact-head/base full parallel qualification, governed merge and archive.
   No test coverage reduction or workflow policy change (#622/#623 separate).

Do not change accepted snapshots, pattern count positivity, public naming
or unrelated modeling contracts. No claim of native equivalence until tested.
