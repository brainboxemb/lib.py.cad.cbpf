# Change 0304 — API reader hierarchy and comprehensibility

Refs #654 (maintainer-approved 2026-12-08), #562 (engineering writing),
documentation architecture. Baseline S124, DEV 6f4e72cf63fd227087a2be6ff56c1777c420b137.
S124 accepted geometry and 165 canonical operation IDs remain unchanged.

## S125 re-delivery decision (2026-12-08)

The earlier maintenance classification and premature promotion were reversed by the maintainer. Change 0315 and #668 restore the S124 boundary; this step deliberately re-delivers the original verified reader payload and the canonical prose follow-up as numbered S125. Historical candidate notes below describe their original status, not the current release authorization. No prior CI pass is treated as S125 qualification.

## Problem and design

A constructor or factory creates a model value; a method acts on a
receiver. The current reader already has Shape and Shape2D overview
pages, but the index, category pages and cheatsheet present bare names.
For instance Box, on and attach are not interchangeable operations.
The detailed reference starts with lengthy contract prose rather than
purpose and usage. The authoring guide incorrectly describes pre-S97
component placement. Improve the existing reader, not the API or data
schema. Use the existing implementation owner metadata and operation
form; do not infer receiver type from the return type or a variable
name. Distinguish functions, constructors, methods, properties and
operators. Keep canonical category routes and all operation anchors.

## Ordered implementation

1. Correct the current model authoring guide with a short create/position/
   combine example and explicit Shape vs Component/Occurrence placement,
   including native revolute attach and its limits.
2. In current compact Pages only, label operation methods with their
   public receiver type(s) from existing implementation metadata; retain
   names for standalone creators and distinguish kind. Provide shared
   Shape/Shape2D overview links from primitive category pages. Keep
   old snapshots' non-compact rendering unchanged. Lead current detail
   with summary and usage, then signature, parameters, return semantics
   and full contract, examples and evidence. Preserve the complete text.
3. Add source-only reader regression with actual current contracts and
   independently specified Box/Shape.on/Component.on/Occurrence.on/
   attach expectations. Check links/anchors, original descriptions and
   usage order, unchanged input data and historical rendering. Check
   all 165 IDs and existing tests, not just the pilot.
4. Use existing documentation and Pages owner CI, including source-only
   candidate rendering and link audits. Inspect rendered desktop/mobile
   reference and cheatsheet before final acceptance; a Markdown or
   template inspection alone does not establish visual quality. Extend
   task-based grouping only after the pilot; no new renderer or registry.
5. Reconcile current guide and stable entry points, remaining consumer
   issues and release readiness within #654. Advance step.txt to step0125 as
   explicitly approved; use full current-head qualification. Do not rewrite
   S124 source/evidence or treat documentation as a new modeling capability.

## Scope and dependencies

No public signature, export, example fixture, verification ID, native
geometry, runtime, requirement or architecture change. Existing Markdown
renderer remains the single reference renderer for this bounded pilot;
native Hugo guide navigation remains authoritative. No new dependency,
test job or duplicate contract. Parallel #622/#374 infrastructure and
catalog remediation remain independently owned.

Status: implemented candidate; exact current-base acceptance pending.


## First candidate and reader review

Draft #657, head df739073584aac5668867aba9c9ff7e297bba0f0.
Primary source run 48013477991 failed only at one Ruff formatting difference
(generator.py dictionary comprehension); isolated documentation, Pages,
build and verification jobs passed. No native selected. Apply exact Ruff
diff before rerun; artifact 16145922702 retains it.

Current-template job 147296770166 passed in Pages run 48013478022.
Downloaded actual rendered artifact 16146274347. HTML inspection confirmed
task headings, Box and Shape.on links, distinct Component.on/Occurrence.on
and attach headings. Locally rendered exact artifact HTML and its compiled
CSS in offline Chromium at 1440x900 and 390x844 (no scripts or navigation;
browser URL access blocked). The desktop reading order was improved, but
narrow parameter and cheatsheet table cells split words and clipped the
description column. A CSS-only stacked-row prototype on the same artifact
fixed those visible issues. Adopt it for the current reader only using
markers, with desktop and historical table layout retained. Suppress an
exact duplicate usage caption; combine kind and summary on one line.

Additional bounded guide corrections use current canonical rectangular
pattern, automatic cut switch, sheet-metal and presentation contracts.
README points to current lane step files rather than falsely presenting
S107 as current; AGENTS.md no longer asserts that every checkout is main.
No canonical API YAML or native example bytes changed. The misleading
on_center example caption remains a canonical-contract wording follow-up,
not a new geometry capability. Final exact-head qualification and rendered
mobile review remain required.


Second head 486068abfe5d8c175a98bf16d72b85eae3576f87: all affected
isolated owner suites passed, exact source formatting passed in
48014696285; type gate found one incorrect optional form argument to
dict.get. Fix the type narrowing. Current-template job passed again;
downloaded artifact 16145879098 revealed that Goldmark strips raw span
markers even though the CSS was compiled. Use the existing forge-anchor
shortcode for explicit reader markers rather than enabling unsafe HTML.
Re-render and visually inspect the actual generated HTML again.
Separate mixed categories (e.g. primitives with Hole methods) into
standalone calls and methods/operators, using the same operation form
metadata for the three reader surfaces, not additional API records.
No historical render changes.

## Final candidate checks before base refresh

Third candidate af95efe1: Pages 48015185262 green and actual artifact
16146852361 inspected offline at desktop and mobile widths. Existing
forge-anchor shortcode markers now survive Goldmark and the actual
rendered mobile parameter and cheatsheet rows are readable stacked
cards; all ten sampled views fit the viewport. No interactive browser
navigation claim. Constructor/function rows are separate from methods
and operators in mixed categories. Source gate 48015185131 found one
missing list annotation; fixed without changing rendering behavior.

Next source gate 48015599641 found the authoring guide's deliberate
11-example inventory assertion (four additional duplicated snippets).
Rather than weaken the product test or change the executable witness
inventory, refer to canonical API examples in the new explanatory
paragraphs. Independently compared the original 11 fenced executable
examples byte-for-byte against DEV; all unchanged. No product test edit.
Exact draft source gate 48016010794 at d85909a1 passed, including all
eight isolated owner suites. Native geometry not selected.
DEV advanced independently; refresh the temporary branch with the
disjoint current DEV changes (no overwrite of the parallel CI work).
Final current-base qualification remains required. Consumer register
reconciliation is separate PR #660; no new model step or source pin.

## Canonical reader follow-up (previous draft #665; included in S125)

Refs #654 and the S124 release compatibility review. The eleven drawing and
exploded-view operations lack summary/usage fields; drawing parameter prose
uses labels rather than explanations. The on_center caption describes a
center datum that the operation explicitly rejects. Deliver the bounded canonical prose candidate as part of numbered S125,
not as S124 maintenance.

1. Add summaries and short usage fragments based on existing exact examples,
   drawing IR validation and native test_adapter_drawing.py picks. State
   which values are paper vs model coordinates, and that drawing intent is
   not sheet creation. Contextual exploded-view fragments use the assembly
   handles from the complete existing example. No new complete examples.
2. Clarify only parameter descriptions, retaining every name, type, default,
   kind, return type, binding and example path/fixture. Correct the caption
   to Centered on the top face. Preserve canonical IDs and evidence flags.
3. Compare semantic records independent of prose, run the existing cheap
   contract/source gates and candidate Pages. Existing short usage parser
   checks syntax; complete executable examples remain the independent
   model witnesses. Do not equate usage fragments with native verification.
4. **Do not merge into frozen S124.** The exact canonical payload from #665
   is included in S125 with the original reader regression, and is subject
   to full new-milestone qualification. No runtime, signature, example fixture,
   binding, geometry or historical evidence modification. The old #665 branch
   must not merge independently.
