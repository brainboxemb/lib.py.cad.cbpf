# Step0025 — Sketch support and explicit extrusion Boolean

Approved change 0049 (#121). Named planes, authored datums and native
Face support have distinct semantics. Finite extrusions preserve the
existing extent API. Through-all is explicit subtraction of a deferred
extrusion tool from its exact native support; no Depth enum or implicit cut.
