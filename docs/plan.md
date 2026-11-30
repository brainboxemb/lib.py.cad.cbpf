# Forge DEV plan

This canonical plan on main contains only unfinished work. Completed
qualification history belongs in log.md; live status belongs in GitHub.

## Current work

### Step0002 infrastructure closeout (#16)

The S2 library is qualified on dev. Complete the shared PR evidence lane
(build/pr, Pages /pr/), including live ownership, candidate qualification
publication, release/conflict behavior and synchronization to dev.
Keep the stable library lane unchanged until a reviewed grouped promotion.

### Step0003 — selectable stub backend (#17)

Prepare the change proposal for a separately installable snapshot based on
the accepted S2 source. Preserve Forge().configure_backend(backend) and
the explicit session lifecycle. Select a stub or SolidCraft through the
same library contract and thin CLI. Prove deterministic stub operations
without any CAD runtime, and clearly distinguish simulated results from
observed CAD geometry. Review the proposal before implementation.

### Step0004 — multiple independent objects

After S3 acceptance, propose two independent boxes in one neutral model.
Prove frontend-only operation without CAD runtime or implicit union.

### Step0005 — multiple objects on a backend

After S4 acceptance, propose actual multi-object execution and identity
handling. Later feature ordering remains governed by requirements.md.

## Ordering

S2 infrastructure closeout -> S3 acceptance -> S4 acceptance -> S5.
Promote dev to main only at an explicitly reviewed meaningful boundary.
