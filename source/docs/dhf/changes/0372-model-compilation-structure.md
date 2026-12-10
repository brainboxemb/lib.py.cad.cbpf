# Change 0372 — Model compilation structure

Issue #826, part of #809. Ordinary internal refactoring after A01
(#813); keep S136 active. The maintainer directed source organization
and architecture documentation before further modeling extensions.
Product implementation follows accepted A01.

## Problem and owner

Five modules (822 lines at S136) occupy the package root although they
form one compilation responsibility. Move them into one package:

| Existing source | Destination under compilation/ | Responsibility |
| --- | --- | --- |
| model_compiler.py | compiler.py | Compile trusted source, choose roots, construct and validate ModelIR, locate diagnostics |
| model_loader.py | loader.py | Prepare and execute the source in a scoped namespace, collect declared parameters |
| model_parser.py | parser.py | Inspect the AST and identify candidate roots/declarations |
| model_preprocessor.py | preprocessor.py | Insert existing binding calls without executing the source |
| root_parameter_binding.py | root_parameter_binding.py | Bind the selected ordinary Python signature and reject duplicate declaration identities |

An empty package initializer identifies the owner. Forge stays at its
documented public module path and calls compilation.compiler directly.
There is no new wrapper, application orchestration, runtime dependency
or public modeling API. RunLog remains outside this slice.

```mermaid
flowchart TD
    Forge["Forge.load_model"] --> Compiler["compiler.py"]
    Compiler --> Loader["loader.py"]
    Loader --> Parser["parser.py"]
    Loader --> Preprocessor["preprocessor.py"]
    Preprocessor --> Parser
    Loader --> Binding["root_parameter_binding.py"]
    Compiler --> Frontend["Frontend authoring"]
    Loader --> Frontend
    Binding --> Frontend
    Compiler --> IR["Neutral IR"]
    Parser --> IR
    Binding --> IR
```

The parser and preprocessor do not execute Python or open a CAD session.
The loader executes trusted Python; the compiler collects the actual
roots and validates the resulting ModelIR. The standalone parser/file
and loader/file convenience functions remain unchanged. The source-byte
route continues to require neither filesystem I/O nor a CAD backend for
self-contained model compilation.

## Location-sensitive behavior

is_imported_root_function currently compares the first segment of the
callable's module name with __package__. After relocation, __package__
becomes cbpf.compilation. Comparing it unmodified would incorrectly
classify a public CBPF factory such as TaperedBox as an imported
user-authored root. Compare both top-level namespaces instead. Retain
the existing plain-function and wrapped-function checks. This is a
relocation correction, not a new root-binding policy.

## Implementation and evidence

1. Confirm A01 accepted and current DEV. Check actual internal consumers
   and documentation/tooling bindings; update imports, not test identities.
   The public Forge path and independent API inventory remain unchanged.
2. Move implementations in one atomic commit, change only import paths
   and the namespace predicate. Preserve compilation diagnostics, scoped
   imports, declaration tracking, explicit and implicit roots, occurrence
   selection, parameter edit ordering and drawing intent.
3. Add a public source-load regression for ordinary CBPF function roots
   versus imported user functions, including an independently expected
   parameter inventory. Preserve existing source/file and memory fixtures.
4. Update the existing exact static file/import allowlist and boundary
   policy. Compilation may depend on frontend, IR and shared values, not
   the application or backend; those lower layers must not import it.
   Preserve existing unrelated tests and avoid a second registry.
5. Update the existing software architecture owner table, flow diagrams
   and source links. Keep the active plan consistent with actual accepted
   S134–136 archives and A01 evidence; historical records are not rewritten.
6. Compare the moved source bodies against the old ones, run draft checks,
   full exact-head/base Ready qualification and permanent qualification.
   Keep the active milestone and historical snapshots unchanged.

Default-branch searches of catalog, runtime and remote did not return
direct internal compiler imports; this is not proof of absence on all
branches. Existing documentation worker uses the public Forge path.
## Candidate implementation and evidence

A01 permanent run 48366606922 passed. The five compilation modules
have moved; the parser file is byte-identical. Direct comparison of
all five implementation bodies found no differences except the stated
namespace-preserving predicate. Nine existing callers have updated
imports, and two regression cases cover literal public factory roots
and imported ordinary user functions. No old internal root module or
wrapper is retained. The architecture owner map and active plan now
reflect the integrated S136 and A01 evidence.

Draft 48377426990 at 89b91448 passed 1,703 unit cases, six architecture
tests, lint, formatting, types, test contracts and API checks in 18.4 s.
Earlier draft runs stopped at an import formatting finding and a
formatter difference before unit execution. Full Ready and permanent
qualification remain required; source feedback is not CAD equivalence
proof.
