# Change 0215 — Developer model probe and operational validation

Status: bounded developer-tooling continuation, #374, following Change 0211
and maintainer approval to continue on 2026-12-05. No public Forge API change,
new modeling milestone, product/test changes or accepted-evidence rewrite.

## Intent

The D5 source-only workflow and exact native test reproduction are qualified
in #505. A developer must also be able to run a new trusted Python model,
observe its neutral intent, realize it in the configured native runtime,
measure geometry and inspect actual protocol exchanges without writing a
pytest case first. Keep exploration explicitly separate from verification.
No general-purpose CAD shell, new translator, duplicate runtime adapter or
manual result registry.

## Scope and design

- Build module owns one model-probe entry point. Default source-only loads
  trusted model text through existing Forge, writes the input and IR. Native
  mode is explicit; reuse pinned runtime preparation and native batch
  lifecycle, the existing Forge and SolidCraft adapter, measure, save and
  screenshot APIs. Save/render only if explicitly requested. Do not start
  Docker if the model fails to load.
- Use the active root source and an installed developer environment; reject
  installed-product source mismatch. Use a new build/developer subtree or
  external evidence directory. Share root/identity/output checks with
  native-case reproduction. Record source SHA, dirty status, tracked diff
  digest and exact model bytes/digest. This is not a full closure hash of
  arbitrary imports/untracked dependencies. Trusted Python is not sandboxed.
- Record actual neutral IR, native execution and independent measurement
  as separate JSON artifacts. Retain the actual request/reply trace and
  native stderr even on ordinary execution failure. Do not report a
  translator plan as observed runtime commands. No expected geometry
  inferred from model intent. Optional screenshot/native design files remain
  separate; trace and artifacts stay local until explicitly shared.
- Summary records mode, stage, outcome, artifact digest and observed
  runtime launch. A successful exploration is not a verified requirement,
  accepted test or qualification. No existing test gates weakened.
- Document one runnable probe path in the existing authored workflow;
  both agent and Hugo projection reuse it. Model probe is not part of
  source-only docs generation. No duplicate workflow registry.

## Ordered acceptance

1. Reuse shared exploratory checkout/output identity, retain single-case
   reproduction behavior. Source-only unit regressions for guards.
2. Source-only model probe on the existing parametric bottom Box example:
   compare exact IR to authored expected IR. Invalid model produces
   diagnostic, no runtime start and no success; existing output refused.
3. Actual native probe with configured SolidCraft: independent 40 x 30 x 10
   mm geometry expectation (one closed body, volume 12,000 mm³, bounds
   (-20,-15,0) to (20,15,10)); one real CLI launch; raw trace contains
   actual execute and measure exchange, digests verified. Optional image
   and design save explicitly requested in pilot. Invalid native operation
   handling remains testable without fabricating a native failure.
4. Re-run native-case and source-only pilot as appropriate, independent
   modules, source/Pages preview, exact primary qualification. Merge only
   after #505 permanent delivery and a compatible modeling boundary.
5. Keep independent agent comparison separate: baseline vs enhanced
   guidance, same pinned source/model/budget/task, real sessions only.
   This scripted probe is operational proof, not an agent benchmark.

No permanent benchmark gate. Use only repository merge policy.
