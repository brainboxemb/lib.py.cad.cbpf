# Change Request 0479 — Repeat positioned applied sketch extrusions

Status: approved 2027-01-02, S0196, issue #1206.

## Objective

The Split Clamp Block needs a finite cut starting at an editable offset and
a mirror of that applied cut. S0195 accepts a construction-plane start but
rejects the equivalent scalar start offset and positioned sketch because
the cut is lowered to a separate tool and Combine. The maintainer requests
a correction, not an auxiliary plane or hard-coded geometry.

## Design and impact

R1–R6 are closed within their recorded scopes. This is a bounded functional
correction of the applied extrusion planning introduced in S0194/S0195,
not another architecture program. Reuse the same receiver-bound extrusion
path for ordinary finite sketch extrusions selected for repetition, with
join and cut treated consistently. In booleans.py the existing direct
repeat branch only admits joins and excludes extended extents; retain the
existing reference extent branch and allow the scalar start offset for
ordinary finite sources selected alone by a feature mirror. Preserve the
established complete offset join/cut group and pattern histories: their
SolidCraft Combine spans have separate acceptance evidence. The copy plan
already records repeat source identities; record single-source mirror
membership there, independently of geometry. This is a bounded compatibility
boundary, not another geometry-specific translator. Do not select by sketch entity
type. The existing ExtrudeTranslator already preserves the offset and
profile selection, and the existing repeat planner verifies exact
receiver-bound command spans. Do not widen consuming Combine eligibility.
Preserve separate-tool planning when ownership, placement, presentation,
copy or sheet restrictions require it. No frontend or IR API change,
runtime upgrade, standalone multibody support, or MitCAD expansion.
Production Forge v0.30.3 remains independent; no production change or
unverified compatibility claim. Edge selection issue #1205 is separate.

## Acceptance and order

1. Reserve this change and step, then consolidate the duplicate direct
   detached extrusion planning paths. Preserve existing non-repeated
   single-profile tools, reference extents and sheet behavior.
2. Neutral planning tests for a single closed profile, positioned sketch
   and scalar start offset, exact applied extrusion and feature mirror.
   Check symbolic offset and length, unchanged receiver, no separate
   tool or construction-plane start. Retain all existing scope tests.
3. SolidCraft public-chain tests for equivalent positioned and offset
   cuts and joins, mirror about XZ, independently check volume, bounds
   and positions of both repeated features after saved edits and reopen.
   No geometry tolerance relaxation.
4. Review the source diff and existing repeat cases; full Ready,
   permanent and Extended verification, immutable snapshot; only then
   use the accepted snapshot for catalog #693. No MAIN promotion.

