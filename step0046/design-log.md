# S46 — Native basic 3D primitives

Maintainer approved 2026-12-02. Based on accepted S45 24400e45. YAML-first contracts precede implementation. Cone uses exact oriented support intervals; Torus uses ring extents. Native primitive commands and existing Shape history, no approximation. Relative references deferred to #210; no changes to historical steps.

Additional acceptance coverage for the previously agreed existing Shape operations: native join/intersect with known contained geometry, copy inside a component, mirror and linear patterns for both primitives, and file/memory contract parity. The GitHub Actions event queue is delayed; these assertions remain unqualified until an actual full current-head run completes. No change to frozen S45 or lower acceptance thresholds.

Maintainer approved round size alternatives on 2026-12-02. YAML and exact-equivalence fixtures precede frontend normalization. Sphere(10) and Sphere(radius=10) remain radius 10; r=10/d=20 are additional equivalent forms. Circle2D/Cylinder d or r, Cone independent base/top alternatives (omitted top=0); all conflict checks occur in model_definition. Canonical IR dimensions and backend commands are unchanged. Add negative, symbolic, and five saved-native-edit regressions. S47/S48 inherit the accepted S46 implementation later. Qualification still pending; Actions event processing is delayed.
