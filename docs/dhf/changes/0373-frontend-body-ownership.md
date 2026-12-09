# Change 0373 — Common frontend body ownership

Issue #833, part of #809. Ordinary internal organization following A02.
No change to the active milestone or public modeling capabilities.
Implementation requires permanent acceptance of A02 #830.

## Design

The existing Shape class is a common body facade, not a primitive.
It accepts immutable neutral ShapeIR and coordinates authored ownership,
placement, composition, presentation, reference resolution, patterns,
edge modification and sheet forming. Move the one class from
frontend/primitives3d/shape.py to frontend/bodies/shape.py. Do not extract
method implementations, change geometry, introduce mixins, or add an
operation registry in this first slice.

```mermaid
flowchart TD
    Primitive["Primitive constructors"] --> Body["bodies/shape.py: Shape"]
    Sketch["Sketch / loft authoring"] --> Body
    Component["Component authoring"] --> Body
    Compiler["Compilation"] --> Body
    Body --> Operand["Existing Operand / Application protocol"]
    Body --> Owner["Authoring ownership and registration"]
    Body --> IR["Neutral ShapeIR and operation intent"]
    Operand --> IR
```

The existing concrete Hole and PlasticFeature class imports in Shape are
annotation-only. Postponed annotations already apply. Move these into
the type-checking block rather than introduce a runtime dependency on
the primitive package initializer. Check documentation extraction and
supported runtime signature usage. A primitive constructor may depend
on the common body facade, not vice versa. Preserve the existing
primitive package's class export as a direct reference if required;
there is no old shape.py forwarding module, duplicate class or dynamic
module alias. Do not change the public Hole authoring category.

## Verification checkpoints

1. Confirm A02 permanent acceptance and current DEV. Inspect actual
   product, test, API bindings and documentation imports. Source inventory
   identifies 14 existing product callers; default-branch searches of
   external consumers do not establish absence on every branch.
2. Relocate the class and adjust existing imports, exact architecture
   inventory, api-bindings.yml and api-concepts.yml owner paths. Preserve
   operation IDs, signatures, parameters, examples and test identities.
3. Compare all class method bodies against the old owner. Verify one
   class identity through existing constructor routes. Fresh-process
   import, source compilation and actual operand composition must pass.
   Preserve embedded source-only compilation without standalone imports.
4. Verify generated public API inventory, source-based Griffe extraction
   and existing neutral geometry/registration evidence. Preserve runtime
   annotation behavior where it is an established supported contract.
5. Update the existing software-architecture document, including the
   actual dependency direction and source links. Run draft feedback,
   full exact-head/base Ready qualification and permanent qualification.
   No historical snapshot changes.

This is preparation only. Later responsibility extraction requires
a separate bounded design review using actual dependencies and
independent behavior preservation evidence.
