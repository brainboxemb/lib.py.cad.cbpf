# Change 0011 — Step0004 multiple independent objects

Status: proposed; explicit maintainer approval required. Issue #23.
Baseline: S3 integrated into dev by PR #21 at 2e2df1a.

## Public example

~~~python
from forge import Box, Model

model = Model(Box(60, 40, 10), Box(20, 10, 5))
~~~

Two separate ordered geometry intents, each centered in XY with base Z=0.
Overlap is intentional at this phase: no placement or implicit union.
The existing Model(*objects) already converts each Shape to an ordered
ModelIR.objects tuple. Prove the existing design; do not add abstraction
or make unnecessary library changes.

## Scope and evidence

Copy S3 into independently installable step0004. Keep earlier snapshots
unchanged. Retain the single-box sample and inherited backend regression.
Add a real two-box model.py, clean installed frontend-only integration,
unit checks for order, separate values and equal-sized objects without
deduplication. No concrete backend imports during frontend proof.
Both backends still reject multi-object execution explicitly before any
geometry operation; prove this with cheap adapter tests. Real single-box
regression remains part of final acceptance, not the two-box proof.

Record IR at examples/two_boxes/ir.json. Link the Model concept to this
executable example and evidence; retain the distinct single-box observed
and simulated evidence. Generalize evidence link rendering only if
required for the new path.

Use root build.yml for focused development (static, unit, integration,
docs); remove before full acceptance. No placement, names, occurrence
IDs, CSG, new registry, or orchestration. Multi-object backend execution
and identity handling belong to S5.

Acceptance: REQ-009 proven, no new frontend/IR dependency, no runtime
started for two-box integration, explicit unsupported-backend behavior,
generated API/concepts and reviewed full regression.
