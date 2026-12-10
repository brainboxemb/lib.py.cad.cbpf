# Documentation architecture

CBPF maintains one authoritative source for each engineering subject.
The website and machine-readable records are generated views of those
sources and their qualification results. Neither is an additional
source of required product behavior.

## Documentation source ownership

| Subject | Authoritative source |
| --- | --- |
| Public modeling operations and value types | [api/modeling](https://github.com/brainboxemb/lib.py.cad.cbpf/tree/bc4ea8fc654f977f5393f0fdd23efb9238926bbb/api/modeling) |
| API-to-implementation relationships | [API bindings](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/bc4ea8fc654f977f5393f0fdd23efb9238926bbb/api/api-bindings.yml) |
| Public concept classification | [API concepts](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/bc4ea8fc654f977f5393f0fdd23efb9238926bbb/api/api-concepts.yml) |
| Required functional and backend behavior | [Specifications](https://github.com/brainboxemb/lib.py.cad.cbpf/tree/bc4ea8fc654f977f5393f0fdd23efb9238926bbb/docs/dhf/specifications) |
| Verification methods and expected results | [Verification definitions](https://github.com/brainboxemb/lib.py.cad.cbpf/tree/bc4ea8fc654f977f5393f0fdd23efb9238926bbb/docs/dhf/verification) and [authoring guidance](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/bc4ea8fc654f977f5393f0fdd23efb9238926bbb/docs/dhf/verification/authoring.md) |
| Actual executable cases and examples | [tests](https://github.com/brainboxemb/lib.py.cad.cbpf/tree/bc4ea8fc654f977f5393f0fdd23efb9238926bbb/tests) and [examples](https://github.com/brainboxemb/lib.py.cad.cbpf/tree/bc4ea8fc654f977f5393f0fdd23efb9238926bbb/examples) |
| Current architecture and design limits | [Architecture](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/bc4ea8fc654f977f5393f0fdd23efb9238926bbb/docs/dhf/architecture/README.md) and [design impact](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/bc4ea8fc654f977f5393f0fdd23efb9238926bbb/docs/dhf/risks/design-impact.md) |
| Observed qualification results | Exact-revision build evidence, including manifests, JUnit and CAD results |
| Presentation | [site](https://github.com/brainboxemb/lib.py.cad.cbpf/tree/bc4ea8fc654f977f5393f0fdd23efb9238926bbb/site) |

One operation YAML describes syntax, parameters, defaults, units,
usage, constraints and examples. Separate value-type definitions describe
the public geometry types. Stable operation IDs and explicit bindings link
them to the Python implementation. Do not copy signatures or test results
into manually maintained reference tables.

Controlled sources live in [docs/dhf](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/bc4ea8fc654f977f5393f0fdd23efb9238926bbb/docs/dhf/README.md). Planning and proposals
in [docs/notes](https://github.com/brainboxemb/lib.py.cad.cbpf/tree/bc4ea8fc654f977f5393f0fdd23efb9238926bbb/docs/notes) are not authoritative product documentation.
Changes and historical records explain the evolution of the product;
they are not prerequisites for reading its current architecture.

## Extraction and verification

```mermaid
flowchart TD
    A["API YAML + bindings + concepts"] --> D["Documentation module: source extraction"]
    P["Python implementation"] --> D
    S["Specifications and verification criteria"] --> D
    T["Tests and examples"] --> V["Verification module: traceability"]
    A --> V
    S --> V
    D --> B["Build: qualification and evidence"]
    V --> B
    B --> E["Qualified build branch"]
    V --> G["DEV source-only agent records"]
    G --> E
    E --> J["Pages: select source and evidence"]
    C["Current controlled Markdown and API source"] --> J
    J --> O["Document projection"]
    O --> H["Hugo/Hextra static site"]
```

[Documentation extraction](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/bc4ea8fc654f977f5393f0fdd23efb9238926bbb/modules/documentation/src/forge_dev_tools/documentation.py)
uses [Griffe](https://mkdocstrings.github.io/griffe/) to inspect Python
source, validate public symbols and produce JSON and Markdown without
importing a running CAD backend.
[Modeling API validation](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/bc4ea8fc654f977f5393f0fdd23efb9238926bbb/modules/documentation/src/forge_dev_tools/modeling_api.py)
checks actual signatures and declared bindings and emits the public
reference and cheatsheet from the same API definitions.
[Sphinx autodoc](https://www.sphinx-doc.org/en/master/usage/extensions/autodoc.html)
would normally import modules; this is why source extraction was chosen.
A second documentation system is not needed to generate website HTML.

The [verification module](https://github.com/brainboxemb/lib.py.cad.cbpf/tree/bc4ea8fc654f977f5393f0fdd23efb9238926bbb/modules/verification) joins declared
API, specifications, verification methods and executable test identities.
The [build module](https://github.com/brainboxemb/lib.py.cad.cbpf/tree/bc4ea8fc654f977f5393f0fdd23efb9238926bbb/modules/build) executes qualification and
retains actual observations. Source declarations are not evidence that
a test ran, that geometry was measured, or that a backend supports every
declared operation. Use the [traceability guide](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/bc4ea8fc654f977f5393f0fdd23efb9238926bbb/docs/dhf/architecture/traceability.md) for
the exact relationship and evidence rules.

## Publication and identity

| Output | Role |
| --- | --- |
| `build/main`, `build/dev` | Qualification artifacts and generated reference data, tied to exact source and execution identities. DEV additionally contains source-only agent records. |
| `doc/main`, `doc/dev` | Selected controlled text, rendered-page inputs and a manifest of the source, renderer and build commits. DEV copies the existing agent text records without re-executing CAD. |
| `build/test`, `doc/test` | Shared claim-bound candidate evidence and documents, not permanent qualification. |
| `gh-pages` | Static HTML, navigation, search and assets for independent stable, development and test lanes. |

[Document projection](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/bc4ea8fc654f977f5393f0fdd23efb9238926bbb/modules/pages/src/forge_dev_tools/pages/doc_projection.py)
pins the selected source and build commits, copies controlled text,
stages site data and checks that its inputs have not moved.
[Pages generation](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/bc4ea8fc654f977f5393f0fdd23efb9238926bbb/modules/pages/src/forge_dev_tools/pages/generator.py)
selects the current authored guides separately from retained evidence.
A Markdown-only update can therefore appear without rerunning CAD.
When generated evidence or agent records are older than the source,
their original revision remains visible; do not relabel old results
as current observations.

The separate document projection is a publication boundary, not a second
authoring system. It contains selected text and existing generated records
rather than the entire CAD build. The same agent JSON file has the same
content and payload size whether read from build/dev or doc/dev. Independent
per-agent token and cost savings have not been established.

The [CI architecture](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/bc4ea8fc654f977f5393f0fdd23efb9238926bbb/docs/dhf/architecture/development.md#continuous-integration-ci) explains
the trusted publication boundaries, failure handling and qualification
flows. The [site instructions](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/bc4ea8fc654f977f5393f0fdd23efb9238926bbb/site/README.md) own executable
rendering and recovery commands. Pages must not install the build runner
or start a CAD session.

## Website presentation ownership

Use the [shared Hugo/Hextra convention](https://github.com/brainboxemb/meta.cad.solidcraft/blob/main/docs/hugo-pages-styling.md).
The current and history Hugo roots remain separate.
The current content adapter and reusable layouts render structured
data and authored Markdown. Hextra and CSS own navigation and styling;
Python selects inputs, validates provenance, stages data and audits
output. Standalone generated Markdown is useful for qualification and
export but should not become a second website layout engine.

Reader navigation separates model authoring and examples, public API
lookup, formal behavior and verification, and developer documentation.
Modeling Guide cards link to existing family examples instead of copying
model scripts. The example catalog groups file-backed declarations by
canonical source path. The Workspace is an optional reading view, not
a model execution environment.

Keep direct compatibility routes and historical anchors until an equivalent
presentation is qualified. Existing historical pages use their own source
and evidence, not the current source. Source-only template rendering and
browser checks are independent of CAD qualification. Inspect the actual
rendered output and links; passing extraction is not proof of readable
presentation.

## Developer and agent access

Start with the same [repository architecture](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/bc4ea8fc654f977f5393f0fdd23efb9238926bbb/docs/dhf/architecture/orientation.md) and
[development guide](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/bc4ea8fc654f977f5393f0fdd23efb9238926bbb/docs/dhf/architecture/development.md) for both humans and agents.
The public website renders these current guides. With ordinary GitHub
file access an agent can read the relevant authored document and follow
its pinned source links without installing development tools.

[Developer context extraction](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/bc4ea8fc654f977f5393f0fdd23efb9238926bbb/modules/verification/src/forge_dev_tools/developer_context.py)
derives API, implementation, specification and test relationships.
[Agent records](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/bc4ea8fc654f977f5393f0fdd23efb9238926bbb/modules/verification/src/forge_dev_tools/agent_bundle.py)
organize those relationships into selective file lookups;
[publication](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/bc4ea8fc654f977f5393f0fdd23efb9238926bbb/modules/verification/src/forge_dev_tools/publish_agent.py)
refreshes the existing agent subtree on build/dev.
The document projection copies it to doc/dev. Start at its manifest
and index, check the exact source identity, and read the relevant feature
or test record. Fetch qualification evidence separately when a decision
depends on actual observations. Do not load the complete generated
developer-data file for a narrow lookup.

Keep one shared authored guidance surface and one generated relationship
model. No vendor-specific agent registry or new MCP/skill framework is
required for this access route. The existing public discovery and execution
interfaces remain the basis for any future adapter.
