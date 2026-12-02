# Change 0062 — S38 memory-based model compiler

Status: maintainer-approved direction and ordering on 2026-12-02, #174 and
canonical plan #178. S38 follows accepted S37; no historical snapshot edits.

## Contract

Maintainer approved the public application API on 2026-12-02:

```python
forge = Forge()
ir = forge.load_model(source, filename="model.py")  # str or bytes
ir = forge.load_file_model(path)                   # Path or str
```

Source text/bytes are always source, never guessed to be a path. Missing
filename uses "<model>"; it is a logical diagnostic label. The file adapter
reads bytes and delegates to the public source API. No compatibility alias
for the old path-taking load_model in this DEV snapshot. Migrate CLI,
tests, examples, application documentation and plugin integration.
Importing/constructing Forge and loading source must work without the
standalone logging/pathlib modules; lazy-load the file/session adapters
only when requested. Preserve normal standalone logging and diagnostics.

Provide one internal `forge.model_compiler.compile_model_source(data, filename, *, logger=None)`
entry point that consumes trusted Python source bytes and a logical name,
not a physical path. The file loader delegates to the same compiler.
Preserve existing preprocessing, explicit/implicit roots, function and
component parameter scope, feature names, symbolic expressions and IR.
No new consumer modeling exports or compiler backend dependency. The compiler does
not open, save or rebuild a native document.

Separate application I/O: type-only path and logging imports must not
require those OS modules in the compiler import chain. The CLI/file API
keeps its established errors and lifecycle. Logical-source diagnostics
must include stable codes and source location where known, including
syntax, model execution, missing/invalid root and parameter diagnostics.
Keep warning delivery injectable; support a lightweight logger-compatible
sink without requiring a logging subsystem in the embedded interpreter.

## Evidence and implementation

Plugin run 46840963806: 24/26 host cases passed including sandbox, six
guest IR results matched independent CPython references, component
14,234,660 bytes. Two failures concern OS-oriented Forge imports.
Reuse the isolated candidate 2224be88786b719ff99ee50aea7320c31b58915f
from the S36-based experiment only after comparing files and semantics
against accepted S37; the obsolete change number 0061 is superseded.
RustPython patches are separate from Forge. Document storage/save/load,
UI and source persistence are plugin-owned. S39 separately qualifies the
injected native command session, observed identity and lifecycle boundary.

## Acceptance

- Independent checked-in expected IR and file/memory equality, including
  flat sources, explicit/implicit roots, functions, OO/components,
  sketch and shape patterns, named features, fillet and chamfer.
- Source encoding, logical filenames, line/column where available,
  structured exceptions and injectable warnings; no physical file
  access required for compilation of a self-contained model.
- Prove import/compile in a restricted environment; no hidden fallback
  to filesystem-backed model source or process launch. Trusted model
  code itself is not a security sandbox.
- Preserve all file CLI behavior, tests, modeling metadata and native
  geometry qualification. Re-pin plugin after S38 acceptance and
  remove the corresponding local compiler patches; S39 native transport
  remains a separate qualification.
