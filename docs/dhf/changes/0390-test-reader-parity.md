# Change 0390 — Shared TEST reader parity

Refs #868, #656, #563, #845, Change 0245. Maintainer approval 2026-12-10.
Development baseline `c486ff46e73de2407034df0b78577f2b2660f897`.

## Objective and design impact

The shared TEST lane currently renders candidate API evidence through the historical presentation mode. Restore the already approved current reader mode, including standalone calls, receiver-qualified methods, one page title and compact API/cheatsheet links. Keep the candidate's tested source, qualification and exact evidence, existing step-scoped paths, the stale warning and the trusted MAIN publication boundary. Preserve historical rendering and archived evidence.

Expose existing candidate API, cheatsheet, guide and specification destinations on the homepage, before publication information. Use the existing route cards and quick-start actions; do not claim absent Examples or Workspace routes. The unclaimed or waiting homepage must not advertise unavailable content. No modeling behavior, qualification gate, workflow authorization or generated-branch changes.

## Ordered work and acceptance

1. Reuse the current API rendering mode for candidate steps only. Check actual generator output against the current reader output from identical canonical records, with historical output unchanged.
2. Reuse existing reader navigation for candidate destinations. Check available and unavailable TEST homepages in the existing generator and Hugo checks; preserve candidate qualification and revision information.
3. Run existing Pages qualification and rendered browser checks; inspect the actual isolated TEST output, including Primitives 3D and 2D and the homepage. Preserve all prior evidence and links. Review any missing optional reader features separately.
4. Integrate through the existing owner-authorized merge policy. The live TEST renderer is trusted MAIN, so a reviewed stable promotion or separately approved trusted-renderer release is required before this change can affect the shared website. Reconcile the current claim and verify the actual published HTML before declaring completion.

Status: implementation in progress; no qualification or live publication claimed.

## Proposed MAIN release (#871)

MAIN remains at step0125. Apply only the equivalent Pages correction to its existing module layout; do not promote the DEV step0136 product or unrelated infrastructure. Require MAIN-targeted qualification, actual TEST render and owner review before activation. Preserve the #846 claim and publish through the existing trusted workflow. No product release or live publication is authorized by this draft.
