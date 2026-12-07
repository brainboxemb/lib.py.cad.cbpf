# Implementation and regression review checklist

Proposed reusable engineering checklist. Apply the existing
[development policy](development-policy.md) and [test architecture](testing.md);
this is a review aid, not a new CI gate, test framework or acceptance policy.
Use it in each change document before implementation and again before acceptance.
Record applicable cases, exact test IDs and evidence; mark inapplicable conditions
with a short reason. Do not construct an exhaustive Cartesian product of every
dimension. Choose representative combinations and cover each affected boundary
at the cheapest reliable layer.

## 1. Understand the actual contract before writing code

- [ ] Correct issue, workstream, active step, branch and base revision identified.
- [ ] Change document and approved public behavior, non-goals, compatibility,
      dependencies and ordered checkpoints recorded before product implementation.
- [ ] For production parity: pinned production code, existing tests and actual
      authoring examples reviewed; list preserved, extended and deferred behavior.
- [ ] For a consumer defect: retain exact unmodified failing source, dependency
      pin, error/stack, invocation, expected result and independent references.
- [ ] Trace actual values and identities across module loading, frontend,
      component binding, IR, engine and backend. Identify the first incorrect
      boundary and its root cause, not just its visible error.
- [ ] Distinguish invalid inputs from valid but previously unsupported input
      representations. Identify neighboring contracts and existing reusable
      code before proposing a workaround or new API.
- [ ] Add a representative regression first; demonstrate failure for the
      intended reason on the previous implementation. Existing consumer failure
      is evidence, but is not a substitute for the repeatable library regression.

## 2. Conditions to evaluate for every affected public operation

| Condition family | Representative conditions (select applicable ones) |
| --- | --- |
| Input representation | Python literal; named uppercase constant; unit-suffixed dimensioned constant; constant arithmetic/function expression; direct editable Parameter; derived parameter-dependent expression; defaults/keywords; imported values; enum or structured values where supported |
| Value and units | Nominal; minimum/maximum; just below, equal to, just above a threshold; zero/negative where meaningful; fractional versus integral; supported noncanonical units; incompatible dimensions; bool, nonfinite, malformed inputs |
| Dependency semantics | No editable references versus actual parameter identity; shared versus independent driver; derived expressions; foreign or duplicate declaration; dependency survives editing; no accidental conversion to a frozen number or artificial parameter |
| Authoring context | Standalone; reusable component class; instance arguments; module import and configured import paths; named assembly and supported root composition; actual model authoring sequence |
| Identity and ownership | Single object, multiple independent definitions, linked occurrences, same names in distinct owners, exact referenced feature/body/sketch/occurrence; valid copy, move, rotate; invalid cross-owner/ambiguous references |
| Composition | Relevant preceding and subsequent operations; actual receiver type; independent operations in one model; configuration/placement/material combinations only where relevant; do not infer composition parity from isolated symbols |
| Lifecycle | Initial nominal and initially absent/disabled state; edit both directions; independent and linked effects; save/reopen where supported; no Python replay to simulate native behavior |
| Failure behavior | Structured error at correct boundary; no unexpected native side effects; invalid/missing/ambiguous native response; unaffected objects and state remain correct |
| Compatibility | Existing supported calling forms, defaults, old examples, backend-neutral serialization and public API contract; explicit limitations for unsupported forms |

For scalar inputs, compare *semantic equivalence*, not only Python runtime
types. For geometry, compare independent geometric expectations, not only
success status. For relationships and selectors, prove exact identity and
owner path, not only equal labels or similar geometry.

## 3. Test layers and execution order

| Layer | What must be proved when relevant |
| --- | --- |
| Frontend/IR unit | Input classification, units, dependency and identity, validation, exact neutral intent |
| Source integration | Actual public model source and reusable/imported components through model loading and final IR |
| Backend unit / scripted responses | Typed neutral input, exact command mapping, valid/invalid response and native identity handling |
| Source-to-stub integration | Actual model source through loader, IR, Forge and StubConnector; independent expected command fixture, orchestration, bindings, absence of unintended commands |
| Native adapter integration | Neutral IR or native commands; actual geometry and state impossible to prove with a stub |
| Native Forge integration / consumer | Representative complete model interaction and persisted behavior, with independent original geometry/STEP references |

- [ ] Add negative and positive cases at the narrowest owner boundary.
- [ ] Exercise the actual composition through source/stub when a defect
      crosses boundaries; a scripted backend test starting at constructed IR
      cannot detect a frontend loader/binding defect.
- [ ] Assert expected results independently; never generate the expected
      fixture from the same implementation being tested.
- [ ] Check formatting, lint, types, architecture, API contracts and targeted
      cheap tests before invoking native CAD. Prefer local execution when
      available; otherwise use the existing focused CI selection.
- [ ] Batch only native cases that prove actual kernel geometry, native
      dependency, motion or persistence. Do not use the full native suite
      as an iterative syntax/typing/binding debugger.
- [ ] Review exact collected test identities, assertions, coverage gaps and
      relevant combination cases. A green run or high test count is not
      evidence for omitted conditions.
- [ ] Retain existing mandatory full current-head/base and permanent gates;
      focused results do not replace acceptance. Coordinate overlapping
      integration work to avoid invalidating qualified head/base.

## 4. Completion and learning loop

- [ ] Separate library acceptance, consumer adoption and remaining issues.
      For a consumer-driven fix, record representative regression evidence
      and actual consumer result separately; do not close the defect or say
      it is solved merely because the library gate passed.
- [ ] Preserve independent reference data, tolerances and accepted snapshots.
- [ ] Record tested conditions with test IDs, result, exact source revision and
      links to evidence. Record exclusions and reasons.
- [ ] In the existing issue/change record, classify each avoidable iteration:
      missing condition, wrong abstraction/ownership, incorrect oracle, cheap
      preflight failure, unsupported native behavior or coordination.
- [ ] For each new generalizable learning, add or refine a condition in this
      checklist and link the observed regression or retrospective. Do not
      merely record that a run failed. Do not create a second checklist for
      each modeling feature.
- [ ] Record final retrospective after archive according to existing policy:
      actual qualification, remaining consumer gaps, avoidable runs, and
      actionable changes. No fabricated time or unattended progress.

Suggested compact evidence table in a change document:

| Condition / contract | Layer and test ID | Expected observation | Evidence / result |
| --- | --- | --- | --- |
| Actual failing source path | source / TEST-… | Old fails for exact cause; corrected passes | pending |
| Equivalent supported representations | unit/source / TEST-… | Same semantics and identity | pending |
| Composition boundary | source/stub / TEST-… | Independent expected commands and ownership | pending |
| Native-only property | adapter / TEST-… | Independent geometry or saved state | pending |
| Exclusion | n/a | Reason why not applicable | n/a |

## 5. Lessons already observed

| Source | Observed gap | Reusable preventive condition |
| --- | --- | --- |
| [S119 follow-up, Change 0288](../changes/0288-fixed-sheet-driver-expressions.md), #620 | Literal numbers passed while uppercase dimensioned constants and constant arithmetic failed in actual reusable rail source. Native and scripted IR tests bypassed that binding. | Cover semantically equivalent scalar representations through real module/component loading; add source-to-stub integration when boundaries interact. |
| [S112 review](../history/reviews/step0112-sheet-metal-components.md) | Earlier parity audit listed latch but missed relevant receiver/operation compositions. | Test actual model operation order and receiver combinations; a symbol inventory is not behavioral parity. |
| [S110 review](../history/reviews/step0110-import-paths.md) | Real catalog uses flat imported modules, repeated filenames and configured paths; formatting and stale base caused repeat runs. | Include real import/ownership context; run cheap preflight first and coordinate integration boundaries. |
| [S116 review](../history/reviews/step0116-sheet-consumer-parity.md) | Seven draft failures before native geometry, including formatting, sketch binding, Stepdown and typing; isolated qualified scope did not include every later consumer composition. | Preflight cheap checks; cover composition and record limitations explicitly; do not run native CAD to discover cheap errors. |

These lessons are evidence-based starting points, not proof that all later
changes comply. Keep the checklist concise and reviewable; update existing
conditions rather than accumulating duplicated rules.
