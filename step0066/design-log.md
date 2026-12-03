# Step0066 design log

Approved change 0089 on main, #268. Accepted S65 predecessor 1d426a507e56c727bddd6443ffa3e5ed009cbd91; identical qualified S65 tree to candidate 1d64c04c386cadf980880cfb800d40e41fd6af12. Production comparison pin 538faa7e999b5b40c111d1a7c105bbceb15c7ce5.

## Contract and design

S65 delegates standard labels directly to the native sketch.create command. S66 defines a neutral standard frame in shared geometry and uses explicit owner-component XZ axes, because SolidCraft's native XZ string chooses the opposite vertical direction. XY/YZ retain their existing native labels, to be verified against independent axes in the qualification. Reference and face sketches use their actual existing frames; no plane-specific path helper changes. Positive XZ normal changes from +Y to -Y. Solid mirror reflects across the same undirected plane; rectangular solid pattern already uses positive named axes. ExtrudeIR signed distances and native direction remain relative to the sketch frame. Named edge binding observes native sketch axes. Profile picks and sketch pattern inputs remain local. Mitcad bounded Box/fillet/hole adapter does not accept sketches; no new Mitcad capability.

## Migration inventory (initial review)

- examples/consumer_bracket/model.py: Up becomes Down, negative normal extent becomes positive; preserve native world bounds and hole positions.
- examples/extrude_xz/model.py and expected-ir.yml: negate signed distance to retain historical positive world Y extrusion; update protocol fixture to expect explicit frame.
- tests/backend/fixtures/wall_hook.py: local v now world Z; remove coordinate negation only in outline/window, keep world hole coordinates and BOTH unchanged. Inherited production STEP comparison remains authoritative.
- tests/backend/test_named_contour_native.py: reflect XZ local coordinates of existing rectangle, CornerBracket chain, derived Wall Hook outline/window; preserve old world geometry and assertions.
- tests/backend/test_named_contour_probe_native.py: reflect local v for XZ rectangle, keep observed edge and saved-edit proof.
- tests/unit/test_sketch_context.py: purely local IR, no change; shape-pattern tests already use world +X/+Z. BodyMirrorIR coordinate-plane reflection unaffected.
- Remaining source/fixture inventory and production convention verification are incomplete; audit all CI failures and preserve original geometry rather than weakening checks.

## Acceptance

New independent asymmetric profile tests cover all standard planes, positive/negative/symmetric extent, local direction helpers, native sketch axes, all prism vertices, volume and saved height edit. Separate selected-profile and named endpoint tests. Existing face/reference, pattern, arc and mirror suites remain; additional attached orientation and arc/sketch pattern tests may be needed. No external consumer or historical step edits. This candidate is not yet a qualified pin.

## Source and native audit follow-up

Production backend sketch.py blob a16d977fe180f01b192ded40e45e759cf2f8885a: _sketch_plane_frame explicit frame uses positive XZ +X/+Z, but _solidcraft_sketch_create sends the native principal-plane label for ordinary unrotated standalone cases. Thus the production source contains two orientation routes; do not claim identical legacy behavior or transplant it. S66's one documented neutral contract is deliberate.

Focused run 47095266774: 950 unit, 51 integration, 75 architecture, 334 native (all sixteen new standard-plane cases, migrated Bracket/Wall Hook including independent STEP comparison), 1 docs and 26 composition cases passed. Only Ruff formatting of the migrated named contour probe failed, corrected exactly. Add focused XZ sketch-local linear and mirror proofs; existing attached/face/reference suites remained green. Final qualification pending. No new Mitcad sketch support.
