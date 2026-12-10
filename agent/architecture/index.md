# Repository architecture

CBPF is a backend-independent Python CAD modeling library. Model authors
describe geometry, parameters and assemblies; a CAD backend realizes that
intent. The repository contains one active product package and independently
owned development tools. Neither GitHub Actions nor the website is required
to author a model.

```mermaid
flowchart TD
    Model["User model / application"] --> Product["src/cbpf: author, compile, execute"]
    Product --> CAD["Selected CAD backend"]
    Tests["tests: prove behavior"] --> Product
    API["api + controlled specifications"] --> Docs["Documentation and verification tools"]
    Product --> Docs
    Tests --> Docs
    CI["CI and build tools"] --> Tests
    CI --> Evidence["Qualified build output"]
    Docs --> Evidence
    Evidence --> Pages["Pages: document projection and HTML"]
    Pages --> Reader["Human developer"]
    Evidence --> Agent["Agent: selective file access"]
```

The [software architecture](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6327d9855773593886a6780d7fa180ab93bd1bbd/docs/dhf/architecture/software-architecture.md) describes the product
layers and their dependency rules in detail. [Modeling fundamentals](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6327d9855773593886a6780d7fa180ab93bd1bbd/docs/dhf/architecture/fundamentals.md)
introduces the domain vocabulary.

## Source layout and ownership

The reference is the existing [SCPF repository](https://github.com/brainboxemb/lib.py.solidcraft.forge/tree/main),
which uses the qualified [CAD library template](https://github.com/brainboxemb/template.cad.library/tree/e9fb95cd22cb574d615d0bf9a8115c30bbac7ddf).
Keep its separation of permanent project configuration, temporary selection,
library ownership, independent modules and website presentation. Do not copy
unused keys or invent a second infrastructure design.

CBPF currently keeps its active product, API and tests at the root rather than
inside SCPF's cadlib owner, as required by the existing snapshot and package
policy. API metadata, verification inputs and the design/authoring documents
still have root consumers. These are existing differences, not a recommended
new template. The complete package-owner relocation has not been qualified.
The central runtime mapping already follows SCPF; other differences must be
resolved against the reference and actual consumers before moving files.

| Location | Responsibility |
| --- | --- |
| [src/cbpf](https://github.com/brainboxemb/lib.py.cad.cbpf/tree/6327d9855773593886a6780d7fa180ab93bd1bbd/src/cbpf) | The active Python product: frontend, neutral IR, compilation, execution and backend adapters. |
| [api](https://github.com/brainboxemb/lib.py.cad.cbpf/tree/6327d9855773593886a6780d7fa180ab93bd1bbd/api) and [api-bindings.yml](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6327d9855773593886a6780d7fa180ab93bd1bbd/api-bindings.yml) | Public modeling interface, usage and links to implementation. |
| [tests](https://github.com/brainboxemb/lib.py.cad.cbpf/tree/6327d9855773593886a6780d7fa180ab93bd1bbd/tests) | Product verification at the frontend, IR, backend and system boundaries. |
| [examples](https://github.com/brainboxemb/lib.py.cad.cbpf/tree/6327d9855773593886a6780d7fa180ab93bd1bbd/examples) | Executable models and independent expected results; not a second API definition. |
| [docs/dhf](https://github.com/brainboxemb/lib.py.cad.cbpf/tree/6327d9855773593886a6780d7fa180ab93bd1bbd/docs/dhf) | Controlled engineering documents, requirements, specifications, verification criteria and retained change records. |
| [docs/notes](https://github.com/brainboxemb/lib.py.cad.cbpf/tree/6327d9855773593886a6780d7fa180ab93bd1bbd/docs/notes) | Current planning, proposals, handoff and research; not accepted product behavior. |
| [modules](https://github.com/brainboxemb/lib.py.cad.cbpf/tree/6327d9855773593886a6780d7fa180ab93bd1bbd/modules) | Independently owned development and publication tools, each with its own code, tests and dependency declarations. |
| [.github](https://github.com/brainboxemb/lib.py.cad.cbpf/tree/6327d9855773593886a6780d7fa180ab93bd1bbd/.github) | Workflow triggers, job permissions and orchestration. Python modules perform the work. |
| [site](https://github.com/brainboxemb/lib.py.cad.cbpf/tree/6327d9855773593886a6780d7fa180ab93bd1bbd/site) | Hugo presentation and site tests; consumes existing documents and evidence. |
| [AGENTS.md](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6327d9855773593886a6780d7fa180ab93bd1bbd/AGENTS.md), [README.md](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6327d9855773593886a6780d7fa180ab93bd1bbd/README.md) | Repository entry points. |
| [Model authoring](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6327d9855773593886a6780d7fa180ab93bd1bbd/docs/dhf/model-authoring.md) | Controlled modeling guidance for users and agents. |
| [design-log.md](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6327d9855773593886a6780d7fa180ab93bd1bbd/design-log.md) | Active design decisions and deferred questions. |

Root configuration controls existing owners rather than creating a second
implementation:

| File | Responsibility |
| --- | --- |
| [pyproject.toml](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6327d9855773593886a6780d7fa180ab93bd1bbd/pyproject.toml) | Product packaging and development tool configuration. |
| [ci.yml](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6327d9855773593886a6780d7fa180ab93bd1bbd/ci.yml) | Permanent configuration: active milestone, qualification layers, independent check order and pinned runtime roles. |
| [build.yml](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6327d9855773593886a6780d7fa180ab93bd1bbd/build.yml) | SCPF-style branch-local selection override; not permanent acceptance. |
| [qualification.yml](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6327d9855773593886a6780d7fa180ab93bd1bbd/qualification.yml) | Selection of primary, Extended and retired test modules. |
| [composition.yml](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6327d9855773593886a6780d7fa180ab93bd1bbd/composition.yml) | Required operation-composition observations. |
| [api-concepts.yml](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6327d9855773593886a6780d7fa180ab93bd1bbd/api-concepts.yml) | Public API concept hierarchy. |

This separation keeps the runtime package small, lets tests and documentation
operate at the cheapest reliable boundary, and lets infrastructure owners
change independently. Do not copy source, tests or instructions into another
directory merely to provide a different reading view.

## Development infrastructure

| Module | Responsibility |
| --- | --- |
| common | Shared source, evidence and identity utilities. |
| verification | Test inventory, specification links, selection and developer reading records. |
| documentation | API and specification extraction and validation. |
| build | Qualification planning, test execution and evidence collection. |
| archive | Immutable accepted source snapshots and explicit historical maintenance. |
| pages | Document projection, website rendering, audits and publication. |
| ci | Software-change classification, affected-module selection and workflow dispatch. |
| merge-policy | Trusted owner authorization and exact qualification validation. |

The [module instructions](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6327d9855773593886a6780d7fa180ab93bd1bbd/modules/README.md) own the detailed
dependency graph and independent installation/test commands. Qualification
uses the common, verification, documentation and build tools. Pages consumes
common, verification, documentation and archive tools, not the build runner or
a CAD session. CI classification and the merge policy remain standalone.

The [CI architecture](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6327d9855773593886a6780d7fa180ab93bd1bbd/docs/dhf/architecture/development.md#continuous-integration-ci) explains job
flows, code ownership and why candidate execution, acceptance and publication
are separated.

## Source, evidence and publication

| Ref or route | Role |
| --- | --- |
| main | Reviewed stable source and trusted owner-controlled workflow entry points. |
| dev | Active source and development policy. |
| issue branches | Short-lived candidates; pull requests target the selected source lane. |
| archive/steps and snapshot/stepXXXX | Immutable accepted source; never merge this history back into active source. |
| build/main, build/dev | Qualified evidence and generated reading records, bound to source identity. |
| doc/main, doc/dev | Selected documentation inputs and their source/build identities. |
| build/test, doc/test | Shared candidate preview; not accepted evidence. |
| gh-pages | Published static website with independent stable, development and test routes. |

The permanent source is authoritative. Build records show what actually ran;
the document projection selects reader inputs; the website is a presentation
of those inputs. Do not edit generated branches as source. Ordinary changes
do not create a new accepted snapshot. Independent lane publication allows
development documentation to change without promoting stable source.

A document may be newer than its observed test evidence. Check exact source
and build identities before using evidence to support a decision.

## Find the current engineering information

| Question | Authoritative document |
| --- | --- |
| How is product code organized? | [Software architecture](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6327d9855773593886a6780d7fa180ab93bd1bbd/docs/dhf/architecture/software-architecture.md) |
| How does CI select, execute and accept work? | [CI architecture](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6327d9855773593886a6780d7fa180ab93bd1bbd/docs/dhf/architecture/development.md#continuous-integration-ci) |
| How is the documentation generated and published? | [Documentation architecture](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6327d9855773593886a6780d7fa180ab93bd1bbd/docs/dhf/architecture/documentation.md) and [site instructions](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6327d9855773593886a6780d7fa180ab93bd1bbd/site/README.md) |
| What proves a feature works? | [Test architecture](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6327d9855773593886a6780d7fa180ab93bd1bbd/docs/dhf/architecture/testing.md), [traceability](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6327d9855773593886a6780d7fa180ab93bd1bbd/docs/dhf/architecture/traceability.md) and [verification authoring](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6327d9855773593886a6780d7fa180ab93bd1bbd/docs/dhf/verification/authoring.md) |
| How do I make a change? | [Development workflow](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6327d9855773593886a6780d7fa180ab93bd1bbd/docs/dhf/architecture/development.md) and [development policy](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6327d9855773593886a6780d7fa180ab93bd1bbd/docs/dhf/architecture/development-policy.md) |
| How do I find the code and tests for an API? | [Feature discovery](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/6327d9855773593886a6780d7fa180ab93bd1bbd/docs/dhf/architecture/development.md#discover-a-feature-before-installing-development-tools) |

Humans and agents use the same source documents. Start with the question,
read the responsible document, and follow only the relevant source and test
links. Use the generated feature records for selective lookup, not as a
replacement for the source or a complete dependency analysis.

Current architecture, specifications and policy explain the implemented
system. [Changes](https://github.com/brainboxemb/lib.py.cad.cbpf/tree/6327d9855773593886a6780d7fa180ab93bd1bbd/docs/dhf/changes) and [history](https://github.com/brainboxemb/lib.py.cad.cbpf/tree/6327d9855773593886a6780d7fa180ab93bd1bbd/docs/dhf/history) explain how it
evolved; they are not prerequisites for understanding the current system.
