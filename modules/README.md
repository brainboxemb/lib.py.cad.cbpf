# Forge infrastructure modules

Each independently owned Python distribution has its own ci.yml,
pyproject.toml, src and tests. The product Forge package is not part of
these development modules. The six former forge-dev-tools distributions
share a PEP 420 namespace to preserve existing fixture/CLI import names
without forwarding modules or duplicate files.

| Module | Responsibility |
| --- | --- |
| common | Pure snapshot layout, evidence and identity contracts |
| verification | Test inventory, scope, traceability and collection |
| documentation | API and specification extraction, examples and rendering |
| build | Qualification runner, model selection, runtime, native execution and evidence publication |
| archive | Immutable snapshot policy, verification and maintenance |
| pages | Qualified website and PR output; no CAD execution |
| ci | Software change classification |
| merge-policy | Owner-authorized integration policy (separate trusted workflow) |

Install local modules together for qualification: `python -m pip install ./modules/*/`.
For website rendering install common, verification, documentation, archive and
pages only. Individual module tests live with their owners; cross-module
reader/evidence tests belong to pages. The existing public product package
and test contracts remain unchanged. Old archived source checkouts retain
their own original tools layout.

The relocation map is in `test-relocation.json`; this records ownership
and maps original tooling test paths to their new paths without changing
the test assertions. Current and history Hugo projects live under site/.
