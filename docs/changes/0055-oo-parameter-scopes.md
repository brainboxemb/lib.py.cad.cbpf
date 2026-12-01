# Change 0055 — OO models and parameter ownership (S32 proposal)

Status: maintainer authorized S32 implementation on 2026-12-01.
Implement the constructor and class-field forms plus scoped/shared parameter
proof, on a separate candidate after S31. Keep the specific publication
syntax and naming decisions visible for review before final acceptance.

## Motivation and production comparison

Production Forge baseline 538faa7e999b5b40c111d1a7c105bbceb15c7ce5
uses @component classes with numeric class fields or dataclass constructor
fields, inherited defaults, and include= for publishing child defaults.
Parent symbolic inputs keep their original identity. The real catalog's
HUB75 GlassStrip uses class fields, inherited geometry expressions and build().
DEV S17/S18 already has a working @component with an ordinary constructor,
local geometry collection, independent definitions and explicit linked copies.
Do not replace these with a second assembly/factory system.

S30's resolve_parameters indexes names globally and rejects distinct
ParameterIR identities with the same name. ComponentIR owns geometry;
OccurrenceIR refers to a definition. These are sound starting points but
cannot represent independent same-named local declarations merely by
allowing duplicate names. SolidCraft parameters.add uses design-wide names.
Keep semantic identity separate from native spelling and from occurrence
labels. No implicit aliasing by equal default value.

## Authoring forms

Retain the existing normal constructor form:

```python
from forge import Box, component

@component
class Plate:
    def __init__(self, width_mm=60, thickness_mm=10):
        self.width_mm = width_mm
        self.thickness_mm = thickness_mm

    def build(self):
        return Box(self.width_mm, 40, self.thickness_mm)

model = Plate(width_mm=80)
```

Support the production-style plain class-field form, without requiring
a dataclass or a second model base class:

```python
@component
class Plate:
    width_mm = 60
    thickness_mm = 10
    CLEARANCE = 2
    _preview = False

    def build(self):
        return Box(self.width_mm - self.CLEARANCE, 40, self.thickness_mm)

model = Plate(width_mm=80)
```

Recommended: normal constructors preserve their Python signature; plain
classes without a custom constructor may bind declared fields, inherited
base-to-derived in stable order. No class mutation, arbitrary attribute
interception, execution twice, or automatic capture of build() locals.
Uppercase constants and underscore inputs do not declare new native
parameters. Existing symbolic input expressions are preserved. Ordinary
non-scalar Python inputs stay ordinary. If a standalone body rather than
a Component root is needed, review a separate plain model-class entry
contract; do not silently change the current @component return type.

## Ownership and publication

Initial scope rules (implementation proposal within authorized S32):

- An explicitly selected standalone component model exposes its reachable
  public numeric inputs by their authored names. A nested or reused child
  default is fixed unless the author explicitly publishes it; passing an
  existing parent Parameter/Expression always retains that dependency.
- Keep production include= intent as a candidate for opt-in local defaults,
  but do not implement wildcard or alias mapping until naming is reviewed.
  A distinct exposed local must have an explicit stable semantic owner,
  for example the named definition associated with the initial occurrence.
- Two independently authored Plate definitions with identical defaults
  are not implicitly linked. A copy() of one definition shares its
  parameter identities; changing a local dimension changes both linked
  occurrences. Occurrence placement does not create local dimensions.
- Native names are unique in the document. Propose a readable deterministic
  scoped spelling for exposed independent locals (e.g. left__width_mm),
  with validation for collisions and names incompatible with native units.
  The authored owner path and parameter ID remain neutral IR; the backend
  maps them to native names. Never derive identity from backend names or
  transient order. The exact public include= and display naming contract
  remains a review question.
- Parent expressions win over local publication: no duplicate derived
  aliases for a direct Parameter supplied to a child constructor. Distinct
  default values do not imply shared identity.
- num() snapshots retain the existing concrete-only/mixed-use warning;
  ordinary CAD parameter edits never rerun Python constructors or build().

Example shared parent use (preserves current Component/Occurrence shape):

```python
from forge import Box, Component, component

panel_width_mm = 80

@component
class Plate:
    def __init__(self, width_mm=60):
        self.width_mm = width_mm

    def build(self):
        return Box(self.width_mm, 40, 10)

with Component("Frame"):
    left = Plate(width_mm=panel_width_mm, name="left")
    left.copy(name="right").move(x=100)
    Plate(width_mm=50, name="independent").move(x=-100)
```

The left and right occurrence share one definition; the independent
component has its own fixed default and is unaffected by panel_width_mm
unless its own explicit dependency is supplied.

## Implementation boundary and qualification

Reuse S31 signature binding and existing component authoring scopes where
appropriate. Keep source selection in parser/preprocessor/loader, constructor
and declared field binding in the frontend component/model layer, parameter
identity and dependency order in IR, and actual native names in the backend.
No AST access from backend or SolidCraft strings in frontend. Keep scoped
identity as small as the use cases require; do not add a generic registry or
inheritance system beyond ordinary Python.

| Layer | Acceptance |
| --- | --- |
| Python | Explicit constructor/defaults, class-field inheritance/override, distinct instances, no class mutation, one construction/build, non-scalar and private inputs |
| Scope/IR | Parent expression preserved, independent definitions distinct, linked copy same identity, names conflict before backend mutation, reachable-only publication |
| Connector | Deterministic native parameter declaration and expression mapping, observed definition/occurrence identities |
| Native | Standalone edit/save/reopen; two independent plates, two linked copies, parent-driven edits and independent local edits; measure each body's actual dimensions |
| Docs | Executable constructor and class-field examples; table of standalone/shared/local/fixed behavior; explicit compatibility differences |

REQ-001/002/003/008/013/014/016/021/024/027 affected. No new geometry
operations, implicit reuse cache, configuration rules or assembly API.
If SolidCraft cannot represent the proposed local edit isolation, retain
that limitation and adjust the design before implementation. Do not flatten
independent local parameters to get a green test.

Implementation boundary: explicit standalone `model = Plate(...)` exposes
public dimensions; ordinary nested calls keep numeric defaults fixed.
Use existing explicit Parameter for local publication first. Automatic
include=, wildcard/alias mappings and body-only class-root syntax are
separate review items; do not silently introduce them. Native scope probe
#158 exposed the existing Forge backend component-parameter guard, not a
SolidCraft rejection; qualify the guard removal and recursive preflight.
