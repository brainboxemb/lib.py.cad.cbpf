# Step0006 design log — Ordered Boolean operations

Status: candidate, 2026-11-30. Design change [0020](../docs/changes/0020-ordered-booleans.md).

## Accepted decisions

- A Shape owns immutable geometry and local placement; BooleanIR retains
  left and right operand relationships. Python parentheses determine the
  authored expression tree. No additional frontend classes.
- Native lowering uses direct primitive operations or materializes a
  composite tool and combines it with the target. References in the plan
  bind to observed native identities, not predicted names.
- Forge Engine, protocol session and connector responsibilities remain
  unchanged. Scripted connector evidence is not native geometry proof.

## Temporary limitations

| ID | Limitation | Why now | Follow-up / review trigger |
| --- | --- | --- | --- |
| S6-L01 | A Boolean result must retain one surviving native body and its target identity. Newly created split bodies, empty results and replaced target identities are rejected. | Qualify the basic ordered operations without prematurely designing result collections. | [#44](https://github.com/brainboxemb/lib.py.cad.forge.DEV/issues/44): review before independent objects and Components, or earlier when an example needs it. |
| S6-L02 | Box is the only supported primitive. Connected join-only subtrees may use direct additive lowering. | Keep the first mixed-Boolean proof small. | Heterogeneous primitive use cases; reassess general disconnected union semantics with #44. |
| S6-L03 | Placement is geometric, not an independently authored native history feature. | Preserve the S5 proof. | Review explicit history and anchor/face dependencies when their use cases arrive. |

These are snapshot constraints, not permanent public API invariants.

## Open design questions — S6-L01 / #44

A Shape may realize zero, one or several disconnected solids. Native
body identity and geometric connectedness are distinct; inspect actual
SolidCraft responses before deciding the representation.

~~~python
a = Box(60, 40, 10)
b = Box(10, 50, 20)
model = a - b
~~~

Expected geometry: two disconnected solids, 10000 mm³ each (20000 mm³
total). This is a future acceptance case, not a supported S6 example.
Also review complete removal, disjoint intersection, replacement
identities and further operations on a split result.

Do not equate multi-body Boolean results with independently authored
objects or Component ownership. Carry #44 forward until a reviewed
design and native evidence resolve it.

## Qualification observations

Initial candidate run 46442783777: unit, integration, documentation and
native backend passed; static qualification failed on formatting and
type narrowing. Full acceptance still requires all gates green.
