# Change 0339 — Combined acceptance of I011, I012 and I013

Issues #723, #726, #728; parent #374 (T09). Combine three independently source-qualified, disjoint test ownership payloads into a single full qualification and acceptance. This does not create a modeling step or replace the original change records.

## Independently witnessed inputs

| Change | PR | Source head | Draft run | Evidence | Moved functions / cases |
| --- | --- | --- | --- | --- | --- |
| 0336 I011 parameter authoring | #724 | 10aaaa8977079cf76461b0d4e19423abf3e6a337 | 48251035276 | 16258940707 | 11 / 11 |
| 0337 I012 pattern validation | #727 | 07c3ace45d6c7231a0bb1defdb084a18432f4668 | 48253944118 | 16259682424 | 15 / 38 |
| 0338 I013 hole and presentation | #729 | 78fb1b1e4ea09238e359054b62d5e52ccddab90e | 48255074348 | 16260742356 | 9 / 27 |

Each independent draft passed all selected source checks; I012 and I013 also passed build, verification and Pages module tests. Complete JUnit case identities and outcomes match accepted I010 after the stated path mappings. All original function blocks match after the added descriptions and formatting; the retained mixed tests remain at their original paths. All TEST/VER relationships, verification criteria and functional specifications remain unchanged. I012 changes 13 exclusive VER owner labels; I013 changes nine newly moved and six previously stale I010 owner labels. The total is 28 owner-only corrections from unit.legacy to unit.frontend.

## Exact integration plan

1. Preserve all original witness branches and PRs. Verify the three exact payloads against their respective original bases (I011: 42867ccc; I012/I013: 77473031), with 10, 8 and 7 physical paths respectively. The I010 retrospective between these bases is retained. The union contains 25 disjoint paths plus this change record, no build.yml, ci.yml, runtime, production, selection or snapshot changes.
2. Combine on #724 without rewriting original commits. Compare the entire tree by path, object type, mode and blob SHA. Run combined draft source qualification while the modeling acceptance remains independent. No full CAD run at this interim base.
3. S131 #719 owns the next integration boundary. After its permanent qualification/archive, refresh the exact combined payload against accepted DEV once, retain all S131 changes, and compare the actual accepted full evidence. S131 Ready artifact 16260530436 already contains all 76 origin nodes; confirm no destination collisions on accepted revision. Do not use a draft as accepted evidence.
4. Full Ready on exact accepted DEV. Map only the 76 declared unit case paths; compare all JUnit identities/outcomes, inventory, TEST/VER relationships, evidence paths, full selection, composition and API/modeling output. Generated specifications may differ only by the 28 declared owner labels; all other fields must be equal. On accepted S130/I010 baseline expect 1050 functions, 522 to 557 documented, 528 to 493 legacy-pending. If accepted S131 matches the Ready inventory of 1051 functions and 523 documented, expect 558 documented and 493 legacy-pending; use the actual accepted counts.
5. Existing governed merge via #724 only. Verify permanent current qualification, Extended, agent and website publication, and untouched historical trees. Record one shared integration review and close the independent issues/PRs as accepted/superseded only after their exact content is verified in DEV. No mandatory enforcement or new verification gate.
