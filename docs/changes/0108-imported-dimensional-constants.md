# Change 0108 — Step0085: fixed dimensions in ordinary imported Python modules

Status: proposed public contract; maintainer approved the step priority on
2026-12-04, not yet the new API spelling/mechanism. Issue #176.
Baseline: dev 0a903aebfc278ea7d0694b17f7fb84e3b5feebf2 (S84). Production comparison:
`538faa7e999b5b40c111d1a7c105bbceb15c7ce5` (v0.30.1).

## Evidence and scope

CAD #385 required three internal `bind_parameter` calls to recover the
units of imported fixed divisors; CAD #386 removes those internal imports
and consolidates the model. The exact failing consumer expression is
`cadmath.floor(self.size_mm / PITCH_MM)` with a plain imported
`PITCH_MM = 10`. A second case is
`cadmath.min(key_height_mm, TAPER_LENGTH_MM) / TAPER_LENGTH_MM`.
Native SolidCraft evidence in #176 already proves inline dimensional
literals and editable count expressions without a pitch parameter.

S84 already has `DimensionedLiteralIR`, canonical unit conversion,
unit-role resolution, expression arithmetic and native expression lowering.
The selected source preprocessor wraps eligible uppercase assignments using
`bind_parameter`. A normal imported module executes via Python, not that
preprocessor. The name of a plain integer is no longer available at the
arithmetic operator; guessing its unit there would be incorrect.

The pinned production source loader uses normal Python local import
contexts; production frontend scalars have Parameter and Expression,
not a verified equivalent explicit fixed-dimensional literal constructor.
Retain existing import and editable-root behavior. DEV has a stricter
dimensional expression contract; do not transplant the production loader or
relax units simply to make the failing example pass.

## Recommended public contract (approval required)

Use a single explicit public helper for a fixed scalar where automatic
source conventions do not apply:

~~~python
from forge import constant

PITCH_MM = constant(100, unit="mm")
TAPER_LENGTH_MM = constant(10, unit="mm")
~~~

The helper returns the existing symbolic Expression backed by
DimensionedLiteralIR, with no ParameterIR, name or editable declaration.
The unit is required and uses the existing unit vocabulary and validation.
For lengths/angles num() returns canonical mm/degrees; no second conversion.
Plain numeric constants remain ordinary Python values in ordinary modules.
Existing directly selected source `PITCH_MM = 100` keeps its automatic
binding. Explicit expressions remain intact when passed through that same
binding. Existing explicit Parameter and imported component-root contracts
remain unchanged. Do not expose bind_parameter or require internal imports.

Alternative: preprocess imported model modules via an opt-in import loader
or explicit source registration. That could preserve the exact plain
assignment spelling in selected modules, but changes import/cache behavior,
requires ownership and isolation policy, and cannot transparently cover
already imported installed packages. Do not add a global import hook or
mutate module globals. A separate public design decision would be required
if exact automatic syntax for imported modules is mandatory.

## Architecture and implementation plan

REQ-001/002/013/018/021/024/026. No new module or IR/backend type.
1. Approve public spelling and explicit-vs-automatic import contract.
2. Add the narrow helper to frontend parameters; reuse it from existing
   uppercase binding; export through forge and existing API YAML.
3. Add source integration with two ordinary imported component entry
   points and fixed length constants, named editable root arguments and
   dimensionless count/ratio. Check ordinary Python constants and no extra
   parameter; test canonical conversions, invalid units and mismatch.
4. Reuse an existing native editable-pattern scenario with imported
   fixed dimensional values. Verify save/reopen and length edits changing
   count, exact native units and no new editable names. Reuse existing
   native proof; no separate native feasibility PR.
5. Update authoring guide, API inventory and design log; advance step.txt
   only with implementation. Configure branch-local build.yml to S85
   before code qualification; cheap checks first, then required full
   exact-head and permanent dev qualification, archive and publish.
6. Report the concrete consumer result or remaining consumer qualification
   requirement, and the step execution retrospective. No CAD repo writes
   in this change.

No changes to Python import machinery, automatic parameter ownership,
native command vocabulary, model geometry, frozen snapshots, production
Forge or main release lane. No broad parameter refactor.
