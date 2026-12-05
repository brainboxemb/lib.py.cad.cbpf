# RenderDetail shared authoring enum (#500)

Maintainer-approved 2026-12-05, 19:46 CET. CAD consumer #462 / PR #463.
This is a small independently reviewable product patch for the active modeling
owner to integrate at a compatible milestone boundary. Do not merge this draft
onto the frozen S99 source or publish a replacement snapshot. S100 #496 owns
the active implementation, change numbering and acceptance/archive boundary.

## Public contract

```python
from forge import Box, RenderDetail, component

@component
class PurchasedPart:
    render_detail = RenderDetail.BASIC

    def build(self):
        Box(20, 10, 5)
        if self.render_detail == RenderDetail.DETAILED:
            Box(2, 2, 1).move(x=5, z=3)

model = PurchasedPart(render_detail=RenderDetail.DETAILED)
```

A shared enum with exactly BASIC="basic" and DETAILED="detailed". The model
author chooses the geometry, materials (if applicable), and detail level;
the enum does not imply automatic simplification, viewport rendering,
a fixed default for all components, or native live configuration. Preserve
ordinary enum behavior in the root parameter binder: no native numeric
parameter and no IR/backend type change. Both levels keep one component
definition class and a consistent authoring frame; linked occurrences share
the selected definition. No new manager, renderer, or backend command.

## Design impact and parity

Production Forge main 538faa7e999b5b40c111d1a7c105bbceb15c7ce5 has no shared
RenderDetail symbol (source search); this is an additive DEV convention,
not a parity restoration. Existing ordinary Enum support from S63 is reused
unchanged. REQ-001/002/005/016/018/021 remain the relevant contracts. No
backend dependencies, schema, native geometry algorithm or runtime changes.

## Ordered work and checkpoints

1. Record approved public contract and integration boundary (this note).
2. Add immutable shared enum and public export, canonical API value contract.
3. Exercise real public authoring for both values, independent geometry
   selection, no native enum parameter, shared linked occurrence identity.
   Run static, unit, source integration and API/docs checks on this candidate.
4. Hand off this bounded patch to S100 modeling owner for numbered change,
   combined exact-head primary/native qualification and normal policy merge,
   permanent qualification and archive. Do not advance step.txt here.
5. CAD consumes only an accepted exact Forge commit and runs independent
   #462 full catalog checks. Do not use a duplicate consumer enum.
