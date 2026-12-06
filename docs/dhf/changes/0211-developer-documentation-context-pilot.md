# Change 0211 — Developer documentation context pilot

Status: maintainer authorized a bounded design experiment on 2026-12-05
(PR #505, #374, #479); D4 output-first delivery approved; final qualification/adoption pending. See
[design proposal](../../notes/proposals/documentation-system-design.md).

## Scope

D1–D3: evaluate agent navigation and human audit/debugging using the same
source of truth. Keep the physical contract tree unchanged. Build a small,
source-only developer context query and compare equivalent Markdown, YAML
and JSON representations. Support a clean checkout and distinguish dirty
or stale evidence. No new product behavior, milestone, permanent CI gate,
backend symbol registry, website redesign or snapshot change.

## Design and dependencies

Verification owns context selection and relation analysis. Reuse the
documentation module's existing public API and specification loaders,
Griffe source resolution, and verification's static test declarations.
The pilot adds an explicit verification -> documentation dependency (no
reverse dependency, no CAD/build/Pages); inspect package-install closure.
The first query resolves exact API ID, family, public symbol, or marked
logical test ID. Keep family associations advisory and bounded; no
transitive dependency completeness claim. Report implementation links for
existing public bindings, not guessed backend mappings.

Produce a single task-oriented record with source revision, dirty state,
canonical source locations, relevant contract statements, acceptance
criteria, existing test paths/identities and explicit gaps. Render the
same semantic record as JSON, YAML and Markdown. Allow optional matching
retained test evidence; do not promote stale/dirty/diagnostic data to
accepted outcomes. Keep all generated output out of source authority.

## Ordered work and acceptance

1. Record baseline tasks at exact S100 revision and independent expected
   source/contract relations from the actual Box, Shell and Occurrence
   sources. Include unmapped API and internal-only requests.
2. Implement source-only query using existing loaders, not product
   import, runtime, native tests, network or Hugo. Existing authoring
   paths remain authoritative.
3. Unit tests: precise source refs, shared relationships, bounded
   selection, unresolved targets, equivalent serialized views and stale
   evidence rejection. Run actual pilot on current checkout, measure
   output bytes and optionally tokenizer counts, not assume a universal
   winner. Observe real read/navigation tasks; no invented agent runs.
4. Human audit/debug pilot: follow one known S100 observed case through
   the actual report and source; distinguish reproduction instructions
   from actual runtime execution. Record remaining context gaps.
5. Present results and recommend the smallest useful design. Keep the
   PR in draft until review of the prototype; no physical migration or
   new workflow enforcement without a follow-up decision. Existing
   primary qualification and snapshot rules apply to any later merge.

No changes to existing test identities or accepted evidence. Context is
advisory; it never waives qualification or claims completeness.

## D4 — Output-first delivery (maintainer approved 2026-12-05)

The maintainer selected the build branch as the normal reading surface:
read AGENTS.md on the active source track, open `build/dev:agent/index.md`,
then follow topic and exact source references. The query tool is an
optional current-checkout diagnostic, not a prerequisite for reading.

Implementation checkpoints:

1. Generate a browsable Markdown bundle from the existing context model in
   one source inventory pass. Include a topic index, grouped API navigation,
   architecture and task guidance, and reverse links from declared test IDs.
   Pin every source link to the source SHA. No extra authored registry.
2. Build and test a standalone PR preview with documentation dependencies
   only. No CAD or Hugo prerequisite. Verify that every generated local
   link resolves and stale or dirty source cannot be published.
3. Publish only the generated `agent/` subtree on the existing build/dev
   branch, after permanent qualification/archive (or a Markdown-only
   delivery). Preserve historical evidence and snapshot identities. Use
   exact source and target leases; PR previews never write build refs.
   Source-only context is not a qualification result.
4. Evaluate the human developer Hugo navigation and per-case evidence
   links separately, using the same normalized model. A generated agent
   bundle is not a completed human workflow or an agent benchmark.

Keep PR #505 draft until actual generation, module checks, and publication
behavior have been verified. No changes to product behavior or accepted
step evidence.

### D4.4 — Observed diagnostic artifacts

Capture actual changed JSON-RPC traces within the active pytest case, using
the workspace explicitly requested through the existing native batch
interface. Do not infer a path from the test name or add a manual marker.
The verification plugin records exact node identity, relative file path
and SHA-256 after fixture teardown. Join only matching source/scope and
actual JUnit outcomes; validate retained bytes after worker aggregation.
If a workspace is not registered, a trace is absent, or bytes are replaced,
show no link. Historical reports without this optional extension remain
valid. Unmarked diagnostics with observed traces retain their node IDs
without inventing logical TEST/VER obligations. No product fixture,
native geometry assertion or archived evidence is changed.

Acceptance: source-only synthetic pytest and worker-relocation regression,
normalization of marked and unmarked cases, native-batch wiring test,
current Hugo link audit, and later actual native evidence qualification.

### D4.5 — JSON-first agent context and test intent (approved direction)

Supersedes Markdown-first topic delivery. Start at a small revision-bound
index.json, then read one feature JSON containing the related API, contract
statements, acceptance criteria, source references and concise test intent.
Keep authored rationale and workflow guidance as Markdown. Do not generate
parallel verbose topic Markdown or require a tool to read the JSON. Store
repository-relative paths with one source revision per document. Group test
details by source module, with a lookup by formal TEST ID or module/node;
avoid an individual file for every test function. Generate the same test
intent data for the human Hugo view. Reuse the existing test review inventory
for owner/scope and extract authored docstrings, literal test decorators and
direct assertion expressions statically, without importing tests. Include
unmarked, retired and infrastructure definitions, distinguishing them from
collected parameterized cases and formal verification. Do not infer missing
Given/When/Then, test impact, expected numeric values or execution outcomes.
No manual second registry, changed test assertions, or new qualification gate.
Validate generated links, source parity, coverage, and representative read
paths. Compare actual JSON/Markdown bytes and read counts; no independent
agent or tokenizer performance claim without measurement. Existing frozen
step and exact evidence rules remain unchanged.

## D5.1 — Operational entry and first executable route

Maintainer approved continuation after the operational-workflow review
on 2026-12-05. Preserve the existing D4.5 reference and all acceptance
policy. The first implementation slice:

- Shorten AGENTS.md to a dispatch and mandatory guardrails. Move the
  existing detailed governance verbatim (relative links adjusted) to
  the controlled development-policy document. Preserve all prior
  approvals, escalation, merge and parallel-track constraints.
- Author compact domain orientation and one modify/fix workflow under
  existing DHF architecture ownership. Refer to canonical model-authoring,
  architecture, test ownership and module instructions. Publish a
  revision-pinned projection for agent and human reading; do not
  duplicate authored guidance in Python or invent a second registry.
- Validate a clean-checkout setup, targeted Box dimension test and
  source-only docs/qualification command using the actual build module
  and product package. In a disposable checkout, seed an invalid zero
  acceptance at the shared IR dimension boundary, show the existing
  tests detect it, restore exactly and prove the same tests pass.
  Retain logs and expected/observed results as exploratory pilot
  evidence, never accepted qualification. No product/test edits in PR.
- Map the remaining task types as incomplete, rather than inventing
  executable workflows. A native single-case runner and independent
  agent benchmark are separate subsequent checkpoints.

No new merge gate, new milestone, duplicated command framework, or
change to accepted evidence. Compare the candidate orientation paths,
test results, and remaining gaps before extending the next slice.

### D5.2 — Experiment and exact native reproduction (operational pilot)

D5.1 source-route is now demonstrated against S103 candidate merge
c4b90a632e72cfb3834bcaa17a0b0e30a9a29f86 (run 47568934764):
setup succeeded, 49 Box cases passed, a seeded shared zero-dimension
regression failed exactly six cases, all 49 passed after restoring the
bytes, static/unit and docs preflight passed. No product files changed.

Extend the approved operational pilot with two narrowly scoped actions:
inspect a real model's neutral intent through the existing python -m
forge CLI, and reproduce one exact native pytest node in an explicitly
new developer evidence directory. Reuse build/runtime preparation,
qualification scope, existing fixtures, trace observation and exact JUnit
identity. A source-only collection guard must reject a whole module or a
parameterized group before pulling CAD. Exclude retired/unmapped modules.
Allow dirty development intent but record it explicitly; all outputs
are exploratory and never accepted qualification. No change to product
CLI, test assertions, main runner or accepted evidence. Separate native
pilot from the source-only guide checks; a Markdown-only edit must not
need CAD to validate its content. Verify actual Box native result,
runtime launch, trace digest and source identity, or report the gap.
