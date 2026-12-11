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
| ci | Software change classification, workflow operations and exact-source release delivery |
| merge-policy | Owner-authorized integration policy (separate trusted workflow) |

## Module dependencies

The arrows point from a module to the internal packages it imports or
installs. The declarations in each pyproject.toml are authoritative.

```mermaid
flowchart TD
    Build["build: execute qualification"] --> Common["common: shared identity and evidence"]
    Build --> Verification["verification: test and result relationships"]
    Build --> Documentation["documentation: API and specification extraction"]
    Verification --> Common
    Verification --> Documentation
    Documentation --> Common
    Archive["archive: snapshot and maintenance"] --> Common
    Pages["pages: render qualified evidence"] --> Archive
    Pages --> Verification
    Pages --> Documentation
    Pages --> Common
    CI["ci: classify changes, dispatch workflows and publish releases"]
    Merge["merge-policy: trusted integration"]
```

CI and merge-policy are standalone distributions. Pages does not import
the build runner or the product; archive does not execute CAD. The build
module consumes documentation and verification tools, not publication
tools. Each owner has one source root, one test root and declared dependencies.
The archived S83/S84 migration proofs remain data, not active tests.

Current CI runs the qualification tools directly from their four source
roots. It installs their declared external dependencies, not local wheels.
The product is still installed in the development and clean environments.
Independent module installation tests retain their existing purpose.

For an explicit installed-tooling route (including older snapshots),
install the qualification packages together from the repository root in a
fresh virtual environment (the paths also work in PowerShell):

~~~sh
python -m pip install ./modules/common ./modules/verification ./modules/documentation ./modules/build
python -m forge_dev_tools --branch dev --active-step
~~~

Archive and Pages are not installed or tested by product qualification. Full
source lint/type checks still cover their files. Their tests run independently
with their own dependency closures.

For website rendering install only its dependency closure:

~~~sh
python -m pip install ./modules/common ./modules/verification ./modules/documentation ./modules/archive ./modules/pages
~~~

The CI classifier and trusted merge policy are separately installed/tested. Individual module tests live with their owners; cross-module
reader/evidence tests belong to pages. The existing public product package
and test contracts remain unchanged. Old archived source checkouts retain
their own original tools layout.

The relocation map is in `test-relocation.json`; this records ownership
and maps original tooling test paths to their new paths without changing
the test assertions. Current and history Hugo projects live under site/.

## Independent tests (no CAD runtime)

The Step qualification workflow runs independent module tests in clean
virtual environments with their own dependency closures. PR jobs select
owners and reverse dependencies from the exact merge diff and run in
parallel. Known product-only paths do not select unrelated modules;
unknown executable changes select all; Markdown-only changes select none.
Manual dispatch of ci.yml with module set to an owner or all runs only
these module tests (on MAIN after promotion). The workflow retains
separate test evidence for each owner. This is supplementary feedback, not a
substitute for the full primary qualification or accepted snapshot evidence.

For example, from the repository root in a fresh virtual environment:

~~~sh
python -m pip install ./modules/common ./modules/documentation[test]
python -m pytest modules/documentation/tests
~~~

Pages additionally installs verification and archive, but never build or Forge.
Tests that exercise a build integration (including the existing qualification
scope/model-collection plugin tests) belong to build, not verification.
The owner-only merge policy is invoked from the trusted default-branch source;
its standard-library tests also remain in the primary qualification gate.
