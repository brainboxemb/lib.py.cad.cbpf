# Change 0108 — Step0085: fixed dimensions in ordinary imported Python modules

Status: approved 2026-12-04; maintain production-equivalent ordinary Python
authoring, not a mandatory new constant helper. Issue #176.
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

## Production comparison and revised direction

The pinned production source_loader.py executes ordinary Python modules
within a local import context and supports imported component roots.
frontend/scalars.py accepts plain numeric operands and scalar_ir.py retains
untyped ScalarLiteralIR; no variable-name metadata or explicit constant
constructor is required for ordinary authoring. SolidCraft common.py
renders literals according to use-site roles for bounded affine expressions,
and permits mixed-role source parameters. The catalog main Center Coupler
already imports a reusable class from family.py, and Mounting Rail uses
ordinary uppercase dimensional constants. These are source evidence of
production authoring conventions, not proof that the exact new DEV native
floor/round ratio and all saved-edit combinations were supported by production.

The initial mandatory `constant(100, unit="mm")` proposal is withdrawn.
Retain existing ordinary Python authoring in shared modules:

~~~python
PITCH_MM = 100

# In a reusable component or helper:
count = cadmath.floor(length_mm / PITCH_MM)
~~~

DEV has explicit dimensional parameters and stricter expression role
resolution. In parameter_units.py, operand_units currently resolves a
unitless quotient as a dimensional ratio only when both sides already
carry equal dimensional hints. An imported numeric divisor has no hint.
The same operand role function is shared with native expression rendering.
Prefer fixing context-sensitive resolution of plain literals there, using
the required output role and known operand dimension, not guessing the
original Python variable name. For example, a length divided by a plain
literal in a length field is scaling; the same quotient in a count/ratio
context can require a length divisor. Preserve correct native mm/degree
spelling and existing mismatch diagnostics.

Verify nested min/floor/round ratios and multiplication in the actual
Center Coupler source before choosing an inference algorithm. A standalone
numeric quotient can be ambiguous in nested contexts. Do not silently relax
explicit units, mutate module globals, erase parameter units or introduce a
global import hook. If use-site inference cannot distinguish a real
ambiguous case, document it and review the smallest explicit alternative.
Noncanonical imported units (e.g. a plain PITCH_CM = 10) cannot be recovered
from the numeric value alone; this is a distinct contract question.
Existing automatic suffix binding in directly loaded model source stays.

## Architecture and implementation plan

REQ-001/002/013/018/021/024/026. No new module or IR/backend type.
1. Preserve production authoring syntax; exact DEV consumer expressions are
   the regression authority. Use the existing unitless output context to
   disambiguate a plain literal divisor against a known dimensional operand.
2. Repair existing neutral unit-role inference and native rendering if
   sufficient; preserve the current public API and import machinery.
3. Add source integration with two ordinary imported component entry
   points and fixed length constants, named editable root arguments and
   dimensionless count/ratio. Check ordinary Python constants and no extra
   parameter; test plain scaling, nested ratios, explicit unit mismatch
   and existing canonical conversions.
4. Extend the existing native editable-pattern scenario with imported
   fixed dimensional values in an owned Forge integration test. Verify save/reopen and length edits changing
   count, exact native units and no new editable names. Reuse existing
   native proof; no separate native feasibility PR.
5. Update authoring guide, API inventory and design log; advance step.txt
   only with implementation. Configure branch-local build.yml to S85
   before code qualification; cheap checks first, then required full
   exact-head and permanent dev qualification, archive and publish.
6. Report the concrete consumer result or remaining consumer qualification
   requirement, and the step execution retrospective. No CAD repo writes
   in this change.

Preferred scope: no changes to Python import machinery, automatic parameter ownership,
native command vocabulary, model geometry, frozen snapshots, production
Forge or main release lane. No broad parameter refactor.
