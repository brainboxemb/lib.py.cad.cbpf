# Change 0308 — Homepage navigation before publication information

Refs #656, maintainer feedback 2026-12-08; follow-up to Change 0306.

## Scope and acceptance

Move publication information below the Documentation navigation cards on
stable and development homepages, including when no qualified cards exist.
Keep candidate evidence presentation and all revision facts unchanged.
Restore the original red development warning above the blue hero on all
current lane homepages, using the original SCPF text from
02511eaa57d4129a3f90bad327ce5373651decc8
(site/layouts/partials/cad/development-warning.html), changing only the
project name to CBPF. Stable denotes a qualified baseline, not a
production-readiness guarantee. Do not copy the newer SCPF retirement notice.
No changes to other page layouts, historical evidence, API or CAD runtime.

Verify the warning text, single warning before hero, reader cards before
publication information and responsive alignment in the existing homepage
render and browser checks. Integrate by normal merge policy; no new
qualification framework. Status: implementation pending.
