# Change 0201 — Solid Modeling specification chapter pilot

Maintainer direction 2026-12-05: API reference reads well in separate
pages; a functional specification should instead read as a coherent
technical handbook. Approved continuation of #374 and #479 after module
ownership. REQ-005/018/021/023/025: presentation only, no normative or
verification schema changes.

## Pilot and ordered implementation

1. Use the actual S97 normalized families: Box, round primitive dimensions,
   Tube, finite extrusion, Loft, Revolve, named Boolean join-edge provenance.
   Order them as a modeling workflow, not filesystem order. Introduce the
   chapter with the relationship between primitive/profile creation,
   solid-forming operations and combining bodies. Do not copy normative
   statements or API signatures into authored prose.
2. Current and candidate specification preview get one Solid Modeling
   chapter with contents and explicit family section anchors. Reuse
   canonical primary examples, formal behavior clauses, backend contracts,
   verification criteria and observed evidence from the existing family
   renderer. Keep detailed API signatures in the separate API reference.
   Preserve stable SPEC/BKS/VER anchors. Prefix repeated generic section
   headings. The seven S97 families have disjoint record identities;
   reject unexpected duplicate IDs rather than emit ambiguous anchors.
3. Preserve existing family URLs/fragments as compatibility detail pages,
   linked to/from the chapter; remove pilot families from normal current
   navigation/search to avoid duplicate reading results. Verification
   matrix links go to chapter VER anchors; guide cards target chapter
   sections when applicable. Nonpilot families remain in their current
   presentation until pilot review.
4. Historical step and shared historical/PR evidence views stay on the
   original family rendering. A stable lane missing any pilot family
   keeps the original view; never fabricate specification content.
5. Test actual source-only generation, completeness of all 32 SPEC,
   17 BKS and 55 VER IDs (S97 baseline), unique anchors, legacy detail
   URLs, matrix/guide links, no CAD. Render actual Hugo, check local
   links and search routes, and compare historical HTML byte identities
   with the already-qualified full-fetch baseline. Full primary and
   frozen snapshot guard still required for integration.

This pilot is not a new modeling step, no API or YAML contract edits, no
replacement of accepted test evidence. Chapter ordering is a presentation
choice; review it before expanding across the other domains.
