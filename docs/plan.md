# Forge DEV plan

This canonical plan on main contains only unfinished work. Completed
qualification history belongs in log.md; live status belongs in GitHub.

## Current work

### Step0004 — multiple independent objects (#23)

Review change 0011 before implementation. Create an independent snapshot
from the S3 integration on dev. Prove two separate ordered boxes in
frontend/IR using the existing Model(*objects) contract, without a CAD
runtime or implicit union. Retain the single-box backend regression;
multi-object backend execution remains unsupported until S5.

Use branch-local build.yml for focused development. Review the source,
generated concepts and evidence, then require full qualification before
integration. No implementation until explicit change approval.

### Step0005 — multiple objects on a backend

After S4 acceptance, propose actual multi-object execution and identity
handling. Later feature ordering remains governed by requirements.md.

### Focused CI follow-up (#22)

Draft-PR focus has passed live qualification. Verify manual Actions
dispatch step/layer inputs after the workflow is available on main.
The shared PR preview remains full-qualification-only; any extension
to exploratory evidence requires separate review.

## Ordering

S4 review and acceptance -> S5. Promote dev to main only at an explicitly
reviewed meaningful boundary. S2/S3 source and focused CI are integrated
on dev, not yet promoted to the stable source lane. Confirm permanent
dev publication before further implementation.
