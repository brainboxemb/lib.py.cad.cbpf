# Change 0243 — Direct API navigation

Maintainer-approved 2026-12-06, issue #558. P0 reader regression.

## Objective and design impact

The current Development landing describes the API Reference as "Look up a
signature" and the Cheatsheet as "Find an operation". The actual pages exist,
but the familiar names are obscured. Both shall be visible by their exact
names and reachable in one click.

- Put API Reference and Cheatsheet first on the current reader landing.
  Retain explanatory text only as secondary descriptions.
- Expose the same two names in the existing lane-local Hugo main menu when
  their generated pages exist. Do not link an unavailable page.
- Keep existing routes, content, provenance, source ownership and sidebar
  behavior. No CAD behavior, requirement semantics, history, new website
  framework or publication/merge-policy changes.
- This is a presentation correction for REQ-005, REQ-018 and REQ-025.
  Breadcrumbs and broader information architecture are separate follow-ups.

## Ordered implementation and acceptance

1. Correct the existing reader-route titles and order. Test the exact names,
   destination and order with and without optional sections.
2. Add the two existing pages to the independent lane's main menu only when
   available. Test lane isolation and an unavailable reference.
3. Exercise actual rendered lane output using the existing Pages preview.
   Check the landing and direct menu links, including their lane-local
   destinations. Run the existing independent Pages module tests and normal
   required qualification; do not bypass the merge policy.
4. After integration verify the actual Development landing and both links.
   Stable follows normal promotion; do not mutate a historical snapshot.

Status: implementation in progress; no qualification or publication claimed.
