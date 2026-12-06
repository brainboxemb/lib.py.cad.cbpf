# Step0113 — Standard physical operations on sheet metal

Change 0261 / #413; maintainer clarification 2026-12-06 19:54 UTC.
Accepted predecessor S112 source 33de6e39 and immutable snapshot
4bc0de06 (identical tree); permanent and extended checks passed.
Reuse ordinary Hole and CounterboreHole, direct Cylinder cut and
finite sketch extrusion cut before/after forming. Keep exact native
sheet receiver, rule, ownership, flat pattern and parameter edits.
No separate public API or synthetic solid geometry. Retain the S109
exact flat through-cut feature pattern restriction. Native qualification
will determine remaining combinations and flat-pattern representation
limits; do not claim support for unobserved variants.
