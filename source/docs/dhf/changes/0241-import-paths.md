# Change 0241 — Configurable flat module import paths (#556)

Approved 2026-12-06 15:48 UTC; S109 already permanently qualified and archived.
User explicitly requests ordinary module imports, e.g. import HubPanel,
not individual symbols, no package tree and no __init__.py. Wildcards
models/components/*/cbpf and models/**/cbpf must work. Actual catalog
brainboxemb/2026-011-04.cad.cbpf.catalog uses this nested per-model source
layout, including hub75_panel/cbpf/component.py, corner_bracket/cbpf/
corner_bracket.py and hub75_wood_frame/cbpf/{assemblies,parts,materials}.py.
Flat reusable filenames must be meaningful/unique in the configured
namespace; catalog owners can rename files independently.

Production baseline 538faa7e999b5b40c111d1a7c105bbceb15c7ce5
cadlib/src/scpf/source_loader.py already scopes normal sys.path and local
module-cache names, and restores them in finally. CBPF's host Forge calls
compile_model_source; embedded uses the existing source-only boundary.
Reuse ordinary Python resolution rather than extending IR or preprocessor.

## Ordered implementation

1. Configure ordered explicit or glob-expanded directories using
   Forge.set_import_paths. Resolve relative patterns at configuration time
   against cwd, sort matches within each pattern, resolve/deduplicate,
   reject missing/no-directory matches atomically, empty list clears.
   get_import_paths returns resolved directories. Standard glob * and **
   semantics; select directories only, not source files.
2. Scope search path and configured flat module names to one load, restore
   caller's paths and previously cached same-name modules on success/error.
   Repeat load reads normal Python imports afresh; first matching directory
   wins for duplicate names. Refuse names that shadow CBPF or Python core
   modules; not a sandbox and not a concurrent interpreter context.
   No implicit model directory/root discovery, no change to default imports,
   no custom finder/loader. Only apply filesystem imports when configured
   on host; embedded compile_model_source remains filesystem-neutral.
3. Reuse public source/file load methods and existing CLI with repeated
   --import-path. Source-only test through actual Forge: nested catalog
   directories, imported component plus helper, absolute/relative/glob,
   path precedence/cache isolation, failure restoration and clear.
   Source tests first via existing static/unit/integration plan. No
   native test duplication; full exact-head/base primary acceptance
   and permanent qualification/archive as usual.
4. Update authoring guide and developer route with actual use. Actual
   consumer catalog migration and Remote/RustPython/WASM host integration
   are independent; do not claim they work before qualification. Final
   numbered DHF retrospective after acceptance, including agent adherence.

Non-scope: automatic package generation, recursive module resolution
beyond configured glob paths, custom import syntax, project TOML,
new package installation, native geometry or runtime protocol changes.

## Acceptance

Accepted #557 at `a77105bf`, permanent primary 47671542558 and extended
47672018921 passed. Immutable `snapshot/step0110` at `d17d63ae` matches
accepted tree. [Completion review](../history/reviews/step0110-import-paths.md).
The configured host paths are qualified on CPython; catalog adoption,
Remote and RustPython/WASM import configuration remain independent.
