# Change 0146 — Component material and appearance (proposed S93)

Status: proposal for maintainer review; no source or API implementation approved by this document.
Issue #314. Baseline S92 merge cde3dd926e8703b7056789b7c7e7f2e272d76b01;
wait for its permanent qualification and archive before dependent implementation.

## Production comparison and need

Pinned production Forge 538faa7e999b5b40c111d1a7c105bbceb15c7ce5
supports body-level `with_material(name, *, density_g_cm3, color=None)`
and `with_appearance(color)` in `cadlib/src/scpf/frontend/shape.py` and
`presentation.py`. DEV already implements both, including exact native
material/appearance assignment, validation and conflict detection.
Production does not supply the proposed component-level contract, so this
is a deliberate extension rather than routine parity restoration.
The actual MFT insert at CAD exp 95f80faa8 has material and appearance
class fields and calls the body methods in build(); its accepted workaround
must remain valid until the consumer chooses to migrate.

## Public contract proposed for review

```python
from forge import Box, Material, component

PETG = Material("PETG", density_g_cm3=1.27, color="#707070")

@component
class Bracket:
    def build(self):
        return Box(20, 10, 4)

bracket = Bracket().with_material(PETG).with_appearance("#202020")
other = Bracket().with_material(Material("Aluminum", density_g_cm3=2.7))
linked = bracket.copy(name="Linked")
```

Material is an immutable reusable value, with the same validated name,
density (g/cm³) and optional opaque RGB default look as existing MaterialIR.
It is not a CAD parameter, a native handle or an automatically populated
material database. Reuse the existing validator; do not duplicate it.

Component.with_material and Component.with_appearance return the same
completed component handle, selecting defaults for its directly owned
final bodies. An explicit body material or appearance takes precedence
over that respective component default; nested component definitions
keep their own assignments. Material and appearance are independent:
a color override never changes density or mass. An unassigned body remains
unassigned. Component defaults apply to all its directly owned final
bodies, not construction tools or consumed operands.

First slice: assignment after build, before placement/copy/child
references or final configuration. Reject later changes with a clear
diagnostic instead of invalidating immutable ComponentIR references or
silently changing linked occurrences. Linked copies share the definition
and therefore its selected physical material; independently built
components can select different materials. Do not expose a per-occurrence
physical material or silently make a copy independent.

Direct Component context construction may take the same optional typed
material and appearance defaults. Constructor sugar on decorated
factories, e.g. Bracket(material=PETG), needs an explicit compatibility
decision: existing classes already declare fields of that name and some
constructors accept arbitrary kwargs. Recommend starting with the fluent
form and direct context defaults; preserve all existing decorated
constructor arguments without conditional interception. A later decision
can add explicit factory options if required. Existing body signatures
remain unchanged.

## Design impact

- Keep one immutable material value/validator and extend the neutral
  component definition with optional presentation defaults. Omit unset
  fields from serialized IR. No geometry, placement, parameter, feature
  identity or native-ID changes.
- ComponentIR identity is significant: copy, placement and child paths
  retain the exact object. Do not replace it after dependent references
  exist; validate that boundary in the frontend. Preserve the underlying
  ShapeIR objects for feature/configuration references.
- Existing SolidCraftBackend._execute_components already isolates owner
  scopes and records direct final bodies; ShapeTranslator.plan_model
  returns final root indices. Bind defaults to the exact observed final
  root identities, respecting explicit annotations and preserving
  existing assignment order. Do not infer identity from display names
  or assign to consumed tools, children, or linked copies separately.
- Extend the existing material conflict preflight to component defaults
  before native edits. Reuse presentation.py's material.create/list/
  inspect/assign and appearance.assign validation; no new native
  geometry commands or parallel material manager. Validate supported
  multi-result roots by actual observed identities, failing closed if
  identity/precedence is ambiguous.
- Backend-neutral authoring, no engine dependencies in frontend/IR.
  Existing unsupported backends remain explicit.

## Ordered work and evidence (after approval)

1. Document public API examples and exact precedence, immutability and
   linkage constraints. Add cheap unit/IR cases for validation, defaults,
   construction equivalence, unchanged old calls, identity-safe
   ordering, no extra parameters, nested definitions and conflict cases.
2. Implement existing backend presentation reuse with scripted adapter
   tests for exact final-body target selection and conflict before edits.
   Cover mixed explicit/default and independent/linked definitions.
3. One batched native qualification: two small known-volume solids,
   explicit override, nested component, linked and independent parts.
   Assert physical material, calculated mass, RGB, unchanged bounds/
   volume and native occurrence/definition identity; save/reopen and
   edit a dimension, verify material/appearance and changed mass persist.
4. Update modeling reference and design log, run focused cheap gate then
   native, full exact-head and permanent acceptance; publish immutable
   snapshot/step0093. Consumer catalog migration/STEP acceptance remains
   independent. Preserve original body-level API and all existing
   qualification gates.

No material database, per-occurrence overrides, assembly joints, sheet
metal or general appearance inheritance expansion in this slice.
