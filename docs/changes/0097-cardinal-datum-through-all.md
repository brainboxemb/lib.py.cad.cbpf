# Change 0097 — same-owner cardinal datum through-all cuts (#307)

Maintainer requested a separate priority repair step 2026-12-03: S73 after Shell, before open paths/arcs. Preserve frozen snapshots and shift only unaccepted reservations. Existing #308 Tube preparation becomes S76.

## Problem and intended behavior

Simple MFT worktop migration catalog #369 at S70 fails in ExtrudeIR before native execution when plane=board.top is followed by sketch.extrude(through_all=True). The explicit board.face(Faces.TOP) workaround succeeds in model definition. #121 deliberately separates Reference (authored datum) and Face (actual topology); do not change their global meanings.

Target the concise same-owner cardinal-datum subtraction spelling. Inspect exact receiver ownership, require an outward cardinal normal and native inward through-all cut. Existing Face behavior remains. Candidate implementation: resolve the cardinal datum into a uniquely qualified supporting native face only for this through-all operation, without rewriting the sketch's authored datum generally; verify local frame/origin equivalence, including signed and transformed owners where supported. Prefer an associative native datum-plane cut if proven equivalent. Do not select a convenient but geometrically different face, freeze the support height, or lower through-all into a fixed-depth cutter. Fail clearly when support is ambiguous, missing or different from the datum. Preserve all existing finite extrusions, on/attach/align, and Reference/Face contracts. Priority and repair intent approved; exact resolution mechanism must be qualified; no broad public API redesign.

## Acceptance

- Reproduce issue #307 on predecessor; minimal top/bottom Box cases and actual catalog #369 worktop including grid profile selection.
- Compare explicit Face and cardinal datum forms: same final solid, native feature target/direction and intended sketch frame; save/reopen and independent thickness edits, translated/rotated/post-cut owners where qualified.
- Reject noncardinal, foreign receiver, ambiguous/missing support, standalone/join/intersection and invalid extent arguments before unsafe execution. If a datum cannot be safely resolved, recommend explicit face where appropriate.
- Unit/IR, native regression, docs and full exact-head/permanent qualification. No production or consumer repository edits in this step.
