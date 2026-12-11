# Step0139 — Feature pattern recovery (Draft)

[Change 0404](changes/0404-feature-pattern-recovery.md), issue #939,
candidate PR #941. S138 remains the last accepted modeling milestone.
This summary describes the proposed implementation, not an accepted
release or archive.

## Design

Reuse the existing applied-operation identity, receiver history and
SolidCraft feature-pattern commands. Support immediate chamfer and
fillet repetition, selected hole/modifier groups in timeline order,
and feature-instance omission in all four pattern modes. Keep neutral geometry
and source selection independent of the CAD backend. Preserve
existing single-source serialization and body-pattern behavior.

Reuse the named operation selector for an unsuppressed Hole and its
top rim, including after a feature pattern if the original rim
survives. Retain the exact shared path sketch identity during
one receiver execution. Do not introduce a coordinate-based
selection fallback or separate feature-pattern architecture.

## Production comparison

Pinned SCPF stable bd9f4a4749c72be115eec78637ebf75667770cb1.
Preserve existing single-source use and grouped rectangular/circular
source selection. CBPF also supports its existing independent
linear/path methods, exact receiver references, rectangular grid
alignment and initial physical-position suppression. Path groups and
feature-instance omission are candidate CBPF extensions beyond the
reviewed production pattern interface. Existing models do not
require migration; new source sequences and omission need the
candidate library. Production Forge is unchanged.

## Limits and deferred work

Ordinary-solid feature omission is required in all four modes.
Body and sheet omission remain excluded. See Change 0404 for the
initial index and saved-edit behavior. Each grouped application must
produce one feature on the receiver; additive joins retain the
existing immediate rectangular subset. General cut-edge lineage,
arbitrary histories, copied bodies, Boss patterns and grouped
multi-command operations remain outside the qualified scope.

The full-size worktop is an Extended library regression, not
approval of the catalog's physical bevel dimension or model change.
Actual consumer adoption remains separate (#939, catalog #286).

## Qualification

Draft revision 2996f6ed passed the full primary suite in run
48809362247: 1,437 unit, 475 source integration, 606 SolidCraft
and 538 tooling tests, with four affected independent modules.
The prior worktop witness passed run 48806173550. A later source
review repaired an additive group eligibility gap and added
neutral planning and rejection tests; requalify the new revision
before Ready. No permanent S139 evidence, accepted snapshot or
catalog version pin exists yet.
