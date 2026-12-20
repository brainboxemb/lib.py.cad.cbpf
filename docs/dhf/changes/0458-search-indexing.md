# Change 0458 — Exclude non-production CBPF documentation from Google Search

| Item | Value |
| --- | --- |
| Status | Approved scope; verification pending |
| Decision | Maintainer request, 2026-12-20 |
| Issue | [#1147](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/1147) |
| Base DEV revision | `28218f459fd9ce18d924a644c13a6a0638bb63b9` |
| Dependencies | Existing Hextra 0.13.0 and independent Pages rendering; central sitemap PR brainboxemb/brainboxemb.github.io#12 |

## Objective and current behaviour

The stable CBPF documentation should be eligible for Google Search. Published DEV and TEST landing pages currently emit the theme's index, follow metadata. Although the central sitemap lists only MAIN routes, Google can discover the other routes through ordinary links.

## Required behaviour

| ID | Requirement | Verification and expected result |
| --- | --- | --- |
| R1 | MAIN pages remain indexable with the existing canonical URLs and sitemap. | Render stable home, documentation and history routes; the Googlebot noindex directive is absent. |
| R2 | DEV and TEST documentation, including development history, must emit a Googlebot noindex, follow directive. | Render the shared Hugo partial on each lane and a nested page; one directive on every nonproduction fixture. Audit actual lane landing pages during the existing render. |
| R3 | Legacy TEST and history redirects must remain navigable and must not be indexed as standalone pages. | Extend existing redirect tests to check the directive, target and query/fragment preservation. |
| R4 | Local site search, independent publication, product API, CAD evidence and MAIN sitemap membership remain unchanged. | Existing Pages tests and render audits pass; review the source diff and published sitemap. |

## Design impact

The shared Hugo layout is copied into current and history projects by the existing staging function. Add the Hextra head-end hook there, selecting the nonproduction URL prefixes from the page permalink. The specific Googlebot directive takes precedence for Google without replacing the theme's canonical metadata. The two existing manually generated redirect paths emit the same directive. No new workflow or application dependency is introduced.

## Ordered checkpoints

1. Add the shared hook and explicit redirect metadata.
2. Add focused render and redirect tests; validate actual rendered landing pages using the existing Pages renderer.
3. Review exact-head software and Pages results through the current DEV policy. Coordinate with the ongoing CI workflow separation (#1140); do not bypass required gates.
4. Integrate and verify the DEV/TEST output and unchanged MAIN sitemap. MAIN promotion is a separate maintainer decision.

## Non-scope and rollback

No modeling or runtime changes, no edits to generated branches, no new CI workflow, no new external service, and no Search Console submission. Other search engines and historical MAIN content are not changed by the Googlebot-specific rule; compatibility redirects are not standalone search results. Revert the bounded source changes using the established merge policy if rendering or publication fails.

Public HTTP fetch could not be verified using the available web tool; generated HTML and deployment evidence will be distinguished from actual Google indexing.
