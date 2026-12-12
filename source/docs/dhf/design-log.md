# Step0142 — Direct applied feature mirror (Draft)

[Change 0408](changes/0408-direct-applied-feature-mirror.md), issues #946 and #947.
S141 accepted at 3d7975a7; permanent primary run 48966125455 and the
identical-tree snapshot at af9f56bd were verified.

## Design

Keep the existing whole-body mirror and add keyword-only applied feature
selection. Reuse S141's exact selection and offset helpers, shared
receiver-history span resolution and the existing observed feature ledger.
FeatureMirrorIR retains same-receiver continuity, owner-local plane,
canonical operation references and original history. No new body is
created by the feature mirror.

## Production comparison

Pinned SCPF stable bd9f4a4749c72be115eec78637ebf75667770cb1 exposes
rectangular/circular feature selection but not this public mirror contract.
Existing public pattern and body mirror signatures remain compatible.
Production Forge is unchanged; no consumer migration required.

## Limits and verification

Direct single-command applied cuts and associated edge modifiers only.
Recursive repeat sources and multi-command/additive spans remain separate
S143/S144. Keep the existing test infrastructure. Controlled responses
and independent CAD geometry tests are prepared; execution evidence pending.
