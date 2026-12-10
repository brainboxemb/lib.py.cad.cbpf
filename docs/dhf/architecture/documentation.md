# API documentation and discovery design

Status: change 0015 supersedes the original source-only modeling reference direction.

The normative modeling API lives in each snapshot's api/modeling/ category tree. One operation per YAML file, with typed parameters, defaults, units, descriptions, constraints and executable examples. api-bindings.yml links those stable operation IDs to the Python implementation. Griffe validates signatures and generates the separate developer reference. Modeling reference, cheatsheet and modeling.json are projections of the same public contract.

## API writing and review standard

Maintainer decision, 2026-12-09 (#845): correct the complete current
public API reference before resuming the product source restructuring.
The API is written for a mechanical designer using Forge, not for the
developer of its CAD adapter.

- Use ordinary, precise engineering English. Explain the modeling task
  first, then the required input, expected result and practical usage.
  Define unfamiliar terms when first needed. Do not write implementation
  shorthand or invent jargon.
- Use short paragraphs, descriptive topic labels and concrete examples
  with dimensions and units. Do not concatenate unrelated obligations
  into one paragraph. Prefer purpose, syntax, parameters, usage,
  behavior and limitations in a consistent reading order.
- Describe parameter meaning, units, defaults, valid ranges, direction,
  reference frame and failure conditions where applicable. Explain what
  the resulting body or operation does, including parameter changes
  when part of the existing contract.
- The word "native" is forbidden as a descriptive term, including
  summaries, parameter descriptions, examples' reader-facing titles,
  captions and support labels. Use SolidCraft or MitCAD where the
  actual system matters, or describe the actual CAD feature, model,
  drawing, command or measured result. Do not rename code identifiers,
  stable IDs, paths, protocol fields or frozen historical sources.
- Keep the public behavior and limits explicit. Internal class names,
  implementation mechanisms, qualification history and step numbers
  belong to the relevant specification, architecture, verification or
  change record, not to basic usage instructions. Name a CAD system
  in an API limitation only if the distinction affects the user.
- Review each operation against its existing API contract, source,
  relevant specifications and executable examples. Do not silently
  broaden support or remove a restriction. Preserve signatures,
  defaults, units, IDs, example code and evidence.
- Review the actual published-looking Hugo page, not just YAML or
  generated Markdown. Check paragraph structure, example usefulness,
  terminology and navigation. A green build does not prove that the
  explanation is understandable.
- Use the existing homepage palette and reader typography. Keep task
  navigation compact, provide a direct link to the complete API index
  and retain the operation table of contents on detail pages. Put usage,
  signatures, parameters and behavior before secondary support evidence.
  Support and verification may be expanded in place; qualification and
  exact source revision remain visible. Review actual desktop and
  narrow-screen pages in both themes without changing historical views.

Use the existing API YAML as the single source and existing rendering
pipeline. Work through every active operation and value type, recording
reviewed, corrected and pending entries. A word scan or paragraph
length scan is an aid, not acceptance. Do not resume product source
restructuring merely because the first example is corrected.

## Tool selection

[Griffe](https://mkdocstrings.github.io/griffe/) is used for source-based implementation validation and developer reference extraction. Test source-only mode with runtime dependencies absent. [Sphinx autodoc](https://www.sphinx-doc.org/en/master/usage/extensions/autodoc.html), [Napoleon](https://www.sphinx-doc.org/en/master/usage/extensions/napoleon.html) and autosummary are an alternative; conventional autodoc imports modules, which is a consideration for backend-free generation.

Do not pick a second website system solely to extract API data. Canonical JSON and optional standalone Markdown are generated from source, following shared site conventions. Generated qualification output belongs in build evidence, not manually edited source. Hugo owns website presentation; new website-specific Python markup generation is not the target architecture.

## Documentation source ownership

The controlled product documents live in docs/dhf/ and the public API at
root api/. See [DHF document control](../README.md). Working notes and
proposals under docs/notes/ are not publication inputs. Generated
build/<step>/docs output is evidence, not an authored contract.

Change 0197 assigns canonical API/specification generation to
`modules/documentation` and website rendering to `modules/pages`. Build owns
qualification and evidence collection; Pages reads those results without
installing the build module or running CAD. See the
[standalone module instructions](../../../modules/README.md) for independent
installation and testing.

The reader-facing presentation uses the existing Hugo/Hextra site, keeping
API, cheatsheet, specifications and verification routes distinct. A Modeling
Guide indexes authored tasks at the same revision and links to the existing
family examples; it is not a second registry or duplicate source. Landing
navigation starts with reader intent, not the qualification step table. A readable
family page combines expected behavior, canonical API usage, backend
realization and observed verification; the detailed IDs and evidence remain
available without making them the main reading experience. Source paths and
historical evidence must remain revision-bound. Change 0188 owns the visual
redesign. Change 0242 requires each publication lane to generate its own
site from its exact source revision; the trusted publisher accepts static
output without interpreting the candidate's documentation.

## Website presentation ownership (Change 0201)

Follow the [shared Hugo/Hextra convention](https://github.com/brainboxemb/meta.cad.solidcraft/blob/main/docs/hugo-pages-styling.md)
and the CAD model-project native content-adapter pattern. The current and
history Hugo roots remain separate. Use authored content, structured
JSON/YAML, content adapters, layouts and reusable partials; Hextra and CSS
own the common shell and styling. Python Pages selects exact source/evidence,
validates provenance, stages data, audits output and publishes it. Python
Documentation may still generate standalone Markdown as a qualification
or export format; that must not become a second website layout engine.

The first native chapter is a bounded pilot. Existing family routes,
verification matrix, API and history remain compatible until equivalent
Hugo presentation is qualified. Next migrate current family/specification
navigation, then verification and modeling-guide pages, API/cheatsheet
and landings. Migrate historical presentation separately only with exact
route/anchor/evidence equivalence. Remove old page-assembly code after each
qualified slice; avoid parallel permanent implementations. Test current
Hugo presentation without fetching history or running CAD, and separately
retain the full primary and complete Pages publication checks.

## Ownership and linkage

| Data | Authoritative source |
| --- | --- |
| Public modeling names, signatures, types, descriptions | Hierarchical API contract |
| Concept membership | Category hierarchy in API contract |
| Example source | Inline contract code or referenced executable example |
| IR operation | Actual generated IR evidence |
| Backend execution | Actual instrumented request/result from backend test |
| Supported backend/step | Observed capability with provenance; distinguish not tested, not supported, failed and verified |

Proposed linkage: stable concept key (e.g. primitives.box), public qualified symbol, example ID, IR operation ID and execution correlation ID. A documentation join links these without asserting that one API call always maps to one backend action. Do not add runtime decorators just for documentation if static extraction suffices.

S1 generates API JSON, Markdown reference and concept overview, with links to source and example IR. S2 extends the overview with actual backend traces and verified geometry. Example output may contain backend request details but neutral API docs must not duplicate backend commands. Record step and source commit for provenance; keep private or sensitive runtime data out of publication.

## Future MCP and skills

Forge owns API metadata and modeling guidance. An MCP adapter consumes version-compatible public discovery and execution contracts. Skills provide modeling strategy and tested examples; generate/check symbol references from the same API inventory. No MCP server or skill framework is introduced in S1.

S1 examples are user-owned model.py files executed by the engine's public loader. The generated IR evidence comes from the actual engine CLI. The engine entry point is documented separately from the modeling API.

## Readable operation definitions (change 0017)

S5 adds summary, detailed paragraph description and concrete usage snippets.
Full executable examples and independent expected-ir.yml fixtures remain
separate. Reference renders usage; cheatsheet uses summary and first usage.
Historical inline examples and expectations remain supported.
