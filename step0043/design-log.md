# S43 — Hole family

Change 0066 and #197: native target-dependent hole operations; no independent cylinder cutter. First slice implements explicit absolute entry and direction, simple blind/through-all depth, and named feature intent. Native qualification pending. Added typed native counterbore, countersink and thread options; tests cover initial analytic geometry and command binding. Face placement and native qualification remain pending. Carry forward unresolved S42 items, including #179 and deferred feature mirror/groups. Preserve historical snapshots.

Run 46909278929 qualified all four absolute-entry constructors. Added face-relative YAML contract, native attached sketch point implementation and parameter-following regression; qualification pending. Explicit native direction behavior and modeled threads require further proof.

Run 46910796877: 528 unit, 51 integration and all 209 native tests passed, including attached hole and upstream height edit. Remaining gate failures were formatter, two mypy variable annotations and YAML `on` parsed as a boolean; corrected in this revision. Native modeled thread and named-feature pattern evidence still required.

Run 46911540152 passed the full active S43 gate after the static/docs repairs. Before merge, added actual feature-pattern and rotated independent-target cases, plus isolated modeled left-hand thread with runout; final evidence pending.
