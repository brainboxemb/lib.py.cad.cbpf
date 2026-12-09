# Change 0333 — I009: reviewed test ownership and advisory delta

- Infrastructure issue: #717; parent program #374 (T07/T09).
- Integration PR: #621. Baseline DEV: `dded55b95c006d2ec6273924a5209269c0935e43`.
- Independent witnesses: #621 `c4b95598f77e7c36b22e9ac1c49a51eb6228d3e3` (full Ready run 48157279332); #715 `81e175a4648dc9f942850ddf2aa9e071ef217c1d` (draft 48158493471 and Pages 48158493556); #716 `f6441541723b550246e81705614406b3024b35f2` (focused 48159983651 and restored draft 48160681228).
- No production behavior, mandatory ratchet, exception policy, new schema, native runtime, workflow or historical snapshot change.

## Scope and evidence

Consolidate Changes 0282, 0281 and 0332 in one qualification cycle. Keep the 15 frontend test functions (31 collected cases) and four composite-reference primary cases, migrating only ownership, fixtures and node identities as documented in the individual changes. Preserve all assertions and selection scope. Restore the residual advisory case delta with eight additional verification-tool cases, reusing the existing adopted-qualification reader. The accepted source identity and original execution identity remain distinct. The advisory report never grants acceptance or imposes a mandatory gate.

Exact source blob inventory (old baseline -> reviewed candidate; `absent` means no file):

| PR | Path | Old SHA | New SHA |
|---|---|---|---|
| #621 | `tests/unit/test_body_names.py` | `0c0351543c256c44cc8e2171b832e0fe247b1ac3` | `aa0b6cb84b1654c470d9a73b6ed1bb7827c1c19a` |
| #621 | `tests/unit/test_edge_modifiers.py` | `ecb120a61fa23ff342744967f4d7d387b8a2c1c5` | `d5d173a7e0f89fd4945994e1c8d3255a46d80bf2` |
| #621 | `tests/unit/test_edges_between.py` | `afcf21f53a07d5a9f8b187d6d5ce206714d9adce` | `525ad50165369be861067db72323e8949bff7514` |
| #621 | `docs/dhf/changes/0282-name-edge-test-ownership.md` | `absent` | `e365c7ac2ad1104698b3c0bf86a992180b3ac9b0` |
| #621 | `tests/unit/frontend/test_body_name_intent.py` | `absent` | `b81c0c7620156f3c6f8de0670a99cb5394aca3c8` |
| #621 | `tests/unit/frontend/test_edge_modifier_intent.py` | `absent` | `4138d1c2211024d56ad38734f79170a4dcc5d7fe` |
| #621 | `tests/unit/frontend/test_edge_selector_intent.py` | `absent` | `c151e3ecfd0ded8b87069bc988938448ff73ea26` |
| #715 | `modules/verification/src/forge_dev_tools/verification_delta.py` | `1c247c1845d7b21ccdb0ed4d4bb5d873a9e3ce84` | `3abf287ffa9def38de9b1812daa3ee9262b886e6` |
| #715 | `modules/verification/tests/test_verification_delta.py` | `624a5837abb2ef9f68ababb9f240eed9334d0ae2` | `8c28b032400e77f807822c49d11fc6cc4b5a8cdf` |
| #715 | `docs/dhf/changes/0281-advisory-case-inventory-delta.md` | `absent` | `a76fdf5cd90a5a67d7ef666d6056dec154f06e41` |
| #716 | `composition.yml` | `bb3f0e6191fd81702b1645738df8e16d579dbbad` | `d2161b9348bb5535af987daaa6dfcc316376a2e7` |
| #716 | `qualification.yml` | `ad7a31b8a92f97f68547ccd1ddf2e00f38d47f0d` | `ee8c3455688183aa422b82cfbae2c258834f22e7` |
| #716 | `tests/native_legacy/test_composite_reference_native.py` | `6bcb4bcbff8ecc4e8f47b1d6facd67109bad183a` | `absent` |
| #716 | `docs/dhf/changes/0332-composite-reference-test-ownership.md` | `absent` | `ebc934db7c50395875be472ea1447ef84fc20535` |
| #716 | `tests/integration/forge/test_composite_reference_native.py` | `absent` | `4ea5ac35a78fb952be76cd3721b78b039e2c8800` |

The three physical path sets are disjoint, including the composite rename. The separately owned S130 correction #712 has no overlapping changed path on the pinned base. Preserve its integration boundary; do not merge this infrastructure candidate before its permanent qualification. The existing `build.yml` blob is inherited, not replaced by a temporary focused selection.

## Acceptance and integration

1. Atomically combine the exact reviewed blobs and this record, preserving the original isolated commits and evidence.
2. Run cheap combined draft checks; refresh once against accepted current DEV after S130. Compare exact changed path inventory, preserving all independent modeling changes.
3. Full Ready qualification on exact current head/base: compare against accepted same-base evidence, applying only the declared 31 unit and four native node path mappings; verify all other test identities/outcomes, composition mappings, selection, and TEST/VER evidence. Eight additional verification-module cases are expected; no silent lost proof.
4. Use normal governed integration and verify permanent current qualification, Extended, agent and Pages publication, and untouched historical trees. Record final measured results and blockers in the iteration report. Close superseded drafts only after their exact payload is accepted.

Earlier isolated results are witnesses, not combined permanent acceptance. No claim of timing improvement from moving tests. Batching saves repeated qualification cycles only if the combined candidate passes.
