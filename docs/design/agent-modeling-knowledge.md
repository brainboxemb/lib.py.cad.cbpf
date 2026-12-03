# Forge DEV modeling knowledge for agent consumers (#339)

Status: proposed design; no public contract implementation or historical snapshot change.
References: REQ-005, REQ-018–021, REQ-025–026; Remote #132/#134; Runtime #54/#55.
The accepted old Forge/SCPF agent knowledge and MCP skills-first workflow are precedents, not a source of Forge DEV syntax.

## Verified baseline

Inspected the actual qualified Step0077 build at immutable build/dev commit
`0e6dbaaf12150706650bcea272887331b4a07611`. Its
`step0077/manifest.json` reports source `b54cb6c0c267fe2c4a6695e985156bc78d1f9f34`,
result passed, all five gates passed, and api_generate, api_validate and
api_examples passed. The generated artifacts are already present:
 
| Artifact | Observed content | Git blob |
| --- | --- | --- |
| docs/modeling.json | schema 1, step, 105 operations, 8 geometry types, 126 usage entries, 123 distinct referenced example files | cadb7af4ec767ed6ed5ebcdc6ed7032199ac3654 |
| docs/api.json | schema 1, step, 110 symbols with implementation/member evidence including engine and IR | 9dc255e607cc8ed083473448906daa8aaa02f6b5 |

All 105 operation records already include stable ID, name, form, summary,
description, usage, parameters, returns, return description, examples with
source and expected IR, category, syntax, support, evidence and implementation
symbol/source/line. Receiver occurs on 26 records, overloads on three, operators
on seven. The raw modeling artifact is about 837 k characters. It is not
appropriate to inject it in a system prompt or return it in one tool call.

No need for a second API inventory or new documentation extractor.
Use modeling.json as the normative consumer projection. The api.json developer
reference may supply verified implementation identity/member information but
must not be treated as an authoring allowlist or override YAML defaults/overloads.
For example its Box __init__ signature does not encode the same default and
keyword-only information as modeling.json's
`Box(length, width, height, *, anchor=Anchor.CENTER, name=None)`.
The developer Shape symbol includes internal to_ir; Forge Engine has execute,
save and screenshot. None of these becomes an agent capability through
documentation discovery.

## Minimal proposed deliverables

1. Reuse the two existing generated JSON artifacts and qualification manifest
   from the same immutable accepted build, with source step/SHA, build SHA and
   artifact digests recorded by the consumer. Do not fetch a mutable Pages alias
   at runtime. Start with existing schema 1; only extend the generator where
   evidence shows an actual missing semantic field.
2. Maintain a concise Forge DEV modeling SKILL.md, versioned in the next
   approved snapshot, with references to stable operation IDs and executable
   examples. It describes the authoring workflow, not a copy of the API.
3. Produce a small generated authoring index/projection **only if** needed:
   stable operation IDs, category, public authoring owner/symbol, summary,
   precise signatures/overloads, public export inventory and example IDs.
   Generate from the same contract/bindings/source validation, with no second
   hand-maintained registry. Explicitly identify properties, aliases, operators
   and complete vs partial member inventories for static checks.
4. Bundle a verified skill and generated data at consumer build time; publish
   them through the existing build evidence mechanism. Existing examples
   already appear in modeling.json; no second example corpus or copy maintained
   in Remote. If splitting into smaller artifacts, derive losslessly from the
   accepted model data and preserve example path, code and provenance.

Proposed layout (subject to approval): snapshot skill at
`skills/forge-modeling/SKILL.md`, generated consumer bundle under
`docs/agent/` in qualification evidence, containing skill, a manifest and
small lookup index, with existing docs/modeling.json as source. No changes
to frozen S77 and no server or new runtime dependency in Forge DEV.

## Lookup and consumer workflow

Reuse the old MCP discovery/read/API lookup **pattern**. A consumer can expose
skill_list/skill_reference, api_index/api_lookup and example lookup (names
are consumer contracts). Return compact category/index pages; exact lookup by
operation ID or owner-qualified symbol. The bare name move is ambiguous between
four operations; copy between four; rotate between three. Never guess which
one to return. Use bounded page sizes/response byte limits and stable order.
Avoid returning large expected IR or traces by default; they are evidence,
not instructions. No arbitrary filesystem or network access in lookup.

Session context identifies the installed step and tells the agent to read the
skill, consult exact operation contracts before authoring, then validate the
source and repair diagnostics. In-memory model creation and CAD execution
remain consumer operations. Do not claim that upstream observed SolidCraft
support implies the current Remote WASM adapter can execute it.

Example: S77 consumer_plate uses Box, Anchor.BOTTOM, Edges.VERTICAL, fillet,
Hole(..., through_all=True).on(body.top), body + hole and rectangular_pattern.
The exact accepted example is already in modeling.json and
examples/consumer_plate/model.py. The independent acceptance task is the
user's 80 x 40 x 5 mm mounting plate with four 5 mm holes at 10 mm offsets,
not a worked-out answer embedded in the skill.

## Validation boundary

Forge DEV owns authoring API/semantics and ForgeError. The runtime owns pure
Python parse/compile-only (no authored execution), conservative static API
checks based on exact public inventory and bounded zero-import WASM IR
evaluation. Known invalid imports and known receiver methods should receive
actionable diagnostics. Dynamic/uncertain receivers or incomplete metadata
must not produce definite false errors. API names are case-sensitive; a
known Shape has no cut or translate method; use - or move respectively.
Operators and root model discovery must follow the actual contract.
IR success is not CAD execution success. Remote displays diagnostics by
model ID and source revision and exposes validation feedback to the agent.

## Qualification

- Verify generated artifact identity and manifest, reject stale/mixed steps.
- Validate skill operation/example references against the existing generator;
  check that examples are the exact qualified source, not a duplicate.
- Verify export, owner, aliases, argument kinds, defaults, overload and
  return-type consistency against bindings and implementation; preserve
  ambiguity and unknown/partial metadata. Do not infer defaults from the
  developer-only signature display.
- Audit inherited descriptions such as cut.yml's historical S6 restriction
  against current qualified behavior; correct only in an approved later step.
- Existing docs/api_examples gates remain authoritative, add small contract
  tests for bundle generation and deterministic serialization. Do not add a
  duplicate native suite for unchanged examples.
- Consumer acceptance: exact version and skill discovery, lookup of Box,
  Hole.on, Shape.rectangular_pattern and booleans.cut; ambiguous move; unknown
  forge.box/Shape.cut; known invalid vs dynamic uncertain validation; real
  Codex authors a new model from a natural-language request and checks it.
  Consumer runtime pin and knowledge identity must agree. Windows acceptance
  and production execution are separate from documentation qualification.

## Design impact

REQ-018 is already substantially implemented; REQ-020 is the remaining
Forge-owned workflow and validation of links. REQ-019 is consumer integration.
No new model DSL, no new API registry, no native backend or execution change.
Approval requested for the small versioned skill/bundle contract and any
demonstrated generator additions. Upstream implementation is not authorized
by this design document alone.
