# Change 0019 — Image-first model results

Status: maintainer requested 2026-11-30; issue #38.

Present each example as a single readable result group, immediately after
the qualification summary. Put cases with native preview.png first;
display each real screenshot before other evidence. Use human-readable
example titles and concise verification summaries from actual evidence.
Link the original preview, model source, native model, IR, execution,
verification, diagnostic and session artifacts at their immutable
revisions. Match stub_<case> evidence to the corresponding example
without labeling it native. Do not invent previews for IR-only or
diagnostic cases. Keep full raw evidence links and test results below.
Render the same grouping for stable, development and candidate lanes.
Never substitute current source for unavailable qualified source.

REQ-008/025: presentation only; no CAD execution, model or snapshot
changes. Test model ordering, image placement, artifact ownership,
stub grouping, missing previews and candidate provenance. Publish the
shared generator via main and reconcile dev without source promotion.
