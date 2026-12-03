# Change 0077 — S53 object-oriented IR ownership

Status: maintainer requested IR-first implementation 2026-12-02; internal refactor within approved architecture, no modeling API or semantic change. Depends on accepted S52. Supersedes the previous ordering of change 0076 (shared backend extraction moves to S54). #210, audit #230.

## Findings and design

S51 has 17 IR modules. shape.py is 1,397 lines, with more than 20 classes and repeated concrete type dispatch for construction, translation, authored origin, orientation, primitive support and reference points. Adding a primitive currently requires edits to unrelated branches in ShapeIR and a central _primitive_anchor_offset. sketch.py is 662 lines; ProfileIR has a useful common interface but contour, slot, Boolean and sketch ownership are still grouped. parameter_units.py walks dataclasses and dispatches units on concrete geometry types. Production Forge v0.30.1 (538faa7) has a BodyIR base and separated profiles/operations/features, but still uses centralized serialization/normalization and concrete type dispatch. Preserve established semantic contracts rather than copying the old architecture.

Use composition: ShapeIR owns one immutable geometry object plus authored placement and labels. Primitive geometry owns its exact analytical dimensions, bounds offset and authored axes. Operation nodes own their dependencies and authored intent; reference objects own selectors, not realized topology. A common interface expresses real substitutable behavior, not an empty type or universal visitor. Backend/kernel still resolve actual geometry, feasible native operations and associative references. No backend imports, native IDs, kernel assumptions or extra CAD solver in IR. Frozen dataclasses are appropriate for immutable value objects; they are not the problem.

## First implementation slice

Introduce a common PrimitiveGeometryIR contract and group the five existing 3D primitives under ir/primitives3d. Move exact analytical half-extents and authored orientation to the actual primitive objects; common anchor offset composes these values symbolically. ShapeIR delegates instead of switching on five types. Preserve public Forge API, existing internal import compatibility where needed, dataclass field order and serialized inspection values. Keep actual face lookup, composite feasibility and backend lowering outside this abstraction. Existing narrow numeric Reference.frame and AttachmentIR lowering remain explicit legacy debt for the following slice; do not make those restrictions new base-class invariants.

Further IR slices (before generic backend extraction): split shape operations (Boolean, transformations, placement, edge modifiers, holes, patterns) and sketch profile ownership into focused modules; move authored-origin dependency behavior to actual operation nodes; separate backend-dependent validation from structural invariants, review scalar unit traversal and parameter ownership. Do not equate OO with adding inheritance everywhere or creating forwarding wrappers. Review each slice and preserve behavior and accepted evidence.

## Acceptance

Full static imports and stepdown tests, no native dependencies in IR. Test primitive polymorphism, analytical symbolic bounds and orientation; preserve original anchor, transformation, serialization and native geometry tests unchanged, including exact consumer Plate after S52 is accepted. No frozen snapshot modification. Full active-step gate before dev merge. No claim that this refactor alone qualifies new geometry or resolves all composition gaps.

## Frontend ownership alignment (maintainer clarification)

S52 moves the complete Hole family to frontend/primitives3d/hole.py. S53 is an OO frontend and IR review: align source ownership with the public API domain structure, beginning with primitives, components and named features. Keep the public forge imports and Shape methods unchanged; do not mirror every documentation page into a module or introduce mixins/forwarding classes solely for navigation. Review Shape and Sketch's mixed responsibilities and separate real collaborators where justified. Align dependency and documentation tests with actual package ownership. Defer shared backend extraction until these boundaries are coherent. No broad refactor is claimed by this document.
