# Forge fundamentals

Forge describes **CAD intent in Python**. A modeling script is not a
sequence of backend API calls. The frontend creates neutral geometry
and operation intent; the engine executes it only when requested.
Measured topology, CAD models, drawings and runtime handles belong to the backend.

## Learn from one executable example

Read [parametric bottom box](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b53c1d8db3cbbf7697685a9c7db4e7e1a3c08f56/examples/parametric_bottom_box/model.py).
It declares three independent dimensions, constructs a Box, and places
its bottom datum at the origin. A script need not assign a variable
called model: the loader collects the final unconsumed roots.
For the next modeling task, see the [shape placement and composition specification](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b53c1d8db3cbbf7697685a9c7db4e7e1a3c08f56/docs/dhf/specifications/features/shape-composition.yml).
The [model authoring guide](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b53c1d8db3cbbf7697685a9c7db4e7e1a3c08f56/docs/dhf/model-authoring.md) explains
selection of explicit roots, functions, components and instances.

| Concept | Meaning for a developer |
| --- | --- |
| Shape / sketch | Author geometry and operations; construction does not create geometry in a CAD system. |
| Component / instance / assembly | Reusable geometry definition, placed occurrence and grouped occurrences. Do not confuse definition identity with placement. |
| Parameter | An independent editable input, or an explicitly named dependent expression. Derived arithmetic normally stays associative without a new input name. |
| Units | Canonical geometry is mm and degrees; declared unit intent and dimensional consistency are validated. |
| Datum / anchor | A bounds anchor selects a fixed point of the bounds; a named reference belongs to a particular shape. |
| IR | Immutable backend-neutral intent and typed dependencies; JSON is an inspection representation, not the CAD system's command protocol. |
| Measurement | An independent observed result, not a second copy of the input or an assumed success. |

## Development implications

- Preserve user-facing modeling semantics and the public contract.
- Keep symbolic dependency intent until the responsible layer resolves it;
  an explicit numeric snapshot is not a parameter edit in a saved CAD model.
- Prefer local shape operations before positioning and combining when
  modeling intent allows; do not infer CAD topology from frontend names.
- Test the public intent, neutral representation and measured CAD geometry at
  their respective boundaries. Avoid proving the translator with its own
  output as the expected value.

Next read the [architecture orientation](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b53c1d8db3cbbf7697685a9c7db4e7e1a3c08f56/docs/dhf/architecture/orientation.md) for ownership and
dependency direction, then the [developer workflow](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b53c1d8db3cbbf7697685a9c7db4e7e1a3c08f56/docs/dhf/architecture/development.md).
This orientation is not a second public API specification; use the
current [model authoring guide](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/b53c1d8db3cbbf7697685a9c7db4e7e1a3c08f56/docs/dhf/model-authoring.md),
[API](https://github.com/brainboxemb/lib.py.cad.cbpf/tree/b53c1d8db3cbbf7697685a9c7db4e7e1a3c08f56/api) and relevant formal contracts for exact behavior.
