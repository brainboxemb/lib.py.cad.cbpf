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

## Consolidated P0 breadcrumb correction — #561

The maintainer also reported missing breadcrumb navigation. Inspection of the
published HTML confirmed that the generic Hextra list and single layouts
disable breadcrumbs by default. The native Hextra breadcrumb also omits the
home page. Enable the existing page parameter through the current site's
Hugo cascade. Override only the theme breadcrumb partial to render the
actual clickable ancestors, including the lane root, with the current page
identified separately. Use the existing shared palette and wrapping layout;
do not change the history project's configuration or renderer.

The first candidate's independent Pages module tests passed. Static
qualification rejected one import formatting issue, and actual lane
rendering rejected the missing canonical trailing slash on the menu links.
Correct both issues and batch the independently approved breadcrumb fix
into the same qualification retry instead of a separate full CAD run.
The actual lane audit additionally checks the root, API category and Box
specification hierarchy. No gates are waived and no model evidence changed.

## Candidate evidence

- First candidate `95067dc2`: independent Pages module run 47673108158
  passed; static import formatting rejected, and actual lane rendering
  run 47673108183 rejected the noncanonical menu paths.
- Consolidated candidate `fa27091b`: independent Pages module run
  47673709339 passed, and complete Pages run 47673709250 passed, including
  actual independently rendered main, dev and test lanes and the new
  direct menu/breadcrumb audit. The required full primary run 47673709360
  passed lint but rejected two Python files on formatting; native
  execution was not performed, and downstream evidence validation
  correctly did not report native support as observed. Apply the exact
  formatter diff without changing the audited behavior; rerun required
  qualification at the resulting head. No merge or publication yet.
