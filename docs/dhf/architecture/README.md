# Architecture

Start with the [software architecture](software-architecture.md) for the
current system structure, responsibilities, dependencies, execution and
model identity. It describes the implemented system, including limitations;
the functional specifications define the required product behavior.

| Need | Document |
| --- | --- |
| Understand the modeling concepts | [Modeling fundamentals](fundamentals.md) |
| Understand the actual software | [Software architecture](software-architecture.md) |
| Follow source compilation and CAD execution | [Compilation flow](software-architecture.md#22-compilation-flow), [execution flow](software-architecture.md#51-backend-execution-flow), [authored reference normalization](software-architecture.md#41-authored-reference-normalization-change-0374), [ordered parameter edits](software-architecture.md#61-ordered-parameter-edits) |
| Understand module ownership and structure debt | [Package boundaries](software-architecture.md#2-package-boundaries), [source organization program](software-architecture.md#8-source-organization-improvement-program) |
| Understand required behavior | [Functional specifications](../specifications/) |
| Verify behavior | [Verification authoring](../verification/authoring.md) and [test architecture](testing.md) |
| Understand the engineering records and website | [Traceability](traceability.md) and [documentation ownership](documentation.md) |
| Change the software | [Development workflow](development.md), [policy](development-policy.md) and [current plan](../../notes/plan.md) |

The other documents in this directory retain their existing paths pending
a separate ownership review. They are not additional descriptions of
product architecture.

Historical decisions belong to [Changes](../changes/) and [History](../history/).
The previous mixed historical architecture text remains available at its
[exact pre-review revision](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/9a0900da24c7ba1a045ec890f1c3857aa93a5851/docs/dhf/architecture/README.md).
The [S135 proposal](../../notes/proposals/s135-operation-composition.md) is
a design review, not an accepted extension of the product contract.
