# Change 0022 — Model source in PR preview

Status: requested 2026-11-30, issue #46.

Render the tested Python model under each native preview in every lane.
For PR evidence, resolve the exact merge revision recorded by the owner
and manifest; if missing locally, fetch the PR merge ref as Git data
without checkout or execution and verify its identity. If the merge
ref moved or the revision is unavailable, show an explicit notice and
omit source rather than substituting a newer model. Keep fenced source
rendering, immutable links and the trusted main renderer. Add a link
to the step design log when present. No CAD or snapshot changes.

REQ-008/025: source and geometry evidence must refer to the same
revision; test matching and mismatched candidate revisions, missing
source, safe code rendering and candidate fetch without checkout.
