# Change 0368 — Frontend scalar authoring structure

Issue #812, part of #809. The maintainer directed the source structure
review after S136, before further modeling extensions. Ordinary internal
refactoring; keep the accepted product milestone unchanged.
S136 permanent qualification and all three snapshot tags were verified
on 2026-12-09; archive blocker removed. Maintainer explicitly confirmed
that cadmath belongs entirely in the frontend and no root wrapper is
wanted. Continue within this approved bounded migration.

## Problem and scope

The package root implements seven CAD math functions in cadmath.py.
These functions only depend on frontend scalar construction. The
frontend also separates parameter expressions, parameter edit authoring
and scalar manufacturing compensation into unrelated root files.
The existing component-specific parameter binding is a different
responsibility and stays with components.

Place the scalar authoring responsibilities in one package:

```text
cbpf/
  frontend/
    parameters/
      __init__.py             existing parameter package interface
      expressions.py         Parameter, Expression, scalar conversion,
                             declaration tracking and binding
      cadmath.py              seven existing math functions
      edits.py                authored set conversion
      compensation.py         Compensation, grow, shrink
```

Move the existing implementations rather than rewrite them. The root facade exports the actual frontend cadmath module directly. Root
modeling exports and existing `cbpf.frontend.parameters` imports retain
object identities and signatures. No root cadmath.py or dynamic alias
registry; the authored interface is `from cbpf import cadmath` or
`from cbpf import *`. The API inventory retains `cbpf.cadmath` as a
public attribute path. Direct importing of the former physical submodule
is not an additional compatibility contract. The internal tapered box imports the owning frontend module.
Update internal references to the two relocated implementation modules.
Do not add another implementation, another scalar representation or
extra compatibility modules for undocumented paths without demonstrated
consumer need. The compiler and IR are unchanged in this slice.

## Verification

- Compare moved implementations to their previous definitions, excluding
  intended import changes. Verify public exports refer to the same objects
  as their owning implementation, not wrappers.
- Retain all existing symbolic scalar, compensation, parameter edit,
  source compilation and saved-model edit cases. Preserve declaration
  tracking contexts, unit inference, expression serialization and diagnostics.
- The API generator must still enumerate all seven `cbpf.cadmath` members
  and retain their existing function contracts. Keep public symbols and
  signatures unchanged. Verify the source and installed package routes.
- Preserve the no-standalone-import memory compilation case.
- Update the existing exact static file/import allowlist and verify
  the internal frontend no longer imports the root CAD math facade.
  Keep all unrelated rules and the complete qualification inventory.
- Full Ready and permanent qualification. No new milestone or historical
  snapshot change.

## Implemented candidate

The four implementation modules were moved; expressions.py is byte-identical
to the former parameters.py. The other three differ only by their scalar
import path. Five callers were updated, one export-identity case added,
and the existing exact file/import allowlist adjusted. No runtime logic,
IR, backend commands, API contract or active milestone changed.

Draft run 48364464992 at bcd1a223 passed lint, format, types, six
architecture tests, all 1,701 unit tests, test contracts and API checks
(32.8 seconds). Earlier attempts stopped at four import-order findings
and one formatter difference; neither reached unit execution. The current
architecture document now includes six Mermaid dependency, flow and
sequence diagrams. The final exact-head/base Ready qualification and
permanent qualification remain mandatory. No geometry equivalence claim
from source-only evidence.
