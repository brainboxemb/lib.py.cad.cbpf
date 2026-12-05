# Change 0211 — Developer documentation context pilot

Status: maintainer authorized a bounded design experiment on 2026-12-05
(PR #505, #374, #479); final design/adoption not approved. See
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
