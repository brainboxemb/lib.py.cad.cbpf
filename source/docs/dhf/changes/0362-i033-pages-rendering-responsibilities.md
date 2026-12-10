# Change 0362 — Pages rendering responsibilities

Issue #795; parent #374. Baseline DEV 0f25d5ce. Independent of I031/I032.

## Audit and design

The 2192-line generator combines lane selection and Git evidence reading
with Markdown API navigation, family specification views and verification
matrices. History bootstrap and append import this entire module merely
to escape a table cell or write a page. Split the rendering functions
according to these existing responsibilities, not by arbitrary file size.

- Keep SiteGenerator, source identity, lane/history selection, artifact
  links and evidence matching in generator.py.
- Put API reference, guide, category and reader-route presentation in
  api_pages.py. It consumes normalized data and calls the family renderer.
- Put family specification and verification matrix rendering in
  specification_pages.py.
- Put the three existing Markdown helpers in markdown.py; both history
  modules import only the helper they use.

Keep all four within the existing Pages distribution. No new dependency,
wrapper, rendering algorithm, route, evidence schema or public contract.
Current Hugo versus historical Markdown choices remain unchanged.

## Ordered acceptance

1. Extract the existing functions and update all direct consumers/tests,
   including preview, historical rendering and evidence tests. Compare
   original and moved bodies with normalized function names and docstrings.
2. Keep exact existing Markdown, links, source/build SHA checks and
   template selection. Exercise existing current and legacy API, family,
   matrix, history and homepage contract tests.
3. Run Pages module qualification, reader and actual browser checks, then
   full Ready qualification on current DEV before integration. Read-only
   PR proof must not publish or alter any accepted historical snapshot.
