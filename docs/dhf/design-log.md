# Step0155 — Selected-face Draft (Accepted)

[Change 0423](changes/0423-selected-face-draft.md), #999.
S154 permanent and immutable snapshot verified; Extended passed.

## Design

Add one receiver-preserving Draft operation with an explicit neutral
plane and selected cardinal planar faces. Preserve angle and plane
expressions, use the existing exact face resolver and construction plane
binding, delegate solid geometry to SolidCraft. Pinned SCPF
bd9f4a4749c72be115eec78637ebf75667770cb1 has taper but no selected-face
Draft method. Additive public API; no existing method or default changes.
Raw point selection can draft more than one face at a boundary; exact
inclined contour side selection and applied Boolean repeat eligibility
remain separate review items. No consumer or production SCPF changes.

## Verification

Public/IR validation, exact command and same-receiver contract, independent
volume and section checks including angle, source dimensions and translated
neutral plane edits. Full Ready checks, permanent evidence and immutable
archive verified. Permanent primary 49081606742 passed; exact snapshot
719e993bf06b50774667be893ee8f46449a2bc4e. See the [S155 review](history/reviews/step0155-selected-face-draft.md).
