# Change 0302 — Restore SCPF-style landing pages

Refs #656, maintainer request 2026-12-08. Independent Pages work on dev,
based on 6f4e72cf63fd227087a2be6ff56c1777c420b137. No modeling step.

## Objective and design impact

Restore the blue hero, compact qualification information and consistent
header/content alignment of SCPF. Reference the production SCPF
`site/layouts/home.html` and `site/assets/css/custom.css` (main
92a32a8d08ae7dd50579a19f72edfaf21c3ce5f9). The red SCPF retirement notice
does not apply to the active CBPF project.

Keep Hextra, current/history separation, exact revision projection,
conditional reader routes and independently published stable/dev/test
lanes. No CAD behavior, requirement, runtime, qualification gate or
production SCPF source changes. The test lane is candidate evidence only.

## Ordered work and acceptance

1. Use a current-only native home template and the existing palette.
   Match the navbar's 1080px shell and mobile gutters; keep one H1.
   Keep the qualification facts in the existing generator and render them
   in a compact panel using a scoped shortcode, not copied metadata.
2. Keep the existing API Reference, Cheatsheet, Examples and Workspace
   routes and exact evidence links. Preserve missing-evidence messages;
   neither a source tip nor a PR result implies accepted qualification.
3. Add focused generator and rendered-home tests for stable, dev and test,
   including missing evidence. Use the existing Pages-only candidate
   build and browser checks; inspect desktop/mobile light/dark screenshots
   and compare with SCPF. No new CAD run needed for visual acceptance.
4. Integrate only through the existing merge policy after exact-head
   required checks and visual review; do not claim the shared test slot
   without coordination. Stable promotion remains a separate decision.

Status: approved scope, implementation and evidence pending.
