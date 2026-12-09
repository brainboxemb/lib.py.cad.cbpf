---
title: "Architecture"
---

[Controlled source](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cea9b90de93b5f270f6884916324d98bcc6117f8/docs/dhf/architecture/README.md)

# Architecture

Start with the [software architecture](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cea9b90de93b5f270f6884916324d98bcc6117f8/docs/dhf/architecture/software-architecture.md) for the
current system structure, responsibilities, dependencies, execution and
model identity. It describes the implemented system, including limitations;
the functional specifications define the required product behavior.

| Need | Document |
| --- | --- |
| Understand the modeling concepts | [Modeling fundamentals](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cea9b90de93b5f270f6884916324d98bcc6117f8/docs/dhf/architecture/fundamentals.md) |
| Understand the actual software | [Software architecture](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cea9b90de93b5f270f6884916324d98bcc6117f8/docs/dhf/architecture/software-architecture.md) |
| Follow source compilation and CAD execution | [Compilation flow](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cea9b90de93b5f270f6884916324d98bcc6117f8/docs/dhf/architecture/software-architecture.md#22-compilation-flow), [execution flow](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cea9b90de93b5f270f6884916324d98bcc6117f8/docs/dhf/architecture/software-architecture.md#51-backend-execution-flow), [ordered parameter edits](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cea9b90de93b5f270f6884916324d98bcc6117f8/docs/dhf/architecture/software-architecture.md#61-ordered-parameter-edits) |
| Understand module ownership and structure debt | [Package boundaries](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cea9b90de93b5f270f6884916324d98bcc6117f8/docs/dhf/architecture/software-architecture.md#2-package-boundaries), [source organization program](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cea9b90de93b5f270f6884916324d98bcc6117f8/docs/dhf/architecture/software-architecture.md#8-source-organization-improvement-program) |
| Understand required behavior | [Functional specifications](../specifications/) |
| Verify behavior | [Verification authoring](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cea9b90de93b5f270f6884916324d98bcc6117f8/docs/dhf/verification/authoring.md) and [test architecture](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cea9b90de93b5f270f6884916324d98bcc6117f8/docs/dhf/architecture/testing.md) |
| Understand the engineering records and website | [Traceability](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cea9b90de93b5f270f6884916324d98bcc6117f8/docs/dhf/architecture/traceability.md) and [documentation ownership](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cea9b90de93b5f270f6884916324d98bcc6117f8/docs/dhf/architecture/documentation.md) |
| Change the software | [Development workflow](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cea9b90de93b5f270f6884916324d98bcc6117f8/docs/dhf/architecture/development.md), [policy](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cea9b90de93b5f270f6884916324d98bcc6117f8/docs/dhf/architecture/development-policy.md) and [current plan](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cea9b90de93b5f270f6884916324d98bcc6117f8/docs/notes/plan.md) |

The other documents in this directory retain their existing paths pending
a separate ownership review. They are not additional descriptions of
product architecture.

Historical decisions belong to [Changes](../changes/) and [History](../history/).
The previous mixed historical architecture text remains available at its
[exact pre-review revision](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/9a0900da24c7ba1a045ec890f1c3857aa93a5851/docs/dhf/architecture/README.md).
The [S135 proposal](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/cea9b90de93b5f270f6884916324d98bcc6117f8/docs/notes/proposals/s135-operation-composition.md) is
a design review, not an accepted extension of the product contract.

