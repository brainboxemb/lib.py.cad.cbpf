# Change 0306 — Restore SCPF-style landing pages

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

## First implementation evidence and visual review

PR #658 head 341f7787459073bc4117a8f11f6e58b171121b58. Pages run
48014107968 and required qualification run 48014107971 passed, as did
independent history verification 48014107978. The current-template job
reported eight tests including the six homepage cases, 175 API destinations,
24 detailed pages, 281 verification rows and 24 family routes. Browser
artifact 16147520236 contains 12 actual landing screenshots; all three
lane alignment and viewport overflow assertions passed.

Downloaded and visually reviewed CBPF desktop and mobile screenshots.
Compared with SCPF actual layout-evidence artifact 16007413143 (December 6);
the same blue hero, outer alignment and responsive gutters are recognizable.
SCPF exposes primary reader actions in its hero, so add the existing
API Reference, Cheatsheet and Examples destinations as conditional native
Hugo links. Preserve the separate CBPF publication panel and exact
revision facts; no false retirement notice, release or backend claim.
Review the final rendered actions again.

DEV advanced through #653 to 0309054d7b38b6d3f1d3857d19b9366d9ce94ad2.
Its Change 0302 occupied the same number; #657 independently reserved
0304. This record uses 0306 to keep both candidates distinct.
The two PRs' changed file sets are disjoint. Refresh the work branch against
that DEV tip, preserving #653 unchanged. Fresh qualification and browser
checks remain required for the revised candidate.

## Revised candidate evidence

Head a594ed81 passed Pages 48016814899, primary qualification
48016814935, all eight independently selected module jobs and History
48016814845. The Pages owner suite reports 227 passed, 11 skipped.
Downloaded artifact 16147674864 and visually checked the actual revised
desktop/mobile hero; all 12 screenshots and the alignment, overflow and
conditional quick-start link assertions passed. The independent HTML
artifact 16148577148 confirms the exact main/dev route prefixes and no
quick-start links for TEST.

Visual review identified an almost invisible mobile hamburger in the
light screenshot and different navbar typography between themes. Apply
only landing-scoped consistent font weights/sizes and explicit menu
color, and verify computed color before screenshots. No new feature or
CAD change.

DEV moved to 6c91a60ba2427c987c24ddbee93674114a1edaef through #659,
which changes only its existing Change 0302 Markdown record. Refresh
against that exact base without overwriting #659. Do not reuse stale
qualification as a merge gate. Final candidate remains subject to fresh
primary and Pages checks before governed integration.
