# Change 0382 — Loader and compiler test ownership (I045)

Issue: #858. Infrastructure track #374, P1.

## Reason and design impact

The file loader and memory compiler tests exercise multiple collaborating source owners: model compilation, public loading, frontend authoring, IR, diagnostics and Python import isolation. Their checks require no CAD runtime. Keep the two existing responsibilities separate and use the established source integration owner. No product or test infrastructure changes are needed.

## Ordered work and acceptance

1. Review the current source, exact I043 collection and concurrent PRs. The two modules have 21 loader cases and 27 memory compiler cases.
2. Move each module to `tests/integration/source/`. Preserve the test functions, fixtures, parameter matrices and assertions; adjust only the examples directory path for the extra nesting level. Add meaningful Given/When/Then descriptions without changing diagnostic strings.
3. Compare the old and new executable test statements, run the existing cheap checks, then qualify all five layers on the current DEV base.
4. Compare the complete case and outcome inventories, allowing only the 48 documented path and layer changes. Integrate through the owner merge policy and verify permanent evidence.

Component-root migrations are separate because the modeling track is reviewing component ownership. No change to CAD selection, test gates, S136 or accepted snapshots. No speed improvement is claimed.
