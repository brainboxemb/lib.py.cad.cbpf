# S46 — Native basic 3D primitives

Maintainer approved 2026-12-02. Based on accepted S45 24400e45. YAML-first contracts precede implementation. Cone uses exact oriented support intervals; Torus uses ring extents. Native primitive commands and existing Shape history, no approximation. Relative references deferred to #210; no changes to historical steps.

Additional acceptance coverage for the previously agreed existing Shape operations: native join/intersect with known contained geometry, copy inside a component, mirror and linear patterns for both primitives, and file/memory contract parity. The GitHub Actions event queue is delayed; these assertions remain unqualified until an actual full current-head run completes. No change to frozen S45 or lower acceptance thresholds.
