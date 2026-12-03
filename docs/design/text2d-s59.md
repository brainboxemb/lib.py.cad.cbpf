# S71 Text2D — proposed contract and native feasibility

Status: maintainer approved earlier ordering 2026-12-03, public design for review. #198. Public API not implemented. Native feasibility #240 passed 47054890237 on SolidCraft 0.54.1; S71 follows accepted S70. Production Forge reference v0.30.1 at 538faa7e999b5b40c111d1a7c105bbceb15c7ce5, frontend/profiles.py blob 83d3c25df833813a93dcb9c1615ef65d5cf9f919. Production has Text2D(text, *, height=6.0, font="DejaVu Sans Bold"), native editable lettering, baseline-local placement. SolidCraft 0.54.1 reference sketch.text blob 452c7a603be73c70a66db0b62c0e0e2b2689b457 adds explicit native alignment, font styles, scalar baseline/height/angle, line spacing and text expressions.

## Proposed first public contract

    Text2D("FORGE", height=6, font="DejaVu Sans Bold").move(x=-15, y=-3)

Keep production spelling and baseline semantics; decide reproducible default font before implementation (production DejaVu Sans Bold vs runtime built-in Liberation Sans). Height is capital height in mm, not font point size. Preserve numeric expressions for height and local movement, plain authored text and font family. Non-empty text/font, finite positive height, typed geometry. Do not introduce text-to-polygons or an external font renderer. Native text owns glyph outlines and counters. Text2D belongs under Primitives2D; use the existing Sketch context and extrusion/Boolean operators. Multi-glyph text may have disconnected regions; do not silently union disconnected bodies, fill counters, or select only first region. For first proof use attached finite add/cut on an existing plate. Independent text extrusion and result cardinality require explicit evidence before advertising support.

## Native investigation and acceptance

- Use fixed known font and uppercase I (simple), O (counter), and two separated glyphs (IO). Record actual sketch.text result, curve IDs and region list, and whether native text identity remains available after sketch.finish.
- Use one bottom-anchored Box 60 x 40 x 5 with text on its exact top face. Raised letters and recessed engraving through existing attached extrude. Verify one target body, untouched bounds except raised Z, positive/negative volume delta, interior counter retained and separated glyphs all included. Derive expected material using native planar region area and independent volume measurement; additionally use actual point/section checks. Do not compare screenshots alone.
- Save/reopen; change height and placement parameters independently, verify native sketch expressions and changed geometry without recompiling. Verify font identity and missing-font behavior; no unreported fallback. Test text containing newline and non-ASCII only after native evidence.
- Explicitly review optional bold/italic, horizontal/vertical alignment, rotation and multiline spacing, font portability, and text-expression parameters. First native slice need not publish them. Existing Shape2D rotate or pattern contract must be either qualified or explicitly restricted; don't silently accept unsupported combinations.
- Neutral Text2DIR stores semantic text and scalar values; frontend owns validation, adapter owns native command and actual region identities; no generated outlines in IR. Mitcad capability remains unverified until proven. Existing architecture and composition gate remain mandatory.



## S71 implementation review (after S70)

Proposed default: preserve production DejaVu Sans Bold explicitly; do not
silently use native Liberation Sans. Runtime support for the tested font, exact saved font identity and missing-font rejection are proven by the IO experiments #240 and #295. First slice single nonblank line of
literal text in a single-entity attached sketch, with symbolic height and
baseline XY. Require the exact receiver and finite join/cut. Defer standalone
multi-body extrusion, mixed-entity sketches, text rotation, patterning,
point-selected profiles, text expressions, and multiline/unicode expansion
until independently qualified. Review these limits before implementation.

Native 0.54.1 sketch.text returns dynamic curves, created delta and link ID;
it does not report a fixed curve count or a font name in its response schema.
Keep that link in execution evidence only. Inspect the finished sketch and
validate all returned curve IDs, distinguish native construction/guide
curves, reject duplicate/unobserved identities and missing text regions.
Do not pass the complete glyph curve list as one boundary. The native
probe #240 selected observed profile outer loops excluding loops listed
as holes of another profile, preserving O's counter. In S71 verify each
chosen loop belongs to the text's actual returned curves and cover every
normal material region. Native profile selection must feed ExtrudeCommand
profiles and preserve one attached receiver. Do not rely on all_profiles
if it also fills counters. A narrow dynamic-region branch in existing
sketch execution is preferable to a general rewrite; current
SketchEntityCommand.curve_count and boundary aggregation intentionally
assume known contour size. Keep ordinary primitives on that path.

The existing native probe used IO, fixed font, raised/cut attached text,
height 6 -> 8 and baseline X -10 -> -5; 304 native tests passed.
Public API tests should additionally assert the unchanged geometry
path, exact native text link and profile list, saved editable expressions,
cap height and actual counter material. Test negative cases before native
mutation where possible. New source imports must be reflected in the
exact architecture guard and public API YAML bindings; use executable
documentation and native evidence. No unapproved public implementation.

Follow-up raw native boundary probe #295 at cb84cc1158e782f7a2ca5562b4eb830601c77190 investigates missing-font rejection, native edit_text on the saved link, actual counter/letter ray hits and standalone text cardinality. Native run 47121855951 passed all five new cases; overall formatting-only failure corrected at 72bb4cbd394d674cc443610b95f567869eb9020b, strengthened metadata/cardinality assertions awaiting rerun. Artifact 15730543408 inspected: native sketch.inspect.links contains {id: j1, kind: text, source: {type: text, font: DejaVu Sans Bold, text: IO, height: 6, at: [-10,-3], angle: 0}}. Direct edit_text after reopening retained j1, height 8, same font and baseline. IO creates 20 actual curves and 3 observed profiles; two material regions (areas 9.2833221701 and 21.6577136707 mm² at height 6), one counter (9.7374763857 mm²), correct raised/cut ray hits and area scaling. Unknown font explicitly rejected. Standalone IO native extrude returns two independently closed bodies, Body1 and Body2; one Shape is not a valid general result. Keep standalone sketch authoring as a possible separately reviewed scope; attached single-entity text add/cut is the proven one-body public target. Do not silently union or pick one glyph.

## Maintainer decision 2026-12-03

Approved the existing production-compatible Text2D API for attached sketch engraving and raised text, retaining all glyph regions and counters. Standalone text extrusion is a separate low-priority roadmap item #298; do not delay S71 or Shell for it. Proceed with implementation under change 0094. No multi-body API introduced here.
